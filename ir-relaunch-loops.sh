#!/bin/bash
# IR relanza loops unicos setsid si muertos (3660/3661 muertos por restart). Anti-duplicado pgrep exacto.
set -u
cd /home/hatch/workspace/voicebox-apk || exit 1
VIG="fc-vigilante.py"
REP="fc-repush-loop.sh"
if pgrep -f "$VIG" >/dev/null || pgrep -f "$REP" >/dev/null; then
  echo "YA_EXISTEN"
  pgrep -af "$VIG|$REP"
  exit 9
fi
setsid nohup python3 "$VIG" >> fc-vigilante.log 2>&1 < /dev/null &
echo "vigilante_pid=$!" > ir-loops.txt
setsid nohup bash "/home/hatch/workspace/voicebox-apk/$REP" >> /home/hatch/fc-repush.log 2>&1 < /dev/null &
echo "repush_pid=$!" >> ir-loops.txt
sleep 5
cat ir-loops.txt
pgrep -af "$VIG|$REP"
PIDS=$(sed -n 's/.*_pid=//p' ir-loops.txt | tr '\n' ',' | sed 's/,$//')
ps -o pid,ppid,sid,etime,cmd -p "$PIDS"
echo "IR_LOOPS_RELAUNCHED $(date -u +%FT%TZ)"
