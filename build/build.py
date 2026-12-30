# AI 学習ツールを組み立てる：python3 build/build.py <出力先>（既定はリポジトリの直下）
import json, os, sys, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from src import S
from cards import CATS, CARDS
from prompt import ROLES, TASKS, READERS, FORMATS, LENS, TONES, CHECKS, TPL, TPL_SCENES, IMG, IMG_MODES, IMG_PRESETS, IMG_STEPS, VID, VID_STEPS, VID_MODES
from world import TL, TL_AREAS, CASES, TOOLS, TOOLS_AT, TOOLS_PICK, SAFE, HOWTO
from learn import COURSE, MCQ, SKILLS, GLOSS
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
ROOT = os.path.dirname(HERE)
CHECKED = '2026-12-30'
JST = dt.timezone(dt.timedelta(hours=9))
VER = 'ai-' + dt.datetime.now(JST).strftime('%Y%m%d%H%M')
err = []
ids = [c['id'] for c in CARDS]
if len(set(ids)) != len(ids): err.append(('dup card', [i for i in ids if ids.count(i) > 1]))
CI = set(ids); CATK = {k for k, _ in CATS}
for c in CARDS:
    for f in ('id', 'cat', 'lv', 'name', 'en', 'one', 'df', 'easy', 'ana', 'field', 'why', 'ks', 'src', 'rel'):
        if f not in c: err.append(('card field', c.get('id'), f))
    if c['cat'] not in CATK: err.append(('cat', c['id']))
    for k in c['src']:
        if k not in S: err.append(('card src', c['id'], k))
    for r in c['rel']:
        if r not in CI: err.append(('rel', c['id'], r))
    for k in c['ks']:
        if k[0] not in ('k1', 'k2', 'k3', 'k4'): err.append(('ks', c['id'], k[0]))
    if not c['src']: err.append(('no src', c['id']))
def chk_cards(where, lst):
    for x in lst:
        if x not in CI: err.append((where, x))
def chk_src(where, lst):
    for x in lst:
        if x not in S: err.append((where, x))
for d in COURSE: chk_cards('course', d['cards'])
in_course = {x for d in COURSE for x in d['cards']}
for c in ids:
    if c not in in_course: err.append(('not in course', c))
for q in MCQ:
    if q['card'] not in CI: err.append(('mcq card', q['q'][:20]))
    if len(q['a']) != 4 or len(set(q['a'])) != 4: err.append(('mcq a', q['q'][:20]))
    chk_src('mcq src', q['src'])
for t in TL:
    chk_cards('tl', t['c']); chk_src('tl src', t['src'])
    if t['a'] not in TL_AREAS: err.append(('tl area', t['t']))
TL.sort(key=lambda t: t['d'])
for x in CASES: chk_cards('case', x['c']); chk_src('case src', x['src'])
for x in TOOLS: chk_src('tool src', x['src'])
for g in SAFE:
    for it in g['items']: chk_cards('safe', [it[1]]); chk_src('safe src', [it[2]])
for x in HOWTO: chk_cards('how', x['c']); chk_src('how src', x['src'])
for x in TPL:
    chk_cards('tpl', x['cards'])
    if x['scene'] not in TPL_SCENES: err.append(('tpl scene', x['id']))
    if x['task'] not in [t[0] for t in TASKS]: err.append(('tpl task', x['id']))
    if x['fmt'] not in [f[0] for f in FORMATS]: err.append(('tpl fmt', x['id']))
    for k in x['chk']:
        if k not in [c[0] for c in CHECKS]: err.append(('tpl chk', x['id'], k))
for x in SKILLS:
    chk_cards('skill', x['cards'])
    if not (1 <= x['day'] <= len(COURSE)): err.append(('skill day', x['id']))
    if len(x['lv']) != 4: err.append(('skill lv', x['id']))
for g in GLOSS: chk_cards('gloss', [g[3]])
for g in IMG:
    if 'opts' in g:
        oids = [o[0] for o in g['opts']]
        if len(set(oids)) != len(oids): err.append(('img dup', g['k']))
        for o in g['opts']:
            if len(o) < 5: err.append(('img opt', o[0]))
IGK = {g['k']: g for g in IMG}
for p in IMG_PRESETS:
    for k, v in p['s'].items():
        g = IGK.get(k)
        if not g or 'opts' not in g: err.append(('preset key', p['id'], k)); continue
        oids = {o[0] for o in g['opts']}
        for x in (v if isinstance(v, list) else [v]):
            if x not in oids: err.append(('preset val', p['id'], k, x))
        if g.get('one') and isinstance(v, list): err.append(('preset one', p['id'], k))
    for k in p.get('f', {}):
        if k not in IGK or 'free' not in IGK[k]: err.append(('preset free', p['id'], k))
stepk = [k for _, _, ks in IMG_STEPS for k in ks]
if sorted(stepk) != sorted(IGK): err.append(('img steps', sorted(set(IGK) ^ set(stepk))))
VGK = {g['k']: g for g in VID}
for g in VID:
    if 'opts' in g:
        oids = [o[0] for o in g['opts']]
        if len(set(oids)) != len(oids): err.append(('vid dup', g['k']))
        for o in g['opts']:
            if len(o) != 4: err.append(('vid opt', o[0]))
vstep = [k for _, _, ks in VID_STEPS for k in ks]
for k in vstep:
    if k not in VGK and k not in ('bg', 'time'): err.append(('vid step', k))
if sorted(k for k in vstep if k in VGK) != sorted(VGK): err.append(('vid steps', sorted(set(VGK) ^ set(vstep))))
for x in TPL:
    if x['task'] not in [t[0] for t in TASKS]: err.append(('tpl task2', x['id']))
used = set()
for c in CARDS: used |= set(c['src'])
for L in (TL, CASES, TOOLS, HOWTO):
    for x in L: used |= set(x['src'])
for q in MCQ: used |= set(q['src'])
for g in SAFE:
    for it in g['items']: used.add(it[2])
used |= {'jp_dss', 'jp_dss2', 'jp_dss12', 'g_ws', 'a_pbp', 'o_pe', 'g_ps', 'g_img', 'jp_ppc', 'jp_cr2', 'jp_gl', 'owasp'}
unused = set(S) - used
if unused: err.append(('unused src', sorted(unused)))
if err:
    for e in err: print('ERR', e)
    sys.exit(1)
FEEDS = json.load(open(os.path.join(ROOT, 'tools', 'feeds.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'tools', 'feeds.json')) else []
FEEDN = {f['id']: f['name'] for f in FEEDS}
D = dict(ver=VER, checked=CHECKED, cats=CATS, cards=CARDS, src=S, roles=ROLES, tasks=TASKS, readers=READERS, formats=FORMATS, lens=LENS, tones=TONES,
         checks=CHECKS, tpl=TPL, scenes=TPL_SCENES, img=IMG, imgmodes=IMG_MODES, presets=IMG_PRESETS, imgsteps=IMG_STEPS, vid=VID, vidsteps=VID_STEPS, vidmodes=VID_MODES, tl=TL, tlareas=TL_AREAS, cases=CASES, tools=TOOLS, toolsat=TOOLS_AT,
         pick=TOOLS_PICK, safe=SAFE, howto=HOWTO, course=COURSE, mcq=MCQ, skills=SKILLS, gloss=GLOSS)
js = json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
assert t.count('__DATA__') == 1 and t.count('__FEEDN__') == 1
art = open(os.path.join(HERE, 'art.js'), encoding='utf-8').read()
assert t.count('/*__ART__*/') == 1
t = t.replace('__DATA__', js).replace('__FEEDN__', json.dumps(FEEDN, ensure_ascii=False)).replace('/*__ART__*/', art)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(t)
sw = open(os.path.join(HERE, 'sw.template.js'), encoding='utf-8').read().replace('__VER__', VER)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
man = dict(name='AI 学習ツール', short_name='AI学習', start_url='./', scope='./', display='standalone', background_color='#f5f4f9', theme_color='#1d1b3a', lang='ja',
           description='AI のしくみ・プロンプト・毎日のニュース・安全な使い方を、公式の情報と日付つきで学ぶ非公式のツール',
           icons=[dict(src='icons/icon-192.png', sizes='192x192', type='image/png'), dict(src='icons/icon-512.png', sizes='512x512', type='image/png'), dict(src='icons/maskable-512.png', sizes='512x512', type='image/png', purpose='maskable')])
json.dump(man, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
for src_name in ('icon-192.png', 'icon-512.png', 'maskable-512.png'):
    sp = os.path.join(HERE, 'icons', src_name)
    if os.path.exists(sp):
        open(os.path.join(OUT, 'icons', src_name), 'wb').write(open(sp, 'rb').read())
print(f'built {VER} {len(t)} bytes; {len(CARDS)} cards, {len(MCQ)} mcq, {len(TPL)} tpl, {len(TL)} tl, {len(S)} src, {len(GLOSS)} gloss, {len(FEEDN)} feeds, {len(HOWTO)} how, {len(IMG_PRESETS)} presets')
