#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Robin Dey (OpenKalki). Prepared with AI assistance (Kenny agent).
"""Reproducible open-source Bengali->English MT ensemble for the bd-minority paper.

Usage:
    python run_oss_mt.py ITEMS.tsv [--models opus,nllb,indictrans2,indictrans2rot,m2m100,argos] [--out .]

ITEMS.tsv columns used: id, source_sentence_bn (verbatim, never edited here).
Each item is NFC-normalised and split at Bengali sentence ends (। ? !); segments
are translated one by one (small models truncate long multi-sentence input) and
joined with a single space. Segments are recorded in outputs.jsonl.

Determinism: torch.manual_seed(0), torch.set_num_threads(N), greedy decoding
(do_sample=False, num_beams=1), max_new_tokens=256. Models are pinned to the HF
commit hash given in --revisions (JSON) or resolved at run time and recorded in
MODELS.tsv together with the sha256 of every weight file.

Outputs (appended / rewritten in --out):
    outputs.jsonl  one line per item x model
    MODELS.tsv     model id, revision, weight sha256(s), decoding params, status
"""
import argparse, csv, datetime, hashlib, json, os, platform, re, sys, time, traceback, unicodedata

SEED = 0
GEN = dict(do_sample=False, num_beams=1, max_new_tokens=256)
MODELS = {
    "opus": "Helsinki-NLP/opus-mt-bn-en",
    "nllb": "facebook/nllb-200-distilled-600M",
    "indictrans2": "ai4bharat/indictrans2-indic-en-dist-200M",  # gated on HF: needs token + accepted terms
    # ungated: rotary-PE IndicTrans2 indic-en 200M by co-author Raj Dabre (MIT), used when the gated repo is unavailable
    "indictrans2rot": "prajdabre/rotary-indictrans2-indic-en-dist-200M",
    "m2m100": "facebook/m2m100_418M",
    "argos": "argostranslate:bn->en",
}
WEIGHT_PAT = re.compile(r"\.(safetensors|bin|pt|model|spm|SRC|TGT)$|^sentencepiece|ctranslate2", re.I)


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def split_sents(s):
    s = unicodedata.normalize("NFC", s).strip()
    return [p.strip() for p in re.split(r"(?<=[।?!])\s+", s) if p.strip()]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fetch(model_id, revision):
    from huggingface_hub import HfApi, snapshot_download
    if not revision:
        revision = HfApi().model_info(model_id).sha
    # prefer safetensors when present; otherwise pytorch_model.bin
    files = HfApi().list_repo_files(model_id, revision=revision)
    has_st = any(f.endswith(".safetensors") for f in files)
    ign = ["*.h5", "*.msgpack", "*.onnx", "*.ot", "*.tflite", "onnx/*", "*.gguf"]
    ign += ["*.bin"] if has_st else ["*.safetensors"]
    path = snapshot_download(model_id, revision=revision, ignore_patterns=ign)
    hashes = {}
    for root, _, fs in os.walk(path):
        for f in sorted(fs):
            if WEIGHT_PAT.search(f):
                p = os.path.join(root, f)
                hashes[os.path.relpath(p, path)] = sha256(os.path.realpath(p))
    return path, revision, hashes


def load_hf(key, path):
    import torch
    torch.manual_seed(SEED)
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
    if key.startswith("indictrans2"):
        from IndicTransToolkit.processor import IndicProcessor
        tok = AutoTokenizer.from_pretrained(path, trust_remote_code=True)
        model = AutoModelForSeq2SeqLM.from_pretrained(path, trust_remote_code=True, torch_dtype=torch.float32).eval()
        ip = IndicProcessor(inference=True)

        def tr(seg):
            batch = ip.preprocess_batch([seg], src_lang="ben_Beng", tgt_lang="eng_Latn")
            enc = tok(batch, truncation=True, padding="longest", return_tensors="pt", return_attention_mask=True)
            with torch.no_grad():
                out = model.generate(**enc, use_cache=True, min_length=0, **GEN)
            dec = tok.batch_decode(out, skip_special_tokens=True, clean_up_tokenization_spaces=True)
            return ip.postprocess_batch(dec, lang="eng_Latn")[0]
        return tr

    if key == "nllb":
        tok = AutoTokenizer.from_pretrained(path, src_lang="ben_Beng")
    elif key == "m2m100":
        tok = AutoTokenizer.from_pretrained(path)
        tok.src_lang = "bn"
    else:
        tok = AutoTokenizer.from_pretrained(path)
    legacy = os.path.join(path, "pytorch_model.bin")
    if os.path.exists(legacy) and not any(f.endswith(".safetensors") for f in os.listdir(path)):
        # Helsinki-NLP/opus-mt-bn-en ships only a pre-PyTorch-1.6 (non-zip) pickle,
        # which torch>=2.6 refuses with weights_only=True. Load it explicitly from the
        # official repo (sha256 recorded in MODELS.tsv) and pass the state dict in.
        sd = torch.load(legacy, map_location="cpu", weights_only=False)
        from transformers import AutoConfig
        cfg = AutoConfig.from_pretrained(path)
        model = AutoModelForSeq2SeqLM.from_config(cfg)
        missing, unexpected = model.load_state_dict(sd, strict=False)
        model.tie_weights()
        # only position-embedding buffers (sinusoidal, recomputed) may be missing
        bad = [k for k in missing if "embed_positions" not in k and "lm_head" not in k]
        if bad or unexpected:
            raise RuntimeError(f"state_dict mismatch missing={bad} unexpected={unexpected}")
        model = model.eval()
    else:
        model = AutoModelForSeq2SeqLM.from_pretrained(path).eval()
    extra = {}
    if key == "nllb":
        extra["forced_bos_token_id"] = tok.convert_tokens_to_ids("eng_Latn")
    elif key == "m2m100":
        extra["forced_bos_token_id"] = tok.get_lang_id("en")

    def tr(seg):
        enc = tok(seg, return_tensors="pt", truncation=True, max_length=512)
        with torch.no_grad():
            out = model.generate(**enc, **GEN, **extra)
        return tok.batch_decode(out, skip_special_tokens=True)[0]
    return tr


def load_argos():
    # Default Stanza sentence splitter crashes for bn (KeyError 'packages' in stanza 1.10);
    # items are already split per sentence above, so use the light MiniSBD splitter.
    os.environ.setdefault("ARGOS_CHUNK_TYPE", "MINISBD")
    import argostranslate.package as ap, argostranslate.translate as at
    ap.update_package_index()
    pk = [p for p in ap.get_available_packages() if p.from_code == "bn" and p.to_code == "en"]
    if not pk:
        raise RuntimeError("no Argos bn->en package in index")
    p = pk[0]
    dl = p.download()
    h = sha256(dl)
    ap.install_from_path(dl)
    t = at.get_translation_from_codes("bn", "en")
    meta = {"revision": f"argos-package {p.package_version} ({os.path.basename(dl)})", "hashes": {os.path.basename(dl): h}}
    return (lambda seg: t.translate(seg)), meta


def main():
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("items")
    ap_.add_argument("--models", default="opus,nllb,indictrans2,indictrans2rot,m2m100,argos")
    ap_.add_argument("--out", default=".")
    ap_.add_argument("--revisions", default=None, help="JSON {model_id: commit} to pin exact revisions")
    ap_.add_argument("--threads", type=int, default=6)
    a = ap_.parse_args()

    import torch
    torch.manual_seed(SEED)
    torch.set_num_threads(a.threads)
    revs = json.load(open(a.revisions)) if a.revisions else {}
    rows = list(csv.DictReader(open(a.items, encoding="utf-8"), delimiter="\t"))
    os.makedirs(a.out, exist_ok=True)
    outp = os.path.join(a.out, "outputs.jsonl")
    mpath = os.path.join(a.out, "MODELS.tsv")
    mrows = {}
    if os.path.exists(mpath):
        for r in csv.DictReader(open(mpath, encoding="utf-8"), delimiter="\t"):
            mrows[r["key"]] = r
    env = f"python {platform.python_version()}; torch {torch.__version__}; {platform.platform()}"

    for key in [k.strip() for k in a.models.split(",") if k.strip()]:
        mid = MODELS[key]
        t0 = time.time()
        rec = {"key": key, "model_id": mid, "revision": "", "weight_sha256": "",
               "decoding": json.dumps(GEN if key != "argos" else {"argos": "default (CTranslate2 beam as packaged)"}),
               "status": "", "load_s": "", "translate_s": "", "env": env}
        try:
            if key == "argos":
                tr, meta = load_argos()
                rec["revision"], hashes = meta["revision"], meta["hashes"]
            else:
                from huggingface_hub import HfApi
                rec["revision"] = revs.get(mid) or HfApi().model_info(mid).sha
                path, rev, hashes = fetch(mid, rec["revision"])
                tr = load_hf(key, path)
            rec["weight_sha256"] = "; ".join(f"{k}={v}" for k, v in sorted(hashes.items()))
            rec["load_s"] = f"{time.time() - t0:.1f}"
            t1 = time.time()
            with open(outp, "a", encoding="utf-8") as fo:
                for r in rows:
                    segs = split_sents(r["source_sentence_bn"])
                    outs = [tr(s) for s in segs]
                    fo.write(json.dumps({"id": r["id"], "model": mid, "revision": rec["revision"],
                                         "output": " ".join(o.strip() for o in outs),
                                         "segments": [{"bn": s, "en": o} for s, o in zip(segs, outs)],
                                         "decoding": json.loads(rec["decoding"]), "utc": utc()},
                                        ensure_ascii=False) + "\n")
                    print(key, r["id"], "|", " ".join(outs), flush=True)
            rec["translate_s"] = f"{time.time() - t1:.1f}"
            rec["status"] = "OK"
        except Exception as e:
            traceback.print_exc()
            rec["status"] = f"FAILED: {type(e).__name__}: {str(e)[:300]}".replace("\t", " ").replace("\n", " ")
        mrows[key] = rec
        with open(mpath, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rec.keys()), delimiter="\t")
            w.writeheader()
            for v in mrows.values():
                w.writerow({k: v.get(k, "") for k in rec.keys()})
        print(f"== {key}: {rec['status']} load {rec['load_s']}s translate {rec['translate_s']}s", flush=True)


if __name__ == "__main__":
    main()
