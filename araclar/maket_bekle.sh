#!/bin/bash
# bash araclar/maket_bekle.sh <iş adı> <uzantı jpg|mp4> <çıktı klasörü> : sonuç "maket" release'ine düşene kadar bekler (API sorgusu yok, sınıra takılmaz).
# Her denemede YENİ iş adı ver; eski adın dosyası hazır sanılır.
L=https://github.com/AtiGameStudio/dusk-atlas/releases/download/maket
for i in $(seq 1 ${SAY:-240}); do curl -sfIL -o /dev/null "$L/$1.txt" && break; sleep ${ARA:-45}; done
sleep 8; curl -sfL -o "$3/$1.txt" "$L/$1.txt" || { echo "zaman doldu"; exit 1; }; curl -sfL -o "$3/$1.$2" "$L/$1.$2" && echo "indi $1.$2" || echo "çizim başarısız, günlük:"; tail -c 1500 "$3/$1.txt"
