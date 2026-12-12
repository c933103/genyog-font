#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
c=1f06b99e2ca9ba1aa06dc26701e1a900ffa57a91
curl -fsSL "https://api.github.com/repos/c933103/genyog-font/git/trees/$c?recursive=1" -o tree.json
for loc in TC TW; do
  name="GenYoGothic2${loc}-R.otf"
  curl -fsSL "https://raw.githubusercontent.com/c933103/genyog-font/$c/otf/$loc/$name" -o "$name"
done
curl -fsSL 'https://github.com/c933103/cjkfont1/releases/download/v0.102/CJKFont1-0.102-KX-Regional-Subsets.zip' -o kx.zip
printf 'cf46a18cb6c1ed08c7e9f82c04b6fe4ab460ae71e4e6439c3bc0c57c4fe61344  kx.zip\n' | sha256sum -c
unzip -jo kx.zip '*/SubsetOTF/Sans/*-Regular.otf' '*/OTC/Sans/Regular.ttc'
python verify-genyo-kx.py
