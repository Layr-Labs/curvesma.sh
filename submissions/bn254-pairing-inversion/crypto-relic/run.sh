#!/bin/sh
# crypto-relic bn254-pairing-inversion: reproduce the cost model
# (GT-DLP ledger plus the charged conversion line).
set -e
cd "$(dirname "$0")"
python3 workmodel.py
