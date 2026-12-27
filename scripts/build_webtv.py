"""Generate the Kodi Web TV panel from the bundled, reviewed M3U."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1] / "skin.x3no.fjord"
file = root / "xml/Custom_1161_Fjord.xml"
lines = (root / "playlists/WebTV.m3u").read_text(encoding="utf-8").splitlines()
if lines[0] != "#EXTM3U" or len(lines) < 3 or len(lines) % 2 != 1:
    raise ValueError("Invalid playlist")
window = ET.Element("window", id="1161")
def add(parent, tag, value, **attrs):
    child = ET.SubElement(parent, tag, attrs)
    child.text = str(value)
    return child

add(window, "defaultcontrol", 8610)
add(window, "backgroundcolor", "FF080F1E")
controls = ET.SubElement(window, "controls")
def block(parent, kind, x, y, w, h, **attrs):
    obj = ET.SubElement(parent, "control", type=kind, **attrs)
    for k,v in zip(("left","top","width","height"),(x,y,w,h)):
        add(obj,k,v)
    return obj

def image(parent,x,y,w,h,path,color):
    obj = block(parent,"image",x,y,w,h)
    add(obj,"texture","fjord/"+path,colordiffuse=color,**({"border":"30"} if path.endswith("png") else {}))

def label(parent,x,y,w,h,value,font,color="FFFFFFFF",align="left"):
    obj = block(parent,"label",x,y,w,h)
    for tag,v in [("label",value),("font","fj"+str(font)),("textcolor",color),("align",align),("aligny","center")]:
        add(obj,tag,v)
    return obj

image(controls,0,0,1920,1080,"night.jpg","FF6D82A2")
label(controls,84,38,800,48,"FJORD     /     TV NA ŻYWO",22,"FF9AE1FF")
label(controls,80,85,900,88,"Web TV",66)
add(label(controls,1550,60,280,60,"$INFO[System.Time(HH:mm)]",32,align="right"),"visible","!Skin.HasSetting(FjordNoClock)")
label(controls,920,107,910,52,"$INFO[Container(8610).ListItem.Label]   /   $INFO[Container(8610).ListItem.Label2]",28,"FFE7F4FF","right")
panel=block(controls,"panel",68,190,1784,772,id="8610")
for key in ("onleft","onright","onup","ondown"):
    add(panel,key,8610)
add(panel,"orientation","vertical")
add(panel,"scrolltime",160)
for focus in (False,True):
    tile=ET.SubElement(panel,"focusedlayout" if focus else "itemlayout",width="446",height="193")
    fg="FF0A172D" if focus else "FFFFFFFF"
    hint="FF224769" if focus else "FFBCD6EC"
    image(tile,8,7,430,179,"solid.png","FFFFFFFF" if focus else "ED11233E")
    label(tile,35,18,85,44,"$INFO[ListItem.Property(number)]",24,hint)
    label(tile,135,18,274,44,"$INFO[ListItem.Property(section)]",22,hint,"right")
    add(label(tile,34,62,377,63,"$INFO[ListItem.Label]",32,fg),"scroll",str(focus).lower())
    label(tile,35,126,287,43,"$INFO[ListItem.Label2]",24,hint)
    label(tile,326,126,82,43,"GRAJ" if focus else "TV",22,"FF006A78" if focus else "FF79E8D0","right")
content=ET.SubElement(panel,"content")
seen=set()
for n,(meta,url) in enumerate(zip(lines[1::2],lines[2::2]),1):
    if (url in seen or not re.fullmatch(r"https://[A-Za-z0-9._:/-]+[.]m3u8",url)
            or not urlsplit(url).hostname or not meta.startswith("#EXTINF:")):
        raise ValueError(f"Check channel {n}")
    seen.add(url)
    attrs=dict(re.findall(r'([a-z-]+)="([^"]+)"',meta))
    item=ET.SubElement(content,"item",id=str(n))
    add(item,"label",attrs["tvg-name"])
    add(item,"label2",attrs["fjord-detail"])
    add(item,"property",f"{n:02}",name="number")
    add(item,"property",attrs["group-title"].upper(),name="section")
    add(item,"onclick",f"PlayMedia({url})")
label(controls,84,979,1250,58,"OK    Oglądaj        /        Wstecz    Źródła TV",25,"FFCEE4F6")
label(controls,1440,979,390,58,"$INFO[Container(8610).CurrentItem]   /   $INFO[Container(8610).NumItems]",25,"FFCEE4F6","right")
ET.indent(window,space="  ")
data=ET.tostring(window,encoding="utf-8",xml_declaration=True)+b"\n"
if "--check" in sys.argv:
    if data!=file.read_bytes():
        sys.exit("Run scripts/build_webtv.py to sync Web TV")
else:
    file.write_bytes(data)
