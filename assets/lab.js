/* KISA 핀테크 API 연구실 — 공통 도구 (외부 라이브러리 없음) */
(function () {
  'use strict';
  var CREW = {
    doctor: { name: '박사', img: 'doctor' },
    haru: { name: '조수 하루', img: 'haru' },
    jupanbot: { name: '주판봇', img: 'jupanbot' },
    fruitfly: { name: '초파리 연구원', img: 'fruitfly' }
  };
  var FACE = { happy: 'E01', explain: 'E07', think: 'E09', cheer: 'E12', calm: 'E13' };
  var ROOT = document.currentScript.src.replace(/lab\.js.*$/, '');

  function el(t, c, txt) { var e = document.createElement(t); if (c) e.className = c; if (txt != null) e.textContent = txt; return e; }
  function face(who, f) { return ROOT + 'chars/' + CREW[who].img + '_' + (FACE[f] || 'E13') + '.webp'; }

  /* <div class="talk" data-talk='[["doctor","explain","..."], ...]'></div> 를 말풍선으로 바꾼다 */
  function talks() {
    document.querySelectorAll('[data-talk]').forEach(function (box) {
      var lines = JSON.parse(box.getAttribute('data-talk'));
      box.removeAttribute('data-talk');
      lines.forEach(function (l) {
        var s = el('div', 'say'), im = el('img'); im.src = face(l[0], l[1]); im.alt = CREW[l[0]].name; im.loading = 'lazy';
        var b = el('div', 'bub'); b.appendChild(el('b', '', CREW[l[0]].name)); b.appendChild(document.createTextNode(l[2]));
        s.appendChild(im); s.appendChild(b); box.appendChild(s);
      });
    });
    document.querySelectorAll('img[data-crew]').forEach(function (im) {
      var p = im.getAttribute('data-crew').split(':'); im.src = face(p[0], p[1]); im.alt = im.alt || CREW[p[0]].name;
    });
  }

  /* 확인 퀴즈: <div class="q" data-answer="1"><p>질문</p><button>보기</button>…<p class="ex" hidden>해설</p></div> */
  function quiz() {
    document.querySelectorAll('.quiz .q').forEach(function (q) {
      var ans = +q.getAttribute('data-answer'), bs = q.querySelectorAll('button'), ex = q.querySelector('.ex');
      bs.forEach(function (b, i) {
        b.type = 'button';
        b.addEventListener('click', function () {
          bs.forEach(function (x) { x.classList.remove('right', 'wrong'); });
          b.classList.add(i === ans ? 'right' : 'wrong');
          if (ex) { ex.hidden = false; ex.firstChild && (ex.dataset.v = i === ans ? '1' : '0'); }
        });
      });
    });
  }

  function getJSON(u) { return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status + ' ' + u); return r.json(); }); }

  /* 선 그래프(SVG). pts: [{x:라벨, y:값}], marks: 표시할 x 라벨 목록 */
  function lineChart(pts, opt) {
    opt = opt || {};
    var W = 720, H = 240, P = 36, ys = pts.map(function (p) { return p.y; });
    var lo = Math.min.apply(null, ys), hi = Math.max.apply(null, ys); if (hi === lo) { hi += 1; lo -= 1; }
    var pad = (hi - lo) * 0.08; lo -= pad; hi += pad;
    function X(i) { return P + (W - 2 * P) * (pts.length === 1 ? 0.5 : i / (pts.length - 1)); }
    function Y(v) { return H - P + (P * 2 - H) * (v - lo) / (hi - lo); }
    var d = pts.map(function (p, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(p.y).toFixed(1); }).join('');
    var s = '<svg class="chart" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + (opt.label || '그래프') + '">';
    [lo + (hi - lo) * 0.1, (lo + hi) / 2, hi - (hi - lo) * 0.1].forEach(function (v) {
      s += '<line x1="' + P + '" x2="' + (W - P) + '" y1="' + Y(v) + '" y2="' + Y(v) + '" stroke="#e3e7ef"/>' +
        '<text x="' + (P - 4) + '" y="' + (Y(v) + 4) + '" font-size="11" text-anchor="end" fill="#566078">' + fmt(v) + '</text>';
    });
    (opt.marks || []).forEach(function (m) {
      var i = pts.findIndex(function (p) { return p.x === m.x; }); if (i < 0) return;
      s += '<line x1="' + X(i) + '" x2="' + X(i) + '" y1="' + P / 2 + '" y2="' + (H - P) + '" stroke="#c0392b" stroke-dasharray="4 3"/>' +
        '<text x="' + X(i) + '" y="' + (P / 2 - 2) + '" font-size="11" text-anchor="middle" fill="#c0392b">' + m.label + '</text>';
    });
    s += '<path d="' + d + '" fill="none" stroke="' + (opt.color || '#2f5f9e') + '" stroke-width="2.2"/>';
    s += '<text x="' + P + '" y="' + (H - 10) + '" font-size="11" fill="#566078">' + pts[0].x + '</text>' +
      '<text x="' + (W - P) + '" y="' + (H - 10) + '" font-size="11" text-anchor="end" fill="#566078">' + pts[pts.length - 1].x + '</text>';
    return s + '</svg>';
  }
  function fmt(v) { var a = Math.abs(v); return a >= 1e4 ? Math.round(v).toLocaleString('ko-KR') : a >= 100 ? v.toFixed(0) : v.toFixed(2); }

  window.Lab = { el: el, face: face, getJSON: getJSON, lineChart: lineChart, fmt: fmt };
  document.addEventListener('DOMContentLoaded', function () { talks(); quiz(); });
})();
