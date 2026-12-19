#!/bin/bash
# KK relanza loops unicos setsid si muertos (2461/2462 muertos, VM restart ~18:10 UTC). Anti-duplicado pgrep exacto.
set -u
cd /home/hatch/workspace/voicebox-apk || exit 1
OUT=/home/hatch/workspace/kk-voicebox-20261219
if pgrep -f "fc-vigilante.py" >/dev/null || pgrep -f "fc-repush-loop.sh" >/dev/null; then
  echo "YA_EXISTEN"; pgrep -af "fc-vigilante.py|fc-repush-loop.sh"; exit 9
fi
setsid nohup python3 fc-vigilante.py >> fc-vigilante.log 2>&1 < /dev/null &
echo "vigilante_pid=$!" > "$OUT/kk-loops.txt"
setsid nohup bash /home/hatch/workspace/voicebox-apk/fc-repush-loop.sh >> /home/hatch/fc-repush.log 2>&1 < /dev/null &
echo "repush_pid=$!" >> "$OUT/kk-loops.txt"
sleep 5
cat "$OUT/kk-loops.txt"
pgrep -af "fc-vigilante.py|fc-repush-loop.sh" | tee -a "$OUT/kk-loops.txt"
PIDS=$(sed -n 's/.*_pid=//p' "$OUT/kk-loops.txt" | tr '\n' ',' | sed 's/,$//')
ps -o pid,ppid,sid,etime,cmd -p "$PIDS" | tee -a "$OUT/kk-loops.txt"
echo "KK_LOOPS_RELAUNCHED $(date -u +%FT%TZ)" | tee -a "$OUT/kk-loops.txt"
