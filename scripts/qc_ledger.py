"""Recompute size/SHA-256 for every ledger row against local evidence (EVIDENCE_DIR). Manufacturer files are not redistributed."""
import csv,hashlib,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ED=os.environ.get('EVIDENCE_DIR'); L=os.path.join(ROOT,'evidence','ACQUISITION_LEDGER.csv')
rows=list(csv.DictReader(open(L))); out=[]
for r in rows:
    f=os.path.join(ED,r['file']) if ED else None
    if f and os.path.exists(f):
        b=open(f,'rb').read(); ok=(len(b)==int(r['bytes']) and hashlib.sha256(b).hexdigest()==r['sha256'])
        out.append([r['file'],len(b),'MATCH' if ok else 'MISMATCH'])
    else: out.append([r['file'],'','NOT_AVAILABLE_LOCALLY'])
w=csv.writer(open(os.path.join(ROOT,'qc','LEDGER_VERIFICATION.csv'),'w')); w.writerow(['file','bytes_now','status']); w.writerows(out)
st=[o[2] for o in out]; print('ledger rows',len(rows),{s:st.count(s) for s in set(st)})
if 'MISMATCH' in st: sys.exit(1)
