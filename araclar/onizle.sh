#!/bin/bash
# bash araclar/onizle.sh <sahne> <klasör> <t1,t2,..> [sütun] [genişlik] : kareleri çizer, <klasör>/sheet.jpg tablosu yapar
[ -n "$3" ] || { echo "kullanım: onizle.sh <sahne> <klasör> <t1,t2,..>"; exit 1; }
rm -rf "$2"; mkdir -p "$2"; (cd "$(dirname "$0")/.." && node iso/kaydet.js "$1" --v "sahneler/$1.json" --kare "$3" --cikti "$2" 2>&1 | grep -iE "error|hata|at |KONSOL" | grep -v 404 | head -5; python araclar/kare_tablosu.py "$2" "${4:-4}" "${5:-360}")
