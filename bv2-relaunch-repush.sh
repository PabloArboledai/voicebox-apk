#!/bin/bash
cd ~/workspace/voicebox-apk || exit 1
ts=$(TZ=America/Ciudad_Juarez date '+%F %T %Z')
if pgrep -f '[x]-kaggle-vigilante.py' >/dev/null; then echo "vigilante_ya_vivo $(pgrep -f '[x]-kaggle-vigilante.py'|tr '\n' ' ')"
else echo "BV2 RELANZAMIENTO $ts vigilante muerto (runtime restart ~02:19 MST), relanzando unico" >> audios/continuo-kaggle/vigilante-x.log
setsid nohup ~/.venv-kaggle/bin/python x-kaggle-vigilante.py >> audios/continuo-kaggle/vigilante-x.log 2>&1 < /dev/null & echo "vigilante_nuevo_pid=$!"; fi
if pgrep -f '[x]-repush-loop.sh' >/dev/null; then echo "repush_ya_vivo $(pgrep -f '[x]-repush-loop.sh'|tr '\n' ' ')"
else echo "BV2 RELANZAMIENTO $ts repush muerto (runtime restart ~02:19 MST), relanzando unico" >> bu-repush.log
setsid nohup bash x-repush-loop.sh >> bu-repush.log 2>&1 < /dev/null & echo "repush_nuevo_pid=$!"; fi
sleep 3; pgrep -af '[x]-kaggle-vigilante.py|[x]-repush-loop.sh'; TZ=America/Ciudad_Juarez date '+%T %Z'
