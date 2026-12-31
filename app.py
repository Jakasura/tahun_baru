import base64
import json
from pathlib import Path

import streamlit as st

# ===== GANTI BAGIAN INI =====
NAMA = "Sayangku, cintaku, duniaku, rejekiku, babyyy"
DARI = "Aku"
PESAN = """Happy New Year, sayangku ❤️
Terima kasih sudah menjadi bagian dari perjalanan hidupku tahun ini. I hope this new year brings you more happiness, peace, good health, and everything beautiful that you deserve.

Aku nggak tahu apa saja yang akan kita hadapi ke depannya, but I hope we can go through it together. Laugh together, grow together, learn from each other, and be there for one another, even on the difficult days.

I don't promise that everything will always be perfect, but I promise to keep choosing you, understanding you, and loving you sincerely.

Semoga tahun ini menjadi awal dari banyak cerita indah yang bisa kita kenang bersama.

I love you, sayangku. Here's to another year, and hopefully many more years with you. ❤️"""
TAWARAN = """I'll love you now, just as I loved you before, and I'll keep loving you until my very last day.

It's not a temporary promise. It's a lifetime guarantee.

And I won't let time, distance, difficult days, or even the messiest moments make me forget what you mean to me.

I'll remind myself every single day, if I have to. I'll put it on my calendar, write it on every page, and find a thousand little ways to remember that loving you is something I choose, every day.

I want to be your certainty in a world full of uncertainties. The person you never have to question, the heart you never have to doubt, and the home you can always come back to.

That's my final offer, my love.

No negotiations, no expiration date, no hidden conditions.

Because honestly, I have nothing more valuable to offer than a lifetime of loving you, sincerely and wholeheartedly.

Aku sayang banget sama kamu, sayang. Lebih dari yang bisa aku ucapkan, dan rasanya terus bertambah setiap hari 🥰❤️

I love you a thousand, thousand times, sayangku, cintaku, duniaku, rejekiku. Dan kalau seribu kali masih belum cukup, aku akan terus mengulanginya seumur hidupku 💖"""
# ============================

st.set_page_config(page_title="Happy New Year sayangku cintaku ❤️", page_icon="❤️")
st.markdown("""<style>
:root {color-scheme: only light;}
.stApp {background: #c9607a !important;}
header, footer {visibility: hidden;}
.block-container {padding: 0;}
.stApp iframe {position: fixed; inset: 0; width: 100vw; height: 100vh; height: 100dvh; border: 0; z-index: 999999;}
</style>""", unsafe_allow_html=True)

HALAMAN = """<!doctype html>
<meta charset="utf-8">
<meta name="color-scheme" content="only light">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Lora&display=swap" rel="stylesheet">
<style>
:root {color-scheme: only light;}
* {box-sizing: border-box; margin: 0;}
html {scroll-behavior: smooth; scrollbar-width: thin; scrollbar-color: #ffd9c7 #c9607a;
  overscroll-behavior: none; background: #c9607a;}
body {min-height: 100vh; min-height: 100dvh; padding: 16px 0; overflow-x: hidden; display: grid; place-items: center;
  background: radial-gradient(circle at 50% 30%, #f6a5b0, #c9607a 75%);
  font-family: Lora, Georgia, serif; color: #8a3149;}
.anggrek {position: absolute; width: clamp(110px, 30vw, 220px); aspect-ratio: 1; pointer-events: none;
  background: url(__ANGGREK__) no-repeat left top / contain;}
.layar {position: fixed;}
.kartu {width: 130px;}
.ki {left: -8px;} .ka {right: -8px; transform: scaleX(-1);}
.a {top: -8px;} .b {bottom: -8px; transform: scaleY(-1);}
.ka.b {transform: scale(-1);}
canvas {position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none;}
h1, h2 {font-family: 'Dancing Script', cursive;}

#amplop {position: relative; width: min(320px, 86vw); height: 210px; border: 0;
  background: #ffd3cc; border-radius: 10px; cursor: pointer; perspective: 800px;
  box-shadow: 0 18px 40px #0006; animation: goyang 2.4s ease-in-out infinite;}
#amplop i {position: absolute; inset: 0;}
.depan {background: #fbb4b4; z-index: 2;
  clip-path: polygon(0 0, 50% 55%, 100% 0, 100% 100%, 0 100%);}
.tutup {background: #f59aa3; z-index: 3; transform-origin: top; transition: transform .7s;
  clip-path: polygon(0 0, 100% 0, 50% 60%);}
.segel {position: absolute; top: 96px; left: 50%; translate: -50%; z-index: 4;
  font-size: 46px; transition: opacity .3s;}
.kertas {position: absolute; left: 6%; right: 6%; top: 14px; height: 180px; z-index: 1;
  background: #fff7f2; border-radius: 6px; transition: transform .7s .6s;}
.buka .tutup {transform: rotateX(180deg); z-index: 0;}
.buka .segel {opacity: 0;}
.buka .kertas {transform: translateY(-110px);}
.buka {animation: none !important;}

#amplop, #surat, #offer {display: none;}
#surat, #offer { position: relative; width: min(440px, 90vw); margin: 20px 0; text-align: center; padding: 105px 28px; background: #fff7f2;
  border: 10px double #e58a95; border-radius: 18px;
  outline: 4px solid #ffd9c7; outline-offset: 4px; animation: muncul .8s both;}
#tanya {position: relative; text-align: center; color: #fff; padding: 20px;}
#tanya h1 {font-size: 2.4rem; margin-bottom: 30px;}
.tombol {font: inherit; border: 0; border-radius: 99px; padding: 12px 24px; margin: 8px;
  background: #e56b80; color: #fff; cursor: pointer; transition: .25s;}
#tidak {background: #fff1ea; color: #8a3149;}
#offer h1 {font-size: 2.1rem;}
#offer p {white-space: pre-line; line-height: 1.9; margin-top: 18px;}
#surat h1 {font-size: 2.3rem; line-height: 1.25;}
#surat p {white-space: pre-line; line-height: 1.9; margin: 20px 0;}
#surat h2 {font-size: 1.6rem;}
.baris {display: block; min-height: 1em; opacity: 0; transform: translateY(24px);
  transition: opacity .8s, transform .8s;}
.baris.tampil {opacity: 1; transform: none;}
#surat p, #offer p {white-space: normal;}
#offer h1 {min-height: 1.4em;}
#offer h1.ketik::after {content: '|'; animation: kedip .7s steps(1) infinite;}
@keyframes kedip {50% {opacity: 0;}}
#bisu {position: fixed; top: 12px; right: 12px; z-index: 5; display: none;}
/* hiasan amplop */
#amplop {outline: 2px solid #e8c27a; outline-offset: 5px;}
#amplop svg {position: absolute; inset: 0; width: 100%; height: 100%; fill: none;
  stroke: #d9a94f; stroke-width: 3; vector-effect: non-scaling-stroke;}
#amplop .depan {background: radial-gradient(#fff6 2px, transparent 2.5px) 0 0 / 18px 18px,
  linear-gradient(160deg, #fcc4c4, #f49aa8);}
#amplop .tutup {background: radial-gradient(#fff5 2px, transparent 2.5px) 0 0 / 18px 18px,
  linear-gradient(#e9748a, #f7a9b0);}
.segel {width: 60px; height: 60px; display: grid; place-items: center; font-size: 28px;
  border-radius: 50%; background: radial-gradient(circle at 35% 30%, #d4536e, #8f1f3d);
  border: 4px solid #a82c4b; box-shadow: 0 4px 8px #0005, inset 0 0 0 2px #e8c27a;
  animation: denyut 1.4s ease-in-out infinite;}
.untuk {position: absolute; bottom: 14px; left: 0; right: 0; text-align: center;
  font: 700 1.35rem 'Dancing Script', cursive; font-style: normal; color: #7a2239;}
@keyframes denyut {50% {scale: 1.12;}}
@keyframes goyang {50% {transform: translateY(-10px) rotate(-1.5deg);}}
@keyframes muncul {from {opacity: 0; transform: scale(.7) translateY(60px);}}
</style>

<canvas id="langit"></canvas>
<audio id="lagu" loop src="__LAGU__"></audio>
<button class="tombol" id="bisu" aria-label="Musik">🔊</button>
<div id="tanya">
  <h1>Sayaang, izinkan aku bawa kamu ke tahun 2027 yaa?</h1>
  <button class="tombol" id="mau">mauuuu</button>
  <button class="tombol" id="tidak">hmmm ngga tau</button>
</div>
<button id="amplop" aria-label="Buka amplop">
  <i class="kertas"></i>
  <i class="depan"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path vector-effect="non-scaling-stroke" d="M0 100 L42 49 M100 100 L58 49 M0 0 L50 55 L100 0"/></svg><span class="untuk">untuk sayangku ♡</span></i>
  <i class="tutup"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path vector-effect="non-scaling-stroke" d="M0 0 L50 60 L100 0"/></svg></i>
  <span class="segel">💌</span>
</button>
<div id="surat">
  <h1 id="nama"></h1>
  <p id="pesan"></p>
  <h2>Dari <span id="dari"></span> 💕</h2>
  <button class="tombol" id="lanjut">here's my offer</button>
</div>
<div id="offer">
  <h1>Here's the offer.</h1>
  <p id="tawaran"></p>
</div>

<script>
// anggrek di empat sudut: layar (pertanyaan & amplop) dan bingkai surat
const pasang = (induk, kelas) => ['ki a', 'ka a', 'ki b', 'ka b'].forEach(p =>
  induk.insertAdjacentHTML('beforeend', `<div class="anggrek ${kelas} ${p}"></div>`));
pasang(document.body, 'layar');
document.querySelectorAll('#surat, #offer').forEach(k => pasang(k, 'kartu'));

const data = __DATA__;
for (const k in data) document.getElementById(k).textContent = data[k];

const amati = new IntersectionObserver(daftar => daftar.filter(d => d.isIntersecting).forEach((d, i) => {
  d.target.style.transitionDelay = i * .12 + 's';
  d.target.classList.add('tampil');
  amati.unobserve(d.target);
}), {threshold: .2});
for (const id of ['pesan', 'tawaran']) {
  const p = document.getElementById(id);
  p.replaceChildren(...data[id].split('\\n').map(t => {
    const b = document.createElement('span');
    b.className = 'baris'; b.textContent = t; amati.observe(b);
    return b;
  }));
}

const c = document.getElementById('langit'), x = c.getContext('2d');
let percik = [];
function ukur() { c.width = innerWidth; c.height = innerHeight; }
ukur(); addEventListener('resize', ukur);

function ledak() {
  const px = Math.random() * c.width, py = Math.random() * c.height * .6;
  const warna = ['#e56b80', '#ffd9c7', '#ffd86b', '#ffffff', '#d98cff'][Math.random() * 5 | 0];
  for (let i = 0; i < 70; i++) {
    const a = Math.random() * 6.283, v = Math.random() * 4 + 1;
    percik.push({x: px, y: py, vx: Math.cos(a) * v, vy: Math.sin(a) * v, hidup: 1, warna});
  }
}
function gambar() {
  x.clearRect(0, 0, c.width, c.height);
  percik = percik.filter(p => p.hidup > 0);
  for (const p of percik) {
    p.x += p.vx; p.y += p.vy; p.vy += .03; p.vx *= .98; p.hidup -= .012;
    x.globalAlpha = Math.max(p.hidup, 0); x.fillStyle = p.warna;
    x.beginPath(); x.arc(p.x, p.y, 2.5, 0, 6.283); x.fill();
  }
  requestAnimationFrame(gambar);
}
gambar(); ledak(); setInterval(ledak, 900);

const el = id => document.getElementById(id);
const amplop = el('amplop');
let kali = 0;
el('tidak').onclick = e => {
  kali++;
  e.target.style.transform = `translate(${(kali % 2 ? 1 : -1) * 60}px, ${30 + Math.random() * 60}px) scale(${Math.max(1 - kali * .1, .6)})`;
  el('mau').style.fontSize = Math.min(1 + kali * .2, 2.2) + 'rem';
};
el('bisu').onclick = () => {
  const l = el('lagu');
  l.muted = !l.muted;
  el('bisu').textContent = l.muted ? '🔇' : '🔊';
};
function ketik() {
  const h = document.querySelector('#offer h1'), huruf = [...h.textContent];
  h.textContent = ''; h.classList.add('ketik');
  let i = 0;
  const t = setInterval(() => {
    h.textContent += huruf[i++];
    if (i === huruf.length) { clearInterval(t); setTimeout(() => h.classList.remove('ketik'), 1500); }
  }, 110);
}
el('mau').onclick = () => {
  if (el('lagu').getAttribute('src')) {
    el('lagu').play().catch(() => {});
    el('bisu').style.display = 'block';
  }
  el('tanya').style.display = 'none';
  amplop.style.display = 'block';
};
el('lanjut').onclick = () => {
  el('surat').style.display = 'none';
  el('offer').style.display = 'block';
  ketik();
  scrollTo({top: 0, behavior: 'instant'});
  ledak(); ledak(); ledak();
};
amplop.onclick = () => {
  amplop.onclick = null;
  amplop.classList.add('buka');
  setTimeout(() => {
    amplop.style.display = 'none';
    document.getElementById('surat').style.display = 'block';
    scrollTo({top: 0, behavior: 'instant'});
    document.querySelectorAll('.layar').forEach(d => d.remove());
    for (let i = 0; i < 5; i++) setTimeout(ledak, i * 200);
  }, 1500);
};
</script>"""

data = json.dumps({"nama": NAMA, "dari": DARI, "pesan": PESAN, "tawaran": TAWARAN}).replace("<", "\\u003c")
png = (Path(__file__).parent / "orchid_corner.png").read_bytes()
uri = "data:image/png;base64," + base64.b64encode(png).decode()
mp3 = Path(__file__).parent / "lagu.mp3"  # opsional
lagu = "data:audio/mpeg;base64," + base64.b64encode(mp3.read_bytes()).decode() if mp3.exists() else ""
isi = HALAMAN.replace("__DATA__", data).replace("__ANGGREK__", uri).replace("__LAGU__", lagu)
if hasattr(st, "iframe"):
    st.iframe(isi, height=720)
else:  # Streamlit versi lama
    import streamlit.components.v1 as components
    components.html(isi, height=720, scrolling=True)
