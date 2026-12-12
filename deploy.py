#!/usr/bin/env python3
"""Publie une version : python3 deploy.py SOURCE.html "v31" ["note"]
Copie le jeu en index.html avec BUILD = la version, et écrit version.json (le jeu affiche « Relancer » quand il diffère)."""
import sys,re,json,datetime
src,ver=sys.argv[1],sys.argv[2];note=sys.argv[3] if len(sys.argv)>3 else ver
s=open(src,encoding='utf-8').read()
s,n=re.subn(r"const BUILD='[^']*';","const BUILD='%s';"%ver,s)
assert n==1,'BUILD introuvable'
open('index.html','w',encoding='utf-8').write(s)
json.dump({'v':ver,'n':note,'t':datetime.datetime.utcnow().isoformat(timespec='seconds')+'Z'},open('version.json','w',encoding='utf-8'),ensure_ascii=False)
print('ok',ver)
