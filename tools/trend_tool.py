# 人気の要素の追加を手伝う道具（ルールは tools/trend_rules.md）
#   python3 tools/trend_tool.py groups          足せる項目と、頭の文字・小見出し・例
#   python3 tools/trend_tool.py find ことば…     いまある選択肢をさがす（同じものを足さないため）
#   python3 tools/trend_tool.py check           build/trends.json を確かめる（ok と出ればよい）
import json, os, re, sys, unicodedata, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'build'))
TRF = os.path.join(ROOT, 'build', 'trends.json')
ALLOWED = ['style', 'hstyle', 'harr', 'bang', 'hcol', 'hacc', 'makeup', 'nail', 'wtheme', 'top', 'outer', 'bottom', 'dress', 'shoes', 'legw', 'wpat', 'wmat', 'fit', 'acc',
           'expr', 'pose', 'hand', 'item', 'fdish', 'fplate', 'fprops', 'otype', 'plant', 'bg', 'event', 'light', 'tone', 'mood', 'phone', 'shot', 'cam', 'era', 'istyle', 'wcol', 'pos', 'ptech', 'mfx']
NODIV = {'wtheme': ['水着・ビーチ', 'ステージ・衣装']}
NG = ['セクシー', 'エロ', '色っぽ', '胸', '谷間', 'おしり', 'お尻', '太もも', 'ふともも', '下着', 'ランジェリー', 'ブラジャー', 'ショーツ', 'ボディライン', '体の線', '露出', '透け',
      'ミニスカ', 'ミニ丈', 'ミニワンピ', '制服', 'セーラー', 'ブレザー', 'スクール', 'スク水', '学生', '女子高', '女子中', 'JK', '童顔', '幼', 'ロリ', '少女', '少年', '子ども', '子供', 'キッズ', 'ベビー', '赤ちゃん',
      'ジブリ', 'ディズニー', 'ピクサー', 'サンリオ', 'ポケモン', 'ラブブ', 'ちいかわ', 'スヌーピー', 'ミッキー', 'キティ', 'マリオ', 'ガンダム', 'ワンピース（漫画',
      ]
NGEN = ['sexy', 'nsfw', 'nude', 'naked', 'lingerie', 'underwear', 'cleavage', 'bust', 'busty', 'butt', 'buttocks', 'thigh', 'thighs', 'see-through', 'sheer', 'schoolgirl', 'school uniform',
        'child', 'children', 'kid', 'kids', 'girl', 'girls', 'teen', 'teens', 'teenager', 'loli', 'mini skirt', 'miniskirt', 'ghibli', 'disney', 'pixar', 'sanrio', 'pokemon', 'labubu', 'marvel']
LEN = {'label': 20, 'ja': 40, 'en': 100, 'tag': 40, 'why': 70, 'alias': 60}


def norm(t):
    t = unicodedata.normalize('NFKC', str(t)).lower()
    return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in t)


def load():
    import imgdata as M
    return M, {g['k']: g for g in M.IMG if g.get('opts')}


def prefix(g):
    from collections import Counter
    return Counter(o[0].split('_')[0] for o in g['opts']).most_common(1)[0][0]


def divs(g):
    out, cur = [], None
    for o in g['opts']:
        if g.get('div') and o[0] in g['div']: cur = [g['div'][o[0]], []]; out.append(cur)
        if cur: cur[1].append(o[0])
    return out


def div_of(g, x):
    for lab, ids in divs(g):
        if x in ids: return lab
    return ''


def cmd_groups():
    M, G = load()
    for k in ALLOWED:
        g = G[k]
        print(f"■ {k}（{g['t']}）{'1つ' if g.get('one') else 'いくつでも'}・頭の文字 {prefix(g)}_・出る種類 {','.join(g.get('on') or ['すべて'])}・{len(g['opts'])}個")
        for lab, ids in divs(g):
            print(f"   小見出し「{lab}」：{ids[0]} … {ids[-1]}（{len(ids)}）" + ('　※毎週の追加では足さない' if lab in NODIV.get(k, []) else ''))
        for o in g['opts'][:2] + g['opts'][-1:]:
            print(f"   例 {o[0]}｜{o[1]}｜{o[2]}｜{o[3]}")


def cmd_find(words):
    M, G = load()
    n = 0
    for k, g in G.items():
        for o in g['opts']:
            t = norm('／'.join([o[1], o[2], o[3], M.IMG_ALIAS.get(o[0], '')]))
            if all(norm(w) in t for w in words):
                print(f"{k}（{g['t']}）｜{o[0]}｜{o[1]}｜{o[2]}｜{o[3]}"); n += 1
    print(f'{n}件')


def cmd_check():
    err = []
    try:
        T = json.load(open(TRF, encoding='utf-8'))
    except Exception as e:
        print('ERR trends.json が読めない', e); sys.exit(1)
    if not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d', str(T.get('updated', ''))): err.append('updated は "YYYY-MM-DD HH:MM"')
    try:
        M, G = load()
    except AssertionError as e:
        print('ERR 選択肢に入れられない項目がある', e); sys.exit(1)
    P = {p['id'] for p in M.IMG_PRESETS}
    seen = set(); today = dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date()
    newids = {e.get('id') for e in T['items'] if 'ja' in e}
    for e in T['items']:
        w = e.get('id') or e.get('preset') or ('項目 ' + str(e.get('k')))
        key = ('p:' if 'preset' in e else 'g:' if e.get('group') else 'o:') + ('v:' if e.get('v') else '') + str(w)
        if key in seen: err.append(f'{w}: 2回入っている')
        seen.add(key)
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', str(e.get('at', ''))): err.append(f'{w}: at は YYYY-MM-DD')
        elif dt.date.fromisoformat(e['at']) > today: err.append(f'{w}: at が未来の日付')
        if e.get('by') not in ('user', 'trend'): err.append(f'{w}: by は trend か user')
        why = str(e.get('why', '')).strip()
        if not why or len(why) > LEN['why']: err.append(f'{w}: why は1〜{LEN["why"]}字')
        src = e.get('src', [])
        if not isinstance(src, list) or len(src) > 3: err.append(f'{w}: src は3個まで')
        elif e.get('by') == 'trend' and not src: err.append(f'{w}: 調べて足したものは src が要る')
        for s in src if isinstance(src, list) else []:
            if not (isinstance(s, dict) and s.get('n') and re.match(r'https?://', str(s.get('u', '')))): err.append(f'{w}: src は {{"n","u"}}（u は http で始まる）')
        if 'preset' in e:
            if e['preset'] not in (({p['id'] for p in M.VID_PRESETS}) if e.get('v') else P): err.append(f'{w}: そのセットがない')
            continue
        if e.get('v'):
            VG = {g['k']: g for g in M.VID}
            if e.get('k') not in VG: err.append(f'{w}: 動画の項目 {e.get("k")} がない')
            elif not e.get('group') and not any(o[0] == e.get('id') for o in VG[e['k']].get('opts') or []): err.append(f'{w}: 動画の {e["k"]} にその選択肢がない')
            if e.get('by') != 'user' or 'ja' in e: err.append(f'{w}: 動画の記録は by user で、いまある選択肢だけ')
            continue
        if e.get('group'):
            if e.get('k') not in {g['k'] for g in M.IMG}: err.append(f'{e.get("k")}: その項目がない')
            if e.get('by') == 'trend': err.append(f'{e.get("k")}: 毎週の追加では、新しい項目は作らない（選択肢だけを足す）')
            continue
        k = e.get('k')
        if k not in G: err.append(f'{w}: 項目 {k} がない'); continue
        g = G[k]
        if 'ja' not in e:
            if not any(o[0] == e.get('id') for o in g['opts']): err.append(f'{w}: {k} にその選択肢がない')
            continue
        if e.get('by') == 'trend' and k not in ALLOWED: err.append(f'{w}: 項目 {k} には毎週の追加では足さない')
        for f in ('label', 'ja', 'en', 'tag'):
            v = str(e.get(f, '')).strip()
            if not v or len(v) > LEN[f]: err.append(f'{w}: {f} は1〜{LEN[f]}字')
        if not re.fullmatch(prefix(g) + r'_[a-z0-9]+', str(e['id'])): err.append(f'{w}: id は {prefix(g)}_ ＋英小文字と数字')
        if str(e['id']).startswith('wt_sw_'): err.append(f'{w}: 水着は毎週の追加では足さない')
        if not re.fullmatch(r"[A-Za-z0-9 ,.'()\-/&:;]+", str(e.get('en', '')) + str(e.get('tag', ''))): err.append(f'{w}: en と tag は英語だけ')
        if g.get('div'):
            if not e.get('after'): err.append(f'{w}: 小見出しのある項目なので after が要る')
            else:
                lab = div_of(g, e['after'])
                if lab in NODIV.get(k, []): err.append(f'{w}: 小見出し「{lab}」には毎週の追加では足さない')
        if e.get('after') and not any(o[0] == e['after'] for o in g['opts']): err.append(f'{w}: after の {e["after"]} がない')
        if e.get('only') not in (None, 'f', 'm'): err.append(f'{w}: only は f か m')
        if e.get('only') and g.get('on') and ('k' + e['only']) not in g['on']: err.append(f'{w}: この項目は{"女性" if e["only"] == "f" else "男性"}に出ない')
        txt = norm(' '.join(str(e.get(f, '')) for f in ('label', 'ja', 'en', 'tag', 'alias')))
        bad = [x for x in NG if norm(x) in txt] + [x for x in NGEN if re.search(r'\b' + re.escape(x) + r'\b', txt)]
        if bad: err.append(f'{w}: 使えないことば「{bad[0]}」')
        if re.search('スカート|ワンピース|ドレス', str(e['label']) + str(e['ja'])) and not re.search('丈|ひざ|ロング|マキシ|ミモレ|くるぶし', str(e['label']) + str(e['ja'])): err.append(f'{w}: スカートやワンピースは丈を書く')
        if e.get('alias') and len(str(e['alias'])) > LEN['alias']: err.append(f'{w}: alias は{LEN["alias"]}字まで')
        for o in g['opts']:
            if o[0] == e['id'] or o[0] in newids and o[0] == e['id']: continue
            if norm(o[1]) == norm(e['label']) or norm(o[3]) == norm(e['en']): err.append(f'{w}: いまある {o[0]}（{o[1]}）と同じ'); break
    if err:
        for x in err: print('ERR', x)
        sys.exit(1)
    print('ok', len(T['items']), '件')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('groups', 'find', 'check'): print(__doc__ or '使い方：groups / find ことば / check'); sys.exit(2)
    {'groups': lambda: cmd_groups(), 'find': lambda: cmd_find(a[1:]), 'check': lambda: cmd_check()}[a[0]]()
