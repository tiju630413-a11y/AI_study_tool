/* ================= 絵（見本のイラスト） =================
   どの絵も作成者が描いたオリジナルのイラスト（SVG）。実在の人・作品・写真は使わない。
   座標：人物の頭の中心が (0,0)。足もとが y≈143。屋外の地平線は y≈8、室内の壁と床のさかいは y≈96。 */
const ART = (() => {
  let N = 0;
  const U = p => p + (++N).toString(36);
  const r1 = v => Math.round(v * 10) / 10;
  const X0 = -340, X1 = 340, Y0 = -300, Y1 = 330;
  const SK = '#f2c9a5', SKD = '#d9a57e', LIP = '#a24b40', INK = '#2e2320';
  const HC = { hc_bk: '#211c1b', hc_dbr: '#4b3023', hc_br: '#8e5d38', hc_gr: '#8e8a86', hc_sv: '#cdd1d8' };
  function hex(c) { c = c.replace('#', ''); return [0, 2, 4].map(i => parseInt(c.slice(i, i + 2), 16)); }
  function mix(a, b, t) { const x = hex(a), y = hex(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * t).toString(16).padStart(2, '0')).join(''); }
  const dk = (c, t) => mix(c, '#000000', t == null ? .25 : t), lt = (c, t) => mix(c, '#ffffff', t == null ? .25 : t);
  const arr = v => Array.isArray(v) ? v : (v ? [v] : []);

  /* ---------- 人物 ---------- */
  function spec(s) {
    const sex = s.sex || 'x_n';
    return { sex, age: s.age || '', face: arr(s.face), hlen: s.hlen || (sex === 'x_m' ? 'h_s' : sex === 'x_f' ? 'h_m' : 'h_bob'), hs: arr(s.hstyle), hcol: s.hcol || '', expr: s.expr || '', pose: s.pose || 'p_stand', wear: s.wear || '', item: arr(s.item) };
  }
  function hairColor(P) { if (HC[P.hcol]) return HC[P.hcol]; if (P.age === 'g60') return '#b3afaa'; if (P.age === 'g50') return '#5a524d'; return '#3b281f'; }
  const WEAR = {
    '': { top: '#7f9cc4', bot: '#3f4a5c', kind: 'shirt' },
    w_suit: { top: '#2c3b66', bot: '#2c3b66', inner: '#f4f6fa', kind: 'jacket' },
    w_bc: { top: '#6b7482', bot: '#3d4350', inner: '#cfe0f5', kind: 'jacket' },
    w_work: { top: '#3f6fa1', bot: '#33557c', kind: 'work' },
    w_lab: { top: '#f6f7f9', bot: '#5b6372', inner: '#bcd3ee', kind: 'lab' },
    w_tee: { top: '#2f8f8a', bot: '#3c4658', kind: 'tee' },
    w_knit: { top: '#e5d6b9', bot: '#2f3a52', kind: 'knit' },
    w_coat: { top: '#c8a574', bot: '#3d3a3a', kind: 'coat' },
    w_kimono: { top: '#4a5f70', bot: '#4a5f70', inner: '#ece5d6', obi: '#b38b4d', kind: 'kimono' },
  };
  const ALTC = ['#b8664f', '#5b8b62', '#8a6fb0', '#c0904a'];
  const LEN = { h_vs: -1, h_s: 0, h_bob: 15, h_m: 31, h_l: 58 };
  function facePath(rx, ry) { return `M${-rx},-2 C${-rx},${r1(-ry * 1.06)} ${rx},${r1(-ry * 1.06)} ${rx},-2 C${rx},${r1(ry * .56)} ${r1(rx * .46)},${ry} 0,${ry} C${r1(-rx * .46)},${ry} ${-rx},${r1(ry * .56)} ${-rx},-2 Z`; }
  function wavyV(x, y0, y1, amp, n, dir) { // 縦の波線（x 一定、y0→y1）
    let d = '', step = (y1 - y0) / n;
    for (let i = 0; i < n; i++) { const ya = y0 + step * i, yb = ya + step; d += ` Q${r1(x + amp * dir * (i % 2 ? -1 : 1))},${r1((ya + yb) / 2)} ${r1(x)},${r1(yb)}`; }
    return d;
  }
  function hairBack(P, rx, ry, hc) {
    const L = LEN[P.hlen] != null ? LEN[P.hlen] : 0, tied = P.hs.some(x => ['hs_up', 'hs_pony', 'hs_bun'].includes(x));
    let h = '';
    if (P.hs.includes('hs_pony')) { const tl = Math.max(L, 12) + 10; h += `<path d="M${rx - 4},-13 C${rx + 10},-14 ${rx + 11},${r1(tl * .45)} ${rx + 5},${tl} C${rx + 3},${r1(tl * .55)} ${rx + 1},0 ${rx - 4},-7 Z" fill="${hc}"/>`; }
    if (P.hs.includes('hs_bun')) h += `<circle cx="0" cy="${r1(-ry - 5)}" r="7.6" fill="${hc}"/><circle cx="-2" cy="${r1(-ry - 7)}" r="2.3" fill="#fff" opacity=".12"/>`;
    if (P.hs.includes('hs_up')) h += `<ellipse cx="${rx - .5}" cy="-5" rx="5.2" ry="7.4" fill="${hc}"/>`;
    if (tied || L <= 0) {
      if (P.hs.includes('hs_curl') && L <= 0) for (let a = 200; a <= 340; a += 22) { const t = a * Math.PI / 180; h += `<circle cx="${r1(Math.cos(t) * (rx + 1.5))}" cy="${r1(Math.sin(t) * (ry + 1.5) - 1)}" r="4.4" fill="${hc}"/>`; }
      return h;
    }
    const wb = rx + (L > 40 ? 7 : L > 20 ? 5 : 3.5);
    if (P.hs.includes('hs_curl')) {
      for (let a = 190; a <= 350; a += 16) { const t = a * Math.PI / 180; h += `<circle cx="${r1(Math.cos(t) * (rx + 3))}" cy="${r1(Math.sin(t) * (ry + 3) - 2)}" r="5" fill="${hc}"/>`; }
      for (let y = 0; y <= L; y += 6.5) for (const sx of [-1, 1]) h += `<circle cx="${r1(sx * (rx + 2 + (y / Math.max(L, 1)) * (wb - rx - 2)))}" cy="${r1(y)}" r="${y > L - 7 ? 4 : 5}" fill="${hc}"/>`;
      return h;
    }
    const wave = P.hs.includes('hs_wave');
    let d = `M${-rx - 3},-2 C${-rx - 4},${r1(-ry - 8)} ${rx + 4},${r1(-ry - 8)} ${rx + 3},-2`;
    d += wave ? wavyV(wb, -2, L - 4, 2.2, 4, 1) : ` L${wb},${L - 4}`;
    d += ` Q${wb - 1},${L + 2} ${wb - 6},${L + 1} L${-wb + 6},${L + 1} Q${-wb + 1},${L + 2} ${-wb},${L - 4}`;
    d += wave ? wavyV(-wb, L - 4, -2, 2.2, 4, -1) : ` L${-rx - 3},-2`;
    h += `<path d="${d} Z" fill="${hc}"/>`;
    return h;
  }
  function hairFront(P, rx, ry, hc, t) {
    const L = LEN[P.hlen] != null ? LEN[P.hlen] : 0, tied = P.hs.some(x => ['hs_up', 'hs_pony', 'hs_bun'].includes(x));
    const hl = lt(hc, .35); let h = '';
    if (P.hs.includes('hs_curl')) {
      for (let a = 195; a <= 345; a += 15) { const tt = a * Math.PI / 180; h += `<circle cx="${r1(Math.cos(tt) * (rx - .5))}" cy="${r1(Math.sin(tt) * (ry - .5) - 3)}" r="4.6" fill="${hc}"/>`; }
      h += `<circle cx="${-rx + 2}" cy="-4" r="3.6" fill="${hc}"/><circle cx="${rx - 2}" cy="-4" r="3.6" fill="${hc}"/>`;
      if (P.hs.includes('hs_bang')) for (let x = -8; x <= 8; x += 4) h += `<circle cx="${x}" cy="-10" r="3.4" fill="${hc}"/>`;
      return h;
    }
    const sideLong = L >= 15 && !tied;
    if (L < 0) h += `<path d="M${-rx - .8},-1 C${-rx - 1.2},${r1(-ry - 3.5)} ${rx + 1.2},${r1(-ry - 3.5)} ${rx + .8},-1 L${rx - .6},-6 Q${rx - 2},${r1(-ry + 2.5)} 0,${r1(-ry + 2)} Q${-rx + 2},${r1(-ry + 2.5)} ${-rx + .6},-6 Z" fill="${hc}"/>`;
    else if (sideLong) h += `<path d="M${-rx - 2.6},8 C${-rx - 3.6},${r1(-ry - 6.5)} ${rx + 3.6},${r1(-ry - 6.5)} ${rx + 2.6},8 L${rx - .4},8 L${rx - .8},-4 Q${rx - 2},-12 5,${r1(-ry + 3.6)} Q-3,${r1(-ry + 5.4)} -7,${r1(-ry + 4)} Q${-rx + 1},-10 ${-rx + .8},-4 L${-rx + .4},8 Z" fill="${hc}"/>`;
    else if (tied) h += `<path d="M${-rx - 1.6},1 C${-rx - 2.4},${r1(-ry - 5)} ${rx + 2.4},${r1(-ry - 5)} ${rx + 1.6},1 L${rx - .6},-3 Q${rx - 2},${r1(-ry + 3.5)} 0,${r1(-ry + 2.8)} Q${-rx + 2},${r1(-ry + 3.5)} ${-rx + .6},-3 Z" fill="${hc}"/><path d="M-5,${r1(-ry + 1)} Q0,${r1(-ry - 1.5)} 6,${r1(-ry + .5)}" stroke="${hl}" stroke-width=".7" fill="none" opacity=".6"/>`;
    else h += `<path d="M${-rx - 1.6},1 C${-rx - 2.6},${r1(-ry - 5.5)} ${rx + 2.6},${r1(-ry - 5.5)} ${rx + 1.6},1 L${rx - .5},-4 Q${rx - 1},-11 6,${r1(-ry + 4)} Q-2,${r1(-ry + 6)} -6,${r1(-ry + 4.4)} Q${-rx + 1},-10 ${-rx + .6},-4 Z" fill="${hc}"/>`;
    if (P.hs.includes('hs_fade') && L <= 0) { const fc = mix(hc, SK, .55); h += `<path d="M${-rx - 1.3},0 L${-rx - 1.2},-7 L${-rx + 1.2},-7 L${-rx + .6},0 Z" fill="${fc}"/><path d="M${rx + 1.3},0 L${rx + 1.2},-7 L${rx - 1.2},-7 L${rx - .6},0 Z" fill="${fc}"/>`; }
    if (P.hs.includes('hs_bang')) h += `<path d="M${-rx + .2},-5 L${-rx + 1},${r1(-ry + 2)} Q0,${r1(-ry - 3)} ${rx - 1},${r1(-ry + 2)} L${rx - .2},-5 L9,-4 L6,-6 L3,-3.6 L0,-5.8 L-3,-3.6 L-6,-6 L-9,-4 Z" fill="${hc}"/>`;
    else if (P.hs.includes('hs_side')) h += `<path d="M${-rx + .2},-4 Q-11,${r1(-ry + 1)} 6,${r1(-ry + 1.5)} Q13,${r1(-ry + 3)} ${rx - .3},-3 Q7,-9 -1,-9.5 Q-8,-8.5 ${-rx + .2},-4 Z" fill="${hc}"/>`;
    if (L >= 31 && !tied) for (const sx of [-1, 1]) {
      const x0 = sx * (rx - .5), x1 = sx * (rx + 4.5), x2 = sx * (rx + 3.5);
      h += P.hs.includes('hs_wave')
        ? `<path d="M${r1(x0 - sx * 1.5)},-4 Q${r1(x1 + sx * 4)},${r1(L * .25)} ${r1(x1 + sx * 1)},${r1(L * .5)} Q${r1(x1 - sx * 2)},${r1(L * .75)} ${r1(x2 + sx * 2)},${L} Q${r1(x0 + sx * 1.5)},${L} ${r1(x0 - sx * .5)},${r1(L * .55)} Q${r1(x0 - sx * 3)},${r1(L * .25)} ${r1(x0 - sx * 3.4)},4 Z" fill="${hc}"/>`
        : `<path d="M${r1(x0 - sx * 1.5)},-4 Q${r1(x1 + sx * 2.5)},${r1(L * .45)} ${r1(x2 + sx * 1.5)},${L} Q${r1(x0 + sx * 2)},${L + 1} ${r1(x0 - sx * 1)},${r1(L * .55)} Q${r1(x0 - sx * 3)},${r1(L * .2)} ${r1(x0 - sx * 3.4)},4 Z" fill="${hc}"/>`;
    }
    h += `<path d="M${-rx + 3},${r1(-ry + 1)} Q${-rx + 6},${r1(-ry - 3)} 1,${r1(-ry - 3.2)}" stroke="#fff" stroke-width="1.1" fill="none" opacity=".18"/>`;
    return h;
  }
  function eyes(P, t, dx, big) {
    const fx = 1 - .3 * Math.abs(t), ex = [-5.6 * fx + dx, 5.6 * fx + dx], e = P.expr;
    const kind = e === 'e_laugh' ? 'arc' : e === 'e_calm' ? 'lid' : e === 'e_surp' ? 'wide' : P.face.includes('f_almond') ? 'alm' : 'dot';
    const bg = big || P.face.includes('f_bigeye');
    let h = '';
    ex.forEach((x, i) => {
      if (Math.abs(t) > .8 && Math.sign(x - dx) === Math.sign(t)) return;
      const y = -1;
      if (kind === 'arc') h += `<path d="M${r1(x - 2.4)},${y + .6} Q${r1(x)},${y - 2.6} ${r1(x + 2.4)},${y + .6}" stroke="${INK}" stroke-width="1.3" fill="none" stroke-linecap="round"/>`;
      else if (kind === 'lid') h += `<ellipse cx="${r1(x)}" cy="${y + .4}" rx="1.8" ry="1.1" fill="${INK}"/><path d="M${r1(x - 2.4)},${y - .2} Q${r1(x)},${y - 1.4} ${r1(x + 2.4)},${y - .2}" stroke="${INK}" stroke-width="1" fill="none"/>`;
      else if (kind === 'wide') h += `<ellipse cx="${r1(x)}" cy="${y}" rx="2.7" ry="3.1" fill="#fff" stroke="${INK}" stroke-width=".6"/><circle cx="${r1(x)}" cy="${y + .2}" r="1.6" fill="${INK}"/>`;
      else if (kind === 'alm') h += `<path d="M${r1(x - 2.7)},${y + .4} Q${r1(x)},${y - 2.1} ${r1(x + 2.7)},${y - .5} Q${r1(x)},${y + 1.4} ${r1(x - 2.7)},${y + .4} Z" fill="${INK}"/><circle cx="${r1(x + .6)}" cy="${y - .5}" r=".5" fill="#fff"/>`;
      else { const rx = bg ? 2.5 : 1.75, ry = bg ? 3.1 : 2.25, px = e === 'e_think' ? -.7 : 0, py = e === 'e_think' ? -.9 : 0; h += `<ellipse cx="${r1(x + px)}" cy="${r1(y + py)}" rx="${rx}" ry="${ry}" fill="${INK}"/><circle cx="${r1(x + px + .55)}" cy="${r1(y + py - .8)}" r="${bg ? 1 : .6}" fill="#fff"/>`; if (bg) h += `<circle cx="${r1(x + px - .7)}" cy="${r1(y + py + 1)}" r=".45" fill="#fff" opacity=".8"/>`; }
      if (P.sex === 'x_f' && kind !== 'arc') h += `<path d="M${r1(x + (x > dx ? 2 : -2))},${y - 1.6} l${x > dx ? 1.3 : -1.3},-.9" stroke="${INK}" stroke-width=".8"/>`;
    });
    return h;
  }
  function brows(P, t, dx, hc) {
    const fx = 1 - .3 * Math.abs(t), w = P.sex === 'x_m' ? 1.7 : 1.15, c = dk(hc, .2), e = P.expr; let h = '';
    [-5.6 * fx + dx, 5.6 * fx + dx].forEach((x, i) => {
      if (Math.abs(t) > .8 && Math.sign(x - dx) === Math.sign(t)) return;
      const side = i === 0 ? -1 : 1;
      let y = -7.2, inner = 0, outer = 0;
      if (e === 'e_surp') y = -10; if (e === 'e_serious') { inner = 1.2; outer = -.4; } if (e === 'e_conf') y = -7.8; if (e === 'e_think' && i === 1) y = -8.6;
      h += `<path d="M${r1(x - side * 2.8)},${r1(y + inner)} Q${r1(x)},${r1(y - 1.3)} ${r1(x + side * 2.8)},${r1(y + outer)}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round"/>`;
    });
    return h;
  }
  function mouth(P, dx) {
    const e = P.expr, x = dx * 1.1;
    if (e === 'e_laugh') return `<path d="M${r1(x - 6)},7.8 Q${r1(x)},15.6 ${r1(x + 6)},7.8 Z" fill="#8b3a33"/><path d="M${r1(x - 5.2)},8.1 Q${r1(x)},9.8 ${r1(x + 5.2)},8.1 L${r1(x + 4.7)},9.2 Q${r1(x)},10.4 ${r1(x - 4.7)},9.2 Z" fill="#fff"/>`;
    if (e === 'e_surp') return `<ellipse cx="${r1(x)}" cy="10.4" rx="2.3" ry="2.9" fill="#8b3a33"/>`;
    if (e === 'e_serious') return `<path d="M${r1(x - 4)},9.6 L${r1(x + 4)},9.6" stroke="${LIP}" stroke-width="1.3" stroke-linecap="round"/>`;
    if (e === 'e_think') return `<path d="M${r1(x - 1.6)},10 Q${r1(x + 1.4)},8.9 ${r1(x + 4)},10.3" stroke="${LIP}" stroke-width="1.2" fill="none" stroke-linecap="round"/>`;
    if (e === 'e_conf') return `<path d="M${r1(x - 4.6)},9.2 Q${r1(x + .6)},11.4 ${r1(x + 4.6)},7.5" stroke="${LIP}" stroke-width="1.4" fill="none" stroke-linecap="round"/>`;
    if (e === 'e_smile') return `<path d="M${r1(x - 5)},8.3 Q${r1(x)},12.8 ${r1(x + 5)},8.3" stroke="${LIP}" stroke-width="1.5" fill="none" stroke-linecap="round"/>`;
    if (e === 'e_calm') return `<path d="M${r1(x - 3.4)},9 Q${r1(x)},10.9 ${r1(x + 3.4)},9" stroke="${LIP}" stroke-width="1.2" fill="none" stroke-linecap="round"/>`;
    return `<path d="M${r1(x - 3.6)},9 Q${r1(x)},10.7 ${r1(x + 3.6)},9" stroke="${LIP}" stroke-width="1.2" fill="none" stroke-linecap="round"/>`;
  }
  function head(P, o, rx, ry, hc) {
    const t = o.turn || 0, dx = 4.5 * t; let h = '';
    const covered = (LEN[P.hlen] || 0) >= 15 && !P.hs.some(x => ['hs_up', 'hs_pony', 'hs_bun'].includes(x));
    if (!covered) for (const sx of [-1, 1]) { if (Math.abs(t) > .5 && sx === Math.sign(t)) continue; h += `<ellipse cx="${r1(sx * (rx - .4) + dx * .2)}" cy="1.5" rx="2.6" ry="4" fill="${SK}"/><path d="M${r1(sx * (rx - .2) + dx * .2)},0 q${sx * 1.2},1.5 0,3" stroke="${SKD}" stroke-width=".7" fill="none"/>`; }
    h += `<path d="${facePath(rx, ry)}" fill="${SK}"/>`;
    if (o.style !== 's_flat') h += `<path d="M${r1(-rx + 2)},6 Q${r1(-rx + 3)},${r1(ry - 2)} 0,${r1(ry - .5)}" stroke="${SKD}" stroke-width="1.2" fill="none" opacity=".35"/>`;
    if (['e_smile', 'e_laugh'].includes(P.expr) || (P.sex === 'x_f' && !P.expr)) h += `<ellipse cx="${r1(-7.6 + dx)}" cy="5" rx="2.6" ry="1.4" fill="#ef8f86" opacity=".35"/><ellipse cx="${r1(7.6 + dx)}" cy="5" rx="2.6" ry="1.4" fill="#ef8f86" opacity=".35"/>`;
    const ag = { g40: .26, g50: .38, g60: .5 }[P.age];
    if (ag) { h += `<path d="M${r1(-5 + dx)},5.5 q-1.6,2.6 -.6,5" stroke="${SKD}" stroke-width=".9" fill="none" opacity="${ag + .2}"/><path d="M${r1(5 + dx)},5.5 q1.6,2.6 .6,5" stroke="${SKD}" stroke-width=".9" fill="none" opacity="${ag + .2}"/>`; if (P.age !== 'g40') h += `<path d="M${r1(-7.5 + dx)},2.2 q1.8,1 3.6,0 M${r1(4 + dx)},2.2 q1.8,1 3.6,0" stroke="${SKD}" stroke-width=".7" fill="none" opacity="${ag}"/>`; if (P.age === 'g60' && !P.hs.includes('hs_bang') && !P.hs.includes('hs_side')) h += `<path d="M-5,-11 q5,-1.6 10,0 M-4,-12.8 q4,-1.3 8,0" stroke="${SKD}" stroke-width=".7" fill="none" opacity=".5"/>`; }
    if (P.face.includes('f_freck')) [[-8, 3], [-6.6, 4.4], [-9, 4.6], [-7.4, 2.4], [8, 3], [6.6, 4.4], [9, 4.6], [7.4, 2.4]].forEach(([x, y]) => h += `<circle cx="${r1(x + dx)}" cy="${y}" r=".45" fill="#b0704f" opacity=".75"/>`);
    if (P.face.includes('f_skin')) [[-9, 6], [-3, 12], [8, 7], [4, 13], [-6, -4], [6, -5], [0, 4]].forEach(([x, y]) => h += `<circle cx="${r1(x + dx)}" cy="${y}" r=".35" fill="${SKD}" opacity=".5"/>`);
    h += `<path d="M${r1(dx * 1.2 + .3)},2.4 Q${r1(dx * 1.2 + 1.7)},5.6 ${r1(dx * 1.2)},6.5" stroke="${SKD}" stroke-width="1" fill="none" stroke-linecap="round"/>`;
    h += eyes(P, t, dx, o.style === 's_anime') + brows(P, t, dx, hc) + mouth(P, dx);
    if (P.face.includes('f_beard')) h += `<path d="M${-rx + .6},3 C${-rx + 1},${r1(ry * .95)} ${rx - 1},${r1(ry * .95)} ${rx - .6},3 L${rx - 2.6},5 C${rx - 3.4},11.5 6,14.2 0,14.4 C-6,14.2 ${-rx + 3.4},11.5 ${-rx + 2.6},5 Z" fill="${hc}" opacity=".9"/><path d="M${r1(-5.4 + dx)},7.3 Q${r1(dx)},5.4 ${r1(5.4 + dx)},7.3 Q${r1(dx)},8.5 ${r1(-5.4 + dx)},7.3 Z" fill="${hc}" opacity=".9"/>` + mouth(P, dx);
    if (P.face.includes('f_glass')) h += `<g fill="none" stroke="#2d2d33" stroke-width="1"><rect x="${r1(-10.6 + dx)}" y="-4.4" width="8.6" height="6.2" rx="1.6"/><rect x="${r1(2 + dx)}" y="-4.4" width="8.6" height="6.2" rx="1.6"/><path d="M${r1(-2 + dx)},-2.4 L${r1(2 + dx)},-2.4"/></g>`;
    else if (P.face.includes('f_round_g')) h += `<g fill="none" stroke="#6b4a2f" stroke-width="1.1"><circle cx="${r1(-5.8 + dx)}" cy="-1.2" r="4.2"/><circle cx="${r1(5.8 + dx)}" cy="-1.2" r="4.2"/><path d="M${r1(-1.6 + dx)},-1.8 Q${r1(dx)},-3 ${r1(1.6 + dx)},-1.8"/></g>`;
    return h;
  }
  function limb(pts, w, color) { const [a, b, c] = pts; return `<path d="M${r1(a[0])},${r1(a[1])} L${r1(b[0])},${r1(b[1])} L${r1(c[0])},${r1(c[1])}" stroke="${color}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`; }
  function hand(p, kind) {
    const [x, y] = p;
    if (kind === 'open') return `<circle cx="${r1(x)}" cy="${r1(y)}" r="4.4" fill="${SK}"/>` + [-3, -1, 1, 3].map(d => `<path d="M${r1(x + d)},${r1(y - 2)} l${r1(d * .35)},-4.4" stroke="${SK}" stroke-width="1.9" stroke-linecap="round"/>`).join('') + `<path d="M${r1(x - 3.8)},${r1(y + .5)} l-3,-2" stroke="${SK}" stroke-width="2" stroke-linecap="round"/>`;
    if (kind === 'point') return `<circle cx="${r1(x)}" cy="${r1(y)}" r="3.9" fill="${SK}"/><path d="M${r1(x + 2)},${r1(y - 2)} l5,-4.2" stroke="${SK}" stroke-width="2" stroke-linecap="round"/>`;
    if (kind === 'none') return '';
    return `<circle cx="${r1(x)}" cy="${r1(y)}" r="4.1" fill="${SK}"/>`;
  }
  function itemSVG(id, x, y, sc) {
    sc = sc || 1; const T = `transform="translate(${r1(x)},${r1(y)}) scale(${sc})"`;
    if (id === 'i_tab') return `<g ${T}><rect x="-7" y="-9" width="14" height="18" rx="1.8" fill="#2b2f36"/><rect x="-5.6" y="-7.4" width="11.2" height="14.6" rx=".8" fill="#9cc0ea"/><path d="M-4,-4 h7 M-4,-1 h5 M-4,2 h6" stroke="#fff" stroke-width=".8" opacity=".8"/></g>`;
    if (id === 'i_pc') return `<g ${T}><rect x="-12" y="-1.8" width="24" height="3.6" rx="1.2" fill="#5a6069"/><rect x="-11" y="-1.2" width="22" height="1" fill="#8a9099"/></g>`;
    if (id === 'i_cup') return `<g ${T}><path d="M-5,-6 L5,-6 L4,6 L-4,6 Z" fill="#f5f2ec" stroke="#cfc8bd" stroke-width=".6"/><path d="M5,-3 q4,0 3.6,3.6 q-.4,2.4 -4.2,2" stroke="#f5f2ec" stroke-width="1.8" fill="none"/><ellipse cx="0" cy="-6" rx="5" ry="1.3" fill="#6b4226"/><path d="M-4,1 h8" stroke="#b56a3d" stroke-width="1.6"/></g>`;
    if (id === 'i_book') return `<g ${T}><rect x="-6.5" y="-8" width="13" height="16" rx="1" fill="#b5523f"/><rect x="4.5" y="-7.5" width="1.6" height="15" fill="#f4efe4"/><path d="M-3.5,-4 h6" stroke="#f4d9a8" stroke-width="1"/></g>`;
    if (id === 'i_doc') return `<g ${T}><rect x="-6" y="-9.5" width="12" height="15" fill="#fff" stroke="#c9ced6" stroke-width=".5"/><path d="M-4,-7 h8 M-4,-5 h8 M-4,-3 h6" stroke="#9aa3ae" stroke-width=".6"/><rect x="-7" y="-6" width="14" height="14" rx="1" fill="#4f7fbf"/></g>`;
    return '';
  }
  function person(P, o) {
    o = o || {};
    if (o.style === 's_icon') return pict(P, o);
    const t = o.turn || 0;
    const W = (P.sex === 'x_f' ? 20.5 : P.sex === 'x_m' ? 24.5 : 22.5) * (1 - .2 * Math.abs(t));
    const [rx, ry] = P.face.includes('f_round') ? [15, 15] : P.face.includes('f_long') ? [12.3, 18] : [13.4, 16.4];
    const hc = hairColor(P);
    const wd = Object.assign({}, WEAR[P.wear] || WEAR['']);
    if (o.alt) { const c = ALTC[(o.alt - 1) % ALTC.length]; if (['shirt', 'tee', 'knit'].includes(wd.kind)) wd.top = c; else if (wd.kind === 'jacket') wd.inner = lt(c, .55); }
    const pose = P.pose, kind = wd.kind;
    const longB = kind === 'lab' ? 112 : kind === 'coat' ? 116 : kind === 'kimono' ? 141 : 80;
    let L = [[-W + 3, 29], [-W - 2, 55], [-W - 1, 80]], R = [[W - 3, 29], [W + 2, 55], [W + 1, 80]], hL = 'fist', hR = 'fist', legs = 'stand', pre = '', post = '', mid = '';
    const hold = P.item.length && ['p_stand', 'p_walk', 'p_look', 'p_explain', 'p_talk'].includes(pose) ? P.item[0] : '';
    if (pose === 'p_arms') { L = [[-W + 3, 29], [-W - 1, 53], [W - 7, 50]]; R = [[W - 3, 29], [W + 1, 56], [-W + 7, 54]]; hL = 'none'; hR = 'none'; }
    if (pose === 'p_wave') { L = [[-W + 3, 29], [-W - 11, 12], [-W - 12, -12]]; hL = 'open'; }
    if (pose === 'p_pc') { L = [[-W + 3, 29], [-W, 54], [-10, 67]]; R = [[W - 3, 29], [W, 54], [10, 67]]; hL = hR = 'none'; legs = 'sit'; }
    if (pose === 'p_walk') { L = [[-W + 3, 29], [-W - 6, 53], [-W - 11, 74]]; R = [[W - 3, 29], [W + 3, 54], [W + 3, 79]]; legs = 'walk'; }
    if (pose === 'p_explain') { R = [[W - 3, 29], [W + 12, 19], [W + 24, 5]]; hR = 'point'; pre += `<g><rect x="${W + 20}" y="-34" width="76" height="62" rx="2" fill="#fbfbf8" stroke="#a9b0b9" stroke-width="2"/><path d="M${W + 30},-20 h40 M${W + 30},-10 h52 M${W + 30},0 h30" stroke="#3e7bc4" stroke-width="2.2" stroke-linecap="round"/><path d="M${W + 72},8 l8,-10 l8,6" stroke="#d1584b" stroke-width="2" fill="none"/><path d="M${W + 30},30 L${W + 26},62 M${W + 86},30 L${W + 90},62" stroke="#8d949c" stroke-width="2"/></g>`; }
    if (pose === 'p_cup') { L = [[-W + 3, 29], [-W + 1, 57], [-4, 52]]; R = [[W - 3, 29], [W - 1, 57], [4, 52]]; hL = hR = 'none'; post += itemSVG('i_cup', 0, 49, 1.05) + `<circle cx="-4.5" cy="53" r="3.6" fill="${SK}"/><circle cx="4.5" cy="53" r="3.6" fill="${SK}"/>`; }
    if (pose === 'p_talk') { const s = t >= 0 ? 1 : -1; if (s > 0) { R = [[W - 3, 29], [W + 5, 52], [W - 1, 62]]; } else { L = [[-W + 3, 29], [-W - 5, 52], [-W + 1, 62]]; } }
    if (hold) { L = [[-W + 3, 29], [-W - 1, 56], [-W + 8, 63]]; mid += itemSVG(hold, -W + 9, 56, 1); hL = 'fist'; }
    if (pose === 'p_pc') {
      pre += `<rect x="-30" y="-6" width="60" height="96" rx="6" fill="#4b5563"/>`;
      post += `<g><path d="M-16,49 L16,49 L18,71 L-18,71 Z" fill="#c9ced6"/><path d="M-14,51 L14,51 L15.6,69 L-15.6,69 Z" fill="#aeb5bf"/><circle cx="0" cy="60" r="1.6" fill="#e9edf2"/><rect x="-62" y="71" width="124" height="7" rx="1.5" fill="#d7c4a5"/><rect x="-60" y="78" width="120" height="44" fill="#c3ae8b"/><path d="M-56,122 L-56,144 M56,122 L56,144" stroke="#8c7a5e" stroke-width="3"/></g>`;
      if (P.item.includes('i_cup')) post += itemSVG('i_cup', 30, 64, .9);
      if (P.item.includes('i_book') || P.item.includes('i_doc')) post += itemSVG(P.item.includes('i_book') ? 'i_book' : 'i_doc', -34, 66, .8);
    }
    let h = pre;
    h += `<g>${hairBack(P, rx, ry, hc)}</g>`;
    // 脚
    if (legs !== 'sit' && kind !== 'kimono') {
      const lp = legs === 'walk' ? [[-7, 80, -17, 136], [7, 80, 13, 138]] : [[-7.5, 80, -8, 137], [7.5, 80, 8, 137]];
      lp.forEach(([a, b, c, d]) => h += `<path d="M${a},${b} L${c},${d}" stroke="${wd.bot}" stroke-width="11" stroke-linecap="round"/><ellipse cx="${c + (c < 0 ? -1.5 : 1.5)}" cy="${d + 4}" rx="7" ry="3.4" fill="#2b2b30"/>`);
    }
    if (kind === 'kimono' && legs !== 'sit') h += `<ellipse cx="-7" cy="142" rx="5.5" ry="2.6" fill="#f4f1ea"/><ellipse cx="7" cy="142" rx="5.5" ry="2.6" fill="#f4f1ea"/>`;
    // 首
    h += `<rect x="-5" y="${r1(ry - 5)}" width="10" height="${r1(31 - ry)}" fill="${SKD}"/>`;
    // 胴
    const flare = longB > 80 ? 3 : 0, B = legs === 'sit' ? Math.min(longB, 80) : longB;
    const torso = `M${r1(-W)},33 Q${r1(-W)},24 ${r1(-W + 8)},23 L${r1(W - 8)},23 Q${r1(W)},24 ${r1(W)},33 L${r1(W - 2 + flare)},${B} L${r1(-W + 2 - flare)},${B} Z`;
    const sleeve = kind === 'tee' ? wd.top : wd.top;
    const back = pose === 'p_look';
    const armBehind = pose === 'p_arms' ? '' : '';
    h += armBehind;
    // 腕（体のうしろ側にくる腕を先に）
    const drawArm = (pts, hk) => {
      let a = '';
      if (kind === 'lab') a += limb(pts, 9.6, '#c8ced6');
      if (kind === 'tee') { const [p0, p1] = pts, m = [p0[0] + (p1[0] - p0[0]) * .42, p0[1] + (p1[1] - p0[1]) * .42]; a += limb([p0, p1, pts[2]], 8.6, SKD) + limb([p0, p1, pts[2]], 7.2, SK) + limb([p0, m, m], 10.4, dk(wd.top, .28)) + limb([p0, m, m], 9, wd.top); }
      else a += limb(pts, 10.2, dk(sleeve, .28)) + limb(pts, 8.4, sleeve);
      if (kind === 'knit') a += `<circle cx="${r1(pts[2][0])}" cy="${r1(pts[2][1] - 3)}" r="4.4" fill="${dk(wd.top, .08)}"/>`;
      return a + hand(pts[2], hk);
    };
    if (pose === 'p_explain') h += drawArm(R, hR);
    h += `<path d="${torso}" fill="${wd.top}"${kind === 'lab' ? ' stroke="#c8ced6" stroke-width="1"' : ''}/>`;
    if (!back) {
      if (kind === 'jacket') { h += `<path d="M-5.5,23 L5.5,23 L0,44 Z" fill="${wd.inner}"/><path d="M-5.5,23 L-1.5,50 M5.5,23 L1.5,50" stroke="${dk(wd.top, .35)}" stroke-width="1.3"/><circle cx="0" cy="58" r="1.2" fill="${dk(wd.top, .4)}"/><circle cx="0" cy="66" r="1.2" fill="${dk(wd.top, .4)}"/>`; if (P.wear === 'w_suit' && P.sex === 'x_m') h += `<path d="M0,26 L2.4,29 L1.2,44 L0,46 L-1.2,44 L-2.4,29 Z" fill="#7a2632"/>`; }
      if (kind === 'work') h += `<rect x="${r1(-W + 1)}" y="50" width="${r1(2 * W - 2)}" height="5" fill="#e8e27a"/><path d="M-6,23 L0,31 L6,23" stroke="${dk(wd.top, .3)}" stroke-width="1.6" fill="none"/><path d="M0,31 L0,78" stroke="${dk(wd.top, .25)}" stroke-width="1"/>`;
      if (kind === 'lab') h += `<path d="M-5,23 L5,23 L0,40 Z" fill="${wd.inner}"/><path d="M-5,23 L-2,58 M5,23 L2,58" stroke="#c8ced6" stroke-width="1.2"/><rect x="${r1(-W + 5)}" y="64" width="9" height="7" fill="none" stroke="#c8ced6" stroke-width="1"/>`;
      if (kind === 'tee') h += `<path d="M-6,23.4 Q0,29.5 6,23.4" stroke="${dk(wd.top, .3)}" stroke-width="1.5" fill="none"/>`;
      if (kind === 'knit') { h += `<path d="M-6.5,23.2 Q0,30.5 6.5,23.2" stroke="${dk(wd.top, .12)}" stroke-width="3" fill="none"/>`; for (let x = -W + 6; x < W - 4; x += 5) h += `<path d="M${r1(x)},32 L${r1(x)},78" stroke="${dk(wd.top, .1)}" stroke-width=".8"/>`; }
      if (kind === 'coat') h += `<path d="M-7,23 L-1,40 L-11,32 Z M7,23 L1,40 L11,32 Z" fill="${dk(wd.top, .12)}"/><rect x="${r1(-W + 1)}" y="60" width="${r1(2 * W - 2)}" height="5" fill="${dk(wd.top, .25)}"/><circle cx="-5" cy="48" r="1.1" fill="${dk(wd.top, .45)}"/><circle cx="5" cy="48" r="1.1" fill="${dk(wd.top, .45)}"/><circle cx="-5" cy="74" r="1.1" fill="${dk(wd.top, .45)}"/><circle cx="5" cy="74" r="1.1" fill="${dk(wd.top, .45)}"/>`;
      if (kind === 'kimono') h += `<path d="M-6,22 L1,37" stroke="${wd.inner}" stroke-width="3.4" stroke-linecap="round"/><path d="M6,22 L-10,58" stroke="${wd.inner}" stroke-width="3.6" stroke-linecap="round"/><rect x="${r1(-W + 1)}" y="56" width="${r1(2 * W - 2)}" height="10" fill="${wd.obi}"/><path d="M${r1(-W + 1)},61 L${r1(W - 1)},61" stroke="${dk(wd.obi, .3)}" stroke-width="1"/>`;
      if (kind === 'shirt') h += `<path d="M-5,23 L0,29 L5,23" stroke="${lt(wd.top, .5)}" stroke-width="1.6" fill="none"/><circle cx="0" cy="40" r=".9" fill="${lt(wd.top, .5)}"/><circle cx="0" cy="52" r=".9" fill="${lt(wd.top, .5)}"/>`;
    }
    h += mid;
    if (pose !== 'p_explain') h += drawArm(L, hL);
    h += pose === 'p_explain' ? drawArm(L, hL) : drawArm(R, hR);
    h += post;
    // 頭
    h += head(P, Object.assign({}, o, { turn: back ? .92 : t }), rx, ry, hc);
    h += hairFront(P, rx, ry, hc, t);
    if (back) h += `<path d="M${-rx - 2.4},6 C${-rx - 3.4},${r1(-ry - 6)} ${rx - 2},${r1(-ry - 6)} ${rx - 4},-6 Q2,-2 1,10 Q-6,13 ${-rx - 2.4},6 Z" fill="${hc}"/>`;
    if (P.wear === 'w_work') h += `<path d="M${-rx - 3},-6 C${-rx - 3},${r1(-ry - 11)} ${rx + 3},${r1(-ry - 11)} ${rx + 3},-6 Z" fill="#f3f3ee" stroke="#cfcfc6" stroke-width=".8"/><rect x="${-rx - 5.5}" y="-7.5" width="${2 * rx + 11}" height="3.2" rx="1.5" fill="#e6e6de"/><path d="M0,${r1(-ry - 7.6)} L0,-7" stroke="#d4d4cb" stroke-width="2"/>`;
    return `<g>${h}</g>`;
  }
  function pict(P, o) { // 図解・アイコンの画風
    const c = '#3f62c9', W = 21; let h = '';
    if (P.pose === 'p_explain') h += `<rect x="30" y="-34" width="70" height="56" rx="4" fill="#ffffff" stroke="${c}" stroke-width="3"/><path d="M40,-18 h40 M40,-6 h28" stroke="${c}" stroke-width="3" stroke-linecap="round"/>`;
    h += `<circle cx="0" cy="-2" r="13" fill="${c}"/><path d="M${-W},34 Q${-W},22 -10,22 L10,22 Q${W},22 ${W},34 L${W - 2},84 L${-W + 2},84 Z" fill="${c}"/>`;
    if (P.pose !== 'p_pc') h += `<path d="M-9,84 L-10,138 M9,84 L10,138" stroke="${c}" stroke-width="12" stroke-linecap="round"/>`;
    const armL = P.pose === 'p_wave' ? 'M-18,30 L-30,6 L-32,-14' : 'M-18,30 L-24,56 L-25,80';
    const armR = P.pose === 'p_explain' ? 'M18,30 L30,18 L40,2' : 'M18,30 L24,56 L25,80';
    h += `<path d="${armL}" stroke="${c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="${armR}" stroke="${c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    if (P.pose === 'p_pc') h += `<rect x="-40" y="62" width="80" height="8" rx="3" fill="#9fb3e8"/><path d="M-16,44 L16,44 L18,62 L-18,62 Z" fill="#9fb3e8"/>`;
    return `<g>${h}</g>`;
  }
  function topPerson(P) { // 真上から
    const hc = hairColor(P), wd = WEAR[P.wear] || WEAR[''], W = 24;
    return `<g><ellipse cx="0" cy="8" rx="${W + 5}" ry="12" fill="${wd.top}"/><ellipse cx="${-W - 2}" cy="16" rx="5" ry="10" fill="${wd.top}"/><ellipse cx="${W + 2}" cy="16" rx="5" ry="10" fill="${wd.top}"/><circle cx="${-W - 2}" cy="27" r="4" fill="${SK}"/><circle cx="${W + 2}" cy="27" r="4" fill="${SK}"/><circle cx="0" cy="2" r="14" fill="${hc}"/><path d="M-6,-6 Q0,-10 6,-6" stroke="#fff" stroke-width="1.2" fill="none" opacity=".2"/></g>`;
  }
  /* ---------- 人物以外 ---------- */
  function dog() { return `<g><path d="M18,104 q24,-8 20,-30 q-2,-6 -6,-2 q2,16 -16,22 Z" fill="#c98a4f"/><ellipse cx="0" cy="98" rx="26" ry="22" fill="#d99a5e"/><ellipse cx="0" cy="104" rx="13" ry="15" fill="#f4e9dc"/><path d="M-16,112 L-16,124 M-5,114 L-5,125 M5,114 L5,125 M16,112 L16,124" stroke="#d99a5e" stroke-width="7" stroke-linecap="round"/><path d="M-16,40 L-20,22 L-6,34 Z M16,40 L20,22 L6,34 Z" fill="#c98a4f"/><circle cx="0" cy="52" r="19" fill="#d99a5e"/><ellipse cx="0" cy="60" rx="10" ry="8" fill="#f4e9dc"/><circle cx="-7" cy="48" r="2" fill="${INK}"/><circle cx="7" cy="48" r="2" fill="${INK}"/><ellipse cx="0" cy="56" rx="3" ry="2.2" fill="${INK}"/><path d="M-3,61 Q0,64 3,61" stroke="${INK}" stroke-width="1" fill="none"/></g>`; }
  function mug(top) { if (top) return `<g><circle cx="0" cy="88" r="22" fill="#f7f5f0" stroke="#d9d3c8" stroke-width="1.5"/><circle cx="0" cy="88" r="17" fill="#6b4226"/><path d="M22,88 h10" stroke="#f7f5f0" stroke-width="5" stroke-linecap="round"/></g>`; return `<g><ellipse cx="0" cy="118" rx="34" ry="5" fill="#000" opacity=".12"/><rect x="-20" y="66" width="40" height="50" rx="5" fill="#f7f5f0"/><rect x="-20" y="66" width="12" height="50" rx="5" fill="#fff" opacity=".7"/><path d="M20,76 q15,0 14,14 q-1,11 -14,10" stroke="#f0ece5" stroke-width="6" fill="none"/><ellipse cx="0" cy="66" rx="20" ry="4.5" fill="#ebe5da"/><ellipse cx="0" cy="66.5" rx="16" ry="3.2" fill="#6b4226"/></g>`; }
  function food(top) {
    if (top) return `<g><rect x="-110" y="20" width="220" height="140" rx="10" fill="#b98b5a"/><rect x="-104" y="26" width="208" height="128" rx="8" fill="#c99a68"/><ellipse cx="-38" cy="62" rx="34" ry="20" fill="#fff"/><path d="M-62,62 q24,-18 50,-4 l8,-8 l0,22 l-8,-8 q-26,14 -50,-2 Z" fill="#d08a4a"/><circle cx="-50" cy="58" r="1.6" fill="${INK}"/><circle cx="-36" cy="118" r="22" fill="#2e2e33"/><circle cx="-36" cy="118" r="18" fill="#fbfbf8"/><circle cx="20" cy="118" r="22" fill="#5b3424"/><circle cx="20" cy="118" r="18" fill="#c48a4f"/><circle cx="15" cy="114" r="3" fill="#3f6e3a"/><circle cx="25" cy="121" r="2.4" fill="#f2efe6"/><circle cx="58" cy="66" r="16" fill="#fff"/><circle cx="58" cy="66" r="11" fill="#4f8a3d"/><path d="M78,40 L98,140" stroke="#5a3b22" stroke-width="3"/><path d="M84,40 L104,140" stroke="#5a3b22" stroke-width="3"/></g>`;
    return `<g><ellipse cx="0" cy="116" rx="52" ry="12" fill="#000" opacity=".1"/><ellipse cx="0" cy="110" rx="48" ry="13" fill="#fbfbf8"/><ellipse cx="0" cy="106" rx="34" ry="8" fill="#eeeae2"/><path d="M-28,104 q8,-26 28,-28 q20,2 28,28 Z" fill="#e6b45e"/><path d="M-18,96 q6,-8 12,-2 M2,92 q6,-8 12,0 M-6,84 q4,-6 10,-2" stroke="#c87a3a" stroke-width="2" fill="none"/><circle cx="-10" cy="94" r="3" fill="#5d9a46"/><circle cx="12" cy="98" r="3" fill="#c64a3a"/></g>`;
  }
  /* ---------- 背景 ---------- */
  const SKY = { '': ['#6aaee8', '#d8ecfb'], t_morn: ['#9fcaf0', '#ffe3bd'], t_noon: ['#5aa3e6', '#cfe8fb'], t_gold: ['#ec7f45', '#ffd497'], t_night: ['#0b1330', '#2b3a6c'], t_rain: ['#7c8894', '#b6bfc8'], t_snow: ['#b4c1cf', '#eaf0f5'], t_cloud: ['#a0abb7', '#dbe0e5'] };
  function sky(T, defs, hz, x0, x1) {
    const id = U('sk'), [a, b] = SKY[T] || SKY[''];
    defs.push(`<linearGradient id="${id}" x1="0" y1="${Y0}" x2="0" y2="${hz}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`);
    x0 = x0 == null ? X0 : x0; x1 = x1 == null ? X1 : x1;
    let h = `<rect x="${x0}" y="${Y0}" width="${x1 - x0}" height="${hz - Y0 + 2}" fill="url(#${id})"/>`;
    if (T === 't_night') { for (let i = 0; i < 26; i++) { const x = x0 + ((i * 97) % (x1 - x0)), y = Y0 + 30 + ((i * 53) % Math.max(40, hz - Y0 - 60)); h += `<circle cx="${x}" cy="${y}" r="${i % 3 ? 1 : 1.6}" fill="#fff" opacity="${i % 2 ? .7 : .45}"/>`; } h += `<circle cx="${x1 - 90}" cy="${Math.max(Y0 + 60, hz - 160)}" r="14" fill="#f4f1d6"/><circle cx="${x1 - 84}" cy="${Math.max(Y0 + 60, hz - 160) - 4}" r="12" fill="${a}"/>`; }
    if (T === 't_gold') h += `<circle cx="${x0 + 150}" cy="${hz - 22}" r="26" fill="#fff1c9" opacity=".95"/>`;
    if (T === 't_noon' || T === '' ) h += `<circle cx="${x1 - 80}" cy="${Math.max(Y0 + 50, hz - 190)}" r="18" fill="#fffbe8" opacity=".9"/>`;
    if (T === 't_morn') h += `<circle cx="${x0 + 110}" cy="${hz - 60}" r="20" fill="#fff6dc" opacity=".95"/>`;
    if (['t_cloud', 't_rain', 't_snow'].includes(T)) [[-150, hz - 140], [60, hz - 170], [190, hz - 110], [-40, hz - 90]].forEach(([x, y]) => h += `<g fill="${T === 't_rain' ? '#9aa4ae' : '#f2f4f6'}" opacity=".9"><ellipse cx="${x}" cy="${y}" rx="44" ry="13"/><ellipse cx="${x - 18}" cy="${y - 8}" rx="22" ry="13"/><ellipse cx="${x + 14}" cy="${y - 12}" rx="26" ry="15"/></g>`);
    else if (T !== 't_night') [[-170, hz - 150], [130, hz - 120]].forEach(([x, y]) => h += `<g fill="#fff" opacity=".75"><ellipse cx="${x}" cy="${y}" rx="34" ry="9"/><ellipse cx="${x + 12}" cy="${y - 7}" rx="18" ry="10"/></g>`);
    return h;
  }
  function weather(T, x0, y0, w, hh) {
    let h = '';
    if (T === 't_rain') for (let i = 0; i < 70; i++) { const x = x0 + ((i * 37) % w), y = y0 + ((i * 61) % hh); h += `<path d="M${x},${y} l-3,11" stroke="#e8eef5" stroke-width="1" opacity=".5"/>`; }
    if (T === 't_snow') for (let i = 0; i < 70; i++) { const x = x0 + ((i * 41) % w), y = y0 + ((i * 67) % hh); h += `<circle cx="${x}" cy="${y}" r="${i % 3 ? 1.3 : 2}" fill="#fff" opacity=".85"/>`; }
    return h;
  }
  function windowPane(defs, T, x, y, w, hgt) {
    const cid = U('cw'); defs.push(`<clipPath id="${cid}"><rect x="${x}" y="${y}" width="${w}" height="${hgt}"/></clipPath>`);
    let h = `<g clip-path="url(#${cid})">${sky(T, defs, y + hgt - 20, x, x + w)}`;
    for (let i = 0; i < Math.ceil(w / 24); i++) { const bx = x + i * 24, bh = 20 + ((i * 37) % 48); h += `<rect x="${bx}" y="${y + hgt - bh}" width="20" height="${bh}" fill="${T === 't_night' ? '#1e2747' : '#9fb0c4'}"/>${T === 't_night' ? `<rect x="${bx + 5}" y="${y + hgt - bh + 6}" width="3" height="3" fill="#ffd77a"/><rect x="${bx + 12}" y="${y + hgt - bh + 14}" width="3" height="3" fill="#ffd77a"/>` : ''}`; }
    h += weather(T, x, y, w, hgt) + `</g><rect x="${x}" y="${y}" width="${w}" height="${hgt}" fill="none" stroke="#c4cad2" stroke-width="5"/><path d="M${x + w / 2},${y} L${x + w / 2},${y + hgt} M${x},${y + hgt / 2} L${x + w},${y + hgt / 2}" stroke="#c4cad2" stroke-width="3"/>`;
    return h;
  }
  const INDOOR = ['b_office', 'b_meet', 'b_factory', 'b_ware', 'b_class', 'b_cafe'];
  function background(id, T, defs, hz, wb) {
    const night = T === 't_night'; let h = '';
    const floor = (c, c2) => `<rect x="${X0}" y="${wb}" width="${X1 - X0}" height="${Y1 - wb}" fill="${c}"/>` + (c2 ? [0, 1, 2, 3, 4, 5].map(i => `<path d="M${X0},${wb + 14 + i * 26} L${X1},${wb + 14 + i * 26}" stroke="${c2}" stroke-width="1.4" opacity=".5"/>`).join('') : '');
    const wall = c => `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${wb - Y0}" fill="${c}"/>`;
    if (id === 'b_office') {
      h += wall('#eef0f3') + windowPane(defs, T, -300, -200, 230, 210) + windowPane(defs, T, 70, -200, 230, 210) + floor('#c8b7a0', '#b4a48c');
      h += `<rect x="-250" y="56" width="120" height="8" fill="#e2d7c6"/><rect x="-244" y="64" width="6" height="34" fill="#9a8c78"/><rect x="-142" y="64" width="6" height="34" fill="#9a8c78"/><rect x="-220" y="20" width="56" height="34" rx="3" fill="#2f3540"/><rect x="-216" y="24" width="48" height="26" fill="${night ? '#5c7fb4' : '#a9c6e8'}"/><rect x="-196" y="54" width="8" height="4" fill="#2f3540"/>`;
      h += `<path d="M190,96 L200,60 L230,60 L240,96 Z" fill="#c2795a"/><g fill="#4f8f55"><ellipse cx="215" cy="40" rx="22" ry="26"/><ellipse cx="196" cy="50" rx="14" ry="18"/><ellipse cx="236" cy="48" rx="14" ry="20"/></g>`;
    } else if (id === 'b_meet') {
      h += wall('#f2f4f7') + windowPane(defs, T, -330, -210, 660, 170);
      for (let x = -300; x <= 300; x += 75) h += `<rect x="${x}" y="-40" width="72" height="${wb + 40}" fill="#bcd6ea" opacity=".35"/><path d="M${x},-40 L${x},${wb}" stroke="#aebdcc" stroke-width="2"/>`;
      h += floor('#b9c0c9', '#a7aeb8') + `<rect x="-240" y="82" width="480" height="10" rx="3" fill="#fbfbfb"/><rect x="-240" y="92" width="480" height="6" fill="#d9dde2"/>`;
      [-200, -120, 120, 200].forEach(x => h += `<rect x="${x - 14}" y="58" width="28" height="26" rx="6" fill="#59606b"/>`);
    } else if (id === 'b_factory') {
      h += wall('#d6dbe0') + `<g stroke="#8d969f" stroke-width="4">${[-300, -200, -100, 0, 100, 200, 300].map(x => `<path d="M${x},${Y0} L${x + 50},-150"/>`).join('')}<path d="M${X0},-150 L${X1},-150"/></g>`;
      [[-300, 120], [-160, 100], [110, 130], [250, 90]].forEach(([x, w]) => h += `<rect x="${x}" y="${wb - 110}" width="${w}" height="110" rx="4" fill="#8e9aa7"/><rect x="${x + 10}" y="${wb - 96}" width="${w * .4}" height="36" rx="2" fill="#5b6774"/><circle cx="${x + w - 18}" cy="${wb - 86}" r="5" fill="#5fd06a"/><circle cx="${x + w - 34}" cy="${wb - 86}" r="5" fill="#f2b84b"/><rect x="${x + 10}" y="${wb - 50}" width="${w - 20}" height="8" fill="#6f7c89"/>`);
      [-120, 80].forEach(x => h += `<path d="M${x},${Y0} L${x},-120" stroke="#6b737c" stroke-width="2"/><path d="M${x - 16},-120 L${x + 16},-120 L${x + 10},-110 L${x - 10},-110 Z" fill="#6b737c"/><ellipse cx="${x}" cy="-106" rx="12" ry="4" fill="#fff8d8" opacity=".9"/>`);
      h += floor('#a6aeb6') + `<g>${Array.from({ length: 30 }, (_, i) => `<path d="M${X0 + i * 24},${wb + 22} l12,0 l-10,12 l-12,0 Z" fill="${i % 2 ? '#222' : '#e8c62e'}"/>`).join('')}</g>`;
    } else if (id === 'b_ware') {
      h += wall('#e3e1dc');
      [-330, -170, -40, 40, 170, 330].forEach(x => h += `<rect x="${x - 4}" y="-200" width="8" height="${wb + 200}" fill="#e07a3a"/>`);
      [-160, -95, -30, 35].forEach(y => { for (const [x0, x1] of [[-330, -40], [40, 330]]) { h += `<rect x="${x0}" y="${y}" width="${x1 - x0}" height="6" fill="#2f5d9b"/>`; for (let x = x0 + 8; x < x1 - 30; x += 34) h += `<rect x="${x}" y="${y - 30}" width="30" height="30" fill="${(x + y) % 3 ? '#c99a5c' : '#b98a50'}"/><path d="M${x + 15},${y - 30} L${x + 15},${y}" stroke="#e6cfa3" stroke-width="3"/>`; } });
      h += floor('#b7b3ab', '#a8a49c');
    } else if (id === 'b_class') {
      h += wall('#f3f1ea') + `<rect x="-150" y="-140" width="210" height="110" rx="3" fill="#fcfcfa" stroke="#9aa1a9" stroke-width="5"/><path d="M-130,-116 h90 M-130,-100 h130 M-130,-84 h70" stroke="#3e7bc4" stroke-width="4" stroke-linecap="round"/><rect x="-150" y="-30" width="210" height="6" fill="#9aa1a9"/>` + windowPane(defs, T, 120, -170, 180, 150) + floor('#cfc0a8', '#bcae96');
      [-250, -150, 150, 250].forEach(x => h += `<rect x="${x - 40}" y="70" width="80" height="8" fill="#b99f7b"/><path d="M${x - 34},78 L${x - 34},100 M${x + 34},78 L${x + 34},100" stroke="#8a765b" stroke-width="3"/>`);
    } else if (id === 'b_cafe') {
      h += wall('#7d5135'); for (let x = X0; x < X1; x += 26) h += `<rect x="${x}" y="${Y0}" width="13" height="${wb - Y0}" fill="#8a5a3b"/>`;
      h += `<rect x="-300" y="-110" width="210" height="6" fill="#5c3b27"/>` + [-280, -240, -200, -160, -120].map(x => `<rect x="${x}" y="-128" width="14" height="18" rx="2" fill="#efe6d6"/>`).join('');
      [-60, 60, 180].forEach(x => h += `<path d="M${x},${Y0} L${x},-150" stroke="#2a1d14" stroke-width="2"/><path d="M${x - 16},-150 L${x + 16},-150 L${x + 10},-136 L${x - 10},-136 Z" fill="#2a1d14"/><circle cx="${x}" cy="-132" r="18" fill="#ffd38a" opacity=".35"/><circle cx="${x}" cy="-134" r="5" fill="#fff1c4"/>`);
      h += `<rect x="${X0}" y="30" width="${X1 - X0}" height="${wb - 30}" fill="#5c3b27"/><rect x="${X0}" y="26" width="${X1 - X0}" height="8" fill="#7a5038"/>` + floor('#6e4a33', '#5e3f2b');
    } else if (id === 'b_studio') {
      const g = U('st'); defs.push(`<linearGradient id="${g}" x1="0" y1="${Y0}" x2="0" y2="${Y1}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fbfbfb"/><stop offset=".6" stop-color="#ededed"/><stop offset="1" stop-color="#dedede"/></linearGradient>`);
      h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="url(#${g})"/>`;
    } else if (id === 'b_plain') {
      h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="#e9e3f6"/><circle cx="-120" cy="-120" r="110" fill="#f3eefb"/><circle cx="160" cy="90" r="140" fill="#e2daf2"/>`;
    } else if (id === 'b_city') {
      h += sky(T, defs, hz + 30);
      const bs = [[-330, 70, 190], [-255, 60, 140], [-190, 80, 230], [-105, 56, 160], [-45, 90, 120], [50, 70, 210], [125, 60, 150], [190, 90, 250], [285, 70, 170]];
      bs.forEach(([x, w, hh], i) => { const base = hz + 40; h += `<rect x="${x}" y="${base - hh}" width="${w}" height="${hh}" fill="${night ? '#1d2645' : ['#9aa8b8', '#b6c0cc', '#8d9bad'][i % 3]}"/>`; for (let yy = base - hh + 10; yy < base - 10; yy += 16) for (let xx = x + 8; xx < x + w - 8; xx += 14) h += `<rect x="${xx}" y="${yy}" width="7" height="8" fill="${night ? (((xx + yy) / 2) % 3 < 1.4 ? '#ffd77a' : '#2b355c') : '#dfe8f2'}" opacity="${night ? .9 : .7}"/>`; });
      h += `<rect x="${X0}" y="${hz + 40}" width="${X1 - X0}" height="${Y1 - hz - 40}" fill="${night ? '#2c2f38' : '#8b9097'}"/><rect x="${X0}" y="${hz + 40}" width="${X1 - X0}" height="16" fill="${night ? '#3a3e49' : '#b9b4ab'}"/>` + [-260, -140, -20, 100, 220].map(x => `<rect x="${x}" y="${hz + 92}" width="60" height="6" fill="#f2f2f2" opacity=".7"/>`).join('');
      if (night) [-210, -60, 90, 240].forEach(x => h += `<path d="M${x},${hz + 40} L${x},${hz - 60}" stroke="#4a4f5a" stroke-width="3"/><circle cx="${x}" cy="${hz - 62}" r="16" fill="#ffd88a" opacity=".3"/><circle cx="${x}" cy="${hz - 62}" r="4" fill="#fff3c8"/>`);
      h += weather(T, X0, Y0, X1 - X0, Y1 - Y0);
    } else if (id === 'b_park') {
      h += sky(T, defs, hz) + `<g fill="#4f7d46">${Array.from({ length: 16 }, (_, i) => `<circle cx="${X0 + i * 45}" cy="${hz - 6 + (i % 3) * 3}" r="${22 + (i % 4) * 4}"/>`).join('')}</g><rect x="${X0}" y="${hz}" width="${X1 - X0}" height="${Y1 - hz}" fill="${T === 't_snow' ? '#eef2f5' : '#8fc46c'}"/>`;
      h += `<path d="M-24,${hz} L24,${hz} L160,${Y1} L-160,${Y1} Z" fill="${T === 't_snow' ? '#dfe5ea' : '#e2d3b0'}"/>`;
      [[-190, 1], [210, 1.2]].forEach(([x, k]) => h += `<rect x="${x - 6 * k}" y="${hz - 70 * k}" width="${12 * k}" height="${100 * k}" fill="#7a5a3d"/><g fill="${T === 't_snow' ? '#e8eef2' : '#5f9a4e'}"><circle cx="${x}" cy="${hz - 90 * k}" r="${40 * k}"/><circle cx="${x - 30 * k}" cy="${hz - 64 * k}" r="${28 * k}"/><circle cx="${x + 30 * k}" cy="${hz - 66 * k}" r="${30 * k}"/></g>`);
      h += weather(T, X0, Y0, X1 - X0, Y1 - Y0);
    } else if (id === 'b_sea') {
      const sg = U('se'); defs.push(`<linearGradient id="${sg}" x1="0" y1="${hz}" x2="0" y2="${hz + 50}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${night ? '#152446' : T === 't_gold' ? '#c9785a' : '#2f7fb8'}"/><stop offset="1" stop-color="${night ? '#24365f' : T === 't_gold' ? '#e8a777' : '#79bfe0'}"/></linearGradient>`);
      h += sky(T, defs, hz) + `<rect x="${X0}" y="${hz}" width="${X1 - X0}" height="52" fill="url(#${sg})"/>` + [0, 1, 2, 3].map(i => `<path d="M${X0 + i * 40},${hz + 14 + i * 9} q20,-4 40,0 t40,0 t40,0" stroke="#fff" stroke-width="1.4" fill="none" opacity=".45"/>`).join('') + `<rect x="${X0}" y="${hz + 50}" width="${X1 - X0}" height="${Y1 - hz - 50}" fill="${night ? '#8f8a7a' : '#ead8a8'}"/><path d="M${X0},${hz + 50} q60,8 120,0 t120,0 t120,0 t120,0 t120,0 t120,0" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>`;
      if (T === 't_gold') h += `<rect x="${-180}" y="${hz + 2}" width="60" height="46" fill="#ffe3a6" opacity=".35"/>`;
      h += weather(T, X0, Y0, X1 - X0, Y1 - Y0);
    } else if (id === 'b_mount') {
      h += sky(T, defs, hz + 10);
      const far = night ? '#2b375a' : mix((SKY[T] || SKY[''])[1], '#5d7290', .55), near = night ? '#1f2b3d' : '#5a7a62';
      h += `<path d="M${X0},${hz + 10} L-220,${hz - 120} L-150,${hz - 60} L-60,${hz - 170} L40,${hz - 70} L120,${hz - 140} L230,${hz - 50} L${X1},${hz - 110} L${X1},${hz + 10} Z" fill="${far}"/><path d="M-82,${hz - 140} L-60,${hz - 170} L-36,${hz - 138} L-50,${hz - 132} L-60,${hz - 142} L-70,${hz - 132} Z M100,${hz - 116} L120,${hz - 140} L140,${hz - 114} L124,${hz - 110} Z" fill="#fff" opacity=".9"/><path d="M${X0},${hz + 20} L-170,${hz - 40} L-60,${hz + 6} L60,${hz - 50} L190,${hz + 4} L${X1},${hz - 30} L${X1},${hz + 30} L${X0},${hz + 30} Z" fill="${near}"/><rect x="${X0}" y="${hz + 26}" width="${X1 - X0}" height="${Y1 - hz - 26}" fill="${T === 't_snow' ? '#eef2f5' : night ? '#2f4a36' : '#9cc77a'}"/>`;
      h += weather(T, X0, Y0, X1 - X0, Y1 - Y0);
    } else {
      const g = U('dg'); defs.push(`<linearGradient id="${g}" x1="0" y1="${Y0}" x2="0" y2="${Y1}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#eef2f7"/><stop offset="1" stop-color="#dbe2ea"/></linearGradient>`);
      h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="url(#${g})"/>`;
    }
    if (night && !INDOOR.includes(id) && id) h += `<rect x="${X0}" y="${hz}" width="${X1 - X0}" height="${Y1 - hz}" fill="#0b1330" opacity=".42"/>`;
    if (INDOOR.includes(id)) {
      if (night) h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="#0b1230" opacity=".3"/><circle cx="0" cy="-160" r="150" fill="#ffd9a0" opacity=".14"/>`;
      if (T === 't_gold') h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="#ff9e4a" opacity=".1"/>`;
      if (T === 't_rain' || T === 't_cloud') h += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="#6f7a86" opacity=".08"/>`;
    }
    return h;
  }
  /* ---------- フィルター ---------- */
  const MAT = {
    o_warm: '1.08 0 0 0 .03  0 1.01 0 0 .01  0 0 .86 0 0  0 0 0 1 0', o_cool: '.9 0 0 0 0  0 .98 0 0 .02  0 0 1.1 0 .05  0 0 0 1 0',
    m_retro: '.636 .461 .113 0 0  .209 .812 .101 0 0  .163 .320 .479 0 0  0 0 0 1 0', m_future: '.9 0 0 0 0  0 1 0 0 .02  0 0 1.12 0 .06  0 0 0 1 0',
    s_cine: '1.06 0 0 0 .01  0 1 0 0 0  0 .06 .92 0 .05  0 0 0 1 0',
  };
  function toneFilter(defs, tone, moods) {
    let p = '';
    if (MAT[tone]) p += `<feColorMatrix type="matrix" values="${MAT[tone]}"/>`;
    if (tone === 'o_mono') p += `<feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.08" intercept="-.04"/><feFuncG type="linear" slope="1.08" intercept="-.04"/><feFuncB type="linear" slope="1.08" intercept="-.04"/></feComponentTransfer>`;
    if (tone === 'o_vivid') p += `<feColorMatrix type="saturate" values="1.55"/>`;
    if (tone === 'o_pastel') p += `<feColorMatrix type="saturate" values=".55"/><feComponentTransfer><feFuncR type="linear" slope=".78" intercept=".22"/><feFuncG type="linear" slope=".78" intercept=".22"/><feFuncB type="linear" slope=".78" intercept=".22"/></feComponentTransfer>`;
    moods.forEach(m => {
      if (MAT[m]) p += `<feColorMatrix type="matrix" values="${MAT[m]}"/>`;
      if (m === 'm_calm') p += `<feColorMatrix type="saturate" values=".8"/>`;
      if (m === 'm_fun') p += `<feColorMatrix type="saturate" values="1.15"/>`;
      if (m === 'm_bright') p += `<feComponentTransfer><feFuncR type="linear" slope="1.05" intercept=".05"/><feFuncG type="linear" slope="1.05" intercept=".05"/><feFuncB type="linear" slope="1.05" intercept=".05"/></feComponentTransfer>`;
      if (m === 'm_pro') p += `<feComponentTransfer><feFuncR type="linear" slope="1.04" intercept="-.02"/><feFuncG type="linear" slope="1.04" intercept="-.02"/><feFuncB type="linear" slope="1.06" intercept="-.01"/></feComponentTransfer>`;
    });
    if (!p) return '';
    const id = U('tn'); defs.push(`<filter id="${id}" color-interpolation-filters="sRGB">${p}</filter>`); return id;
  }
  function styleFilter(defs, style, vb) {
    const [x, y, w, hh] = vb, k = hh / 120, id = U('sf');
    if (style === 's_water') defs.push(`<filter id="${id}" x="${x}" y="${y}" width="${w}" height="${hh}" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="${r1(.05 / k * 100) / 100}" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${r1(4.2 * k)}" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="${r1(.5 * k)}" result="b"/><feComponentTransfer in="b"><feFuncR type="linear" slope=".8" intercept=".19"/><feFuncG type="linear" slope=".8" intercept=".19"/><feFuncB type="linear" slope=".8" intercept=".2"/></feComponentTransfer></filter>`);
    else if (style === 's_oil') defs.push(`<filter id="${id}" x="${x}" y="${y}" width="${w}" height="${hh}" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="${r1(.35 / k * 100) / 100}" numOctaves="1" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${r1(3 * k)}" xChannelSelector="R" yChannelSelector="B" result="d"/><feColorMatrix in="d" type="saturate" values="1.3" result="s"/><feComponentTransfer in="s"><feFuncR type="linear" slope="1.08" intercept="-.03"/><feFuncG type="linear" slope="1.08" intercept="-.03"/><feFuncB type="linear" slope="1.08" intercept="-.03"/></feComponentTransfer></filter>`);
    else if (style === 's_sketch') defs.push(`<filter id="${id}" color-interpolation-filters="sRGB"><feColorMatrix in="SourceGraphic" type="saturate" values="0" result="g"/><feComponentTransfer in="g" result="l"><feFuncR type="linear" slope=".32" intercept=".68"/><feFuncG type="linear" slope=".32" intercept=".68"/><feFuncB type="linear" slope=".32" intercept=".68"/></feComponentTransfer><feConvolveMatrix in="g" order="3" kernelMatrix="-1 -1 -1 -1 8 -1 -1 -1 -1" preserveAlpha="true" result="e"/><feColorMatrix in="e" type="matrix" values="-5 0 0 0 1  -5 0 0 0 1  -5 0 0 0 1  0 0 0 1 0" result="ln"/><feComposite in="ln" in2="l" operator="arithmetic" k1="1" k2="0" k3="0" k4="0"/></filter>`);
    else if (style === 's_anime') defs.push(`<filter id="${id}" color-interpolation-filters="sRGB"><feColorMatrix in="SourceGraphic" type="saturate" values="1.15" result="c"/><feColorMatrix in="SourceGraphic" type="saturate" values="0" result="g"/><feConvolveMatrix in="g" order="3" kernelMatrix="-1 -1 -1 -1 8 -1 -1 -1 -1" preserveAlpha="true" result="e"/><feColorMatrix in="e" type="matrix" values="-3.2 0 0 0 1  -3.2 0 0 0 1  -3.2 0 0 0 1  0 0 0 1 0" result="ln"/><feComposite in="ln" in2="c" operator="arithmetic" k1="1" k2="0" k3="0" k4="0"/></filter>`);
    else if (style === 's_pixel') { const b = r1(hh / 30); defs.push(`<filter id="${id}" x="${x}" y="${y}" width="${w}" height="${hh}" filterUnits="userSpaceOnUse" primitiveUnits="userSpaceOnUse"><feFlood x="${r1(x + b / 2)}" y="${r1(y + b / 2)}" width="${r1(b / 5)}" height="${r1(b / 5)}"/><feComposite x="${x}" y="${y}" width="${b}" height="${b}"/><feTile result="a"/><feComposite in="SourceGraphic" in2="a" operator="in"/><feMorphology operator="dilate" radius="${r1(b / 2)}"/></filter>`); }
    else return '';
    return id;
  }
  function glossFilter(defs, k, strong) {
    const id = U('gl');
    defs.push(`<filter id="${id}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="${r1(3.2 * k)}" result="b"/><feSpecularLighting in="b" surfaceScale="${strong ? 5 : 3}" specularConstant="${strong ? .9 : .55}" specularExponent="${strong ? 22 : 16}" lighting-color="#ffffff" result="sp"><fePointLight x="-90" y="-160" z="${r1(220 * k)}"/></feSpecularLighting><feComposite in="sp" in2="SourceAlpha" operator="in" result="spc"/><feComposite in="SourceGraphic" in2="spc" operator="arithmetic" k1="0" k2="1" k3="${strong ? .55 : .22}" k4="0"/></filter>`);
    return id;
  }
  function rimFilter(defs, color, dark, k) {
    const id = U('rm'), r = r1(1.3 * k);
    defs.push(`<filter id="${id}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="${r}" result="d"/><feFlood flood-color="${color}"/><feComposite in2="d" operator="in" result="rim"/><feGaussianBlur in="rim" stdDeviation="${r1(r * .7)}" result="rb"/><feComponentTransfer in="SourceGraphic" result="dk"><feFuncR type="linear" slope="${dark}"/><feFuncG type="linear" slope="${dark}"/><feFuncB type="linear" slope="${dark}"/></feComponentTransfer><feMerge><feMergeNode in="rb"/><feMergeNode in="dk"/></feMerge></filter>`);
    return id;
  }
  /* ---------- 構図 ---------- */
  const CROP = { c_close: [-25, 27, 46], c_bust: [-27, 56, 70], c_waist: [-29, 94, 78], c_knee: [-31, 122, 82], c_full: [-37, 153, 88], c_wide: [-90, 186, 220] };
  const RATIO = { a11: [1, 1], a45: [4, 5], a169: [16, 9], a916: [9, 16], a32: [3, 2], a23: [2, 3] };
  const LENSK = { z_24: .7, z_35: .85, z_50: 1, z_85: 1.35, z_200: 1.9, z_macro: 2.2 };
  function scene(s, f, o) {
    o = o || {}; f = f || {};
    const defs = [], subj = s.subj || 'u_person', isP = subj === 'u_person';
    const style = 'style' in o ? o.style : (s.style || '');
    const P = spec(s);
    const [rw, rh] = o.ratio || RATIO[s.ar] || [4, 3];
    const ang = s.angle || '', T = s.time || '';
    let shot = o.shot || s.shot || (isP ? 'c_waist' : (subj === 'u_land' || subj === 'u_room') ? 'c_wide' : 'c_bust');
    let n = isP ? ({ n2: 2, n3: 3 }[s.num] || 1) : 1; if (isP && P.pose === 'p_talk' && n < 2) n = 2;
    let vb;
    if (isP) {
      if (s.lens === 'z_macro') shot = 'macro';
      let [a, b, minW] = shot === 'macro' ? [-11, 9, 26] : CROP[shot] || CROP.c_waist;
      let cx = 0;
      if (ang === 'v_low' && shot !== 'macro') a -= 10;
      if (P.wear === 'w_work' && shot !== 'macro') a -= 5;
      if (n === 2) minW += 52; if (n === 3) minW += 84;
      if (P.pose === 'p_explain' && n === 1 && shot !== 'c_close' && shot !== 'macro') { minW += 48; cx = 26; }
      if (P.pose === 'p_wave' && shot === 'c_close') { a -= 4; }
      let hh = b - a, w = hh * rw / rh;
      if (w < minW) { w = minW; const nh = w * rh / rw; if (shot === 'c_close' || shot === 'macro') a = (a + b) / 2 - nh / 2; else a = Math.min(a, (a + b) / 2 - nh / 2 + (nh - (b - a)) * .35); hh = nh; }
      if (ang === 'v_top') { hh = Math.max(hh, 90); w = hh * rw / rh; a = -hh / 2 + 6; cx = 0; }
      vb = [r1(cx - w / 2), r1(a), r1(w), r1(hh)];
    } else {
      const H = ang === 'v_top' && !o.shot && !s.shot ? 175 : ({ c_close: 70, c_bust: 100, c_waist: 130, c_knee: 150, c_full: 170, c_wide: 280 }[shot] || 110);
      let hh = H, w = hh * rw / rh; if (w < H * .8) { w = H * .8; hh = w * rh / rw; }
      const cy = (subj === 'u_land' || subj === 'u_room') ? -20 : (ang === 'v_top' ? 88 : 92);
      vb = [r1(-w / 2), r1(cy - hh / 2), r1(w), r1(hh)];
    }
    const k = vb[3] / 120;
    // 地平線・壁
    const shift = ang === 'v_low' ? 46 : ang === 'v_high' ? -58 : 0;
    const hz = 8 + shift, wb = 96 + shift * .6;
    let bgId = s.bg || o.bgDefault || (subj === 'u_land' ? 'b_mount' : subj === 'u_room' ? 'b_cafe' : '');
    let bgSvg;
    if (ang === 'v_top') { const fc = INDOOR.includes(bgId) ? ({ b_cafe: '#7a5038', b_office: '#c8b7a0', b_class: '#cfc0a8', b_factory: '#a6aeb6', b_ware: '#b7b3ab', b_meet: '#b9c0c9' })[bgId] : bgId === 'b_park' ? '#8fc46c' : bgId === 'b_sea' ? '#ead8a8' : bgId === 'b_city' ? '#8b9097' : bgId === 'b_studio' ? '#ececec' : '#dfe5ec'; bgSvg = `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="${fc}"/>` + Array.from({ length: 14 }, (_, i) => `<path d="M${X0},${Y0 + i * 48} L${X1},${Y0 + i * 48}" stroke="#000" stroke-width="1" opacity=".05"/>`).join(''); }
    else bgSvg = background(bgId, T, defs, hz, wb);
    const lk = LENSK[s.lens] || 1;
    const pivot = INDOOR.includes(bgId) ? wb - 60 : hz;
    let blur = 0;
    if (s.dof === 'd_bokeh') blur = 2.4 * k * (lk > 1 ? 1.2 : 1); else if (!s.dof && lk >= 1.35) blur = 1.2 * k; if (s.lens === 'z_macro') blur = 3 * k;
    if (style === 's_photo' && !s.dof) blur = Math.max(blur, .7 * k);
    let bgG = `<g transform="translate(0,${pivot}) scale(${lk}) translate(0,${-pivot})">${bgSvg}</g>`;
    if (blur) { const bid = U('bl'); defs.push(`<filter id="${bid}" x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" filterUnits="userSpaceOnUse"><feGaussianBlur stdDeviation="${r1(blur)}"/></filter>`); bgG = `<g filter="url(#${bid})">${bgG}</g>`; }
    if (s.dof === 'd_bokeh' && (T === 't_night' || s.light === 'l_neon' || bgId === 'b_city' || bgId === 'b_cafe')) bgG += Array.from({ length: 9 }, (_, i) => `<circle cx="${r1(vb[0] + vb[2] * ((i * 37) % 100) / 100)}" cy="${r1(vb[1] + vb[3] * ((i * 23) % 60) / 100)}" r="${r1((5 + (i % 3) * 3) * k)}" fill="${['#ffd88a', '#ff9ec4', '#9fe0ff'][i % 3]}" opacity=".35"/>`).join('');
    // 人物・主題
    let figs = '';
    if (isP) {
      if (ang === 'v_top') figs = topPerson(P);
      else {
        const sideT = ang === 'v_side' ? .95 : 0;
        const st = style;
        const vScale = ang === 'v_low' ? 'translate(0,143) scale(1,1.06) translate(0,-143)' : ang === 'v_high' ? 'scale(1,.94)' : '';
        if (n === 1) figs = `<g transform="${vScale}">${person(P, { style: st, turn: sideT })}</g>`;
        else if (n === 2) { const talk = P.pose === 'p_talk'; const P2 = Object.assign({}, P, { hlen: P.hlen === 'h_l' ? 'h_bob' : P.hlen === 'h_s' ? 'h_vs' : P.hlen, hs: P.hs.filter(x => x !== 'hs_bang') }); figs = `<g transform="${vScale}"><g transform="translate(-27,0) scale(.92)">${person(P, { style: st, turn: talk ? .6 : sideT })}</g><g transform="translate(27,2) scale(.9)">${person(P2, { style: st, turn: talk ? -.6 : sideT, alt: 1 })}</g></g>`; }
        else { const P2 = Object.assign({}, P, { hs: [] }), P3 = Object.assign({}, P, { hlen: P.hlen === 'h_s' ? 'h_bob' : 'h_s', hs: [] }); figs = `<g transform="${vScale}"><g transform="translate(-42,-8) scale(.8)">${person(P2, { style: st, alt: 1 })}</g><g transform="translate(42,-8) scale(.8)">${person(P3, { style: st, alt: 2 })}</g><g transform="translate(0,2) scale(.9)">${person(P, { style: st, turn: sideT })}</g></g>`; }
      }
    } else if (subj === 'u_animal') figs = dog();
    else if (subj === 'u_object') figs = mug(ang === 'v_top');
    else if (subj === 'u_food') figs = food(ang === 'v_top');
    if (figs && (style === 's_photo' || style === 's_3d' || style === 's_cine')) figs = `<g filter="url(#${glossFilter(defs, k, style === 's_3d')})">${figs}</g>`;
    if (figs && (s.light === 'l_back' || s.light === 'l_neon')) figs = `<g filter="url(#${rimFilter(defs, s.light === 'l_neon' ? '#ff5fc2' : '#fff4d0', s.light === 'l_neon' ? .86 : .62, k)})">${figs}</g>`;
    let shadow = (isP && ['c_full', 'c_wide'].includes(shot) && ang !== 'v_top') || style === 's_3d' ? `<ellipse cx="0" cy="${isP ? 146 : 120}" rx="${n > 1 ? 70 : 34}" ry="6" fill="#000" opacity=".14"/>` : '';
    // 光
    let behind = '', over = '';
    const L = s.light;
    if (L === 'l_back') { const g = U('lg'); defs.push(`<radialGradient id="${g}"><stop offset="0" stop-color="#fff8dc" stop-opacity=".95"/><stop offset="1" stop-color="#fff8dc" stop-opacity="0"/></radialGradient>`); behind += `<circle cx="0" cy="-10" r="${r1(150 * Math.max(k, .5))}" fill="url(#${g})"/>`; }
    if (L === 'l_neon') { const g1 = U('ng'), g2 = U('ng'); defs.push(`<radialGradient id="${g1}"><stop offset="0" stop-color="#ff4fb8" stop-opacity=".38"/><stop offset="1" stop-color="#ff4fb8" stop-opacity="0"/></radialGradient><radialGradient id="${g2}"><stop offset="0" stop-color="#3fd6ff" stop-opacity=".34"/><stop offset="1" stop-color="#3fd6ff" stop-opacity="0"/></radialGradient>`); behind += `<rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" fill="#0b0820" opacity=".32"/>`; over += `<circle cx="${r1(vb[0])}" cy="${r1(vb[1] + vb[3] * .4)}" r="${r1(vb[3] * .9)}" fill="url(#${g1})"/><circle cx="${r1(vb[0] + vb[2])}" cy="${r1(vb[1] + vb[3] * .5)}" r="${r1(vb[3] * .9)}" fill="url(#${g2})"/>`; }
    if (L === 'l_win') over += `<path d="M${r1(vb[0] - vb[2] * .1)},${r1(vb[1])} L${r1(vb[0] + vb[2] * .45)},${r1(vb[1])} L${r1(vb[0] + vb[2] * .95)},${r1(vb[1] + vb[3])} L${r1(vb[0] + vb[2] * .25)},${r1(vb[1] + vb[3])} Z" fill="#fffbe6" opacity=".2"/>`;
    if (L === 'l_studio') { const g = U('sg'); defs.push(`<radialGradient id="${g}"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>`); over += `<circle cx="${r1(vb[0] + vb[2] * .15)}" cy="${r1(vb[1] + vb[3] * .2)}" r="${r1(vb[3] * .55)}" fill="url(#${g})"/><circle cx="${r1(vb[0] + vb[2] * .9)}" cy="${r1(vb[1] + vb[3] * .25)}" r="${r1(vb[3] * .4)}" fill="url(#${g})"/>`; }
    if (L === 'l_drama') { const g = U('dr'); defs.push(`<linearGradient id="${g}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".45" stop-color="#000" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></linearGradient>`); over += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" fill="url(#${g})"/>`; }
    if (L === 'l_soft') over += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" fill="#fff" opacity=".05"/>`;
    // 雰囲気の上がき
    const moods = arr(s.mood);
    if (moods.includes('m_fun')) over += Array.from({ length: 16 }, (_, i) => `<rect x="${r1(vb[0] + vb[2] * ((i * 41) % 100) / 100)}" y="${r1(vb[1] + vb[3] * ((i * 29) % 45) / 100)}" width="${r1(3 * k)}" height="${r1(1.6 * k)}" transform="rotate(${(i * 37) % 180} ${r1(vb[0] + vb[2] * ((i * 41) % 100) / 100)} ${r1(vb[1] + vb[3] * ((i * 29) % 45) / 100)})" fill="${['#ff6b6b', '#ffd93d', '#6bcbff', '#7ee08a'][i % 4]}"/>`).join('');
    if (moods.includes('m_future')) { let gl = ''; for (let i = 1; i < 8; i++) gl += `<path d="M${r1(vb[0] + vb[2] * i / 8)},${vb[1]} L${r1(vb[0] + vb[2] * i / 8)},${r1(vb[1] + vb[3])}" stroke="#5fe1ff" stroke-width="${r1(.4 * k)}" opacity=".25"/>`; over += gl; }
    // 画風
    const sf = styleFilter(defs, style, vb);
    let inner = `<g class="vbg">${bgG}</g>${behind}<g class="vfig">${shadow}${figs}</g>${over}`;
    if (sf) inner = `<g filter="url(#${sf})">${inner}</g>`;
    if (style === 's_water') inner += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" fill="#fffaf0" opacity=".12"/>`;
    if (style === 's_cine') { const gm = U('gr'); defs.push(`<filter id="${gm}" x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency="${r1(1.6 / k * 10) / 10}" numOctaves="1" seed="2"/><feColorMatrix type="saturate" values="0"/></filter>`); inner += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" filter="url(#${gm})" opacity=".07"/>`; }
    const tf = toneFilter(defs, s.tone || '', moods.concat(style === 's_cine' ? ['s_cine'] : []));
    if (tf) inner = `<g filter="url(#${tf})">${inner}</g>`;
    // 仕上げ（文字・黒帯・周辺の暗さ）
    let top = '';
    const txt = (f.text || '').trim();
    if (txt) {
      const ff = { ft_min: '"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif', ft_hand: '"Yomogi","Klee One","Hiragino Maru Gothic ProN",cursive' }[s.font] || '"Hiragino Sans","Noto Sans JP",sans-serif';
      const fw = s.font === 'ft_goth' || !s.font ? 800 : 600, fs = r1(Math.min(vb[2] / Math.max(4, [...txt].length) * 1.25, vb[3] * .13));
      top += `<rect x="${vb[0]}" y="${r1(vb[1] + vb[3] * .78)}" width="${vb[2]}" height="${r1(vb[3] * .22)}" fill="#000" opacity=".28"/><text x="${r1(vb[0] + vb[2] / 2)}" y="${r1(vb[1] + vb[3] * .92)}" text-anchor="middle" font-size="${fs}" font-weight="${fw}" fill="#fff" style="font-family:${ff}">${String(txt).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c])).slice(0, 40)}</text>`;
    }
    if (style === 's_cine') top += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${r1(vb[3] * .11)}" fill="#000"/><rect x="${vb[0]}" y="${r1(vb[1] + vb[3] * .89)}" width="${vb[2]}" height="${r1(vb[3] * .11) + 1}" fill="#000"/>`;
    if (style === 's_photo' || moods.includes('m_retro')) { const vg = U('vg'); defs.push(`<radialGradient id="${vg}" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${moods.includes('m_retro') ? .38 : .18}"/></radialGradient>`); top += `<rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" fill="url(#${vg})"/>`; }
    const cls = o.cls || 'art';
    return `<svg class="${cls}" viewBox="${vb.join(' ')}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><defs>${defs.join('')}</defs><rect x="${vb[0]}" y="${vb[1]}" width="${vb[2]}" height="${vb[3]}" fill="#dfe5ec"/>${o.wrapStart || ''}${inner}${o.wrapEnd || ''}${top}</svg>`;
  }
  /* ---------- 小さな見本の絵（図・アイコン） ---------- */
  const box = (inner, vb, bgc) => `<svg class="art" viewBox="${vb || '0 0 100 100'}" aria-hidden="true" focusable="false"><rect x="-500" y="-500" width="1100" height="1100" fill="${bgc || '#eef1f7'}"/>${inner}</svg>`;
  const LBL = (x, y, t, sz, c, w) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${sz || 11}" font-weight="${w || 700}" fill="${c || '#3a3f55'}">${t}</text>`;
  function arThumb(id) {
    const [w, h] = RATIO[id] || [1, 1], k = 70 / Math.max(w, h), W = w * k, H = h * k, x = 50 - W / 2, y = 48 - H / 2;
    return box(`<rect x="${r1(x)}" y="${r1(y)}" width="${r1(W)}" height="${r1(H)}" rx="4" fill="#ffffff" stroke="#5a3fd6" stroke-width="2.4"/><circle cx="${r1(x + W * .3)}" cy="${r1(y + H * .35)}" r="${r1(Math.min(W, H) * .1)}" fill="#ffd36b"/><path d="M${r1(x + 3)},${r1(y + H - 3)} L${r1(x + W * .4)},${r1(y + H * .55)} L${r1(x + W * .6)},${r1(y + H * .75)} L${r1(x + W * .75)},${r1(y + H * .6)} L${r1(x + W - 3)},${r1(y + H - 3)} Z" fill="#8fc46c"/>` + LBL(50, 96, `${w}:${h}`, 10, '#5a3fd6'));
  }
  function subjThumb(id, s) {
    if (id === 'u_person') return scene(Object.assign({}, s, { subj: 'u_person' }), {}, { shot: 'c_bust', ratio: [1, 1], bgDefault: 'b_plain', style: '' });
    if (id === 'u_land') return scene({ subj: 'u_land', bg: 'b_mount', time: s.time }, {}, { ratio: [1, 1], style: '' });
    if (id === 'u_room') return scene({ subj: 'u_room', bg: 'b_cafe', time: s.time }, {}, { ratio: [1, 1], style: '' });
    return scene({ subj: id, bg: id === 'u_food' ? 'b_cafe' : 'b_studio' }, {}, { ratio: [1, 1], style: '' });
  }
  function angleThumb(id) {
    const cam = (x, y, a) => `<g transform="translate(${x},${y}) rotate(${a})"><rect x="-9" y="-6" width="18" height="12" rx="2" fill="#3a3f55"/><path d="M9,-3 L15,-6 L15,6 L9,3 Z" fill="#3a3f55"/><circle cx="-3" cy="-7" r="2.4" fill="#3a3f55"/></g>`;
    const fig = `<circle cx="70" cy="34" r="7" fill="#f2c9a5"/><path d="M62,44 h16 l-2,26 h-12 Z" fill="#7f9cc4"/><path d="M66,70 L65,88 M74,70 L75,88" stroke="#3f4a5c" stroke-width="5" stroke-linecap="round"/><path d="M40,90 L95,90" stroke="#9aa1ab" stroke-width="2"/>`;
    const P = { v_eye: [22, 36, 0, 70, 38], v_low: [22, 84, -32, 70, 40], v_high: [24, 10, 30, 70, 40], v_top: [70, 6, 90, 70, 40], v_side: [22, 56, 0, 70, 56] }[id] || [22, 36, 0, 70, 38];
    let h = fig + cam(P[0], P[1], P[2]) + `<path d="M${P[0] + (id === 'v_top' ? 0 : 14)},${P[1] + (id === 'v_top' ? 12 : 0)} L${P[3]},${P[4]}" stroke="#5a3fd6" stroke-width="1.6" stroke-dasharray="3 2"/>`;
    if (id === 'v_side') h = `<circle cx="70" cy="34" r="7" fill="#f2c9a5"/><path d="M75,34 l3,2 l-3,1" fill="#f2c9a5"/><path d="M65,44 h10 l-1,26 h-8 Z" fill="#7f9cc4"/><path d="M69,70 L68,88 M71,70 L72,88" stroke="#3f4a5c" stroke-width="5" stroke-linecap="round"/><path d="M40,90 L95,90" stroke="#9aa1ab" stroke-width="2"/>` + cam(22, 50, 0) + `<path d="M36,50 L64,52" stroke="#5a3fd6" stroke-width="1.6" stroke-dasharray="3 2"/>`;
    return box(h);
  }
  function lensThumb(id, s) {
    if (id === 'z_macro') return box(`<circle cx="50" cy="50" r="44" fill="#d9ecd0"/>` + [0, 72, 144, 216, 288].map(a => `<ellipse cx="50" cy="32" rx="11" ry="18" fill="#f6a8c0" transform="rotate(${a} 50 50)"/>`).join('') + `<circle cx="50" cy="50" r="9" fill="#f2c94c"/>` + Array.from({ length: 10 }, (_, i) => `<circle cx="${45 + (i % 4) * 3}" cy="${46 + Math.floor(i / 4) * 3}" r=".9" fill="#b98a1c"/>`).join(''));
    return scene(Object.assign({}, s, { lens: id, subj: 'u_person', dof: s.dof, pose: 'p_stand', item: [], num: '', angle: '' }), {}, { shot: 'c_waist', ratio: [1, 1], bgDefault: 'b_city', style: '' });
  }
  function fontThumb(id) {
    const ff = { ft_min: '"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif', ft_hand: '"Yomogi","Klee One","Hiragino Maru Gothic ProN",cursive' }[id] || '"Hiragino Sans","Noto Sans JP",sans-serif';
    return box(`<text x="50" y="52" text-anchor="middle" font-size="30" font-weight="${id === 'ft_goth' ? 800 : 600}" fill="#2d2a40" style="font-family:${ff}">あ字</text><text x="50" y="80" text-anchor="middle" font-size="15" fill="#5b5875" style="font-family:${ff}">Aa 2027</text>`, null, '#fbf9f3');
  }
  const NO = `<circle cx="80" cy="20" r="13" fill="#d1584b"/><path d="M74,14 L86,26 M86,14 L74,26" stroke="#fff" stroke-width="3" stroke-linecap="round"/>`;
  function avoidThumb(id) {
    let h = '';
    if (id === 'v_text' || id === 'vx_text') h = `<rect x="14" y="30" width="72" height="44" rx="4" fill="#fff" stroke="#9aa1ab"/><text x="50" y="58" text-anchor="middle" font-size="16" font-weight="800" fill="#3a3f55">文字</text>`;
    if (id === 'vx_logo') h = `<circle cx="46" cy="54" r="24" fill="#fff" stroke="#9aa1ab"/><path d="M34,62 L46,40 L58,62 Z" fill="#5a3fd6"/>`;
    if (id === 'v_hand') h = `<g transform="translate(46,58)"><circle r="14" fill="#f2c9a5"/>${[-9, -3, 3, 9].map((d, i) => `<path d="M${d},-10 l${d * .25},-18" stroke="#f2c9a5" stroke-width="6" stroke-linecap="round"/>`).join('')}<path d="M-13,2 l-12,-8" stroke="#f2c9a5" stroke-width="6" stroke-linecap="round"/><path d="M15,-6 l10,-12" stroke="#f2c9a5" stroke-width="6" stroke-linecap="round"/></g>`;
    if (id === 'v_extra') h = [26, 46, 66].map((x, i) => `<circle cx="${x}" cy="40" r="8" fill="${i === 2 ? '#c9cede' : '#7f9cc4'}"/><path d="M${x - 9},52 h18 v22 h-18 Z" fill="${i === 2 ? '#c9cede' : '#7f9cc4'}"/>`).join('');
    if (id === 'v_blur' || id === 'vx_blur') { const fid = U('bb'); h = `<defs><filter id="${fid}"><feGaussianBlur stdDeviation="2.6"/></filter></defs><g filter="url(#${fid})"><circle cx="46" cy="54" r="22" fill="#5a8fd6"/><rect x="36" y="44" width="20" height="20" fill="#fff" opacity=".6"/></g>`; }
    if (id === 'v_dist') h = `<ellipse cx="46" cy="56" rx="20" ry="26" fill="#f2c9a5" transform="skewX(-14)"/><circle cx="30" cy="50" r="3" fill="#2e2320"/><circle cx="48" cy="44" r="3" fill="#2e2320"/><path d="M30,68 q10,8 22,-4" stroke="#a24b40" stroke-width="2" fill="none"/>`;
    return box(h + NO);
  }
  function itemThumb(id) { return box(`<circle cx="50" cy="50" r="38" fill="#ffffff"/><g transform="translate(50,50) scale(3)">${itemSVG(id, 0, 0, 1)}</g>`); }
  function thumb(k, id, s, f) {
    s = s || {};
    const base = Object.assign({}, s, { subj: 'u_person' });
    const plain = (ov, shot) => scene(Object.assign({}, base, ov, { bg: 'b_plain', light: '', tone: '', mood: [], dof: '', lens: '', angle: '' }), {}, { shot, ratio: [1, 1], style: '' });
    switch (k) {
      case 'ar': return arThumb(id);
      case 'style': return scene(Object.assign({}, s, { style: id, tone: '', mood: [] }), {}, { shot: s.subj && s.subj !== 'u_person' ? undefined : 'c_bust', ratio: [1, 1], bgDefault: 'b_park', style: id });
      case 'subj': return subjThumb(id, s);
      case 'age': return plain({ age: id }, 'c_bust');
      case 'sex': return plain({ sex: id }, 'c_bust');
      case 'num': return plain({ num: id, pose: s.pose === 'p_pc' ? 'p_stand' : s.pose }, 'c_full');
      case 'face': return plain({ face: [id], expr: s.expr }, 'c_close');
      case 'hlen': return plain({ hlen: id }, 'c_bust');
      case 'hstyle': return plain(Object.assign({ hstyle: [id] }, id === 'hs_fade' && (LEN[spec(base).hlen] || 0) > 0 ? { hlen: 'h_s' } : {}), id === 'hs_pony' || id === 'hs_bun' ? 'c_bust' : 'c_close');
      case 'hcol': return plain({ hcol: id }, 'c_close');
      case 'expr': return plain({ expr: id }, 'c_close');
      case 'pose': return plain({ pose: id, num: '' }, 'c_full');
      case 'wear': return plain({ wear: id, pose: 'p_stand', item: [] }, 'c_knee');
      case 'item': return itemThumb(id);
      case 'bg': return scene(Object.assign({}, base, { bg: id, light: '', dof: '', lens: '', angle: '', mood: [], tone: '', pose: 'p_stand', item: [], num: '' }), {}, { shot: 'c_wide', ratio: [1, 1], style: '' });
      case 'time': return scene(Object.assign({}, base, { time: id, light: '', dof: '', lens: '', angle: '', pose: 'p_stand', item: [], num: '' }), {}, { shot: 'c_wide', ratio: [1, 1], bgDefault: 'b_park', style: '' });
      case 'light': return scene(Object.assign({}, base, { light: id, dof: '', lens: '' }), {}, { shot: 'c_bust', ratio: [1, 1], bgDefault: 'b_class', style: '' });
      case 'shot': return scene(Object.assign({}, base, { shot: id, lens: '', angle: '' }), {}, { shot: id, ratio: [1, 1], bgDefault: 'b_park', style: '' });
      case 'angle': return angleThumb(id);
      case 'lens': return lensThumb(id, s);
      case 'dof': return scene(Object.assign({}, base, { dof: id, lens: 'z_50', pose: 'p_stand', item: [], num: '', angle: '' }), {}, { shot: 'c_waist', ratio: [1, 1], bgDefault: 'b_city', style: '' });
      case 'tone': return scene(Object.assign({}, s, { tone: id, mood: [] }), {}, { shot: s.subj && s.subj !== 'u_person' ? undefined : 'c_bust', ratio: [1, 1], bgDefault: 'b_park', style: '' });
      case 'mood': return scene(Object.assign({}, s, { mood: [id], tone: '' }), {}, { shot: s.subj && s.subj !== 'u_person' ? undefined : 'c_bust', ratio: [1, 1], bgDefault: 'b_park', style: '' });
      case 'font': return fontThumb(id);
      case 'avoid': return avoidThumb(id);
    }
    return box('');
  }
  /* ---------- 動画 ---------- */
  const VSTYLE = { vs_real: 's_photo', vs_cine: 's_cine', vs_anime: 's_anime', vs_3d: 's_3d', vs_clay: 's_3d', vs_water: 's_water' };
  const VSHOT = { vh_cu: 'c_close', vh_med: 'c_waist', vh_full: 'c_full', vh_wide: 'c_wide', vh_ots: 'c_waist', vh_pov: 'c_wide' };
  const VANG = { va_eye: 'v_eye', va_low: 'v_low', va_high: 'v_high', va_top: 'v_top' };
  function vsel(v) {
    const s = { subj: 'u_person', bg: v.bg || 'b_class', time: v.time || '', style: VSTYLE[v.vstyle] || '', shot: VSHOT[v.vshot] || 'c_waist', angle: VANG[v.vangle] || '', pose: 'p_stand', expr: 'e_smile', wear: 'w_bc', hlen: 'h_m', sex: 'x_f', age: 'g30', ar: v.vratio === 'vr_916' ? 'a916' : 'a169' };
    const L = v.vlight; if (L === 'vg_gold') s.time = 't_gold'; if (L === 'vg_night') { s.time = 't_night'; s.light = 'l_neon'; } if (L === 'vg_drama') s.light = 'l_drama'; if (L === 'vg_soft') s.light = 'l_soft';
    s.mood = L === 'vg_bright' ? ['m_bright'] : L === 'vg_calm' ? ['m_calm'] : [];
    if (v.vlens === 'vl_wide') s.lens = 'z_24'; if (v.vlens === 'vl_tele') s.lens = 'z_200'; if (v.vlens === 'vl_bokeh') s.dof = 'd_bokeh';
    if (s.style === 's_3d' && v.vstyle === 'vs_clay') s.tone = 'o_warm';
    if (s.shot === 'c_wide' || s.shot === 'c_full') s.pose = 'p_walk';
    return s;
  }
  function vmoveIcon(id) {
    const a = '#5a3fd6', sw = 2.6, head = (x, y, ang) => `<path d="M0,0 L-7,-4 L-7,4 Z" fill="${a}" transform="translate(${x},${y}) rotate(${ang})"/>`;
    const camI = (x, y, sc) => `<g transform="translate(${x},${y}) scale(${sc || 1})"><rect x="-10" y="-7" width="20" height="14" rx="2" fill="#3a3f55"/><path d="M10,-4 L17,-8 L17,8 L10,4 Z" fill="#3a3f55"/><circle cx="-4" cy="-9" r="3" fill="#3a3f55"/></g>`;
    let h = '';
    if (id === 'vm_static') h = camI(50, 40) + `<path d="M50,48 L38,80 M50,48 L62,80 M50,48 L50,80" stroke="#3a3f55" stroke-width="2.6"/>`;
    if (id === 'vm_pan') h = camI(50, 52) + `<path d="M26,30 Q50,14 74,30" stroke="${a}" stroke-width="${sw}" fill="none"/>` + head(74, 30, 30);
    if (id === 'vm_tilt') h = camI(56, 50) + `<path d="M30,74 Q16,50 30,26" stroke="${a}" stroke-width="${sw}" fill="none"/>` + head(30, 26, -60);
    if (id === 'vm_dolly') h = camI(28, 56) + `<path d="M44,56 L76,56" stroke="${a}" stroke-width="${sw}"/>` + head(80, 56, 0) + `<circle cx="88" cy="44" r="5" fill="#f2c9a5"/><rect x="83" y="50" width="10" height="16" fill="#7f9cc4"/><path d="M14,76 h70" stroke="#9aa1ab" stroke-width="2"/><circle cx="20" cy="70" r="4" fill="none" stroke="#3a3f55" stroke-width="2"/><circle cx="36" cy="70" r="4" fill="none" stroke="#3a3f55" stroke-width="2"/>`;
    if (id === 'vm_truck') h = camI(50, 62) + `<path d="M22,40 L78,40" stroke="${a}" stroke-width="${sw}"/>` + head(80, 40, 0) + head(20, 40, 180);
    if (id === 'vm_zoom') h = `<rect x="18" y="22" width="64" height="48" rx="3" fill="none" stroke="#9aa1ab" stroke-width="2"/><rect x="34" y="34" width="32" height="24" rx="2" fill="none" stroke="${a}" stroke-width="${sw}"/>` + [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sy]) => `<path d="M${50 + sx * 30},${46 + sy * 22} L${50 + sx * 18},${46 + sy * 13}" stroke="${a}" stroke-width="2"/>`).join('');
    if (id === 'vm_crane') h = camI(66, 26, .8) + `<path d="M20,84 L66,34" stroke="#3a3f55" stroke-width="3"/><path d="M14,84 h20" stroke="#3a3f55" stroke-width="3"/><path d="M44,78 Q30,56 46,36" stroke="${a}" stroke-width="${sw}" fill="none"/>` + head(46, 36, -55);
    if (id === 'vm_drone') h = `<g transform="translate(50,32)"><rect x="-8" y="-4" width="16" height="8" rx="2" fill="#3a3f55"/><path d="M-8,-2 L-20,-8 M8,-2 L20,-8" stroke="#3a3f55" stroke-width="2"/><ellipse cx="-20" cy="-9" rx="8" ry="2" fill="#3a3f55"/><ellipse cx="20" cy="-9" rx="8" ry="2" fill="#3a3f55"/></g><path d="M50,44 L50,70" stroke="${a}" stroke-width="${sw}" stroke-dasharray="4 3"/>` + head(50, 74, 90) + `<path d="M16,84 h68" stroke="#8fc46c" stroke-width="4"/>`;
    if (id === 'vm_hand') h = camI(50, 50) + `<path d="M26,30 q6,-6 12,0 t12,0 t12,0 t12,0" stroke="${a}" stroke-width="2.2" fill="none"/><path d="M26,72 q6,-6 12,0 t12,0 t12,0 t12,0" stroke="${a}" stroke-width="2.2" fill="none"/>`;
    if (id === 'vm_arc') h = `<circle cx="50" cy="44" r="7" fill="#f2c9a5"/><rect x="44" y="52" width="12" height="20" fill="#7f9cc4"/><path d="M20,70 A32,18 0 0 0 80,70" stroke="${a}" stroke-width="${sw}" fill="none"/>` + head(80, 70, -60) + camI(20, 70, .6);
    return box(h);
  }
  function paceIcon(id) {
    const n = { vp_slow: 4, vp_norm: 7, vp_fast: 12, vp_slowmo: 3, vp_lapse: 20 }[id] || 6;
    let h = `<path d="M12,60 L88,60" stroke="#9aa1ab" stroke-width="2"/>`;
    for (let i = 0; i < n; i++) { const x = 12 + (76 * i) / (n - 1 || 1); h += `<path d="M${r1(x)},52 L${r1(x)},68" stroke="#5a3fd6" stroke-width="${n > 12 ? 1.4 : 2.6}"/>`; }
    if (id === 'vp_slowmo') h += `<circle cx="50" cy="30" r="14" fill="none" stroke="#3a3f55" stroke-width="2.4"/><path d="M50,22 L50,30 L56,34" stroke="#3a3f55" stroke-width="2.4" fill="none"/>`;
    if (id === 'vp_lapse') h += `<path d="M44,34 L30,26 L30,42 Z M62,34 L48,26 L48,42 Z M80,34 L66,26 L66,42 Z" fill="#3a3f55"/>`;
    return box(h);
  }
  function audioIcon(id) {
    let h = '';
    const spk = `<path d="M24,42 h10 l14,-12 v40 l-14,-12 h-10 Z" fill="#3a3f55"/>`;
    if (id === 'vo_line') h = `<path d="M18,24 h64 a6,6 0 0 1 6,6 v24 a6,6 0 0 1 -6,6 h-40 l-12,12 v-12 h-12 a6,6 0 0 1 -6,-6 v-24 a6,6 0 0 1 6,-6 Z" fill="#fff" stroke="#5a3fd6" stroke-width="2.4"/><path d="M28,38 h44 M28,48 h30" stroke="#3a3f55" stroke-width="3" stroke-linecap="round"/>`;
    if (id === 'vo_sfx') h = `<path d="M50,18 L56,40 L78,34 L62,50 L80,64 L56,60 L50,82 L44,60 L20,64 L38,50 L22,34 L44,40 Z" fill="#ffd36b" stroke="#c9952a" stroke-width="2"/>`;
    if (id === 'vo_amb') h = `<path d="M14,40 q12,-10 24,0 t24,0 t24,0" stroke="#5a8fd6" stroke-width="3" fill="none"/><path d="M14,56 q12,-10 24,0 t24,0 t24,0" stroke="#7ab37a" stroke-width="3" fill="none"/><path d="M14,72 q12,-10 24,0 t24,0 t24,0" stroke="#9aa1ab" stroke-width="3" fill="none"/>`;
    if (id === 'vo_music') h = `<path d="M40,26 L72,20 L72,60" stroke="#3a3f55" stroke-width="4" fill="none"/><path d="M40,26 L40,66" stroke="#3a3f55" stroke-width="4"/><ellipse cx="34" cy="68" rx="8" ry="6" fill="#3a3f55"/><ellipse cx="66" cy="62" rx="8" ry="6" fill="#3a3f55"/>`;
    if (id === 'vo_none') h = spk + `<path d="M60,38 L80,58 M80,38 L60,58" stroke="#d1584b" stroke-width="4" stroke-linecap="round"/>`;
    return box(h);
  }
  function vshotThumb(id, v) {
    const s = vsel(Object.assign({}, v, { vshot: id, vratio: 'vr_169' }));
    if (id === 'vh_ots') return scene(s, {}, { ratio: [1, 1], shot: 'c_waist', wrapEnd: `<ellipse cx="-58" cy="70" rx="40" ry="70" fill="#2c3b4f" opacity=".92"/><circle cx="-52" cy="-14" r="22" fill="#3b281f"/>` });
    if (id === 'vh_pov') return scene(Object.assign({}, s, { subj: 'u_room', bg: s.bg }), {}, { ratio: [1, 1], shot: 'c_wide', wrapEnd: `<g transform="translate(0,96) scale(2.4)">${itemSVG('i_cup', 0, 0, 1)}</g><circle cx="-26" cy="120" r="12" fill="${SK}"/><circle cx="26" cy="120" r="12" fill="${SK}"/>` });
    return scene(s, {}, { ratio: [1, 1], shot: VSHOT[id] });
  }
  function vthumb(k, id, v) {
    v = v || {};
    switch (k) {
      case 'vstyle': return scene(vsel(Object.assign({}, v, { vstyle: id })), {}, { ratio: [1, 1], shot: 'c_bust', style: VSTYLE[id] || '' });
      case 'vshot': return vshotThumb(id, v);
      case 'vangle': return id === 'va_dutch' ? box(`<g transform="rotate(-14 50 50)"><rect x="14" y="24" width="72" height="52" rx="3" fill="#fff" stroke="#5a3fd6" stroke-width="2.4"/><circle cx="50" cy="42" r="7" fill="#f2c9a5"/><rect x="43" y="50" width="14" height="20" fill="#7f9cc4"/></g>`) : angleThumb(VANG[id] || 'v_eye');
      case 'vmove': return vmoveIcon(id);
      case 'vlens': if (id === 'vl_rack') { const fid = U('rk'); return box(`<defs><filter id="${fid}"><feGaussianBlur stdDeviation="2.4"/></filter></defs><g filter="url(#${fid})"><circle cx="30" cy="62" r="14" fill="#e7a24a"/></g><circle cx="68" cy="40" r="10" fill="#f2c9a5"/><rect x="60" y="50" width="16" height="24" fill="#7f9cc4"/><path d="M30,84 Q50,92 68,80" stroke="#5a3fd6" stroke-width="2.4" fill="none"/><path d="M0,0 L-7,-4 L-7,4 Z" fill="#5a3fd6" transform="translate(68,80) rotate(-30)"/>`); }
        return scene(vsel(Object.assign({}, v, { vlens: id })), {}, { ratio: [1, 1], shot: 'c_waist' });
      case 'vlight': return scene(vsel(Object.assign({}, v, { vlight: id })), {}, { ratio: [1, 1], shot: 'c_bust' });
      case 'vpace': return paceIcon(id);
      case 'vaudio': return audioIcon(id);
      case 'vratio': return arThumb(id === 'vr_916' ? 'a916' : 'a169');
      case 'vavoid': return avoidThumb(id);
      case 'bg': return scene(Object.assign(vsel(v), { bg: id, light: '', lens: '', dof: '' }), {}, { ratio: [1, 1], shot: 'c_wide', style: '' });
      case 'time': return scene(Object.assign(vsel(v), { time: id, light: '' }), {}, { ratio: [1, 1], shot: 'c_wide', style: '' });
    }
    return box('');
  }
  function vscene(v) {
    const s = vsel(v), mv = v.vmove || '';
    return scene(s, {}, { cls: 'art vprev mv-' + (mv || 'none'), wrapStart: '<g class="vcam">', wrapEnd: '</g>' });
  }
  /* ---------- 文章の道具のアイコン ---------- */
  const TI = {
    'まとめる': '<path d="M20,26 h60 M20,40 h60 M20,54 h60" stroke="#9aa1ab" stroke-width="4" stroke-linecap="round"/><path d="M50,62 L50,74" stroke="#5a3fd6" stroke-width="3"/><path d="M42,70 L50,78 L58,70" stroke="#5a3fd6" stroke-width="3" fill="none"/><path d="M34,86 h32" stroke="#5a3fd6" stroke-width="5" stroke-linecap="round"/>',
    '作る': '<rect x="22" y="18" width="46" height="62" rx="4" fill="#fff" stroke="#9aa1ab" stroke-width="2.4"/><path d="M30,32 h30 M30,44 h24" stroke="#9aa1ab" stroke-width="3"/><path d="M52,78 L80,50 L88,58 L60,86 L50,88 Z" fill="#5a3fd6"/>',
    '説明': '<path d="M14,22 h72 a6,6 0 0 1 6,6 v30 a6,6 0 0 1 -6,6 h-46 l-14,14 v-14 h-12 a6,6 0 0 1 -6,-6 v-30 a6,6 0 0 1 6,-6 Z" fill="#fff" stroke="#5a3fd6" stroke-width="2.6"/><path d="M48,32 q8,0 8,7 q0,5 -6,7 v4 M50,56 v1" stroke="#3a3f55" stroke-width="3.4" fill="none" stroke-linecap="round"/>',
    '比べる': '<path d="M50,18 L50,84 M26,84 h48" stroke="#3a3f55" stroke-width="3"/><path d="M16,34 h68" stroke="#3a3f55" stroke-width="3"/><path d="M16,34 L8,56 h16 Z M84,34 L76,50 h16 Z" fill="#5a3fd6"/>',
    '案': '<path d="M50,16 a22,22 0 0 1 14,39 v9 h-28 v-9 a22,22 0 0 1 14,-39 Z" fill="#ffd36b" stroke="#c9952a" stroke-width="2.4"/><path d="M38,72 h24 M40,80 h20" stroke="#3a3f55" stroke-width="3.4" stroke-linecap="round"/>',
    '直す': '<rect x="18" y="18" width="52" height="64" rx="4" fill="#fff" stroke="#9aa1ab" stroke-width="2.4"/><path d="M28,34 h32 M28,48 h18" stroke="#9aa1ab" stroke-width="3"/><path d="M28,62 l8,8 l16,-18" stroke="#18753a" stroke-width="4" fill="none"/><path d="M58,46 l24,-24 l8,8 l-24,24 Z" fill="#d1584b"/>',
    '表': '<rect x="14" y="22" width="72" height="56" rx="3" fill="#fff" stroke="#5a3fd6" stroke-width="2.6"/><path d="M14,40 h72 M14,58 h72 M40,22 v56 M64,22 v56" stroke="#5a3fd6" stroke-width="2"/><rect x="14" y="22" width="72" height="18" fill="#ece8fb"/>',
    '問題': '<circle cx="50" cy="50" r="32" fill="#fff" stroke="#5a3fd6" stroke-width="3"/><path d="M40,40 q0,-12 11,-12 q11,0 11,10 q0,7 -9,10 v6 M53,66 v1" stroke="#3a3f55" stroke-width="5" fill="none" stroke-linecap="round"/>',
    '翻訳': '<rect x="12" y="20" width="40" height="40" rx="5" fill="#ece8fb"/><text x="32" y="48" text-anchor="middle" font-size="24" font-weight="800" fill="#3b2a9c">A</text><rect x="48" y="40" width="40" height="40" rx="5" fill="#5a3fd6"/><text x="68" y="68" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">あ</text>',
    '手順': '<circle cx="24" cy="26" r="9" fill="#5a3fd6"/><circle cx="24" cy="50" r="9" fill="#5a3fd6"/><circle cx="24" cy="74" r="9" fill="#5a3fd6"/><text x="24" y="30" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">1</text><text x="24" y="54" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">2</text><text x="24" y="78" text-anchor="middle" font-size="12" font-weight="800" fill="#fff">3</text><path d="M40,26 h44 M40,50 h36 M40,74 h40" stroke="#9aa1ab" stroke-width="4" stroke-linecap="round"/>',
    'レビュー': '<rect x="14" y="16" width="50" height="64" rx="4" fill="#fff" stroke="#9aa1ab" stroke-width="2.4"/><path d="M22,30 h32 M22,42 h26 M22,54 h30" stroke="#9aa1ab" stroke-width="3"/><circle cx="62" cy="58" r="16" fill="#fff" stroke="#5a3fd6" stroke-width="4"/><path d="M74,70 L88,84" stroke="#5a3fd6" stroke-width="6" stroke-linecap="round"/>',
    'ロールプレイ': '<circle cx="30" cy="34" r="11" fill="#f2c9a5"/><path d="M14,76 q0,-24 16,-24 q16,0 16,24 Z" fill="#7f9cc4"/><circle cx="70" cy="34" r="11" fill="#f2c9a5"/><path d="M54,76 q0,-24 16,-24 q16,0 16,24 Z" fill="#b8664f"/><path d="M42,16 h16 l-4,6" stroke="#5a3fd6" stroke-width="2.4" fill="none"/>',
    '抜き出す': '<rect x="10" y="20" width="40" height="56" rx="4" fill="#fff" stroke="#9aa1ab" stroke-width="2.4"/><path d="M18,32 h24 M18,44 h24 M18,56 h18" stroke="#9aa1ab" stroke-width="3"/><path d="M18,44 h24" stroke="#5a3fd6" stroke-width="4"/><path d="M52,48 L62,48" stroke="#5a3fd6" stroke-width="3"/><rect x="64" y="30" width="28" height="36" rx="2" fill="#ece8fb" stroke="#5a3fd6" stroke-width="2"/><path d="M64,42 h28 M64,54 h28 M78,30 v36" stroke="#5a3fd6" stroke-width="1.6"/>',
    '計画': '<rect x="16" y="20" width="68" height="60" rx="5" fill="#fff" stroke="#5a3fd6" stroke-width="2.6"/><path d="M16,34 h68" stroke="#5a3fd6" stroke-width="2.6"/><path d="M28,14 v12 M72,14 v12" stroke="#3a3f55" stroke-width="4" stroke-linecap="round"/><path d="M28,50 l6,6 l10,-12 M28,66 h30" stroke="#3a3f55" stroke-width="3" fill="none"/>',
    '改善': '<path d="M20,74 L40,54 L54,64 L80,30" stroke="#5a3fd6" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M68,28 L82,28 L82,42" stroke="#5a3fd6" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M16,84 h70" stroke="#9aa1ab" stroke-width="3"/>',
  };
  function fmtIcon(id) {
    const L = (y, w) => `<path d="M24,${y} h${w}" stroke="#9aa1ab" stroke-width="3.4" stroke-linecap="round"/>`;
    let h = `<rect x="14" y="10" width="72" height="80" rx="5" fill="#fff" stroke="#c9cfd8" stroke-width="2"/>`;
    if (id === 'bul') h += [26, 42, 58, 74].map(y => `<circle cx="26" cy="${y}" r="3.4" fill="#5a3fd6"/>` + `<path d="M36,${y} h${36 - (y % 3) * 6}" stroke="#9aa1ab" stroke-width="3.4" stroke-linecap="round"/>`).join('');
    if (id === 'tbl') h += `<rect x="22" y="20" width="56" height="58" fill="none" stroke="#5a3fd6" stroke-width="2"/><path d="M22,34 h56 M22,48 h56 M22,62 h56 M44,20 v58" stroke="#5a3fd6" stroke-width="1.6"/><rect x="22" y="20" width="56" height="14" fill="#ece8fb"/>`;
    if (id === 'par') h += L(24, 52) + L(34, 48) + L(44, 52) + L(54, 30) + L(66, 52) + L(76, 40);
    if (id === 'head') h += `<path d="M24,24 h34" stroke="#5a3fd6" stroke-width="5" stroke-linecap="round"/>` + L(36, 48) + L(46, 40) + `<path d="M24,60 h28" stroke="#5a3fd6" stroke-width="5" stroke-linecap="round"/>` + L(72, 46);
    if (id === 'mail') h += `<rect x="22" y="20" width="56" height="34" rx="3" fill="#ece8fb" stroke="#5a3fd6" stroke-width="2"/><path d="M22,20 L50,40 L78,20" stroke="#5a3fd6" stroke-width="2" fill="none"/>` + L(64, 40) + L(74, 30);
    if (id === 'step') h += [24, 44, 64].map((y, i) => `<circle cx="27" cy="${y}" r="6" fill="#5a3fd6"/><text x="27" y="${y + 3.5}" text-anchor="middle" font-size="9" font-weight="800" fill="#fff">${i + 1}</text><path d="M38,${y} h36" stroke="#9aa1ab" stroke-width="3.4" stroke-linecap="round"/>`).join('');
    if (id === 'json') h += `<text x="50" y="58" text-anchor="middle" font-size="30" font-weight="800" fill="#5a3fd6" font-family="ui-monospace,Menlo,monospace">{ }</text>` + L(70, 30);
    return box(h, null, '#f4f5f9');
  }
  function lenIcon(id) { const n = { s: 3, m: 6, l: 10 }[id] || 5; let h = `<rect x="18" y="8" width="64" height="84" rx="5" fill="#fff" stroke="#c9cfd8" stroke-width="2"/>`; for (let i = 0; i < n; i++) h += `<path d="M26,${18 + i * 7.4} h${i === n - 1 ? 24 : 48}" stroke="#5a3fd6" stroke-width="3" stroke-linecap="round"/>`; return box(h, null, '#f4f5f9'); }
  function ticon(kind, key) { if (kind === 'task') return box(TI[key] || '', null, '#f4f5f9'); if (kind === 'fmt') return fmtIcon(key); if (kind === 'len') return lenIcon(key); return ''; }
  /* ---------- カードの図 ---------- */
  const FS = 'font-family:inherit';
  const fb = (x, y, w, h, t, cls, sub) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" class="${cls || 'fx-b'}"/><text x="${x + w / 2}" y="${y + h / 2 + (sub ? -2 : 4.5)}" text-anchor="middle" class="fx-t" font-size="12.5" font-weight="700" style="${FS}">${t}</text>${sub ? `<text x="${x + w / 2}" y="${y + h / 2 + 13}" text-anchor="middle" class="fx-m" font-size="10.5" style="${FS}">${sub}</text>` : ''}`;
  const ar = (x1, y1, x2, y2) => { const a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI; return `<path d="M${x1},${y1} L${x2},${y2}" class="fx-l"/><path d="M0,0 L-7,-4 L-7,4 Z" class="fx-ah" transform="translate(${x2},${y2}) rotate(${r1(a)})"/>`; };
  const tx = (x, y, t, sz, cls, anc) => `<text x="${x}" y="${y}" text-anchor="${anc || 'middle'}" class="${cls || 'fx-t'}" font-size="${sz || 12}" style="${FS}">${t}</text>`;
  const FIG = {
    ml: () => { let h = ''; const L = [[40, [50, 90, 130]], [120, [35, 70, 105, 140]], [200, [35, 70, 105, 140]], [280, [70, 110]]]; for (let i = 0; i < 3; i++) L[i][1].forEach(y1 => L[i + 1][1].forEach(y2 => h += `<path d="M${L[i][0]},${y1} L${L[i + 1][0]},${y2}" class="fx-l2"/>`)); L.forEach(([x, ys], i) => ys.forEach(y => h += `<circle cx="${x}" cy="${y}" r="9" class="${i === 0 || i === 3 ? 'fx-a' : 'fx-b'}"/>`)); return h + tx(40, 162, '入力') + tx(160, 162, '隠れ層（重ねると深層学習）') + tx(280, 162, '出力'); },
    llm: () => tx(16, 30, '今日は　天気が　…', 15, 'fx-t', 'start') + tx(16, 52, '次に来るトークンの確率（例）', 11, 'fx-m', 'start') + [['いい', 62], ['悪い', 18], ['雨', 9], ['その他', 11]].map(([w, p], i) => `<text x="78" y="${78 + i * 22}" text-anchor="end" class="fx-t" font-size="12.5" style="${FS}">${w}</text><rect x="86" y="${66 + i * 22}" width="${p * 3}" height="15" rx="4" class="${i ? 'fx-bar2' : 'fx-bar'}"/><text x="${92 + p * 3}" y="${78 + i * 22}" class="fx-m" font-size="11" style="${FS}">${p}%</text>`).join(''),
    token: () => { const ts = ['生成', 'AI', 'は', '便利', 'です', '。']; let x = 18, h = tx(16, 34, '「生成AIは便利です。」', 14, 'fx-t', 'start'); ts.forEach(t => { const w = 18 + t.length * 13; h += `<rect x="${x}" y="54" width="${w}" height="32" rx="6" class="fx-a"/>` + tx(x + w / 2, 75, t, 13); x += w + 6; }); return h + tx(16, 116, 'トークンに分けて扱う（区切り方はモデルでちがう・図は例）', 10.5, 'fx-m', 'start') + tx(16, 140, '料金と「一度に読める量」は、トークンの数で決まる', 11, 'fx-m', 'start'); },
    transformer: () => { const ws = [['動物', 26], ['は', 54], ['通り', 80], ['を', 106], ['渡らなかった。', 160], ['それ', 222], ['は', 248], ['疲れていた', 288]]; let h = ''; ws.forEach(([w, x]) => h += tx(x, 120, w, 11.5)); h += `<path d="M222,106 Q124,24 26,106" class="fx-att" stroke-width="5"/><path d="M222,106 Q152,56 80,106" class="fx-att" stroke-width="1.6"/>`; return h + tx(160, 150, '「それ」は「動物」を強く見る（自己注意）', 11.5, 'fx-m') + tx(160, 24, '線の太さ＝関係の強さ（例）', 11, 'fx-m'); },
    context: () => `<rect x="20" y="22" width="280" height="110" rx="10" class="fx-a"/>` + tx(160, 16, 'コンテキストウィンドウ（作業の机）', 11.5, 'fx-m') + fb(34, 34, 80, 40, '指示', 'fx-b') + fb(122, 34, 80, 40, '資料', 'fx-b') + fb(210, 34, 76, 40, '会話', 'fx-b') + fb(34, 84, 252, 38, 'モデルの答え', 'fx-b') + `<rect x="230" y="138" width="80" height="26" rx="6" class="fx-b" opacity=".45"/>` + tx(270, 156, '古い会話', 11, 'fx-m') + tx(120, 156, 'あふれた分は使われない →', 11, 'fx-m'),
    temp: () => { const b = (x0, ps, lab) => ps.map((p, i) => `<rect x="${x0 + i * 26}" y="${130 - p}" width="20" height="${p}" rx="3" class="${i ? 'fx-bar2' : 'fx-bar'}"/>`).join('') + tx(x0 + 48, 152, lab, 12); return b(30, [90, 18, 10, 6], '温度が低い') + b(190, [40, 32, 28, 22], '温度が高い') + tx(160, 22, '答えの候補の選ばれやすさ（例）', 11, 'fx-m'); },
    emb: () => { let h = `<path d="M30,140 L300,140 M30,140 L30,20" class="fx-l2"/>`; [['犬', 70, 50], ['猫', 92, 64], ['うさぎ', 66, 78], ['車', 230, 104], ['電車', 258, 86], ['バス', 236, 122]].forEach(([w, x, y]) => h += `<circle cx="${x}" cy="${y}" r="5" class="fx-dot"/>` + tx(x + 8, y + 4, w, 12, 'fx-t', 'start')); return h + `<path d="M100,70 L222,100" class="fx-l" stroke-dasharray="4 4"/>` + tx(160, 160, '意味が近いものは、数の空間で近くに並ぶ', 11.5, 'fx-m'); },
    diffusion: () => { let h = ''; [0, 1, 2, 3].forEach(i => { const x = 18 + i * 76; h += `<rect x="${x}" y="30" width="62" height="62" rx="6" class="fx-b"/>`; for (let j = 0; j < 40 - i * 13; j++) h += `<rect x="${x + 4 + ((j * 37 + i * 11) % 54)}" y="${34 + ((j * 23 + i * 7) % 54)}" width="4" height="4" class="fx-noise"/>`; if (i >= 2) h += `<path d="M${x + 8},${86} L${x + 26},${60} L${x + 38},${74} L${x + 46},${66} L${x + 56},${86} Z" class="fx-mt" opacity="${i === 2 ? .5 : 1}"/><circle cx="${x + 46}" cy="${46}" r="7" class="fx-sun" opacity="${i === 2 ? .5 : 1}"/>`; if (i < 3) h += ar(x + 64, 61, x + 74, 61); }); return h + tx(160, 122, 'ノイズを少しずつ取りのぞいて、画像にする', 12) + tx(160, 144, '（学習では逆に、画像にノイズを足していく）', 11, 'fx-m'); },
    rag: () => fb(8, 20, 74, 40, '質問') + ar(82, 40, 100, 40) + fb(100, 20, 100, 40, '社内の資料を検索') + ar(200, 40, 218, 40) + fb(218, 20, 94, 40, '関係する部分') + ar(265, 60, 265, 84) + fb(160, 86, 150, 44, 'プロンプトに入れて', 'fx-a', 'LLM が答える') + ar(160, 108, 128, 108) + fb(14, 88, 114, 40, '答え（出典つき）', 'fx-a'),
    agent: () => fb(8, 14, 72, 32, '目標') + ar(80, 34, 126, 64) + `<circle cx="160" cy="96" r="40" class="fx-ring"/>` + tx(160, 48, '考える', 12.5) + tx(206, 100, '道具を使う', 12.5, 'fx-t', 'start') + tx(160, 154, '結果を見る', 12.5) + tx(114, 100, 'くり返す', 12.5, 'fx-t', 'end') + ar(196, 124, 248, 140) + fb(250, 128, 64, 30, '完了', 'fx-a'),
    mcp: () => fb(10, 50, 104, 64, 'AI のアプリ', 'fx-a', '（ホスト）') + [['ファイル', 14], ['データベース', 62], ['業務のシステム', 110]].map(([t, y]) => ar(114, 82, 192, y + 18) + fb(194, y, 120, 36, t, 'fx-b')).join('') + tx(152, 160, 'MCP の決まりでつなぐ（サーバ）', 11.5, 'fx-m'),
    a2a: () => fb(14, 46, 96, 52, 'エージェント A', 'fx-a') + fb(210, 46, 96, 52, 'エージェント B', 'fx-a') + `<path d="M112,62 L208,62" class="fx-l"/><path d="M208,82 L112,82" class="fx-l"/>` + tx(160, 56, '仕事を頼む', 11, 'fx-m') + tx(160, 98, '結果を返す', 11, 'fx-m') + fb(20, 124, 84, 32, '道具（MCP）') + fb(216, 124, 84, 32, '道具（MCP）') + `<path d="M62,98 L62,124 M258,98 L258,124" class="fx-l2"/>` + tx(160, 22, 'A2A：エージェントどうし', 12, 'fx-t'),
    chain: () => fb(8, 50, 88, 48, '下書き', 'fx-b', '1回め') + ar(96, 74, 114, 74) + fb(114, 50, 92, 48, '見直し', 'fx-b', '基準で点検') + ar(206, 74, 224, 74) + fb(224, 50, 88, 48, '直す', 'fx-a', '3回め') + tx(160, 130, '段ごとに結果を確かめられる', 11.5, 'fx-m') + tx(160, 28, 'プロンプトの連鎖（自己修正）', 12),
    cot: () => fb(8, 60, 74, 40, '問題') + ar(82, 80, 98, 80) + [0, 1, 2].map(i => fb(100 + i * 50, 52 + (i % 2) * 8, 44, 40, `${i + 1}`, 'fx-b')).join('') + ar(250, 80, 262, 80) + fb(262, 60, 54, 40, '答え', 'fx-a') + tx(170, 34, '答えの前に、考える手順を進める', 11.5, 'fx-m') + tx(175, 126, '考える手順', 11, 'fx-m'),
    struct: () => `<rect x="10" y="24" width="130" height="110" rx="8" class="fx-b"/>` + tx(20, 48, '7月3日 佐藤さん', 11, 'fx-t', 'start') + tx(20, 68, 'が研修の資料を', 11, 'fx-t', 'start') + tx(20, 88, '7月10日までに', 11, 'fx-t', 'start') + tx(20, 108, '作る、と決まった', 11, 'fx-t', 'start') + ar(142, 78, 166, 78) + `<rect x="168" y="24" width="144" height="110" rx="8" class="fx-a"/>` + [['日付', '7/3'], ['担当', '佐藤'], ['内容', '研修の資料'], ['期限', '7/10']].map(([k, v], i) => tx(180, 50 + i * 24, k, 11, 'fx-m', 'start') + tx(222, 50 + i * 24, v, 12, 'fx-t', 'start')).join('') + tx(160, 156, '自由な文 → 決まった形（表・JSON）。値は確かめる', 11, 'fx-m'),
    c2pa: () => `<rect x="16" y="20" width="120" height="120" rx="8" class="fx-b"/><path d="M24,132 L60,80 L84,108 L100,92 L128,132 Z" class="fx-mt"/><circle cx="104" cy="50" r="12" class="fx-sun"/>` + `<rect x="152" y="20" width="160" height="120" rx="8" class="fx-a"/>` + tx(164, 44, 'Content Credentials', 12, 'fx-t', 'start') + tx(164, 68, '作成：AI で生成', 11.5, 'fx-t', 'start') + tx(164, 90, '編集：明るさを調整', 11.5, 'fx-t', 'start') + tx(164, 112, '署名：確かめた ✓', 11.5, 'fx-t', 'start') + tx(160, 160, '画像の「成分表示」。対応しない道具で直すと確かめに失敗', 10.5, 'fx-m'),
    guard: () => fb(4, 40, 58, 40, '入力') + ar(62, 60, 76, 60) + fb(76, 36, 56, 48, '見張り', 'fx-warn') + ar(132, 60, 146, 60) + fb(146, 36, 80, 48, 'エージェント', 'fx-a') + ar(226, 60, 238, 60) + fb(238, 36, 56, 48, '見張り', 'fx-warn') + ar(294, 60, 306, 60) + `<rect x="20" y="110" width="280" height="40" rx="8" class="fx-b"/>` + tx(160, 135, '記録（トレース）：何をしたか・どの道具を呼んだか', 11.5) + `<path d="M186,84 L186,110" class="fx-l2"/>`,
    infer: () => tx(80, 22, '学習（作るとき）', 12.5) + fb(10, 34, 64, 40, 'データ') + ar(74, 54, 92, 54) + fb(92, 34, 64, 40, 'モデル', 'fx-a') + tx(80, 96, '計算と電力がとても多い', 11, 'fx-m') + tx(240, 22, '推論（使うとき）', 12.5) + fb(170, 34, 44, 40, '質問') + ar(214, 54, 226, 54) + fb(226, 34, 44, 40, 'モデル', 'fx-a') + ar(270, 54, 280, 54) + fb(280, 34, 36, 40, '答え') + tx(240, 96, '質問のたびに動く', 11, 'fx-m') + tx(160, 140, 'ふだんチャットで使っているのは「推論」', 12),
    deepres: () => fb(6, 50, 66, 44, '質問') + ar(72, 72, 86, 72) + fb(86, 50, 74, 44, 'プラン', 'fx-b', '直せる') + ar(160, 72, 174, 72) + [0, 1, 2].map(i => `<rect x="${176 + i * 8}" y="${44 + i * 8}" width="54" height="38" rx="6" class="fx-b"/>`).join('') + tx(218, 80, '検索・読む', 11) + ar(246, 72, 258, 72) + fb(258, 50, 58, 44, 'レポート', 'fx-a') + tx(160, 134, '出典を開いて、書いてあることを確かめる', 11.5, 'fx-m'),
    costopt: () => `<rect x="14" y="40" width="190" height="40" rx="6" class="fx-a"/>` + tx(109, 65, '変わらない部分（指示・資料）', 12) + `<rect x="208" y="40" width="98" height="40" rx="6" class="fx-b"/>` + tx(257, 65, '毎回の質問', 12) + tx(109, 102, '→ キャッシュで使い回す', 11.5, 'fx-m') + tx(257, 102, '→ 毎回処理', 11.5, 'fx-m') + tx(160, 26, 'プロンプトの並べ方', 12) + tx(160, 140, '急がない大量の処理は、まとめてバッチで', 11.5, 'fx-m'),
    history: () => `<path d="M14,130 L306,130" class="fx-l2"/><path d="M14,128 C34,128 44,70 64,70 C84,70 92,124 108,124 C124,124 132,60 152,60 C172,60 180,122 196,122 C214,122 236,34 270,26 L306,20" class="fx-l" stroke-width="2.4"/>` + tx(64, 58, '第1次', 12) + tx(64, 44, '推論・探索', 10.5, 'fx-m') + tx(152, 48, '第2次', 12) + tx(152, 34, '知識・ルール', 10.5, 'fx-m') + tx(262, 94, '第3次', 12) + tx(262, 108, '機械学習・深層学習', 10.5, 'fx-m') + tx(262, 122, '生成 AI', 10.5, 'fx-m') + tx(108, 114, '冬', 11, 'fx-m') + tx(196, 112, '冬', 11, 'fx-m') + tx(64, 148, '1950年代後半〜', 10.5, 'fx-m') + tx(152, 148, '1980年代', 10.5, 'fx-m') + tx(262, 148, '2000年代〜', 10.5, 'fx-m') + tx(160, 166, '期待が実現できる範囲を上回ると、ブームは終わってきた', 10, 'fx-m'),
    mltypes: () => fb(6, 26, 98, 56, '教師あり', 'fx-a', '正解つきの例') + fb(111, 26, 98, 56, '教師なし', 'fx-b', '正解なし') + fb(216, 26, 98, 56, '強化学習', 'fx-b', '行動と報酬') + tx(55, 104, '回帰（数）', 11.5) + tx(55, 122, '分類（種類）', 11.5) + tx(160, 104, 'クラスタリング', 11.5) + tx(160, 122, '似たものをまとめる', 10.5, 'fx-m') + tx(265, 104, '方策を学ぶ', 11.5) + tx(265, 122, 'AlphaGo・ロボット', 10.5, 'fx-m') + tx(160, 154, '生成 AI は、正解なしで学んだあと仕上げることも', 10.5, 'fx-m'),
    metrics: () => tx(118, 20, '予測：陽性', 11, 'fx-m') + tx(198, 20, '予測：陰性', 11, 'fx-m') + tx(8, 56, '実際：陽性', 10.5, 'fx-m', 'start') + tx(8, 106, '実際：陰性', 10.5, 'fx-m', 'start') + `<rect x="80" y="28" width="76" height="46" rx="6" class="fx-a"/><rect x="160" y="28" width="76" height="46" rx="6" class="fx-warn"/><rect x="80" y="78" width="76" height="46" rx="6" class="fx-warn"/><rect x="160" y="78" width="76" height="46" rx="6" class="fx-b"/>` + tx(118, 50, 'TP', 13) + tx(118, 66, '当たり', 10, 'fx-m') + tx(198, 50, 'FN', 13) + tx(198, 66, '見逃し', 10, 'fx-m') + tx(118, 100, 'FP', 13) + tx(118, 116, '誤検知', 10, 'fx-m') + tx(198, 100, 'TN', 13) + tx(198, 116, '当たり', 10, 'fx-m') + tx(278, 46, '再現率', 11.5) + tx(278, 62, 'TP÷(TP+FN)', 10, 'fx-m') + tx(278, 96, '適合率', 11.5) + tx(278, 112, 'TP÷(TP+FP)', 10, 'fx-m') + tx(160, 148, '正解率は、陽性が少ないデータではまどわしやすい', 10.5, 'fx-m'),
    overfit: () => `<path d="M30,140 L304,140 M30,140 L30,22" class="fx-l2"/>` + tx(36, 16, '損失（まちがいの大きさ）', 10.5, 'fx-m', 'start') + tx(304, 156, '学習の回数（エポック）', 10.5, 'fx-m', 'end') + `<path d="M34,30 C70,70 110,100 150,110 C200,121 260,128 300,131" class="fx-l" stroke-width="2.2"/><path d="M34,34 C70,72 110,98 150,102 C200,104 250,86 300,64" class="fx-att" stroke-width="2.4"/><path d="M150,40 L150,140" class="fx-l2" stroke-dasharray="4 4"/>` + tx(150, 34, '検証が最小 → ここで止める', 10.5, 'fx-t') + tx(300, 124, '訓練', 11, 'fx-t', 'end') + tx(300, 56, '検証', 11, 'fx-t', 'end') + tx(236, 112, '過学習', 11, 'fx-m'),
    split: () => `<rect x="14" y="40" width="200" height="40" rx="6" class="fx-a"/><rect x="216" y="40" width="44" height="40" rx="6" class="fx-b"/><rect x="262" y="40" width="44" height="40" rx="6" class="fx-warn"/>` + tx(114, 65, '訓練', 13) + tx(238, 65, '検証', 12) + tx(284, 65, 'テスト', 11) + tx(114, 102, '学ぶ', 11, 'fx-m') + tx(238, 100, '比べて', 10.5, 'fx-m') + tx(238, 114, '直す', 10.5, 'fx-m') + tx(284, 100, '最後に', 10.5, 'fx-m') + tx(284, 114, '1回', 10.5, 'fx-m') + tx(160, 24, 'データを3つに分ける（割合は例）', 11, 'fx-m') + tx(160, 148, 'テストで何度も調整すると、結果が当てにならない', 10.5, 'fx-m'),
    gd: () => `<path d="M24,30 C80,150 240,150 296,30" class="fx-l" stroke-width="2.2"/>` + [[35, 50, 6], [53, 73, 5.5], [74, 92, 5], [97, 106, 4.5], [118, 114, 4], [137, 118, 3.6]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" class="fx-dot"/>`).join('') + `<path d="M35,50 L283,53 L27,35" class="fx-l2" stroke-dasharray="4 3"/><circle cx="283" cy="53" r="4.5" class="fx-noise"/><circle cx="27" cy="35" r="4" class="fx-noise"/>` + tx(46, 44, '今の重み', 10.5, 'fx-t', 'start') + tx(160, 140, '損失がいちばん小さい所', 10.5, 'fx-m') + tx(300, 22, '学習率が大きすぎると、はねて下りられない', 10, 'fx-m', 'end') + tx(160, 160, '傾きをたよりに、少しずつ下る（勾配降下法）', 10.5, 'fx-m'),
    stats: () => { const X = v => 30 + v * 26; let h = `<path d="M30,104 L290,104" class="fx-l2"/>` + [0, 5, 10].map(v => tx(X(v), 120, String(v), 10.5, 'fx-m')).join(''); [[1, 1], [2, 1], [8, 3], [9, 4], [10, 1]].forEach(([v, n]) => { for (let i = 0; i < n; i++) h += `<circle cx="${X(v)}" cy="${96 - i * 12}" r="5" class="fx-dot"/>`; }); h += `<path d="M${X(7.3)},28 L${X(7.3)},104" class="fx-l2" stroke-dasharray="4 3"/><path d="M${X(8.5)},16 L${X(8.5)},104" class="fx-att" stroke-width="1.8"/>` + tx(X(7.3) - 6, 36, '平均 7.3', 11, 'fx-t', 'end') + tx(X(8.5) - 4, 22, '中央値 8.5', 11, 'fx-t', 'end') + tx(160, 146, '低い点が2つあると、平均は中央値より下がる', 10.5, 'fx-m') + tx(160, 162, '（10人の満足度・10点満点の例）', 10, 'fx-m'); return h; },
    agenteval: () => { let h = tx(16, 18, '1回の成功率が 75% のとき', 11.5, 'fx-t', 'start') + `<rect x="16" y="28" width="12" height="10" rx="2" class="fx-bar2"/>` + tx(32, 37, 'pass@k（1回でも成功）', 10.5, 'fx-m', 'start') + `<rect x="176" y="28" width="12" height="10" rx="2" class="fx-bar"/>` + tx(192, 37, 'pass^k（毎回成功）', 10.5, 'fx-m', 'start'); [[1, 75, 75], [2, 94, 56], [3, 98, 42]].forEach(([k, a, b], i) => { const x = 58 + i * 86, ha = a * 0.72, hb = b * 0.72; h += `<rect x="${x}" y="${136 - ha}" width="28" height="${ha}" rx="3" class="fx-bar2"/><rect x="${x + 32}" y="${136 - hb}" width="28" height="${hb}" rx="3" class="fx-bar"/>` + tx(x + 14, 131 - ha, a + '%', 10, 'fx-m') + tx(x + 46, 131 - hb, b + '%', 10, 'fx-m') + tx(x + 30, 154, 'k＝' + k + '回', 11); }); return h; },
    aiproj: () => { const st = [['データ', 8, 24], ['準備', 86, 24], ['学習', 164, 24], ['評価', 242, 24], ['検証', 242, 96], ['提供', 164, 96], ['監視', 86, 96]]; let h = st.map(([t, x, y], i) => fb(x, y, 70, 36, t, i === 6 ? 'fx-warn' : i === 2 ? 'fx-a' : 'fx-b')).join(''); h += ar(78, 42, 86, 42) + ar(156, 42, 164, 42) + ar(234, 42, 242, 42) + ar(277, 60, 277, 96) + ar(242, 114, 234, 114) + ar(164, 114, 156, 114) + ar(86, 114, 78, 114) + `<path d="M43,96 L43,60" class="fx-l"/><path d="M0,0 L-7,-4 L-7,4 Z" class="fx-ah" transform="translate(43,60) rotate(-90)"/>`; h += fb(8, 96, 70, 36, '学び直す', 'fx-b') + tx(160, 156, 'データが変われば、監視から学び直しへもどる', 10.5, 'fx-m'); return h; },
  };
  FIG.nn = FIG.ml; FIG.mlops = FIG.aiproj;
  function fig(id) { const f = FIG[id]; return f ? `<svg class="fx" viewBox="0 0 320 170" role="img" aria-label="図">${f()}</svg>` : ''; }
  function preset(p) { return scene(p.s, p.f || {}, { ratio: [4, 3] }); }
  return { scene, thumb, vthumb, vscene, ticon, fig, preset, spec };
})();
