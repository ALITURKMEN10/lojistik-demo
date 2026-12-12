#!/bin/bash
cd /Users/aliturkmen/lojistek-demo
set -a
source .env
set +a
/Users/aliturkmen/lojistek-demo/.venv/bin/python uyari.py >> uyari_log.txt 2>&1