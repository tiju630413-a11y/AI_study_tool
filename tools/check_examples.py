# 整理した活用例（examples/curated.json）と、見送った候補（examples/skip.json）の形を確かめる
# 使い方：python3 tools/check_examples.py   → まちがいがあれば一覧を出して 1 で終わる
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'build'))
V = json.load(open(os.path.join(ROOT, 'tools', 'ex_vocab.json'), encoding='utf-8'))
SRC = {k for k, _ in V['src']}; USE = {k for k, _ in V['use']}; KATA = {k[0] for k in V['kata']}; TOOL = set(V['tool']); SKIP = {k for k, _ in V['skip']}
try:
    import cards  # build/cards.py
    CARD = {c['id'] for c in cards.CARDS}
except Exception:
    CARD = None
DOM = {'qiita': r'^https://qiita\.com/[^/\s]+/items/[0-9a-f]+$', 'zenn': r'^https://zenn\.dev/[^/\s]+/(articles|books)/[^/\s?#]+$', 'bsky': r'^https://bsky\.app/profile/[A-Za-z0-9.-]+/post/[A-Za-z0-9]+$'}
IDP = {'qiita': r'^q:[0-9a-f]+$', 'zenn': r'^z:[^/\s]+/(articles|books)/[^/\s]+$', 'bsky': r'^b:did:[a-z0-9:._%-]+/[A-Za-z0-9]+$'}
DATE = r'^\d{4}-\d{2}-\d{2}$'

def check():
    bad = []
    def need(c, msg):
        if not c: bad.append(msg)
    p = os.path.join(ROOT, 'examples', 'curated.json')
    try:
        cur = json.load(open(p, encoding='utf-8'))
    except Exception as e:
        return [f'curated.json を読めない：{e}']
    items = cur.get('items')
    need(isinstance(items, list), 'items が配列でない')
    seen = set()
    for i, x in enumerate(items or []):
        w = f"#{i} {x.get('id', '?')}"
        s = x.get('s')
        need(s in SRC, f'{w} s')
        need(isinstance(x.get('id'), str) and s in IDP and re.match(IDP[s], x['id']), f'{w} id の形')
        need(x.get('id') not in seen, f'{w} id が重なっている'); seen.add(x.get('id'))
        need(isinstance(x.get('u'), str) and s in DOM and re.match(DOM[s], x['u']), f'{w} u（リンク）の形')
        for k in ('d', 'at'):
            need(isinstance(x.get(k), str) and re.match(DATE, x[k]), f'{w} {k}（日付）')
        for k, lo, hi in (('t', 4, 30), ('a', 1, 40), ('goal', 8, 60), ('how', 20, 150), ('tpl', 40, 600), ('chk', 8, 90)):
            v = x.get(k)
            need(isinstance(v, str) and lo <= len(v.strip()) <= hi, f'{w} {k} の長さ（{lo}〜{hi}字、いま {len(v) if isinstance(v, str) else "なし"}）')
        need(isinstance(x.get('au'), str) and len(x['au']) <= 60, f'{w} au')
        tpl = x.get('tpl') or ''
        need(re.search(r'\{[^{}\n]{1,20}\}', tpl), f'{w} tpl に {{入れる所}} がない')
        need('http' not in tpl and 'http' not in (x.get('how') or ''), f'{w} tpl・how にリンクを入れない')
        for k, voc, lo, hi in (('use', USE, 1, 2), ('kata', KATA, 1, 3), ('tool', TOOL, 1, 3)):
            v = x.get(k)
            need(isinstance(v, list) and lo <= len(v) <= hi and all(y in voc for y in v), f'{w} {k}（{lo}〜{hi}個、決まった名前で）')
        sc = x.get('sc')
        need(isinstance(sc, list) and len(sc) == 3 and all(isinstance(y, int) and 0 <= y <= 2 for y in sc), f'{w} sc（0〜2の数を3つ）')
        need(x.get('lv') in (1, 2, 3), f'{w} lv（1〜3）')
        cs = x.get('cards', [])
        need(isinstance(cs, list) and len(cs) <= 3 and (CARD is None or all(c in CARD for c in cs)), f'{w} cards（あるカードの id を3つまで）')
    sp = os.path.join(ROOT, 'examples', 'skip.json')
    if os.path.exists(sp):
        try:
            sk = json.load(open(sp, encoding='utf-8'))
            for i, x in enumerate(sk.get('items', [])):
                need(isinstance(x.get('id'), str) and x.get('r') in SKIP and re.match(DATE, x.get('at', '')), f'skip #{i} の形（id・r・at）')
                need(x.get('id') not in seen, f"skip #{i} {x.get('id')} は整理ずみにもある")
        except Exception as e:
            bad.append(f'skip.json を読めない：{e}')
    return bad

if __name__ == '__main__':
    b = check()
    if b:
        print('まちがい', len(b)); print('\n'.join(b[:80])); sys.exit(1)
    n = len(json.load(open(os.path.join(ROOT, 'examples', 'curated.json'), encoding='utf-8'))['items'])
    print('ok', n, '件')
