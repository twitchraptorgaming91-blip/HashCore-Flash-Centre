#!/usr/bin/env python3
import hashlib,json,pathlib,re
root=pathlib.Path(__file__).resolve().parents[1]; data=json.loads((root/'releases.json').read_text());expected={'esp32-rev3-chta':('esp32',['CHTA']),'esp32-rev3-dgb':('esp32',['DGB']),'cyd-rev3-triple':('cyd',['CHTA','DGB','BTC'])};assert data['schema']==1;assert len(data['releases'])==len(expected);assert {r['id'] for r in data['releases']}==set(expected)
for r in data['releases']:
 assert (r['board'],r['coins'])==expected[r['id']]
 if r['status']=='pending':assert r['manifest'] is None and r['version'] is None;print(r['id']+': pending / locked');continue
 assert r['status']=='approved' and re.fullmatch(r'manifests/[a-z0-9.-]+\.json',r['manifest']); m=json.loads((root/r['manifest']).read_text());assert m['version']==r['version'] and m['name']==r['name'];assert len(m['builds'])==1; b=m['builds'][0];assert b['chipFamily']=='ESP32' and len(b['parts'])==1;part=b['parts'][0];assert part['offset']==0 and re.fullmatch(r'\.\./firmware/[A-Za-z0-9.-]+\.bin',part['path']);file=root/'manifests'/part['path'];assert hashlib.sha256(file.read_bytes()).hexdigest()==r['sha256'];print(r['id']+': approved / checksum verified')
