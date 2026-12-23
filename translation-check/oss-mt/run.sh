#!/bin/bash
# Exact invocation used for the published run.
cd "$(dirname "$0")"
source venv/bin/activate
export HF_HOME="$PWD/hf-cache" ARGOS_PACKAGES_DIR="$PWD/argos-packages" XDG_DATA_HOME="$PWD/xdg-data" XDG_CACHE_HOME="$PWD/xdg-cache" XDG_CONFIG_HOME="$PWD/xdg-config"
export ARGOS_CHUNK_TYPE=MINISBD PYTHONHASHSEED=0 TOKENIZERS_PARALLELISM=false
nice -n 15 python run_oss_mt.py ITEMS.tsv --revisions revisions.json --threads 6 --models opus,nllb,indictrans2,indictrans2rot,m2m100,argos
