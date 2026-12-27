#!/bin/bash
# bash araclar/parca_kaydet.sh <sahne> <ses.wav> <çıktı.mp4> [parça=4]  : sahneyi paralel parçalarla kaydeder, birleştirir (FFMPEG env)
set -e;  s=$1; w=$2; o=$3; n=${4:-4}; d=$(mktemp -d); L=$(python -c "import json;print(json.load(open('iso/sahneler/$s.json',encoding='utf8'))['sure'])"); P=()
for i in $(seq 0 $((n-1))); do a=$(python -c "print(round($L*30*$i/$n)/30)"); b=$(python -c "print(round($L*30*($i+1)/$n)/30)"); node iso/kaydet.js $s --v sahneler/$s.json --bas $a --son $b --cikti $d/p$i.mp4 --crf ${CRF:-19} > $d/l$i.txt 2>&1 & P+=($!); echo "file 'p$i.mp4'" >> $d/l.txt; done
for p in ${P[@]}; do wait $p; done; tail -qn1 $d/l*.txt  || true; "$FFMPEG" -v error -y -f concat -safe 0 -i "$(cygpath -m $d)/l.txt" -i "$w" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest "$o"; ls -la "$o"
