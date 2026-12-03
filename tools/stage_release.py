#!/usr/bin/env python3
"""Stage an already merged and manually hardware-tested public binary. Does not merge images."""
import argparse, hashlib, json, pathlib, re, shutil
root=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('edition',choices=['esp32-rev3-chta','esp32-rev3-dgb','cyd-rev3-triple']);p.add_argument('version');p.add_argument('binary',type=pathlib.Path);p.add_argument('--sha256',required=True,help='Expected SHA256 from independently verified release artifact');p.add_argument('--approve-public-hardware-tested',action='store_true',required=True,help='Confirm public-only binary, exact offsets/flash size and successful board tests');a=p.parse_args()
if not re.fullmatch(r'[a-z0-9][a-z0-9.-]{0,39}',a.version):p.error('version must contain lowercase letters, numbers, dots or hyphens')
raw=a.binary.read_bytes(); digest=hashlib.sha256(raw).hexdigest()
if digest!=a.sha256.lower():p.error('SHA256 mismatch')
if len(raw)<0x10000 or raw[0x1000]!=0xe9:p.error('Not a recognizable classic ESP32 merged image starting at offset 0; review manually')
if raw[:0x1000]!=b'\xff'*0x1000:p.error('Unexpected data before typical ESP32 bootloader; review manually')
catalog=root/'releases.json';data=json.loads(catalog.read_text());entry=next(r for r in data['releases'] if r['id']==a.edition);stem=f'{a.edition}-{a.version}';dest=root/'firmware'/f'{stem}.bin';manifest=root/'manifests'/f'{stem}.json'
if dest.exists() or manifest.exists():p.error('Version already exists: use a new version to avoid replacing published artifacts')
manifest_data={'name':entry['name'],'version':a.version,'new_install_prompt_erase':True,'new_install_improv_wait_time':0,'builds':[{'chipFamily':'ESP32','parts':[{'path':f'../firmware/{dest.name}','offset':0}]}]}
dest.write_bytes(raw);manifest.write_text(json.dumps(manifest_data,indent=2)+'\n');entry.update(status='approved',version=a.version,manifest=f'manifests/{manifest.name}',sha256=digest);catalog.write_text(json.dumps(data,indent=2)+'\n');print(f'Staged {dest.name}\nSHA256 {digest}\nRun tools/check_releases.py before publishing.')
