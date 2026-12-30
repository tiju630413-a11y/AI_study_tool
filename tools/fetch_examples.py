# AI の活用例・プロンプト例の「候補」を、Qiita・Zenn・Bluesky の公開の投稿から集める
# 保存するのは 投稿元・投稿者・日付・リンク・題名（記事のみ）・タグ・反応の数・当てはまった言葉・用途の分類 だけ。
# 本文は保存しない（読むのは毎朝の整理のときに、リンク先で）。
# 使い方：python3 tools/fetch_examples.py   → examples/cands.json と examples/status.json を更新する
import json, os, re, sys, time, urllib.request, urllib.parse, urllib.error, datetime as dt
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, 'tools', 'ex_sources.json'), encoding='utf-8'))
EXD = os.path.join(ROOT, 'examples')
OUT = os.path.join(EXD, 'cands.json'); ST = os.path.join(EXD, 'status.json'); CUR = os.path.join(EXD, 'curated.json')
JST = dt.timezone(dt.timedelta(hours=9)); NOW = dt.datetime.now(JST)
KEEP_DAYS = 45; MAX_ITEMS = 1500
UA = 'AI_study_tool/1.0 (+https://github.com/tiju630413-a11y/AI_study_tool; personal study; candidates only)'
KW = CFG['kw']; DROP = [d.lower() for d in CFG['drop']]
AUTO = json.load(open(os.path.join(ROOT, 'tools', 'ex_vocab.json'), encoding='utf-8')).get('auto', {})
SINCE = (NOW - dt.timedelta(days=CFG.get('days', 10))).date()

def get(url, headers=None, tries=2):
    h = {'User-Agent': UA, 'Accept': 'application/json, application/rss+xml, application/xml;q=0.9, */*;q=0.5'}
    h.update(headers or {})
    last = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=25) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            last = f'HTTP {e.code}'
            if e.code in (400, 401, 403, 404, 410): break
        except Exception as e:
            last = type(e).__name__
        time.sleep(2 + i * 3)
    raise RuntimeError(last or 'error')

def kws(text):
    t = (text or '')
    return [k for k in KW if k.lower() in t.lower()][:8]

def cats(*texts):
    # 用途の分類（tools/ex_vocab.json の auto）。当てはまるものを3つまで
    t = ' '.join(x or '' for x in texts).lower()
    return [k for k, ws in AUTO.items() if any(w.lower() in t for w in ws)][:3]

def dropped(*texts):
    t = ' '.join(x or '' for x in texts).lower()
    return any(d in t for d in DROP)

def jdate(s):
    s = (s or '').strip()
    if not s: return None
    try:
        d = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
    except Exception:
        try: d = parsedate_to_datetime(s)
        except Exception: return None
    if d.tzinfo is None: d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(JST)

# ---- Qiita（公式の API v2。認証なしは1時間に60回まで。QIITA_TOKEN があれば使う） ----
def qiita():
    out, err = [], []
    tok = os.environ.get('QIITA_TOKEN', '').strip()
    hd = {'Authorization': 'Bearer ' + tok} if tok else {}
    core = set(CFG['qiita']['core'])
    for tag in CFG['qiita']['tags']:
      q = f'tag:{tag} created:>{(SINCE - dt.timedelta(days=1)).isoformat()}'
      for page in range(1, CFG['qiita'].get('pages', 1) + 1):
        url = 'https://qiita.com/api/v2/items?' + urllib.parse.urlencode({'page': page, 'per_page': 100, 'query': q})
        try:
            arr = json.loads(get(url, hd))
        except Exception as e:
            err.append(f'{tag}: {e}'); break
        if not isinstance(arr, list): break
        for it in arr:
            if it.get('private'): continue
            title = it.get('title') or ''; tags = [t.get('name', '') for t in (it.get('tags') or [])]
            k = kws(title + ' ' + ' '.join(tags))
            if not (set(tags) & core) and not k: continue
            if dropped(title, ' '.join(tags)): continue
            d = jdate(it.get('created_at')); u = it.get('user') or {}
            if not d or not re.match(r'^https://qiita\.com/', it.get('url') or ''): continue
            lk, sk = int(it.get('likes_count') or 0), int(it.get('stocks_count') or 0)
            out.append({'id': 'q:' + it['id'], 's': 'qiita', 'u': it['url'], 't': title[:120], 'a': (u.get('name') or u.get('id') or '')[:40], 'au': u.get('id', '')[:40],
                        'd': d.date().isoformat(), 'tg': tags[:6], 'n': {'lk': lk, 'sk': sk}, 'pop': lk + 2 * sk, 'kw': k, 'c': cats(title, ' '.join(tags))})
        time.sleep(1.2)
        if len(arr) < 100: break
    return out, err

# ---- Zenn（公式のトピックごとの RSS） ----
NS = {'dc': 'http://purl.org/dc/elements/1.1/'}
def zenn():
    out, err = [], []
    core = set(CFG['zenn']['core'])
    for tp in CFG['zenn']['topics']:
        url = 'https://zenn.dev/topics/' + urllib.parse.quote(tp) + '/feed'
        try:
            root = ET.fromstring(get(url))
        except Exception as e:
            err.append(f'{tp}: {e}'); continue
        for it in root.iter('item'):
            title = (it.findtext('title') or '').strip(); link = (it.findtext('link') or '').strip()
            m = re.match(r'^https://zenn\.dev/([^/?#]+)/(articles|books)/([^/?#]+)', link)
            if not m: continue
            k = kws(title)
            if tp not in core and not k: continue
            if dropped(title): continue
            d = jdate(it.findtext('pubDate'))
            if not d or d.date() < SINCE: continue
            out.append({'id': f'z:{m[1]}/{m[2]}/{m[3]}', 's': 'zenn', 'u': link, 't': title[:120], 'a': (it.findtext('dc:creator', namespaces=NS) or '').strip()[:40], 'au': m[1][:40],
                        'd': d.date().isoformat(), 'tg': [tp], 'n': {}, 'pop': 0, 'kw': k, 'c': cats(title, tp)})
        time.sleep(1)
    return out, err

# ---- Bluesky（公式の公開 API。本文は当てはまった言葉を調べるのに使うだけで、保存しない） ----
BAPI = ['https://api.bsky.app/xrpc/', 'https://public.api.bsky.app/xrpc/']
ART = {'AIイラスト', 'AIart', 'AI画像', 'AIillustration', 'AI生成', 'AI動画', 'AIアート'}  # 絵の投稿は「画像・動画」だけに分ける
def bget(method, params):
    last = None
    for base in BAPI:
        try:
            return json.loads(get(base + method + '?' + urllib.parse.urlencode(params, doseq=True)))
        except Exception as e:
            last = e
    raise RuntimeError(str(last))

def bsky():
    out, err = [], []
    since = dt.datetime.combine(SINCE, dt.time(0, 0), JST).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    for q in CFG['bsky']['queries']:
        try:
            res = bget('app.bsky.feed.searchPosts', {'q': q, 'lang': 'ja', 'sort': 'top', 'since': since, 'limit': 50})
        except Exception as e:
            err.append(f'{q}: {e}'); continue
        for p in res.get('posts', []):
            rec = p.get('record') or {}; au = p.get('author') or {}
            if p.get('labels') or au.get('labels'): continue
            text = rec.get('text') or ''
            tags = []
            for f in rec.get('facets') or []:
                for ft in f.get('features') or []:
                    if ft.get('$type', '').endswith('#tag') and ft.get('tag'): tags.append(ft['tag'])
            if dropped(text, ' '.join(tags), au.get('displayName'), au.get('handle')): continue
            k = kws(text + ' ' + ' '.join(tags))
            lk = int(p.get('likeCount') or 0); rp = int(p.get('repostCount') or 0); qt = int(p.get('quoteCount') or 0); bm = int(p.get('bookmarkCount') or 0)
            if not [y for y in k if y != 'プロンプト'] or lk < CFG['bsky'].get('min_like', 3): continue  # 「プロンプト」だけでは画像の配布が多いので、ほかの言葉も要る
            m = re.match(r'^at://(did:[a-z0-9:._%-]+)/app\.bsky\.feed\.post/([A-Za-z0-9]+)$', p.get('uri') or '')
            h = au.get('handle') or ''
            if not m or not re.match(r'^[A-Za-z0-9.-]+$', h): continue
            d = jdate(rec.get('createdAt'))
            if not d: continue
            out.append({'id': f'b:{m[1]}/{m[2]}', 's': 'bsky', 'u': f'https://bsky.app/profile/{h}/post/{m[2]}', 't': '', 'a': (au.get('displayName') or h)[:40], 'au': h[:60],
                        'd': d.date().isoformat(), 'tg': tags[:6], 'n': {'lk': lk, 'rp': rp}, 'pop': lk + 3 * rp + 2 * qt + 2 * bm, 'kw': k, 'c': ['media'] if set(tags) & ART else cats(text, ' '.join(tags))})
        time.sleep(1)
    # 同じ人の投稿が並びすぎないように、1人あたり per_author 件まで（反応の多い順）
    lim, seen, byau = CFG['bsky'].get('per_author', 3), set(), {}
    keep = []
    for x in sorted(out, key=lambda y: -y['pop']):
        if x['id'] in seen: continue
        seen.add(x['id'])
        if byau.get(x['au'], 0) >= lim: continue
        byau[x['au']] = byau.get(x['au'], 0) + 1; keep.append(x)
    return keep, err

# ---- 整理した例のうち、元の投稿が消えたものを調べる（作者が消した投稿は出さないため） ----
def gone_check(prev_gone):
    try:
        cur = json.load(open(CUR, encoding='utf-8')).get('items', [])
    except Exception:
        return sorted(prev_gone), []
    gone, err = set(prev_gone), []
    bs = [x['id'] for x in cur if x.get('id', '').startswith('b:')]
    for i in range(0, len(bs), 25):
        part = bs[i:i + 25]
        uris = ['at://' + x[2:].split('/')[0] + '/app.bsky.feed.post/' + x[2:].split('/')[1] for x in part]
        try:
            res = bget('app.bsky.feed.getPosts', {'uris': uris})
            have = {p.get('uri') for p in res.get('posts', [])}
            for x, u in zip(part, uris):
                if u in have: gone.discard(x)
                else: gone.add(x)
        except Exception as e:
            err.append(f'bsky: {e}')
    # Qiita・Zenn は、毎回 12 件ずつ順に確かめる
    others = [x for x in cur if x.get('id', '')[:2] in ('q:', 'z:')]
    start = (NOW.toordinal() * 2 + NOW.hour // 12) % max(1, len(others)) if others else 0
    for x in (others[start:] + others[:start])[:12]:
        try:
            if x['id'].startswith('q:'): get('https://qiita.com/api/v2/items/' + x['id'][2:], tries=1)
            else: get(x['u'], {'Accept': 'text/html'}, tries=1)
            gone.discard(x['id'])
        except RuntimeError as e:
            if str(e) in ('HTTP 404', 'HTTP 410'): gone.add(x['id'])
            else: err.append(f"{x['id']}: {e}")
        time.sleep(1)
    return sorted(gone), err

def main():
    os.makedirs(EXD, exist_ok=True)
    try: old = json.load(open(OUT, encoding='utf-8')).get('items', [])
    except Exception: old = []
    try: prev = json.load(open(ST, encoding='utf-8'))
    except Exception: prev = {}
    first = {x['id']: x.get('first', x.get('d')) for x in old}
    st = {'_run': NOW.strftime('%Y-%m-%d %H:%M'), 'src': {}}
    new = {}
    for name, fn in (('qiita', qiita), ('zenn', zenn), ('bsky', bsky)):
        try:
            items, err = fn()
        except Exception as e:
            items, err = [], [f'{type(e).__name__}: {e}']
        for x in items:
            y = new.get(x['id'])
            if y:  # 2つのタグで見つかったとき
                y['tg'] = list(dict.fromkeys(y['tg'] + x['tg']))[:6]; y['kw'] = list(dict.fromkeys(y['kw'] + x['kw']))[:8]
            else:
                new[x['id']] = x
        st['src'][name] = {'n': len({x['id'] for x in items}), 'err': err[:10], 'ok': bool(items) or not err}
    # 集める範囲（直近の日数）の中で今回見つからなかった古い候補は、条件に合わなくなったものとして外す（その先が取れたときだけ）
    okd = {k for k, v in st['src'].items() if v['n']}
    merged = {x['id']: x for x in old if not (x.get('s') in okd and x.get('d', '') >= SINCE.isoformat() and x['id'] not in new)}
    for k, x in new.items():
        x['first'] = first.get(k) or NOW.date().isoformat()
        merged[k] = x
    lim = (NOW - dt.timedelta(days=KEEP_DAYS)).date().isoformat()
    items = [x for x in merged.values() if x.get('d', '') >= lim]
    items.sort(key=lambda x: (x['d'], x.get('pop', 0)), reverse=True)
    items = items[:MAX_ITEMS]
    gone, gerr = gone_check(prev.get('gone', []))
    st['gone'] = gone; st['gone_err'] = gerr[:10]; st['n'] = len(items)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump({'updated': st['_run'], 'items': items}, f, ensure_ascii=False, separators=(',', ':'))
    with open(ST, 'w', encoding='utf-8') as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: (v['n'], v['err'][:2]) for k, v in st['src'].items()}, ensure_ascii=False), 'total', len(items), 'gone', len(gone))
    if not any(v['n'] for v in st['src'].values()) and not old:
        sys.exit(1)

if __name__ == '__main__':
    main()
