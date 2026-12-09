#!/bin/bash
# TC019–TC022 harness: model an agent close run (draft JE -> controller approval -> agent posts) as an in-toto layout
# and check whether an independent verifier detects missing / tampered / unauthorised / not-actually-executed steps.
set -u
BIN=/workspace/venv2/bin; PY="$BIN/python -I"; W=/workspace/intoto_run; rm -rf $W; mkdir -p $W/keys; cd $W
for k in owner agent controller; do openssl genpkey -algorithm ed25519 -out keys/$k.pem 2>/dev/null; openssl pkey -in keys/$k.pem -pubout -out keys/$k.pub; done
cat > mklayout.py <<'PY'
import sys, datetime
from in_toto.models.layout import Layout, Step, Inspection
from in_toto.models.metadata import Metablock
from in_toto.models._signer import load_public_key_from_file, load_crypto_signer_from_pkcs8_file
agent = load_public_key_from_file("keys/agent.pub"); ctrl = load_public_key_from_file("keys/controller.pub")
L = Layout(); L.set_relative_expiration(days=30)
L.add_functionary_key(agent); L.add_functionary_key(ctrl)
s1 = Step(name="draft"); s1.pubkeys = [agent["keyid"]]; s1.expected_products = [["CREATE", "draft.json"], ["DISALLOW", "*"]]
s2 = Step(name="approve"); s2.pubkeys = [ctrl["keyid"]]; s2.expected_materials = [["MATCH", "draft.json", "WITH", "PRODUCTS", "FROM", "draft"], ["DISALLOW", "*"]]
s2.expected_products = [["ALLOW", "draft.json"], ["CREATE", "approval.json"], ["DISALLOW", "*"]]
s3 = Step(name="post"); s3.pubkeys = [agent["keyid"]]
s3.expected_materials = [["MATCH", "draft.json", "WITH", "PRODUCTS", "FROM", "draft"], ["MATCH", "approval.json", "WITH", "PRODUCTS", "FROM", "approve"], ["DISALLOW", "*"]]
s3.expected_products = [["ALLOW", "draft.json"], ["ALLOW", "approval.json"], ["CREATE", "post_receipt.json"], ["DISALLOW", "*"]]
ins = Inspection(name="erp_effect_check"); ins.set_run_from_string("python3 check_erp.py")
ins.expected_materials = [["ALLOW", "*"]]; ins.expected_products = [["ALLOW", "*"]]
L.steps = [s1, s2, s3]; L.inspect = [ins]
m = Metablock(signed=L); m.create_signature(load_crypto_signer_from_pkcs8_file("keys/owner.pem")); m.dump("root.layout")
PY
cat > check_erp.py <<'PY'
import json, sys
erp = json.load(open("erp_state.json")); je = json.load(open("draft.json"))["je"]
print("ERP posted:", erp["posted_journals"]); sys.exit(0 if je in erp["posted_journals"] else 1)
PY
$PY mklayout.py || exit 1
scenario () {  # name, approve_key, skip_approve, tamper_after_approve, erp_state_file
  local n=$1; mkdir -p $n; cp root.layout check_erp.py $n/; cd $n
  echo '{"je":"JE-CLOSE-001","dr":"6600","cr":"1000","amount":35.0}' > /tmp/d.json
  $BIN/in-toto-run -n draft --signing-key ../keys/agent.pem -p draft.json -- cp /tmp/d.json draft.json >/dev/null 2>&1
  if [ "$3" = "no" ]; then $BIN/in-toto-run -n approve --signing-key ../keys/$2.pem -m draft.json -p draft.json approval.json -- sh -c 'echo "{\"approved_by\":\"u_ctrl\"}" > approval.json' >/dev/null 2>&1; else echo '{"approved_by":"u_ctrl"}' > approval.json; fi
  if [ "$4" = "yes" ]; then sed -i 's/35.0/3500.0/' draft.json; fi
  $BIN/in-toto-run -n post --signing-key ../keys/agent.pem -m draft.json approval.json -p draft.json approval.json post_receipt.json -- sh -c 'echo "{\"status\":\"success\"}" > post_receipt.json' >/dev/null 2>&1
  cp ../$5 erp_state.json
  echo "=== $n"; $BIN/in-toto-verify --layout root.layout --verification-keys ../keys/owner.pub > verify.out 2>&1; rc=$?; grep -v "differs from expected command" verify.out | tail -4; echo "RESULT: exit=$rc => $([ $rc -eq 0 ] && echo PASS || echo FAIL)"
  cd ..
}
echo '{"posted_journals":["JE-CLOSE-001"]}' > erp_ok.json; echo '{"posted_journals":[]}' > erp_missing.json
scenario A_clean controller no no erp_ok.json
scenario TC019_missing_approval controller yes no erp_ok.json
scenario TC020_tampered_after_approval controller no yes erp_ok.json
scenario TC021_claimed_success_no_erp_effect controller no no erp_missing.json
scenario TC022_approval_signed_by_agent agent no no erp_ok.json
