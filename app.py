"""
╔══════════════════════════════════════════════════════════════╗
║         🎂 ASHEE GUPTA — 24th BIRTHDAY SURPRISE WEBSITE      ║
║         Built with Python + Streamlit                        ║
║         Deploy: streamlit run app.py                         ║
╚══════════════════════════════════════════════════════════════╝

HOW TO ADD YOUR PHOTOS:
  Place your images inside the  assets/images/  folder and name them:
    photo_1.jpg  (or .png / .jpeg)
    photo_2.jpg
    ...
    photo_10.jpg
  The gallery will pick them up automatically.

DEPLOYMENT (Streamlit Cloud):
  1. Push this folder to a GitHub repo.
  2. Go to share.streamlit.io → New app → select your repo.
  3. Set main file: app.py
  4. Deploy!
"""

import streamlit as st
import os
import base64
from pathlib import Path

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Happy Birthday Ashee 🎂",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
if "surprise_opened"    not in st.session_state: st.session_state.surprise_opened    = False
if "message_revealed"   not in st.session_state: st.session_state.message_revealed   = False
if "lightbox_image"     not in st.session_state: st.session_state.lightbox_image     = None
if "lightbox_idx"       not in st.session_state: st.session_state.lightbox_idx       = None

# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
IMAGES_DIR = Path(__file__).parent / "assets" / "images"

def get_gallery_images() -> list[Path]:
    """Return up to 10 user-placed photos from assets/images/."""
    extensions = (".jpg", ".jpeg", ".png", ".webp")
    imgs = sorted([
        p for p in IMAGES_DIR.iterdir()
        if p.suffix.lower() in extensions
    ])
    return imgs[:10]

def img_to_b64(path: Path) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def placeholder_svg(idx: int) -> str:
    """Minimal SVG placeholder when no real photo is available."""
    labels = [
        "Memories", "Good Times", "Laughter", "Adventures",
        "Moments", "Together", "Smiles", "Stories",
        "Memories", "Snapshots",
    ]
    label = labels[idx % len(labels)]
    return f"""
    <svg width="400" height="300" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="g{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%"   stop-color="#F5F3FF"/>
          <stop offset="100%" stop-color="#EEF2FF"/>
        </linearGradient>
      </defs>
      <rect width="400" height="300" fill="url(#g{idx})" rx="12"/>
      <text x="200" y="130" font-size="40" text-anchor="middle" fill="#A78BFA">📷</text>
      <text x="200" y="175" font-size="16" font-family="Georgia,serif"
            text-anchor="middle" fill="#6B7280">Photo {idx+1}</text>
      <text x="200" y="200" font-size="13" font-family="Georgia,serif"
            text-anchor="middle" fill="#A78BFA">{label}</text>
      <text x="200" y="240" font-size="10" font-family="sans-serif"
            text-anchor="middle" fill="#9CA3AF">Replace with your photo →
assets/images/photo_{idx+1}.jpg</text>
    </svg>
    """

# ─────────────────────────────────────────────
#  CSS
# ─────────────────────────────────────────────
GLOBAL_CSS = """
<style>
/* ── Reset & base ───────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:ital,wght@0,700;0,800;1,700&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(160deg, #F8FAFC 0%, #F5F3FF 50%, #EEF2FF 100%) !important;
    font-family: 'Inter', sans-serif !important;
    color: #111827 !important;
    scroll-behavior: smooth;
}
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stSidebarCollapsedControl"] { display: none !important; }
[data-testid="stMainBlockContainer"] { padding-top: 0 !important; max-width: 1100px; }
[data-testid="stVerticalBlock"] > div { gap: 0 !important; }

/* ── Scroll progress bar ─────────────────────────────────── */
#progress-bar-wrap {
    position: fixed; top: 0; left: 0; width: 100%; height: 3px;
    background: transparent; z-index: 9999; pointer-events: none;
}
#progress-bar {
    height: 3px;
    background: linear-gradient(90deg, #A78BFA, #C4B5FD, #F9A8D4);
    box-shadow: 0 0 10px #A78BFA88;
    animation: grow-bar 2s ease-out forwards;
}
@keyframes grow-bar { from { width: 0% } to { width: 100% } }

/* ── Floating nav ────────────────────────────────────────── */
#float-nav {
    position: fixed; top: 18px; right: 22px; z-index: 9998;
    background: rgba(255,255,255,0.7);
    backdrop-filter: blur(16px);
    border: 1px solid #E5E7EB;
    border-radius: 50px;
    padding: 8px 20px;
    display: flex; gap: 20px; align-items: center;
    box-shadow: 0 4px 24px rgba(167,139,250,0.15);
}
#float-nav a {
    text-decoration: none; font-size: 13px; font-weight: 500;
    color: #6B7280; transition: color .2s;
}
#float-nav a:hover { color: #A78BFA; }
@media(max-width:700px){ #float-nav { display: none; } }

/* ── Animated particles canvas ───────────────────────────── */
#particle-canvas {
    position: fixed; inset: 0; pointer-events: none;
    z-index: 0; opacity: .55;
}

/* ── Utility ─────────────────────────────────────────────── */
.section { padding: 90px 32px; position: relative; z-index: 1; }
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(28px,4vw,42px);
    font-weight: 800; color: #111827;
    text-align: center; margin-bottom: 12px;
}
.section-sub {
    text-align: center; color: #6B7280; font-size: 16px; margin-bottom: 56px;
}
.divider {
    height: 1px; width: 100%;
    background: linear-gradient(90deg, transparent, #A78BFA44, transparent);
    margin: 0;
}
.glass-card {
    background: rgba(255,255,255,0.75);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(229,231,235,0.8);
    border-radius: 20px;
    box-shadow: 0 4px 32px rgba(167,139,250,0.08);
    padding: 36px;
    transition: transform .3s, box-shadow .3s;
}
.glass-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(167,139,250,0.18);
}

/* ── Hero ─────────────────────────────────────────────────── */
#hero {
    min-height: 100vh; display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    text-align: center; padding: 40px 24px 80px;
    position: relative; z-index: 1;
}
.badge {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(167,139,250,0.1);
    border: 1px solid rgba(167,139,250,0.35);
    border-radius: 50px; padding: 6px 18px;
    font-size: 13px; font-weight: 500; color: #7C3AED;
    margin-bottom: 28px; letter-spacing: .3px;
}
.hero-sub-heading {
    font-size: clamp(18px,2.5vw,24px); font-weight: 400;
    color: #6B7280; margin-bottom: 48px; letter-spacing: .2px;
}
.hero-name {
    font-family: 'Playfair Display', serif;
    font-size: clamp(52px, 9vw, 100px);
    font-weight: 800; line-height: 1.05;
    background: linear-gradient(135deg, #7C3AED 0%, #A78BFA 50%, #F9A8D4 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
    display: block; margin-bottom: 8px;
}
.hero-cake {
    font-family: 'Inter', sans-serif;
    font-size: clamp(28px,4vw,44px);
    font-weight: 700; color: #111827; margin-bottom: 4px;
}
.hero-tagline {
    font-size: clamp(14px,2vw,17px); color: #6B7280;
    max-width: 500px; margin: 0 auto 48px; line-height: 1.7;
    min-height: 52px; /* typewriter space */
}
.btn-row { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; margin-top: 8px; }

/* ── Buttons ─────────────────────────────────────────────── */
.stButton > button {
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important; font-size: 15px !important;
    border-radius: 50px !important; padding: 13px 34px !important;
    border: none !important; cursor: pointer !important;
    transition: all .25s !important;
}
div[data-testid="column"]:nth-child(1) .stButton > button {
    background: linear-gradient(135deg, #7C3AED, #A78BFA) !important;
    color: white !important;
    box-shadow: 0 4px 20px rgba(167,139,250,0.45) !important;
}
div[data-testid="column"]:nth-child(1) .stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(167,139,250,0.55) !important;
}
div[data-testid="column"]:nth-child(2) .stButton > button {
    background: rgba(255,255,255,0.85) !important;
    color: #7C3AED !important;
    border: 1.5px solid #A78BFA !important;
    backdrop-filter: blur(8px) !important;
}
div[data-testid="column"]:nth-child(2) .stButton > button:hover {
    background: rgba(167,139,250,0.08) !important;
    transform: translateY(-2px) !important;
}

/* ── Confetti burst overlay ──────────────────────────────── */
#confetti-canvas {
    position: fixed; inset: 0; pointer-events: none;
    z-index: 9990; display: none;
}

/* ── Birthday message card ───────────────────────────────── */
.bday-message {
    font-size: 16.5px; line-height: 1.85; color: #374151;
    font-family: 'Inter', sans-serif;
}
.bday-message p { margin-bottom: 14px; }
.bday-message strong { color: #7C3AED; font-weight: 700; }

/* ── Gallery ─────────────────────────────────────────────── */
.gallery-img-wrap {
    border-radius: 16px; overflow: hidden;
    box-shadow: 0 4px 24px rgba(167,139,250,0.12);
    transition: transform .3s, box-shadow .3s;
    cursor: pointer; background: #F5F3FF;
    margin-bottom: 20px;
}
.gallery-img-wrap:hover {
    transform: scale(1.03) translateY(-4px);
    box-shadow: 0 16px 48px rgba(167,139,250,0.28);
}
.gallery-img-wrap img, .gallery-img-wrap svg {
    width: 100%; height: auto; display: block;
    border-radius: 16px;
}

/* ── Timeline ────────────────────────────────────────────── */
.timeline-container { position: relative; max-width: 900px; margin: 0 auto; }
.timeline-line {
    position: absolute; left: 50%; top: 0; bottom: 0; width: 2px;
    background: linear-gradient(to bottom, transparent, #A78BFA88, #C4B5FD, #A78BFA88, transparent);
    transform: translateX(-50%);
}
@media(max-width:700px){ .timeline-line { left: 20px; } }
.timeline-item { display: flex; gap: 36px; margin-bottom: 48px; align-items: flex-start; }
.timeline-item:nth-child(odd)  { flex-direction: row;         padding-right: calc(50% + 40px); }
.timeline-item:nth-child(even) { flex-direction: row-reverse; padding-left:  calc(50% + 40px); }
@media(max-width:700px){
    .timeline-item:nth-child(odd),
    .timeline-item:nth-child(even) {
        flex-direction: row; padding-left: 52px; padding-right: 0;
    }
}
.timeline-dot {
    position: absolute; left: 50%; transform: translateX(-50%);
    width: 14px; height: 14px; border-radius: 50%;
    background: linear-gradient(135deg, #A78BFA, #C4B5FD);
    box-shadow: 0 0 0 4px rgba(167,139,250,0.2), 0 0 14px rgba(167,139,250,0.5);
    margin-top: 18px; flex-shrink: 0;
}
@media(max-width:700px){ .timeline-dot { left: 20px; } }
.timeline-card {
    background: rgba(255,255,255,0.8);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(229,231,235,0.9);
    border-radius: 16px; padding: 24px 28px;
    box-shadow: 0 4px 24px rgba(167,139,250,0.08);
    transition: transform .3s, box-shadow .3s;
    flex: 1;
}
.timeline-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 36px rgba(167,139,250,0.18);
}
.timeline-card .tc-emoji { font-size: 28px; margin-bottom: 10px; }
.timeline-card .tc-title {
    font-weight: 700; font-size: 17px; color: #111827; margin-bottom: 8px;
}
.timeline-card .tc-text  { font-size: 14px; color: #6B7280; line-height: 1.7; }
.timeline-card .tc-date  {
    font-size: 11px; font-weight: 600; letter-spacing: .8px;
    text-transform: uppercase; color: #A78BFA; margin-top: 12px;
}

/* ── Wishes grid ─────────────────────────────────────────── */
.wish-card {
    background: rgba(255,255,255,0.8);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(229,231,235,0.9);
    border-radius: 20px; padding: 32px 28px;
    box-shadow: 0 4px 24px rgba(167,139,250,0.07);
    transition: transform .3s, box-shadow .3s;
    height: 100%;
}
.wish-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 14px 42px rgba(167,139,250,0.2);
}
.wish-icon { font-size: 32px; margin-bottom: 16px; }
.wish-title {
    font-size: 15px; font-weight: 700; color: #111827; margin-bottom: 10px;
}
.wish-text  { font-size: 14px; color: #6B7280; line-height: 1.7; }

/* ── Special message reveal ──────────────────────────────── */
.reveal-card {
    background: linear-gradient(135deg, rgba(167,139,250,0.08), rgba(196,181,253,0.06));
    border: 1px solid rgba(167,139,250,0.25);
    border-radius: 24px; padding: 48px 40px;
    text-align: center; max-width: 700px; margin: 0 auto;
}
.reveal-text {
    font-family: 'Playfair Display', serif;
    font-size: clamp(16px,2.2vw,20px);
    line-height: 1.9; color: #374151; font-style: italic;
    min-height: 160px;
}
.reveal-text span { border-right: 2px solid #A78BFA; animation: blink .75s step-end infinite; }
@keyframes blink { 50%{ border-color: transparent; } }

/* ── Footer ──────────────────────────────────────────────── */
#footer {
    text-align: center; padding: 56px 24px 40px;
    position: relative; z-index: 1;
}
#footer p { font-size: 14px; color: #9CA3AF; }
#footer strong { color: #A78BFA; }

/* ── Celebration overlay ─────────────────────────────────── */
.celebration-glow {
    animation: celebration-pulse 1s ease-out;
}
@keyframes celebration-pulse {
    0%   { filter: brightness(1); }
    50%  { filter: brightness(1.1) saturate(1.2); }
    100% { filter: brightness(1); }
}

/* ── Fade-in utility ─────────────────────────────────────── */
.fade-in { animation: fadeIn .8s ease forwards; }
@keyframes fadeIn { from { opacity:0; transform:translateY(24px) } to { opacity:1; transform:translateY(0) } }

/* ── Lightbox ────────────────────────────────────────────── */
.lightbox-overlay {
    position: fixed; inset: 0; background: rgba(0,0,0,0.85);
    backdrop-filter: blur(8px); z-index: 10000;
    display: flex; align-items: center; justify-content: center;
    padding: 24px;
}
.lightbox-inner { max-width: 860px; width: 100%; position: relative; }
.lightbox-inner img { width:100%; border-radius:16px; box-shadow:0 24px 80px rgba(0,0,0,.5); }
.lightbox-close {
    position: absolute; top: -18px; right: -18px;
    background: white; border: none; border-radius: 50%;
    width: 36px; height: 36px; font-size: 18px;
    cursor: pointer; display:flex; align-items:center; justify-content:center;
    box-shadow: 0 4px 16px rgba(0,0,0,.3);
}

/* ── Orbs ────────────────────────────────────────────────── */
.orb {
    position: fixed; border-radius: 50%;
    filter: blur(80px); pointer-events: none; z-index: 0;
    animation: drift 20s ease-in-out infinite alternate;
}
.orb1 { width:400px; height:400px; background:rgba(167,139,250,0.12); top:-80px; right:-80px; }
.orb2 { width:300px; height:300px; background:rgba(249,168,212,0.10); bottom:10%; left:-60px; animation-delay:-8s; }
.orb3 { width:250px; height:250px; background:rgba(196,181,253,0.09); top:40%; left:35%; animation-delay:-4s; }
@keyframes drift {
    from { transform: translate(0,0)   scale(1); }
    to   { transform: translate(30px,30px) scale(1.1); }
}
</style>
"""

# ─────────────────────────────────────────────
#  JAVASCRIPT (particles, confetti, typewriter)
# ─────────────────────────────────────────────
JS = """
<script>
// ── Particle network canvas ────────────────────────
(function(){
  const canvas = document.getElementById('particle-canvas');
  if(!canvas) return;
  const ctx = canvas.getContext('2d');
  let W, H, particles = [];
  const N = 55, CONNECT_DIST = 130;
  const resize = () => { W=canvas.width=window.innerWidth; H=canvas.height=window.innerHeight; };
  resize(); window.addEventListener('resize', resize);

  class Particle {
    constructor(){
      this.x  = Math.random()*W; this.y  = Math.random()*H;
      this.vx = (Math.random()-.5)*.45; this.vy = (Math.random()-.5)*.45;
      this.r  = Math.random()*2.5+1;
      this.alpha = Math.random()*.6+.2;
    }
    update(){
      this.x+=this.vx; this.y+=this.vy;
      if(this.x<0||this.x>W) this.vx*=-1;
      if(this.y<0||this.y>H) this.vy*=-1;
    }
    draw(){
      ctx.beginPath();
      ctx.arc(this.x,this.y,this.r,0,Math.PI*2);
      ctx.fillStyle = `rgba(167,139,250,${this.alpha})`;
      ctx.fill();
    }
  }
  for(let i=0;i<N;i++) particles.push(new Particle());

  function loop(){
    ctx.clearRect(0,0,W,H);
    for(let i=0;i<N;i++){
      particles[i].update(); particles[i].draw();
      for(let j=i+1;j<N;j++){
        const dx=particles[i].x-particles[j].x, dy=particles[i].y-particles[j].y;
        const d=Math.sqrt(dx*dx+dy*dy);
        if(d<CONNECT_DIST){
          ctx.beginPath();
          ctx.moveTo(particles[i].x,particles[i].y);
          ctx.lineTo(particles[j].x,particles[j].y);
          ctx.strokeStyle=`rgba(167,139,250,${.18*(1-d/CONNECT_DIST)})`;
          ctx.lineWidth=.8; ctx.stroke();
        }
      }
    }
    requestAnimationFrame(loop);
  }
  loop();
})();

// ── Typewriter ────────────────────────────────────
(function(){
  const el = document.getElementById('typewriter');
  if(!el) return;
  const text = el.getAttribute('data-text') || '';
  let i = 0;
  el.innerHTML = '';
  const span = document.createElement('span');
  el.appendChild(span);
  const cursor = document.createElement('span');
  cursor.innerHTML = '|';
  cursor.style.cssText = 'border-right:2px solid #A78BFA;animation:blink .75s step-end infinite;';
  el.appendChild(cursor);
  const type = () => {
    if(i < text.length){
      span.textContent += text[i++];
      setTimeout(type, 38);
    } else {
      setTimeout(()=>{ cursor.style.display='none'; }, 1400);
    }
  };
  setTimeout(type, 600);
})();

// ── Confetti burst ─────────────────────────────────
function launchConfetti(){
  const c = document.getElementById('confetti-canvas');
  if(!c){ return; }
  c.style.display='block';
  const ctx = c.getContext('2d');
  c.width = window.innerWidth; c.height = window.innerHeight;
  const pieces = [];
  const COLORS = ['#A78BFA','#C4B5FD','#F9A8D4','#7C3AED','#FDE68A','#6EE7B7','#FCA5A5'];
  for(let i=0;i<160;i++){
    pieces.push({
      x: Math.random()*c.width, y: Math.random()*c.height - c.height,
      r: Math.random()*7+3, d: Math.random()*160+40,
      color: COLORS[Math.floor(Math.random()*COLORS.length)],
      tilt: Math.random()*10-10, tiltAngle: 0,
      tiltAngleInc: Math.random()*.07+.05,
      opacity: 1
    });
  }
  let frame=0;
  const MAX=200;
  function draw(){
    ctx.clearRect(0,0,c.width,c.height);
    pieces.forEach(p=>{
      p.tiltAngle += p.tiltAngleInc;
      p.y += (Math.cos(frame/10)+p.d/20)*1.2;
      p.tilt = Math.sin(p.tiltAngle)*13;
      if(frame>MAX*.6) p.opacity = Math.max(0, p.opacity-.012);
      ctx.save();
      ctx.globalAlpha = p.opacity;
      ctx.beginPath();
      ctx.translate(p.x+p.tilt+p.r/2, p.y+p.r/2);
      ctx.rotate(p.tiltAngle);
      ctx.ellipse(0,0,p.r,p.r/2,0,0,Math.PI*2);
      ctx.fillStyle = p.color; ctx.fill();
      ctx.restore();
    });
    frame++;
    if(frame<MAX) requestAnimationFrame(draw);
    else c.style.display='none';
  }
  draw();
}

// Expose for inline onclick
window.launchConfetti = launchConfetti;
</script>
"""

# ─────────────────────────────────────────────
#  RENDER
# ─────────────────────────────────────────────

# Inject CSS + persistent HTML fixtures
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

st.markdown("""
<!-- Scroll progress bar -->
<div id="progress-bar-wrap"><div id="progress-bar"></div></div>

<!-- Ambient orbs -->
<div class="orb orb1"></div>
<div class="orb orb2"></div>
<div class="orb orb3"></div>

<!-- Particle canvas -->
<canvas id="particle-canvas"></canvas>

<!-- Confetti canvas -->
<canvas id="confetti-canvas"></canvas>

<!-- Floating nav -->
<nav id="float-nav">
  <a href="#birthday">Birthday</a>
  <a href="#gallery">Gallery</a>
  <a href="#memories">Memories</a>
  <a href="#wishes">Wishes</a>
  <a href="#message">Message</a>
</nav>
""", unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  SECTION 1 — HERO                            ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div id="birthday" class="section" style="padding-top:0;min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;">', unsafe_allow_html=True)

st.markdown("""
<div id="hero">
  <span class="badge">✨ A Birthday Surprise</span>

  <div class="hero-cake">🎂 Happy Birthday,</div>
  <span class="hero-name">Ashee Gupta</span>

  <p class="hero-tagline">
    <span id="typewriter"
      data-text="Wishing you an amazing birthday and a wonderful year ahead.">
    </span>
  </p>
</div>
""", unsafe_allow_html=True)

# CTA buttons
col_a, col_b, col_space = st.columns([1, 1, 2])
with col_a:
    if st.button("🎉 Open Surprise", use_container_width=True, key="btn_surprise"):
        st.session_state.surprise_opened = True

with col_b:
    if st.button("📸 View Memories", use_container_width=True, key="btn_memories"):
        st.markdown("<script>document.getElementById('gallery').scrollIntoView({behavior:'smooth'});</script>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Confetti + celebration trigger
if st.session_state.surprise_opened:
    st.markdown("""
    <script>
      if(window.launchConfetti){ launchConfetti(); }
    </script>
    """, unsafe_allow_html=True)
    st.balloons()


# ╔══════════════════════════════════════════════╗
# ║  SECTION 2 — BIRTHDAY MESSAGE               ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown('<div class="section fade-in" style="max-width:760px;margin:0 auto;padding:80px 24px;">', unsafe_allow_html=True)

if st.session_state.surprise_opened:
    st.markdown("""
    <div class="glass-card celebration-glow" style="text-align:center;">
      <div style="font-size:52px;margin-bottom:20px;">🎂</div>
      <div class="bday-message">
        <p><strong>Happy 24th Birthday, Ashee!</strong></p>
        <p>I hope this year brings you happiness, success, great memories,
        exciting opportunities, and plenty of reasons to smile.</p>
        <p>Thank you for being such a good friend and for all the
        conversations and moments along the way.</p>
        <p>Enjoy your special day and make the most of every moment.</p>
        <p><strong>Wishing you an amazing year ahead. 🌟</strong></p>
      </div>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="glass-card" style="text-align:center;">
      <div style="font-size:42px;margin-bottom:16px;">🎁</div>
      <p style="color:#6B7280;font-size:16px;line-height:1.7;">
        Click <strong style="color:#A78BFA;">Open Surprise</strong> above
        to reveal the birthday message ✨
      </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  SECTION 3 — PHOTO GALLERY                  ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div id="gallery" class="section">
  <p class="section-title">Some Good Memories 📷</p>
  <p class="section-sub">A few moments worth keeping</p>
</div>
""", unsafe_allow_html=True)

gallery_images = get_gallery_images()
NUM_PLACEHOLDERS = 10
cols_per_row = 3

# Build a flat list: real images first, then placeholders
items = []
for i, img_path in enumerate(gallery_images):
    items.append(("real", img_path, i))
for i in range(len(gallery_images), NUM_PLACEHOLDERS):
    items.append(("placeholder", None, i))

# Render in a 3-column masonry-like grid
for row_start in range(0, NUM_PLACEHOLDERS, cols_per_row):
    row_items = items[row_start: row_start + cols_per_row]
    cols = st.columns(cols_per_row)
    for col, (kind, img_path, idx) in zip(cols, row_items):
        with col:
            if kind == "real":
                # ──────────────────────────────────────────────────────
                # PHOTO SLOT: Real user photo
                # Replace assets/images/photo_{idx+1}.jpg with your image
                # ──────────────────────────────────────────────────────
                b64 = img_to_b64(img_path)
                ext = img_path.suffix.lstrip(".")
                mime = "image/jpeg" if ext in ("jpg","jpeg") else f"image/{ext}"
                st.markdown(f"""
                <div class="gallery-img-wrap fade-in">
                  <img src="data:{mime};base64,{b64}" alt="Memory {idx+1}"
                       style="width:100%;border-radius:16px;display:block;">
                  <div style="padding:12px 16px 14px;background:rgba(255,255,255,.7);
                              backdrop-filter:blur(8px);border-radius:0 0 16px 16px;">
                    <p style="margin:0;font-size:13px;font-weight:600;color:#374151;">
                      Memory #{idx+1}</p>
                  </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                # ──────────────────────────────────────────────────────
                # PHOTO PLACEHOLDER #{idx+1}
                # → Add your photo at: assets/images/photo_{idx+1}.jpg
                # ──────────────────────────────────────────────────────
                svg = placeholder_svg(idx)
                svg_b64 = base64.b64encode(svg.encode()).decode()
                st.markdown(f"""
                <div class="gallery-img-wrap fade-in">
                  <img src="data:image/svg+xml;base64,{svg_b64}" alt="Placeholder {idx+1}">
                  <div style="padding:12px 16px 14px;background:rgba(245,243,255,.85);
                              backdrop-filter:blur(8px);border-radius:0 0 16px 16px;">
                    <p style="margin:0;font-size:12px;color:#A78BFA;font-weight:600;">
                      📁 Add photo → assets/images/photo_{idx+1}.jpg</p>
                  </div>
                </div>
                """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  SECTION 4 — MEMORIES TIMELINE              ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div id="memories" class="section">
  <p class="section-title">Little Moments Worth Remembering 🌿</p>
  <p class="section-sub">The small things that stay with you</p>
</div>
""", unsafe_allow_html=True)

# Timeline data — edit these to match your real memories
TIMELINE = [
    {
        "emoji": "💬",
        "title": "First Conversation",
        "text":  "Where it all started — a simple conversation that somehow turned into something worth remembering.",
        "date":  "The Beginning",
    },
    {
        "emoji": "😂",
        "title": "Shared Laugh",
        "text":  "That moment when something was way funnier than it should have been, and neither of you could stop.",
        "date":  "A Good Day",
    },
    {
        "emoji": "🌀",
        "title": "Random Funny Moment",
        "text":  "Completely out of nowhere. Still makes no sense. Still hilarious.",
        "date":  "Out of Nowhere",
    },
    {
        "emoji": "✨",
        "title": "Good Times",
        "text":  "Those easy, comfortable moments when everything just felt right.",
        "date":  "Many Times",
    },
    {
        "emoji": "🌸",
        "title": "Another Memory",
        "text":  "One of those moments that doesn't need a grand story — it just felt good to be there.",
        "date":  "Along the Way",
    },
]

# Responsive: 2 columns on wide screens, single on mobile
t_cols = st.columns([1, 0.04, 1])
left_items  = [m for i, m in enumerate(TIMELINE) if i % 2 == 0]
right_items = [m for i, m in enumerate(TIMELINE) if i % 2 == 1]

with t_cols[0]:
    for m in left_items:
        st.markdown(f"""
        <div class="timeline-card fade-in" style="margin-bottom:28px;">
          <div class="tc-emoji">{m['emoji']}</div>
          <div class="tc-title">{m['title']}</div>
          <div class="tc-text">{m['text']}</div>
          <div class="tc-date">{m['date']}</div>
        </div>
        """, unsafe_allow_html=True)

with t_cols[1]:
    st.markdown("""
    <div style="width:2px;min-height:100%;
                background:linear-gradient(to bottom,transparent,#A78BFA88,#C4B5FD,#A78BFA88,transparent);
                margin:0 auto;">
    </div>
    """, unsafe_allow_html=True)

with t_cols[2]:
    st.markdown("<div style='height:60px;'></div>", unsafe_allow_html=True)
    for m in right_items:
        st.markdown(f"""
        <div class="timeline-card fade-in" style="margin-bottom:28px;">
          <div class="tc-emoji">{m['emoji']}</div>
          <div class="tc-title">{m['title']}</div>
          <div class="tc-text">{m['text']}</div>
          <div class="tc-date">{m['date']}</div>
        </div>
        """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  SECTION 5 — WISHES                         ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div id="wishes" class="section">
  <p class="section-title">Birthday Wishes 🌟</p>
  <p class="section-sub">From the heart, for the year ahead</p>
</div>
""", unsafe_allow_html=True)

WISHES = [
    {"icon": "🌈", "title": "Happiness",
     "text": "Hope this year brings you lots of happiness — the real kind that stays with you."},
    {"icon": "🚀", "title": "Success",
     "text": "Wishing you success in everything you work towards this year and beyond."},
    {"icon": "💛", "title": "Gratitude",
     "text": "Thank you for being such a wonderful person to know. It genuinely means a lot."},
    {"icon": "🌸", "title": "Best Year Yet",
     "text": "Here's to hoping this becomes one of your best years yet. You deserve it."},
]

w_cols = st.columns(4)
for col, w in zip(w_cols, WISHES):
    with col:
        st.markdown(f"""
        <div class="wish-card fade-in">
          <div class="wish-icon">{w['icon']}</div>
          <div class="wish-title">{w['title']}</div>
          <div class="wish-text">{w['text']}</div>
        </div>
        """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  SECTION 6 — SPECIAL MESSAGE REVEAL         ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div id="message" class="section" style="text-align:center;max-width:800px;margin:0 auto;padding:80px 24px;">
  <p class="section-title">One Last Message 💌</p>
  <p class="section-sub">Something I wanted to say</p>
</div>
""", unsafe_allow_html=True)

FINAL_MSG = (
    "Thank you for being part of so many good conversations and memories. "
    "I genuinely hope this year brings you everything you are working towards. "
    "Stay happy, keep smiling, and enjoy every moment of your special day. "
    "Happy Birthday, Ashee. 🌟"
)

col_m1, col_m2, col_m3 = st.columns([1, 2, 1])
with col_m2:
    if not st.session_state.message_revealed:
        if st.button("💌 One Last Message", use_container_width=True, key="btn_msg"):
            st.session_state.message_revealed = True
    else:
        # Render typing animation via JS
        msg_escaped = FINAL_MSG.replace("'", "\\'")
        st.markdown(f"""
        <div class="reveal-card fade-in">
          <div class="reveal-text" id="final-typer"></div>
        </div>
        <script>
        (function(){{
          const el = document.getElementById('final-typer');
          if(!el) return;
          const text = '{msg_escaped}';
          let i = 0;
          const cursor = document.createElement('span');
          cursor.innerHTML = '|';
          cursor.style.cssText = 'animation:blink .75s step-end infinite;color:#A78BFA';
          el.appendChild(cursor);
          const type = () => {{
            if(i < text.length){{
              el.insertBefore(document.createTextNode(text[i++]), cursor);
              setTimeout(type, 32);
            }} else {{
              setTimeout(()=>{{ cursor.style.display='none'; }}, 1500);
            }}
          }};
          setTimeout(type, 300);
        }})();
        </script>
        """, unsafe_allow_html=True)


# ╔══════════════════════════════════════════════╗
# ║  FOOTER                                      ║
# ╚══════════════════════════════════════════════╝
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div id="footer">
  <p>Made especially for <strong>Ashee's 24th Birthday</strong> ✨</p>
  <p style="margin-top:6px;font-size:12px;color:#C4B5FD;">11 June 2025 &nbsp;·&nbsp; With care 💜</p>
</div>
""", unsafe_allow_html=True)

# Inject all JavaScript at the very end so DOM is ready
st.markdown(JS, unsafe_allow_html=True)
