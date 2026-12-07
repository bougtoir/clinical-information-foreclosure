import zipfile,re,shutil,sys,os
for f in sys.argv[1:]:
    zin=zipfile.ZipFile(f); tmp=f+'.tmp'; zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        b=zin.read(it.filename)
        if it.filename in ('word/styles.xml','word/document.xml'):
            s=b.decode()
            s=re.sub(r'<w:color [^>]*/>','<w:color w:val="000000"/>',s)
            s=re.sub(r' w:theme(Color|Shade|Tint)="[^"]*"','',s)
            b=s.encode()
        it.date_time=(2026,1,1,0,0,0); zout.writestr(it,b)
    zout.close(); shutil.move(tmp,f)
    s=zipfile.ZipFile(f).read('word/styles.xml').decode(); print(os.path.basename(f),'colors',set(re.findall(r'w:color w:val="([0-9A-F]{6})"',s)))
