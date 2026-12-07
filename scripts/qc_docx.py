"""DOCX vs TXT, run newlines, fonts/colors, OMML, tables, citation order, figure/table citation."""
import re,os,sys,json,zipfile
from docx import Document
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.join(ROOT,'output')
d=Document(os.path.join(O,'MANUSCRIPT_JAMIA_FINAL.docx')); txt=open(os.path.join(O,'MANUSCRIPT_JAMIA_FINAL.txt')).read()
R={}
runs=[r for p in d.paragraphs for r in p.runs]+[r for t in d.tables for c in t._cells for p in c.paragraphs for r in p.runs]
R['runs_with_newline']=sum(('\n' in r.text or '\r' in r.text) for r in runs)
R['runs_non_TNR']=sum(1 for r in runs if r.text.strip() and r.font.name not in (None,'Times New Roman'))
x=zipfile.ZipFile(os.path.join(O,'MANUSCRIPT_JAMIA_FINAL.docx')).read
doc=x('word/document.xml').decode(); sty=x('word/styles.xml').decode()
R['nonblack_colors']=sorted(set(re.findall(r'w:color w:val="([0-9A-Fa-f]{6})"',doc+sty))-{'000000'})
R['theme_colors']=len(re.findall(r'w:themeColor',doc+sty))
R['omml']=doc.count('<m:oMath'); R['tables']=len(d.tables); R['images_embedded']=doc.count('<w:drawing')
R['markdown_residue']=len(re.findall(r'\*\*|__|^#',' '.join(p.text for p in d.paragraphs)))
dt=re.sub(r'\s+',' ',' '.join(p.text for p in d.paragraphs)); tt=re.sub(r'\s+',' ',txt)
body=txt.split('REFERENCES\n')[0]
cites=[int(n) for g in re.findall(r'\[([0-9, \-]+)\]',body) for part in g.split(',') for n in ([part] if '-' not in part else range(int(part.split('-')[0]),int(part.split('-')[1])+1)) if str(n).strip()]
first=[];[first.append(c) for c in cites if c not in first]
R['citation_first_order_ok']=first==list(range(1,len(first)+1)); R['n_cited']=len(first)
R['refs_listed']=len(re.findall(r'^\d+\. ',txt.split('REFERENCES\n')[1].split('FIGURE LEGEND')[0],re.M))
R['citation_space_before']=len(re.findall(r' \[\d',body))
for k in ['Figure 1','Table 1','Table 2']: R[k+'_cited_in_text']=k in body.split('1. THE PROBLEM')[1]
# Actual XML body order: each table must follow its first-citing paragraph, with only its title paragraph between.
from docx.oxml.ns import qn as _qn
els=list(d.element.body.iterchildren()); started=False; seq=[]
for e in els:
    if e.tag==_qn('w:tbl'): seq.append(('TBL',''))
    elif e.tag==_qn('w:p'):
        t=''.join(x.text or '' for x in e.iter(_qn('w:t')))
        if t.strip()=='1. THE PROBLEM': started=True
        if t.strip()=='REFERENCES': break
        if started and t.strip(): seq.append(('P',t))
tpos=[i for i,(k,_) in enumerate(seq) if k=='TBL']
for n in (1,2):
    fc=next((i for i,(k,t) in enumerate(seq) if k=='P' and re.search(r'\bTable %d\b'%n,t) and not t.startswith('TABLE')),None)
    ok=fc is not None and len(tpos)>=n and tpos[n-1]==fc+2 and seq[fc+1][1].startswith('TABLE %d.'%n)
    R['Table %d_xml_after_first_citation'%n]=ok
# Double spacing: every paragraph (body, tables, header/footer) has direct line=480/auto; styles and docDefaults likewise; no exact/atLeast rules or fixed row heights.
W_='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def _sp(p):
    pp=p.find(W_+'pPr'); e=None if pp is None else pp.find(W_+'spacing')
    return None if e is None else (e.get(W_+'line'),e.get(W_+'lineRule'))
allp=list(d.element.body.iter(_qn('w:p')))+[p for s_ in d.sections for hf in (s_.header,s_.footer) for p in hf._element.iter(_qn('w:p'))]
R['paragraphs_checked']=len(allp)
R['paragraphs_not_double']=sum(1 for p in allp if _sp(p)!=('480','auto'))
R['style_spacing_not_double']=sorted(set(re.findall(r'<w:spacing [^>]*w:line="(?!480")\d+"',sty)))
R['line_rule_exact_or_atLeast']=len(re.findall(r'w:lineRule="(exact|atLeast)"',doc+sty))
R['fixed_row_heights']=doc.count('<w:trHeight')
# DOCX text coverage of the TXT body paragraphs (excluding tables/math placeholders)
MATHX=r'R = g\(X\)|q\(X\) = h_q\(R\)|D\(R, A\) = X|h_q'
dt=re.sub(MATHX,'',dt)
miss=[l for l in txt.split('REFERENCES')[0].split('\n') if l and '\t' not in l and l not in ('[Figure 1 about here]',) and re.sub(r'\s+',' ',re.sub(MATHX,'',l)) not in dt and not l.startswith('TABLE')]
R['txt_lines_missing_in_docx']=miss
json.dump(R,open(os.path.join(ROOT,'qc','docx_qc.json'),'w'),indent=1); print(json.dumps(R))
bad=R['runs_with_newline'] or R['nonblack_colors'] or R['theme_colors'] or not R['citation_first_order_ok'] or R['n_cited']!=R['refs_listed'] or R['citation_space_before'] or miss or R['images_embedded'] or R['tables']!=2 or R['paragraphs_not_double'] or R['style_spacing_not_double'] or R['line_rule_exact_or_atLeast'] or R['fixed_row_heights'] or not (R['Table 1_xml_after_first_citation'] and R['Table 2_xml_after_first_citation'])
sys.exit(1 if bad else 0)
