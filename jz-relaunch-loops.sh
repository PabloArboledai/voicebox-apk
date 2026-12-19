#!/bin/bash
# JZ relanza loops unicos setsid si muertos (16074/16075 muertos tras reinicio VM en JZ, verificados ps vacio). Anti-duplicado pgrep exacto.
set -u
cd /home/hatch/workspace/voicebox-apk || exit 1
OUT=/home/hatch/workspace/voicebox-apk
if pgrep -f "fc-vigilante.py" >/dev/null || pgrep -f "fc-repush-loop.sh" >/dev/null; then
  echo "YA_EXISTEN"; pgrep -af "fc-vigilante.py|fc-repush-loop.sh"; exit 9
fi
setsid nohup python3 fc-vigilante.py >> fc-vigilante.log 2>&1 < /dev/null &
echo "vigilante_pid=$!" > "$OUT/jz-loops.txt"
setsid nohup bash /home/hatch/workspace/voicebox-apk/fc-repush-loop.sh >> /home/hatch/fc-repush.log 2>&1 < /dev/null &
echo "repush_pid=$!" >> "$OUT/jz-loops.txt"
sleep 5
cat "$OUT/jz-loops.txt"
pgrep -af "fc-vigilante.py|fc-repush-loop.sh" | tee -a "$OUT/jz-loops.txt"
PIDS=$(sed -n 's/.*_pid=//p' "$OUT/jz-loops.txt" | tr '\n' ',' | sed 's/,$//')
ps -o pid,ppid,sid,etime,cmd -p "$PIDS" | tee -a "$OUT/jz-loops.txt"
echo "JZ_LOOPS_RELAUNCHED $(date -u +%FT%TZ)" | tee -a "$OUT/jz-loops.txt"
