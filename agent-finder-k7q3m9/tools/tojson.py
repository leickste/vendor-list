import json,re,sys
feats=[]
for fn in sys.argv[1:]:
    for line in open(fn):
        line=line.strip()
        if not line: continue
        name,desc,coords=line.split('|',2)
        pts=[[float(a) for a in p.split(',')] for p in coords.split(';')]
        desc=re.sub(r'</?p>','',desc)
        parts=[re.sub(r'<[^>]+>','',x).strip() for x in re.split(r'<div>',desc)]
        parts=[p for p in parts if p and p!='undefined']
        phone=''
        rest=[]
        for p in parts:
            d=re.sub(r'\D','',p)
            if not phone and re.fullmatch(r'[\d\s().+-]{10,}',p) and len(d) in (10,11):
                phone=d[-10:]
            else:
                rest.append(p)
        if name=='Amy Garcia' and not rest: rest=['Albuquerque + Santa Fe, New Mexico']
        area=rest[0] if rest else ''
        notes=' · '.join(rest[1:])
        feats.append({"type":"Feature","properties":{"name":name.replace(' (Edit Service Area)',''),"area":area,"notes":notes,"phone":phone},"geometry":{"type":"Polygon","coordinates":[pts]}})
print(len(feats),file=sys.stderr)
for f in feats:
    if not f['properties']['area']: print('NO AREA:',f['properties']['name'],file=sys.stderr)
json.dump({"type":"FeatureCollection","features":feats},open(sys.argv[0].replace('tojson.py','agents.json'),'w'),separators=(',',':'))
