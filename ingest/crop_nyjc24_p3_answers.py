"""NYJC 2024 H2 P3: crop the 22 drawn-answer assets from the Word PDF (red ticks/captions whited out; Q3(b)(i) arc shifted 2.5 pt).
Run from a folder holding the school answers PDF copied to src.pdf; writes ansout/NYJC_H2_P3_Q<n>_ans-<slot>_2024.png and sizes.json."""
import io, json, os, sys
import pymupdf
from PIL import Image
DPI=400; K=DPI/72
d=pymupdf.open("src.pdf"); out="ansout"; os.makedirs(out,exist_ok=True)
N="NYJC_H2_P3_%s_ans-%s_2024.png"
# key -> list of (page, box) pieces (stacked vertically), desc ; MASK key -> [(page, rect)] white boxes
F={
"Q1_aii":([(3,(240,126,290,157))],"Q1(a)(ii) propene (inline)"),
"Q1_aii2":([(3,(352,112,428,163))],"Q1(a)(ii) acrylic acid (inline)"),
"Q1_bii":([(5,(142,55,188,88))],"Q1(b)(ii) conjugate base (inline)"),
"Q1_biii":([(5,(124,254,247,346))],"Q1(b)(iii) two esters"),
"Q2_di":([(10,(88,52,536,414))],"Q2(d)(i) curly arrows, three equations"),
"Q2_dii":([(10,(73,630,455,723)),(11,(73,54,455,132))],"Q2(d)(ii) answer table (two pages stitched)"),
"Q3_a":([(12,(143,284,466,454))],"Q3(a) boiling point graph"),
"Q3_bi":([(13,(245,52,350,138))],"Q3(b)(i) NH3 shape"),
"Q3_ci":([(13,(88,592,205,682))],"Q3(c)(i) predominant form at pH 7"),
"Q3_civ":([(15,(18,122,526,430))],"Q3(c)(iv) titration curve"),
"Q3_di":([(17,(100,388,539,492))],"Q3(d)(i) Fig 3.2 arrows"),
"Q3_di2":([(17,(100,498,539,614))],"Q3(d)(i) Fig 3.3 arrows"),
"Q4_a":([(18,(156,344,476,610))],"Q4(a) four stereoisomers"),
"Q4_bi":([(19,(134,446,466,566))],"Q4(b)(i) mechanism and intermediate"),
"Q4_bii":([(19,(70,646,212,688))],"Q4(b)(ii) structure of E"),
"Q4_bii2":([(19,(316,646,470,688))],"Q4(b)(ii) alternative structure of E"),
"Q4_di":([(21,(158,349,478,447))],"Q4(d)(i) Hess cycle"),
"Q4_e":([(22,(80,330,498,462))],"Q4(e) structures R S T U"),
"Q5_c":([(24,(78,354,520,444))],"Q5(c) balanced equation"),
"Q5_dii":([(25,(180,336,392,542))],"Q5(d)(ii) iron(III) complex"),
"Q5_ei":([(26,(52,462,538,654))],"Q5(e)(i) completed mechanism"),
"Q5_eii":([(27,(92,52,430,278))],"Q5(e)(ii) bonding in HNCO"),
}
MASK={"Q1_bii":[(5,(184.5,70,190,90))],"Q1_biii":[(5,(226,244,300,259))],"Q3_civ":[(15,(250,132,330,152)),(15,(377.5,205,540,314))],"Q5_eii":[(27,(336,134,432,204))]}

def shift_arc(im,p,b,dx_pt):
    import numpy as np
    src=d; pg=src[p-1]; r=pymupdf.Rect(*b)
    nd=pymupdf.open(); q=nd.new_page(width=pg.rect.width,height=pg.rect.height)
    bb=[x for x in pg.get_image_info(xrefs=True) if pymupdf.Rect(x["bbox"]).intersects(r)][0]
    q.insert_image(pymupdf.Rect(bb["bbox"]),stream=src.extract_image(bb["xref"])["image"])
    pix=q.get_pixmap(clip=r,dpi=DPI); B=np.array(Image.frombytes("RGB",(pix.width,pix.height),pix.samples).convert("L")).astype(int)
    A=np.array(im); a=np.array(im.convert("L")).astype(int)
    x0,y0,x1,y1=[int(v*K) for v in (276.6-3-b[0],101.4-2-b[1],300+3-b[0],114.2+2-b[1])]
    sl=(slice(y0,y1),slice(x0,x1))
    arc=np.zeros(a.shape,bool); arc[sl]=(a[sl]<250)&(B[sl]>=250)
    # erase arc, restore underlying image ink
    A[arc]=255; A[sl]=np.where((B[sl]<250)[...,None],np.array(Image.frombytes("RGB",(pix.width,pix.height),pix.samples))[sl],A[sl])
    dx=int(dx_pt*K); sh=np.zeros(a.shape,bool); sh[:,dx:]=arc[:,:-dx]
    A[sh]=(a[arc.nonzero()[0],arc.nonzero()[1]] if False else 0)
    return Image.fromarray(A)
def render(p,b,key):
    page=d[p-1]; r=pymupdf.Rect(*b)
    pix=page.get_pixmap(clip=r,dpi=DPI); im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
    for blk in page.get_text("dict",clip=r)["blocks"]:
        for l in blk.get("lines",[]):
            for s in l["spans"]:
                if s["color"]==0xff0000 and s["text"].strip():
                    x0,y0,x1,y1=s["bbox"]; im.paste((255,255,255),(int((x0-b[0])*K)-3,int((y0-b[1])*K)-3,int((x1-b[0])*K)+3,int((y1-b[1])*K)+3))
    for mp,m in MASK.get(key,[]):
        if mp==p: im.paste((255,255,255),(int((m[0]-b[0])*K),int((m[1]-b[1])*K),int((m[2]-b[0])*K),int((m[3]-b[1])*K)))
    if key=="Q3_bi": im=shift_arc(im,p,b,2.5)
    return im
sizes=[]
for key,(pieces,desc) in F.items():
    ims=[render(p,b,key) for p,b in pieces]
    if len(ims)>1:
        w=max(i.width for i in ims); h=sum(i.height for i in ims); im=Image.new("RGB",(w,h),(255,255,255)); y=0
        for i in ims: im.paste(i,(0,y)); y+=i.height
    else: im=ims[0]
    ink=im.convert("L").point(lambda v:255 if v<235 else 0); bb=ink.getbbox()
    edges=[n for n,t in zip("LTRB",(bb[0]<=2,bb[1]<=2,bb[2]>=im.width-2,bb[3]>=im.height-2)) if t]
    im=im.crop(bb); o=Image.new("RGB",(im.width+24,im.height+24),(255,255,255)); o.paste(im,(12,12))
    q,s=key.split("_"); n=N%(q,s); o.save(out+"/"+n)
    w,h=round(im.width*72/DPI),round(im.height*72/DPI)
    sizes.append(dict(path=n,w=w,h=h,desc=desc)); print(n,w,"x",h,"TOUCH "+"".join(edges) if edges else "")
json.dump(sizes,open(out+"/sizes.json","w"),indent=1)
