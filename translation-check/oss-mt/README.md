# Open-source MT check: Bengali → English (bd-minority paper, Supplementary S3)

Run by Kenny (AI agent, for Robin Dey / OpenKalki) on **22 Dec 2026, 13:15:49–13:21:16 UTC**.
This is the **local open-source** part of the translation check. PRESS covers web MT, LLM and gloss.

## What was run
- **Input:** `ITEMS.tsv` (PRESS, 33 items), sha256 `834d5bd1bdf3daa790519b8bc6c03e2c53d35a838053880e4149a6b842a04049`. The Bengali was read from the file exactly as stored. Nothing was retyped.
- **Script:** `run_oss_mt.py`, sha256 `1c4dec3e56a25f46259686a81627eab4e6ac82108e831300f697c045f22a4b6d`. The exact command is in `run.sh` and the full console output is in `run.log`.
- **Models:** pinned by Hugging Face commit in `revisions.json`. Weight and tokenizer sha256 hashes are in `MODELS.tsv`.

| key | model | status |
|---|---|---|
| opus | Helsinki-NLP/opus-mt-bn-en @098d4270 | OK |
| nllb | facebook/nllb-200-distilled-600M @f8d333a0 (src `ben_Beng` → `eng_Latn`) | OK |
| indictrans2 | ai4bharat/indictrans2-indic-en-dist-200M @d66a2122 | **FAILED: gated repo on HF (401).** It needs an HF account that has accepted AI4Bharat's terms, and none was available. |
| indictrans2rot | prajdabre/rotary-indictrans2-indic-en-dist-200M @00213ee8 (MIT) | OK. This is the ungated stand-in: the IndicTrans2 indic-en 200M model with rotary position embeddings, published by IndicTrans2 co-author Raj Dabre, run with IndicTransToolkit 1.1.1 preprocessing. **It is not the gated ai4bharat checkpoint.** |
| m2m100 | facebook/m2m100_418M @55c2e61b (src `bn`) | OK |
| argos | Argos Translate package translate-bn_en 1.9 (CTranslate2) | OK |

- **Decoding (HF models):** greedy (`do_sample=False, num_beams=1, max_new_tokens=256`), `torch.manual_seed(0)`, 6 threads, fp32 on CPU. Argos uses its packaged default decoding, with `ARGOS_CHUNK_TYPE=MINISBD` because its default Stanza splitter crashes for `bn`.
- **Segmentation:** each item is NFC-normalised and split at `।`, `?` and `!`. Each segment is translated on its own and the results are joined with a space. Per-segment pairs are in `outputs.jsonl`.
- **Determinism:** a trial run and the final run produced **identical** outputs (132/132 item×model pairs compared).
- **Known deviation:** `opus-mt-bn-en` ships only a pre-PyTorch-1.6 pickle, so it is loaded with `torch.load(weights_only=False)` from the official repo. Its sha256 is recorded in `MODELS.tsv`.

## Machine
A separate CPU machine: Intel Xeon E5-2699 v4 @ 2.20 GHz, 8 vCPU, 11 GiB RAM, no GPU, Ubuntu 24.04.5 LTS, kernel 6.8.0-155, Python 3.12.3. Exact package versions are in `requirements.lock.txt` (key ones: torch 2.16.0+cpu, transformers 4.51.3, IndicTransToolkit 1.1.1, argostranslate 1.11.0, ctranslate2 4.9.4). transformers 5.x is not used because IndicTransToolkit 1.1.1 fails to import with it.

## Reproduce
```bash
python3 -m venv venv && source venv/bin/activate
pip install torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.lock.txt   # (drop the torch line if it conflicts with the CPU wheel)
./run.sh                               # = python run_oss_mt.py ITEMS.tsv --revisions revisions.json ...
```
`outputs.jsonl` is appended to and `MODELS.tsv` is rewritten, so start from an empty directory. Under these conditions a rerun should give byte-identical outputs.

## Files
- `outputs.jsonl`: one record per item × model, with output, segments, revision, decoding and UTC time.
- `MODELS.tsv`: model, revision, weight sha256, decoding, status and timings.
- `SUMMARY.tsv`: our English next to each model's output, plus Kenny's verdict (AGREE / MINOR / DISAGREE) with a one-line reason.

## How to read the verdicts
The verdicts are about **meaning**. The small models (opus-mt, m2m100, Argos) often garble names and drop clauses on news Bengali. NLLB and IndicTrans2 are the reliable systems here. A verdict is DISAGREE only when a reliable output conflicts in meaning with our English **and** the Bengali supports that output. A garbled small-model output alone does not count. Kenny also read every Bengali sentence directly. This is a machine check, not a certified translation.
