#!/usr/bin/env bash

# This generates the same codeplug as generate.py
# using bash scripting. Linux or macOS only.

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
OUTPUT=${OUTPUT:-$DIR/../../OUTPUT}
python -m dzcb \
    --pnwdigital \
    --seattledmr \
    --default-k7abd \
    --k7abd $DIR/k7abd \
    --repeaterbook-proximity-csv "$DIR/prox.csv" \
    --repeaterbook-state washington oregon \
    --scanlists-json "$DIR/scanlists.json" \
    --order "$DIR/order.csv" \
    --replacements "$DIR/replacements.csv" \
    --farnsworth-template-json "$DIR/k7ko-md-uv380.json" \
    --farnsworth-template-json "$DIR/ka7maf-md-uv380.json" \
-- $OUTPUT/$(basename "$DIR")
