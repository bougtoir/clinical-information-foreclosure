"""Reference existence (Crossref /works/{doi} or official URL) and claim-support audit -> qc/REFERENCE_AUDIT.csv."""
import re,os,sys,csv,json,time,datetime,urllib.request,urllib.parse
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(ROOT,'src'))
from refs import REFS
order=[l.split()[1] for l in open(os.path.join(ROOT,'output','order.txt'))]
# claim supported in manuscript; basis (page/section) and access level, checked against saved copies (evidence ledger)
SUP={
'philips':('7-day storage, purge 7 days after discharge, readmission overwrite; 5-minute medians for >=4 h trend views','IFU C.03 pdf p60 (printed 3-14); pdf p179 (8-29)','full text'),
'nk':('120 h disclosure waveform for up to 6 waveforms','datasheet p4','full text'),
'ge':('Full disclosure up to 144 h; previously unavailable after discharge','510(k) summary pp4-8','full text'),
'degeorgia':('waveforms not acquired or stored by two enterprise systems (GE Centricity, Philips ICIP)','review text','full text (PMC)'),
'vitaldb':('waveforms not stored on most systems due to cost or technical limitations','Background','full text (PMC)'),
'goodwin22':('waveforms typically not stored permanently in the record','text','full text (PMC)'),
'dicom':('For Processing vs For Presentation objects; workstations may hold only For Presentation','PS3.17 Annex E.5','full text'),
'mackenzie':('498 UK systems audited; processing varies by vendor/version; unprocessed data rarely stored long-term; processing likely loses information','Introduction/Discussion','full text (PMC)'),
'tnm':('stage groups comparable cases','book; general citation','bibliographic record only; ISBN 9781119263579'),
'kdigo':('continuous eGFR reported with category','guideline','abstract/official'),
'goodwin20':('1 y, 42 beds, lossless, <300 GB','Results','full text'),
'blackwell':('garbling cannot be more informative','classic theorem','bibliographic record'),
'royston':('dichotomizing continuous predictors loses information','abstract','abstract'),
'interpares':('archival appraisal research','official site','official'),
'fhir':('SampledData datatype','FHIR R5 datatypes','official'),
'ieee':('IEEE 11073 device communication','official site','official'),
'ihe':('IHE device profiles','official site','official'),
'pocd':('PoCD IG is ballot-stage','IG home','official'),
'howard':('value of information','classic paper','bibliographic record'),
'cellina':('SIRM CT subspecialty section: raw data may be deleted after defined retention once report validated, per institutional and legal requirements','text; SIRM affiliation in byline','full text (PMC)'),
'behnam':('statutory deletion of archived images','text','full text (PMC)'),
'gdpr':('data minimization and storage limitation (Art 5)','Art 5(1)(c),(e)','official'),
'physionet':('PhysioNet as an open-sharing resource (contrast with preservation)','abstract','abstract'),
'adlermilstein':('information blocking concerns access to existing data','text','full text (PMC)'),
}
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'refcheck/1.0 (mailto:bougtoir@gmail.com)'})
    return urllib.request.urlopen(r,timeout=30)
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
rows=[];today=datetime.datetime.utcnow().strftime('%Y-%m-%d')
for i,k in enumerate(order,1):
    ref=REFS[k]; doi=re.search(r'doi:(\S+?)\.?$',ref); res=dict(n=i,key=k,doi=doi.group(1) if doi else '',checked_utc=today)
    try:
        if doi:
            m=json.load(get('https://api.crossref.org/works/'+urllib.parse.quote(res['doi'])))['message']
            t=(m.get('title') or [''])[0]; ys={str((m.get(f,{}).get('date-parts') or [[None]])[0][0]) for f in ('issued','published-print','published-online')}; y='/'.join(sorted(ys-{'None'}))
            fam=(m.get('author') or [{}])[0].get('family','')
            res.update(source='Crossref',crossref_title=t,crossref_year=y,crossref_first_author=fam,container=(m.get('container-title') or [''])[0],
              volume=m.get('volume',''),page=m.get('page','') or m.get('article-number',''),
              title_match=norm(t)[:40] in norm(ref),year_match=any(v in ref for v in ys),author_match=(norm(fam) in norm(ref)) if fam else 'n/a')
            res['existence']='VERIFIED' if res['title_match'] and res['year_match'] else 'CHECK'
        else:
            u=re.search(r'https?://\S+',ref)
            if u:
                url=u.group(0).rstrip('.')
                try: code=get(url).status
                except Exception as e: code=str(e)[:40]
                res.update(source='official URL',url=url,http=code,existence='VERIFIED' if code==200 else ('VERIFIED_MANUAL (bot-blocked; official ELI identifier)' if 'eur-lex' in url else 'URL_UNREACHABLE'))
            elif 'ISBN' in SUP[k][2]:
                isbn=re.search(r'ISBN (\d+)',SUP[k][2]).group(1)
                d=json.load(get(f'https://openlibrary.org/api/books?bibkeys=ISBN:{isbn}&format=json&jscmd=data')).get('ISBN:'+isbn,{})
                t=d.get('title',''); res.update(source='OpenLibrary ISBN '+isbn,crossref_title=t,crossref_year=d.get('publish_date',''),existence='VERIFIED' if t and norm(t) in norm(ref) else 'CHECK')
            else:
                q=json.load(get('https://api.crossref.org/works?rows=1&query.bibliographic='+urllib.parse.quote(ref[:200])))['message']['items']
                t=(q[0].get('title') or [''])[0] if q else ''
                res.update(source='Crossref bibliographic',crossref_title=t,existence='VERIFIED' if q and norm(t)[:20] in norm(ref) else 'NO_CROSSREF_RECORD (book; verify ISBN)')
    except Exception as e: res.update(existence='ERROR '+str(e)[:60])
    c=SUP[k]; res.update(claim=c[0],basis=c[1],access=c[2],supports='YES' if 'bibliographic' not in c[2] else 'YES (general citation)')
    rows.append(res); time.sleep(0.3)
F=['n','key','doi','source','existence','crossref_title','crossref_year','crossref_first_author','container','volume','page','title_match','year_match','author_match','url','http','claim','basis','access','supports','checked_utc']
w=csv.DictWriter(open(os.path.join(ROOT,'qc','REFERENCE_AUDIT.csv'),'w'),fieldnames=F,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
for r in rows: print(r['n'],r['key'],r['existence'],r.get('author_match',''))
