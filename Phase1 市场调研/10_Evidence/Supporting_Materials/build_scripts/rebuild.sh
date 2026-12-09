#!/bin/bash
# Regenerate all Excel deliverables from source_data and cache formula values with LibreOffice.
cd "$(dirname "$0")" && python3 build_all.py && python3 gen_feature_definitions.py >/dev/null
RECALC=${RECALC:-recalc.py}
for f in $(find ../../.. -name "*.xlsx"); do python3 $RECALC "$f" 90 | grep -q '"total_errors": 0' || echo "FORMULA ERRORS: $f"; done
echo rebuild done
