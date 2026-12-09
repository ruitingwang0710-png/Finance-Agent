# Docling conversion test on synthetic invoices (TC001-TC003). Records success/failure honestly.
import sys, time, json, traceback, os
from docling.document_converter import DocumentConverter
inv = sys.argv[1]; out = sys.argv[2]
files = sorted(f for f in os.listdir(inv) if f.endswith('.pdf'))
conv = DocumentConverter()
res = {}
for f in files:
    t=time.time()
    try:
        r = conv.convert(os.path.join(inv,f))
        md = r.document.export_to_markdown()
        open(os.path.join(out, f.replace('.pdf','.md')),'w').write(md)
        res[f] = {'status':'converted','sec':round(time.time()-t,1),'chars':len(md)}
    except Exception as e:
        res[f] = {'status':'error','sec':round(time.time()-t,1),'error':repr(e)[:500]}
        traceback.print_exc()
    print(f, res[f], flush=True)
json.dump(res, open(os.path.join(out,'docling_results.json'),'w'), indent=1)
