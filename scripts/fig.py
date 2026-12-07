import cairosvg,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(ROOT,'output'); os.makedirs(OUT,exist_ok=True)
BOLD='font-weight="bold"'
DASH='stroke-dasharray="7,5"'
F='font-family="Times New Roman, Liberation Serif, serif"'
def box(x,y,w,h,lines,fill='#ffffff',stroke='#000',fs=15,bold0=True):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    n=len(lines); y0=y+h/2-(n-1)*fs*0.62
    for i,l in enumerate(lines):
        s+=f'<text x="{x+w/2}" y="{y0+i*fs*1.25+fs*0.35}" text-anchor="middle" font-size="{fs}" {F} {BOLD if (i==0 and bold0) else ""}>{l}</text>'
    return s
def arrow(x1,y1,x2,y2,dash=False,col='#000'):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.5" {DASH if dash else ""} marker-end="url(#ah)"/>'
W,H=1100,560
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#ffffff"/>'
s+='<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'
s+=box(30,215,210,130,['Captured digital','object X','(monitor waveform;','unprocessed mammogram)'],fs=15)
s+=f'<text x="560" y="40" text-anchor="middle" font-size="18" {F} font-weight="bold">Upper pathway: loss (classes B–D)</text>'
s+=f'<text x="560" y="300" text-anchor="middle" font-size="18" {F} font-weight="bold">Lower pathway: no loss (class G)</text>'
s+=arrow(240,250,330,120)+arrow(240,310,330,400)
s+=box(335,70,250,100,['Bounded window','or not retained','(eg, purge after discharge)'],fill='#f2f2f2',fs=15)
s+=arrow(585,120,690,120)
s+=box(695,70,270,100,['Only R persists','periodic values;','processed image'],fs=15)
s+=f'<path d="M 760 175 Q 500 235 245 225" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="7,5"/>'
s+=f'<line x1="490" y1="190" x2="530" y2="230" stroke="#000" stroke-width="3"/><line x1="530" y1="190" x2="490" y2="230" stroke="#000" stroke-width="3"/>'
s+=f'<text x="600" y="250" font-size="14" {F} font-style="italic">X cannot be recovered from R</text>'
s+=box(335,330,250,90,['X retained','in a decodable archive'],fs=15)
s+=box(335,430,250,95,['Concise display R','(eg, TNM stage with','retained measurements)'],fill='#f2f2f2',fs=15)
s+=arrow(585,410,720,410)
s+=f'<rect x="725" y="360" width="18" height="100" fill="#000"/><text x="734" y="480" text-anchor="middle" font-size="14" {F}>access gate</text>'
s+=arrow(745,410,850,410)
s+=box(855,360,215,100,['Authorized','future user','can decode X'],fs=15)
s+='</svg>'
open(os.path.join(OUT,'FIGURE_1.svg'),'w').write(s)
cairosvg.svg2png(bytestring=s.encode(),write_to=os.path.join(OUT,'FIGURE_1.png'),output_width=3300)
print('ok')
