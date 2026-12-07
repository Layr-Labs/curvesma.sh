#!/bin/sh
# crypto-relic bn254-gt-dlp: reproduce the cost model and the toy
# yield experiment. No network access needed.
set -e
cd "$(dirname "$0")"
python3 workmodel.py
python3 toy_experiment.py
