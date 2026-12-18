#!/bin/bash
for i in $(seq 1 36); do
  echo "REPUSH $i $(date -u +%FT%TZ)"
  python3 ~/workspace/kaggle-models-monorepo/ops/orchestrator/orch.py run kaggle-testing --agent voicebox-x-kaggle --timeout 1800 -- ~/.venv-kaggle/bin/python ~/workspace/voicebox-apk/fc-repush-once.py w-cpu w-tpu w-cpu2 w-gpu
  sleep 1200
done
