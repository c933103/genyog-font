from pathlib import Path
from fontTools.ttLib import TTFont, TTCollection
from fontTools.pens.recordingPen import DecomposingRecordingPen
from hashlib import sha1, sha256
import json
p=Path(__file__).parent
def outline(f,n):
    g=f.getGlyphSet()
    pen=DecomposingRecordingPen(g)
    g[n].draw(pen)
    return pen.value
def s(f):
    n=f["name"]
    return {str(k):n.getDebugName(k) for k in (1,2,4,6,13,14,16,17)}
f={}
tree=json.loads((p/"tree.json").read_text())
for path in sorted(p.glob("*.otf")):
    b=path.read_bytes()
    git=sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    if not path.name.startswith("CJK"):
        entry=next(x for x in tree["tree"] if x["path"].endswith("/"+path.name))
        assert git==entry["sha"] and len(b)==entry["size"]
    f[path.name] = TTFont(path)
    print("FONT",path.name,len(b),git,sha256(b).hexdigest(),s(f[path.name]),"fsType",f[path.name]["OS/2"].fsType)
kx=next(v for k,v in f.items() if k.startswith("CJK"))
tc=next(v for k,v in f.items() if "TC-R" in k)
tw=next(v for k,v in f.items() if "TW-R" in k)
cm=[x.getBestCmap() for x in (kx,tc,tw)]
sets=[[],[],[]]
for cp,n in sorted(cm[0].items()):
    if cp<0x4e00: continue
    ops=[outline(ft, m[cp]) if cp in m else None for ft,m in zip((kx,tc,tw),cm)]
    if ops[0] != ops[1]: sets[0].append(chr(cp))
    if ops[0] != ops[2]: sets[1].append(chr(cp))
    if ops[1] != ops[2]: sets[2].append(chr(cp))
    print(f"CMP U+{cp:04X} {chr(cp)}", [m.get(cp) for m in cm], [len(x) if x is not None else None for x in ops], [ops[0]==ops[1],ops[0]==ops[2],ops[1]==ops[2]])
print("DIFF lists:",sets)
for t in p.glob("*.ttc"):
    col=TTCollection(t)
    for i, face in enumerate(col.fonts):
        cm0=face.getBestCmap()
        print("OTC",i,s(face),"fsType",face["OS/2"].fsType,"cmap",len(cm0),"matches-otf-covered-outlines",sum(cp in cm0 and outline(face,cm0[cp])==outline(kx,name) for cp,name in cm[0].items()),"of",len(cm[0]))
from PIL import Image, ImageDraw, ImageFont, ImageChops
def bitmap(font, cp):
    im=Image.new("L",(192,192))
    ImageDraw.Draw(im).text((22,146), chr(cp), font=font, fill=255, anchor="ls")
    return im
files=[next(p.glob("*CJK*.otf")), p/"GenYoGothic2TC-R.otf",p/"GenYoGothic2TW-R.otf"]
fonts=[ImageFont.truetype(str(path),120) for path in files]
def changed_pixels(a,b):
    delta=ImageChops.difference(a,b)
    return sum(delta.histogram()[32:])
for j,k in ((0,1),(0,2),(1,2)):
    both=sorted(set(cm[j]) & set(cm[k]))
    han=[cp for cp in both if cp>=0x4e00]
    delta={chr(cp):changed_pixels(bitmap(fonts[j],cp),bitmap(fonts[k],cp)) for cp in han}
    print("RASTER",files[j].name,files[k].name,"threshold=32/255","size=120ppem",sum(v>0 for v in delta.values()),"of",len(delta),"selected",{c:delta[c] for c in "月青靜骨"})
