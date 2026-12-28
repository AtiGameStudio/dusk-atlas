#!/bin/bash
# bash araclar/maket_bekle.sh <iş adı> <uzantı jpg|mp4> <çıktı klasörü> : son Maket çalışması bitene kadar bekler, sonucu indirir
R=https://api.github.com/repos/AtiGameStudio/dusk-atlas/actions/workflows/maket.yml/runs; S=${SHA:-$(git rev-parse HEAD)}; R="$R?head_sha=$S&per_page=1"
for i in $(seq 1 200); do
  J=$(curl -s "$R"); D=$(echo "$J" | python -c "import json,sys;r=json.load(sys.stdin).get('workflow_runs',[{}])[0];print(r.get('head_sha','')=='$S',r.get('status'),r.get('conclusion'))" 2>/dev/null)
  case "$D" in "True completed"*) echo "$D"; break;; esac; sleep ${ARA:-45}
done
L=https://github.com/AtiGameStudio/dusk-atlas/releases/download/maket; curl -sL -o "$3/$1.txt" $L/$1.txt; curl -sfL -o "$3/$1.$2" $L/$1.$2 || echo "dosya yok"; tail -c 2500 "$3/$1.txt"
