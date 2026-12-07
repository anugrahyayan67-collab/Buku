#!/bin/bash
# Pakai: ./build.sh bab01 "Bab 1 Kapan Satu Getaran Selesai?"   atau   ./build.sh semua
set -e; cd "$(dirname "$0")"; R=$PWD
if [ "$1" = semua ]; then dirs=(pembuka $(ls -d bab?? 2>/dev/null) $(ls -d penutup akhir 2>/dev/null || true)); out=Bengkel-Ilmuwan-Jilid-1; sub="Jilid 1: Dari Satu Ayunan sampai Cahaya"
else dirs=($1); out=$1; sub="$2"; fi
tmp=$R/_build; rm -rf $tmp; mkdir -p $tmp
cat > $tmp/_all.md <<M
---
title: "Bengkel Ilmuwan"
subtitle: "$sub"
author: "Osilasi, Gelombang, Bunyi, dan Optik Gelombang · naskah kerja"
lang: id
---

M
for d in "${dirs[@]}"; do for f in $(ls $d/[a-z]-*.md | sort); do sed "s#](fig/#]($R/$d/fig/#g" "$f" >> $tmp/_all.md; printf '\n\n' >> $tmp/_all.md; done; done
pandoc $tmp/_all.md -s --mathml --toc --toc-depth=2 -c $R/alat/buku.css -o $tmp/_all.html
perl -0pi -e 's#<mn>(\d+)</mn><mo>,</mo><mn>(\d+)</mn>#<mn>$1,$2</mn>#g; s#<mn>(\d+)</mn><mo>,</mo><msup><mn>(\d+)</mn>#<msup><mn>$1,$2</mn>#g' $tmp/_all.html
python3 alat/gaya.py $tmp/_all.html
node alat/topdf.cjs "$tmp/_all.html" "$R/$out.pdf" "Bengkel Ilmuwan · $sub"
echo "built $out.pdf"
