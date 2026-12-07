"""NYJC 2024 H2 P3: crop the question-side diagram assets (the figures the user snips and checks) from the Word PDF.
Run from a folder holding the school PDF copied to src.pdf; writes out/NYJC_H2_P3_<slot>_2024.png at 400 dpi."""
import io, json, os, sys
import pymupdf
from PIL import Image
DPI=400
d=pymupdf.open("src.pdf"); out="out"; os.makedirs(out,exist_ok=True)
S="NYJC_H2_P3_%s_2024.png"
# key: (page 1-based, box pt, desc)
F={
"Q1_intro":(2,(240,155,390,236),"Q1 intro acrylic acid"),
"Q1_a":(2,(95,378,490,612),"Q1(a) Fig 1.1 fuel cell"),
"Q1_aiv":(3,(160,383,505,430),"Q1(a)(iv) equation"),
"Q1_b":(4,(160,222,465,416),"Q1(b) Fig 1.2 reductions of acrylic acid"),
"Q1_c":(5,(135,492,475,594),"Q1(c) polymerisation of acrylic acid"),
"Q2_c":(8,(185,262,410,347),"Q2(c) S7 and S8 structures"),
"Q2_d":(9,(180,226,362,276),"Q2 O2 diradical resonance forms"),
"Q2_d2":(9,(88,364,532,661),"Q2(d) Fig 2.1 autoxidation steps"),
"Q2_dii":(10,(150,505,300,626),"Q2(d)(ii) two ethers"),
"Q3_a":(12,(125,108,480,284),"Q3(a) blank axes"),
"Q3_c":(13,(95,336,520,532),"Q3(c) Table 3.1"),
"Q3_civ":(16,(50,80,534,386),"Q3(c)(iv) Fig 3.1 axes"),
"Q3_d":(17,(70,100,530,200),"Q3(d) Fig 3.2"),
"Q3_d2":(17,(70,218,530,318),"Q3(d) Fig 3.3"),
"Q4_a":(18,(268,220,364,310),"Q4(a) Fig 4.1 Cr template"),
"Q4_a2":(18,(314,185,378,213),"Q4(a) ligand O-N arc (inline)"),
"Q4_b":(19,(118,92,478,177),"Q4(b) Fig 4.2"),
"Q4_bi":(19,(88,264,538,426),"Q4(b)(i) Fig 4.3"),
"Q5_b":(23,(112,383,508,521),"Q5(b) Table 5.1"),
"Q5_c":(24,(130,205,525,312),"Q5(c) hydroxamic acid formation"),
"Q5_d":(25,(100,74,522,184),"Q5(d) hydroxamic acid to hydroxamate"),
"Q5_e":(25,(110,632,522,718),"Q5(e) Lossen rearrangement scheme"),
"Q5_ei":(26,(50,50,530,246),"Q5(e)(i) Fig 5.1"),
}
MASK={"Q3_d":[(275,194,325,211)]}
sizes=[]
for k,(p,b,desc) in F.items():
    pix=d[p-1].get_pixmap(clip=pymupdf.Rect(*b),dpi=DPI)
    im=Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    for m in MASK.get(k,[]):
        kk=DPI/72; im.paste((255,255,255),(int((m[0]-b[0])*kk),int((m[1]-b[1])*kk),int((m[2]-b[0])*kk),int((m[3]-b[1])*kk)))
    ink=im.convert("L").point(lambda v:255 if v<235 else 0); bb=ink.getbbox()
    edges=[n for n,t in zip("LTRB",(bb[0]<=2,bb[1]<=2,bb[2]>=im.width-2,bb[3]>=im.height-2)) if t]
    im=im.crop(bb); o=Image.new("RGB",(im.width+24,im.height+24),(255,255,255)); o.paste(im,(12,12))
    n=S%k; o.save("%s/%s"%(out,n))
    w,h=round(im.width*72/DPI),round(im.height*72/DPI)
    sizes.append(dict(path=n,w=w,h=h,desc=desc))
    print(n,w,"x",h,"TOUCH "+"".join(edges) if edges else "")
json.dump(sizes,open(out+"/sizes.json","w"),indent=1)
