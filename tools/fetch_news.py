# 公式の発表などの RSS・Atom から、題名・日付・リンクだけを集める（本文は保存しない）
# 使い方：python3 tools/fetch_news.py   → news/items.json と news/status.json を更新する
import json, re, os, sys, html, datetime as dt, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FEEDS = json.load(open(os.path.join(ROOT, 'tools', 'feeds.json'), encoding='utf-8'))
OUT = os.path.join(ROOT, 'news', 'items.json'); ST = os.path.join(ROOT, 'news', 'status.json')
JST = dt.timezone(dt.timedelta(hours=9)); NOW = dt.datetime.now(JST)
KEEP_DAYS = 180; MAX_ITEMS = 4000
AI = re.compile(r'(?<![A-Za-z])(AI|A\.I\.|LLM|GPT|Gemini|Claude|Copilot|Joule|agentic|agents?)(?![A-Za-z])|OpenAI|Anthropic|ChatGPT|DeepMind|Llama|Mistral|ＡＩ|人工知能|生成AI|機械学習|深層学習|大規模言語|エージェント|machine learning|deep learning|generative|language model|neural', re.I)
NS = {'a': 'http://www.w3.org/2005/Atom', 'rss1': 'http://purl.org/rss/1.0/', 'dc': 'http://purl.org/dc/elements/1.1/', 'rdf': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#'}

def clean(s, n=220):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:n]

def pdate(s):
    s = (s or '').strip()
    if not s: return None
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        d = None
    if d is None:
        try:
            d = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
        except Exception:
            m = re.match(r'(\d{4})-(\d{2})-(\d{2})', s)
            if not m: return None
            d = dt.datetime(int(m[1]), int(m[2]), int(m[3]), tzinfo=JST)
    if d.tzinfo is None: d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(JST)

def txt(e, path):
    x = e.find(path, NS)
    return ''.join(x.itertext()) if x is not None else ''

def parse(data):
    m = re.match(rb'\s*<\?xml[^>]*encoding=["\']([A-Za-z0-9_\-]+)["\']', data)
    enc = m.group(1).decode().lower() if m else 'utf-8'
    if enc not in ('utf-8', 'utf8', 'us-ascii', 'ascii', 'iso-8859-1'):
        data = re.sub(r'^\s*<\?xml[^>]*\?>', '', data.decode(enc, 'replace'), count=1)
    root = ET.fromstring(data); out = []
    tag = root.tag.split('}')[-1]
    if tag == 'rss':
        for it in root.iter('item'):
            out.append((txt(it, 'title'), txt(it, 'link') or txt(it, 'guid'), txt(it, 'pubDate') or txt(it, 'dc:date'), txt(it, 'description')))
    elif tag == 'feed':
        for it in root.findall('a:entry', NS):
            link = ''
            for l in it.findall('a:link', NS):
                if l.get('rel', 'alternate') == 'alternate': link = l.get('href', ''); break
            out.append((txt(it, 'a:title'), link, txt(it, 'a:published') or txt(it, 'a:updated'), txt(it, 'a:summary')))
    else:  # RSS 1.0（RDF）
        for it in root.findall('rss1:item', NS):
            out.append((txt(it, 'rss1:title'), txt(it, 'rss1:link'), txt(it, 'dc:date'), txt(it, 'rss1:description')))
    return out

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'AI_study_tool news list (+https://github.com/tiju630413-a11y/AI_study_tool)', 'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml;q=0.9, */*;q=0.5'})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

def main():
    try: items = json.load(open(OUT, encoding='utf-8'))
    except Exception: items = []
    try: status = json.load(open(ST, encoding='utf-8'))
    except Exception: status = {}
    seen = {i['u'] for i in items}; added = 0
    for f in FEEDS:
        s = status.get(f['id'], {}); s['name'] = f['name']
        try:
            rows = parse(get(f['url']))
            n = 0
            for t, u, d, desc in rows[:f.get('max', 30)]:
                t = clean(t, 200); u = (u or '').strip(); d = pdate(d)
                if not t or not u.startswith('http') or u in seen: continue
                if f.get('ai') and not AI.search(t + ' ' + clean(desc, 600)): continue
                if d is None: d = NOW
                if d > NOW + dt.timedelta(days=1) or d < NOW - dt.timedelta(days=KEEP_DAYS): continue
                items.append({'d': d.strftime('%Y-%m-%d'), 't': t, 'u': u, 's': f['id'], 'k': f['kind']}); seen.add(u); n += 1
            s.update(ok=NOW.strftime('%Y-%m-%d %H:%M'), n=len(rows), add=n, err=''); added += n
        except Exception as e:
            s.update(err=f'{type(e).__name__}: {str(e)[:120]}', at=NOW.strftime('%Y-%m-%d %H:%M'))
        status[f['id']] = s
    ids = {f['id'] for f in FEEDS}
    status = {k: v for k, v in status.items() if k in ids}
    lim = (NOW - dt.timedelta(days=KEEP_DAYS)).strftime('%Y-%m-%d')
    items = [i for i in items if i['d'] >= lim]
    items.sort(key=lambda i: (i['d'], i['s']), reverse=True)
    items = items[:MAX_ITEMS]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(items, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    status['_run'] = {'at': NOW.strftime('%Y-%m-%d %H:%M'), 'added': added, 'total': len(items)}
    json.dump(status, open(ST, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('added', added, 'total', len(items))
    for k, v in status.items():
        if k != '_run' and v.get('err'): print('ERR', k, v['err'])

if __name__ == '__main__':
    main()
