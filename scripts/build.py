"""Build manuscript TXT/DOCX and counts from src/manuscript_src.md + src/refs.py."""
import re,os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'src'))
from refs import *
from docx import Document
from docx.shared import Pt,RGBColor
from docx.enum.text import WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import parse_xml
OUT=os.path.join(ROOT,'output'); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(ROOT,'src','manuscript_src.md')).read()
AI=open(os.path.join(ROOT,'src','ai_disclosure.txt')).read().strip()
assert '\n' not in AI and src.count('{{AI_DISCLOSURE}}')==1
src=src.replace('{{AI_DISCLOSURE}}',AI)
open(os.path.join(OUT,'AI_DISCLOSURE_METADATA.txt'),'w').write(AI+'\n')
order=[]
for m in re.finditer(r'\[(@[^\]]+)\]',src):
    for k in re.findall(r'@(\w+)',m.group(1)):
        if k not in order: order.append(k)
assert set(order)==set(REFS),(set(REFS)-set(order),set(order)-set(REFS))
num={k:i+1 for i,k in enumerate(order)}
def nums(keys):
    ns=sorted(num[k] for k in keys); out=[];i=0
    while i<len(ns):
        j=i
        while j+1<len(ns) and ns[j+1]==ns[j]+1: j+=1
        out.append(f'{ns[i]}-{ns[j]}' if j-i>=2 else ', '.join(map(str,ns[i:j+1]))); i=j+1
    return '['+', '.join(out)+']'
# JAMIA style: citation placed immediately after punctuation, no space: "text.[6]"
txt=re.sub(r' \[(@[^\]]+)\]([.,;:]?)',lambda m:m.group(2)+nums(re.findall(r'@(\w+)',m.group(1))),src)
txt=re.sub(r'"([.,])(\[[0-9, \-]+\])',r'\1"\2',txt)  # American punctuation inside closing quotes
assert '@' not in txt.split('DATA AVAILABILITY')[0].replace(AI,'')
STATEMENTS=['ACKNOWLEDGMENTS','COMPETING INTERESTS','FUNDING','ETHICS','DATA AVAILABILITY']
body=txt.split('1. THE PROBLEM',1)[1].split('\nACKNOWLEDGMENTS',1)[0]
body_wc=len(re.sub(r'\[(Figure|Table) \d about here\]','',body).split())
intro=body.split('2. WHAT COUNTS AS LOSS')[0]; intro_wc=len(intro.split())
abs_=re.search(r'ABSTRACT\n(.*?)\n\n',txt,re.S).group(1); awc=len(abs_.split())
kw=re.search(r'KEYWORDS\n(.*?)\n',txt).group(1).split(';')
counts=dict(body=body_wc,abstract=awc,intro=intro_wc,refs=len(order),tables=2,figures=1,keywords=len(kw))
counts['tables']=len(re.findall(r'\[Table \d about here\]',txt)); counts['figures']=len(set(re.findall(r'\[Figure (\d) about here\]',txt)))
LIM=dict(body=2000,abstract=150,tables=2,figures=3,keywords=5)  # JAMIA Perspective limits, evidence/journal ledger
for k,v in LIM.items(): assert counts[k]<=v,(k,counts[k],v)
json.dump(counts,open(os.path.join(OUT,'counts.json'),'w'),indent=1)
txt=txt.replace('[corresponding-author','Main text word count (excluding title page, abstract, references, figures and tables): %d\n[corresponding-author'%body_wc)
def tab_txt(title,T):
    s=title+'\n\n'+'\t'.join(T[0])+'\n'
    return s+''.join('\t'.join(r)+'\n' for r in T[1:])
TT={1:(TABLE1_TITLE,TABLE1),2:(TABLE2_TITLE,TABLE2)}
full=txt.rstrip()
for i,(t,T) in TT.items(): full=full.replace(f'[Table {i} about here]',tab_txt(t,T).rstrip())
full+='\n\nREFERENCES\n\n'+'\n'.join(f'{i+1}. {REFS[k]}' for i,k in enumerate(order))+'\n\nFIGURE LEGEND\n\n'+FIG_LEGEND+'\n\nAlt text for Figure 1: '+FIG_ALT+'\n'
open(os.path.join(OUT,'MANUSCRIPT_JAMIA_FINAL.txt'),'w').write(full)
open(os.path.join(OUT,'order.txt'),'w').write('\n'.join(f'{num[k]} {k}' for k in order)+'\n')
print(counts)
# ---------- DOCX ----------
M='http://schemas.openxmlformats.org/officeDocument/2006/math'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
RPR='<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/><w:color w:val="000000"/><w:sz w:val="24"/></w:rPr>'
def mr(t): return f'<m:r>{RPR}<m:t xml:space="preserve">{t}</m:t></m:r>'
def sub(b,s): return f'<m:sSub><m:e>{mr(b)}</m:e><m:sub>{mr(s)}</m:sub></m:sSub>'
def omml(expr):
    x=''
    for p in re.split(r'(h_q)',expr):
        if p: x+=sub('h','q') if p=='h_q' else mr(p.replace('&','&amp;').replace('<','&lt;'))
    return parse_xml(f'<m:oMath xmlns:m="{M}" xmlns:w="{W}">{x}</m:oMath>')
MATH=['R = g(X)','q(X) = h_q(R)','D(R, A) = X','h_q']
doc=Document()
for st in doc.styles:
    try:
        if st.font is None: continue
    except Exception: continue
    st.font.name='Times New Roman'; st.font.color.rgb=RGBColor(0,0,0)
    if st.element.rPr is not None and st.element.rPr.rFonts is not None:
        rf=st.element.rPr.rFonts
        for a in ('w:asciiTheme','w:hAnsiTheme','w:eastAsiaTheme','w:cstheme'): rf.attrib.pop(qn(a),None)
        rf.set(qn('w:eastAsia'),'Times New Roman')
doc.styles['Normal'].font.size=Pt(12)
for st in doc.styles:
    pf=getattr(st,'paragraph_format',None)
    if pf is not None and st.element.pPr is not None and st.element.pPr.find(qn('w:spacing')) is not None: pf.line_spacing_rule=WD_LINE_SPACING.DOUBLE
doc.styles['Normal'].paragraph_format.line_spacing_rule=WD_LINE_SPACING.DOUBLE
for sp in doc.styles.element.iter(qn('w:pPrDefault')):
    for e in sp.iter(qn('w:spacing')): e.set(qn('w:line'),'480'); e.set(qn('w:lineRule'),'auto')
pat='('+'|'.join(re.escape(m) for m in MATH)+')'
def para(text,bold=False,size=12):
    assert '\n' not in text
    p=doc.add_paragraph()
    p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.DOUBLE
    for seg in re.split(pat,text):
        if not seg: continue
        if seg in MATH: p._p.append(omml(seg)); continue
        rr=p.add_run(seg); rr.bold=bold; rr.font.color.rgb=RGBColor(0,0,0); rr.font.name='Times New Roman'; rr.font.size=Pt(size)
    return p
def table(title,T):
    para(title,bold=True,size=10)
    t=doc.add_table(rows=len(T),cols=len(T[0])); t.style='Table Grid'
    for i,row in enumerate(T):
        for j,c in enumerate(row):
            cell=t.cell(i,j); cell.text=''; p=cell.paragraphs[0]; p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.DOUBLE
            rr=p.add_run(c); rr.font.size=Pt(10); rr.bold=(i==0 or j==0); rr.font.name='Times New Roman'; rr.font.color.rgb=RGBColor(0,0,0)
    para('')
labels={'TITLE','RUNNING HEAD','AUTHOR','ABSTRACT','KEYWORDS',*STATEMENTS}
for b in txt.strip().split('\n\n'):
    lines=b.split('\n'); m=re.fullmatch(r'\[Table (\d) about here\]',b.strip())
    if m: table(*TT[int(m.group(1))]); continue
    if lines[0] in labels:
        if lines[0]=='ABSTRACT': doc.add_page_break()
        para(lines[0],bold=True)
        for l in lines[1:]: para(l,bold=(lines[0]=='TITLE'))
    elif re.match(r'^\d\. [A-Z]',b): para(b,bold=True)
    else:
        for l in lines: para(l)
doc.add_page_break(); para('REFERENCES',bold=True)
for i,k in enumerate(order): para(f'{i+1}. {REFS[k]}')
doc.add_page_break(); para('FIGURE LEGEND',bold=True); para(FIG_LEGEND,size=10); para('Alt text: '+FIG_ALT,size=10)
for s in doc.sections:
    for hf in (s.header,s.footer):
        for p in hf.paragraphs: p.text=''; p.paragraph_format.line_spacing_rule=WD_LINE_SPACING.DOUBLE
from docx.text.paragraph import Paragraph as _P
for e in doc.styles.element.iter(qn('w:spacing')):
    if e.get(qn('w:line')) is not None: e.set(qn('w:line'),'480'); e.set(qn('w:lineRule'),'auto')
for e in doc.element.body.iter(qn('w:p')): _P(e,None).paragraph_format.line_spacing_rule=WD_LINE_SPACING.DOUBLE
import datetime as _dt
cp=doc.core_properties; cp.created=cp.modified=cp.last_printed=_dt.datetime(2026,1,1); cp.author=cp.last_modified_by='Tatsuki Onishi'; cp.revision=1
doc.save(os.path.join(OUT,'MANUSCRIPT_JAMIA_FINAL.docx'))
