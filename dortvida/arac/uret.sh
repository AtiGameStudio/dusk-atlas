#!/bin/sh
# Bir Dört Vida videosunu baştan sona üretir: sh dortvida/arac/uret.sh <sahne> <çalışma klasörü> [konusmasiz]
# İçinde a/ = İngilizce, tr/ = Türkçe anlatım parçaları (osl_anlat.py). Çıktı: <sahne>.mp4 + <sahne>_tr.m4a (YouTube Türkçe ses kanalı)
A=$1; S=$2; cd "$(dirname "$0")/../../iso" || exit 1
case $A in dv_*) SES=dv_ses.py;; *) SES=osl_ses.py;; esac
if [ "$3" = konusmasiz ]; then nice -n 15 python $SES $A "$S/$A.wav"; else
nice -n 15 python $SES $A "$S/$A.wav" "$S/a"; nice -n 15 python $SES $A "$S/${A}_tr.wav" "$S/tr" && "$FFMPEG" -v error -y -i "$S/${A}_tr.wav" -c:a aac -b:a 160k "$S/${A}_tr.m4a"; fi
[ "$3" = ses ] || nice -n 15 node kaydet.js $A --v sahneler/$A.json --ses "$S/$A.wav" --cikti "$S/$A.mp4" | tail -1
