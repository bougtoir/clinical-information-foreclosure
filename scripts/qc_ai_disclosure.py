"""AI disclosure must be one identical string in src, submission-metadata text, manuscript Acknowledgments, and (if built) the private cover letter."""
import os,sys,json
from docx import Document
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.join(ROOT,'output')
AI=open(os.path.join(ROOT,'src','ai_disclosure.txt')).read().strip()
R={'metadata_equal':open(os.path.join(O,'AI_DISCLOSURE_METADATA.txt')).read().strip()==AI}
ps=[p.text for p in Document(os.path.join(O,'MANUSCRIPT_JAMIA_FINAL.docx')).paragraphs]
i=ps.index('ACKNOWLEDGMENTS'); R['manuscript_ack_equal']=ps[i+1]==AI
R['manuscript_occurrences']=sum(AI in t for t in ps)
cl=os.path.join(os.environ.get('PRIVATE_OUT',''),'COVER_LETTER_JAMIA_FINAL.docx')
if os.environ.get('PRIVATE_OUT') and os.path.exists(cl):
    cps=[p.text for p in Document(cl).paragraphs]; R['cover_letter_equal']=AI in cps; R['cover_letter_occurrences']=sum(AI in t for t in cps)
else: R['cover_letter_equal']='NOT_BUILT'
R['placeholders_remaining']=AI.count('AUTHOR_CONFIRMATION_REQUIRED')
json.dump(R,open(os.path.join(ROOT,'qc','ai_disclosure_qc.json'),'w'),indent=1); print(json.dumps(R))
bad=not R['metadata_equal'] or not R['manuscript_ack_equal'] or R['manuscript_occurrences']!=1 or R['cover_letter_equal'] is False or R.get('cover_letter_occurrences',1)!=1
sys.exit(1 if bad else 0)
