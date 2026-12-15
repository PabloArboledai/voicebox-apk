#!/bin/bash
# CM4 oleada Y: push SOLO bajo lock kaggle-testing (patron x-repush-loop.sh).
# Uso: bash y-oleada.sh --accounts-file <lista-cm3.json> [--check-only|--dry-run]
# No toca vigilante pid5017 ni repush pid5108 (oleadas W/X siguen su curso).
set -u
cd ~/workspace/voicebox-apk || exit 1
echo "Y_OLEADA $(TZ=America/Ciudad_Juarez date '+%F %T %Z') args: $*"
python3 ~/workspace/kaggle-models-monorepo/ops/orchestrator/orch.py run kaggle-testing \
  --agent voicebox-y-kaggle --timeout 3600 -- \
  ~/.venv-kaggle/bin/python ~/workspace/voicebox-apk/y-kaggle-push-sdk.py "$@"
