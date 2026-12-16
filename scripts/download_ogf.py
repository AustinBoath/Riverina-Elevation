import pathlib, urllib.request, time, concurrent.futures, xml.etree.ElementTree as ET
out=pathlib.Path("data/osm");out.mkdir(parents=True,exist_ok=True)
def download(box):
    name="_".join(f"{v:.5f}" for v in box)
    dest=out/(name+".osm")
    url="https://opengeofiction.net/api/0.6/map?bbox="+",".join(map(str,box))
    for attempt in range(4):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"Riverina-Elevation/0.4 (github.com/AustinBoath/Riverina-Elevation)"})
            with urllib.request.urlopen(req,timeout=90) as r: data=r.read()
            if ET.fromstring(data).tag!="osm": raise ValueError("Not OSM XML")
            dest.write_bytes(data);print(name,len(data),flush=True);return
        except Exception as e:
            print(name,e,flush=True);time.sleep(3*(attempt+1))
    raise RuntimeError("Failed "+name)
boxes=[(round(136.70+i*.01,5),round(-38.48+j*.01,5),round(136.71+i*.01,5),round(-38.47+j*.01,5)) for i in range(10) for j in range(8)]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(download,boxes))
nodes={};ways={}
for f in out.glob("*.osm"):
    for e in ET.parse(f).getroot():
        if e.tag=="node":nodes[e.attrib["id"]]=e
        if e.tag=="way":ways[e.attrib["id"]]=e
import json
features=[]
for w in ways.values():
    tags={t.attrib["k"]:t.attrib["v"] for t in w.findall("tag")}
    if not any(k in tags for k in ("highway","waterway")):continue
    refs=[n.attrib["ref"] for n in w.findall("nd")]
    if not all(r in nodes for r in refs):continue
    coords=[[float(nodes[r].attrib["lon"]),float(nodes[r].attrib["lat"])] for r in refs]
    if len(coords)>1:features.append(dict(type="Feature",properties=tags,geometry=dict(type="LineString",coordinates=coords)))
for n in nodes.values():
    tags={t.attrib["k"]:t.attrib["v"] for t in n.findall("tag")}
    if "ele" in tags or tags.get("natural")=="peak":features.append(dict(type="Feature",properties=tags,geometry=dict(type="Point",coordinates=[float(n.attrib["lon"]),float(n.attrib["lat"])])))
(out.parent/"kingsley.geojson").write_text(json.dumps(dict(type="FeatureCollection",features=features)))
print("Features",len(features))
