import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, hashlib
from datetime import datetime, timezone
from pathlib import Path
url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':'MH370 search','hl':'en-US','gl':'US','ceid':'US:en'})
with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'MH370Tracker/1.0'}),timeout=30) as r:
    root=ET.fromstring(r.read())
items=[]; seen=set()
for i in root.findall('./channel/item'):
    title=i.findtext('title',''); link=i.findtext('link',''); key=hashlib.sha256(title.strip().casefold().encode()).hexdigest()
    if key in seen or not link.startswith(('https://','http://')): continue
    seen.add(key); items.append({'id':key,'title':title,'url':link,'source':i.findtext('source','Unknown'),'date':i.findtext('pubDate','')})
if not items: raise RuntimeError('Empty feed; retaining previous data')
p=Path(__file__).resolve().parents[1]/'data/news.json'
p.write_text(json.dumps({'updated':datetime.now(timezone.utc).isoformat(),'items':items[:60]},ensure_ascii=False,indent=2),encoding='utf-8')
