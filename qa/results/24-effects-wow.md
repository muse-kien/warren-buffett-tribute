# Agent 24/40 — lens: effects-wow — model: gemini-4-neon-high

QA/QC REVIEW — AGENT 24 OF 40
LENS: effects-wow (Signature Effects, Emotional Craft & Shareability)
TARGET: https://muse-kien.github.io/warren-buffett-tribute/ (index.html)

======================================================================
1. CONFIRMED ISSUES (VISIBLE IN SOURCE)
======================================================================

[ISSUE 1] Desktop candle flame and candle stick are misaligned (crooked wick)
Quoted code:
  .flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;...}
  @media(max-width:820px){.flame{margin:0 auto}}
  .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
  @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}

Why it hurts:
  On viewports wider than 820px, both .flame (16px wide) and .candle-stick (3px wide) sit flush left at x=0. The stick sits beneath the left edge of the flame instead of centered under it, breaking the illusion of the page's centerpiece ritual.

Exact fix:
  Wrap the flame and stick in a dedicated inline-flex container so alignment holds at every breakpoint:

  HTML replacement inside #candleZone:
    <div class="candle-figure" aria-hidden="true">
      <div class="flame"></div>
      <div class="candle-wick"></div>
      <div class="candle-stick"></div>
    </div>

  CSS replacement:
    .candle-figure{display:inline-flex;flex-direction:column;align-items:center}
    .candle-wick{width:1.5px;height:5px;background:#4a3f24;margin-top:-1px}
    .candle-stick{width:8px;height:44px;background:linear-gradient(90deg,#bfb396,#f2ebd9 45%,#a89b7c);border-radius:2px 2px 1px 1px;box-shadow:inset 0 2px 3px rgba(0,0,0,.22)}
    @media(max-width:820px){.candle-zone{display:flex;flex-direction:column;align-items:center}}

----------------------------------------------------------------------

[ISSUE 2] Unguarded localStorage in candle script can crash all downstream effects
Quoted code:
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
  renderCandle();

  (And later in guestbook submit:)
  localStorage.setItem(KEY,JSON.stringify(list.slice(0,100)));

Why it hurts:
  The guestbook's load() function wraps localStorage in try/catch, but renderCandle() does not. Because renderCandle() executes synchronously BEFORE the compound bars IntersectionObserver, compound calculator, and guestbook initialization, any browser with storage disabled or quota-blocked (strict privacy modes, embedded in-app browsers) throws an uncaught SecurityError and kills every interactive effect below the hero.

Exact fix:
  Add safe storage helpers at the top of the IIFE and use them everywhere:
    function sGet(k){try{return localStorage.getItem(k)}catch(e){return null}}
    function sSet(k,v){try{localStorage.setItem(k,v);return true}catch(e){return false}}

  Replace renderCandle / click handler:
    var candleLit = sGet('wb_candle')==='1';
    function renderCandle(){
      if(candleLit){
        zone.classList.add('lit');
        btn.textContent='Your candle is lit';
        msg.textContent='You have lit a candle in his memory. Thank you.';
      }
    }
    btn.addEventListener('click',function(){
      candleLit=true; sSet('wb_candle','1'); renderCandle();
    });
    renderCandle();

  And in guestbook submit, replace localStorage.setItem(...) with:
    sSet(KEY,JSON.stringify(list.slice(0,100)));

----------------------------------------------------------------------

[ISSUE 3] Zero prefers-reduced-motion support across animations
Quoted code:
  html{scroll-behavior:smooth}
  .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
  .candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
  .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}

Why it hurts:
  Continuous flickering, scrolling transitions, and sliding reveals without a reduced-motion media query can cause discomfort for vestibular-sensitive visitors and undercut the dignified craft of the page.

Exact fix:
  Append to the end of <style>:
    @media (prefers-reduced-motion: reduce){
      html{scroll-behavior:auto}
      .reveal{opacity:1;transform:none;transition:none}
      .candle-zone.lit .flame{animation:none}
      .fill{transition:none}
    }

----------------------------------------------------------------------

[ISSUE 4] Compound bar chart visually misstates the Berkshire vs. S&P 500 ratio by >6x
Quoted code:
  <div class="bar-row">
    <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
    <div class="track"><div class="fill" data-w="100"></div></div>
  </div>
  <div class="bar-row">
    <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
    <div class="track"><div class="fill sp" data-w="4"></div></div>
  </div>

Why it hurts:
  $39,154 / $6,088,896 is 0.64%, not 4% (data-w="4"). Overstating the S&P bar by 6.25x without noting it weakens the exact shock-and-awe visual moment Buffett's compounding deserves.

Exact fix:
  Either render the true proportion (data-w="0.64" with min-width:3px on .fill.sp and a caption "(0.64% of Berkshire's bar — shown at true linear scale)") OR upgrade this block with Signature Effect #2 below.

======================================================================
2. SUGGESTIONS: 3 DIGNIFIED SIGNATURE "WOW" EFFECTS (VANILLA JS/CSS)
======================================================================

The page currently feels respectful and well-typeset, but visually quiet: aside from generic fade-ups and two horizontal bars, there is no unforgettable interactive moment that creates emotion or compels visitors to share the URL. Below are 3 signature effects crafted specifically for Warren Buffett's legacy — restrained, editorial, zero external libraries.

----------------------------------------------------------------------
SIGNATURE EFFECT 1: "LIGHTING THE VIGIL" — Candlelight Hero Illumination & Slow Rising Embers
----------------------------------------------------------------------
Concept & emotional payoff:
  Right now, clicking "Light a candle in his memory" only wakes up a 16px orange dot. Instead, make lighting the candle transform the entire hero subtly and reverently:
  1) Before lighting, the hero sits in quiet twilight and Buffett's portrait has a slightly muted, archival tone (sepia .34, brightness .86).
  2) When clicked, a warm radial candlelight aura blooms across the dark hero over 1.4 seconds, softly lifting Buffett's portrait into warm golden clarity with a delicate brass-gold rim glow.
  3) A lightweight <canvas> behind the hero content releases 18-24 ultra-fine, slow-drifting golden light motes rising gently from the candle flame (like dust in candlelight — never confetti, never busy). The canvas loop automatically pauses when scrolled out of view or when prefers-reduced-motion is active.

Vanilla HTML addition (inside <header class="hero" id="top">, first child):
  <canvas id="emberCanvas" aria-hidden="true"></canvas>

Vanilla CSS addition:
  .hero{position:relative;overflow:hidden;isolation:isolate}
  .hero::before{
    content:"";position:absolute;inset:0;z-index:0;pointer-events:none;
    background:radial-gradient(640px circle at 62% 72%, rgba(235,178,74,.20), rgba(168,133,47,.06) 42%, transparent 72%);
    opacity:0;transition:opacity 1.5s ease;
  }
  .hero.vigil-lit::before{opacity:1}
  .hero .wrap{position:relative;z-index:2}
  #emberCanvas{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none;opacity:0;transition:opacity 1.6s ease}
  .hero.vigil-lit #emberCanvas{opacity:1}
  .portrait img{transition:filter 1.4s ease, border-color 1.4s ease, box-shadow 1.4s ease;filter:sepia(.34) brightness(.86) contrast(1.02)}
  .hero.vigil-lit .portrait img{
    filter:sepia(.10) brightness(1.04) contrast(1.04);
    border-color:#7c6530;
    box-shadow:0 18px 50px rgba(235,178,74,.14);
  }
  @media (prefers-reduced-motion: reduce){
    #emberCanvas{display:none}
    .hero::before,.portrait img{transition:none}
  }

Vanilla JS implementation (add inside the IIFE, triggered by renderCandle()):
  var heroEl = document.getElementById('top');
  var emberCanvas = document.getElementById('emberCanvas');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var embersRunning = false, heroVisible = true;

  function startEmbers(){
    if(embersRunning || reduceMotion || !emberCanvas) return;
    embersRunning = true;
    var ctx = emberCanvas.getContext('2d');
    var w, h, dpr = Math.min(window.devicePixelRatio || 1, 2);
    function resize(){
      w = heroEl.clientWidth; h = heroEl.clientHeight;
      emberCanvas.width = w * dpr; emberCanvas.height = h * dpr;
      ctx.setTransform(dpr,0,0,dpr,0,0);
    }
    resize();
    window.addEventListener('resize', resize);
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){ heroVisible = es[0].isIntersecting; }).observe(heroEl);
    }
    var flameEl = document.querySelector('.flame');
    function origin(){
      var hr = heroEl.getBoundingClientRect(), fr = flameEl.getBoundingClientRect();
      return { x: fr.left - hr.left + fr.width/2, y: fr.top - hr.top };
    }
    var motes = Array.from({length: 22}, function(_, i){
      return { x:0, y:0, vx:0, vy:0, r:0, life: i * 12, max: 140 + Math.random()*120, init:false };
    });
    function resetMote(m){
      var o = origin();
      m.x = o.x + (Math.random()-0.5)*16;
      m.y = o.y + (Math.random()-0.5)*8;
      m.vx = (Math.random()-0.5)*0.22;
      m.vy = -(0.28 + Math.random()*0.42);
      m.r = 0.8 + Math.random()*1.6;
      m.life = 0; m.max = 130 + Math.random()*130; m.init = true;
    }
    function tick(){
      requestAnimationFrame(tick);
      if(!heroVisible || document.hidden) return;
      ctx.clearRect(0,0,w,h);
      for(var i=0;i<motes.length;i++){
        var m = motes[i];
        if(!m.init || m.life >= m.max) resetMote(m);
        m.life++;
        m.x += m.vx + Math.sin(m.life*0.03 + i)*0.12;
        m.y += m.vy;
        var p = m.life / m.max;
        var alpha = Math.sin(p * Math.PI) * 0.55;
        ctx.fillStyle = 'rgba(245, 200, 105, ' + alpha.toFixed(3) + ')';
        ctx.beginPath();
        ctx.arc(m.x, m.y, m.r, 0, Math.PI*2);
        ctx.fill();
      }
    }
    tick();
  }
  // Inside renderCandle(), when lit:
  // heroEl.classList.add('vigil-lit');
  // startEmbers();

----------------------------------------------------------------------
SIGNATURE EFFECT 2: "THE SNOWBALL CURVE" — Self-Drawing Gold-Ink Exponential SVG Chart with Interactive Scrubbing & Linear/Log Toggle
----------------------------------------------------------------------
Concept & emotional payoff:
  Buffett's defining intellectual metaphor is "the snowball": 99%+ of his wealth compounded after age 50. Two static bars hide the curve's breathtaking geometry. Replace or precede the two bars in #compound with a bespoke, museum-engraved SVG chart plotting $100 invested in 1965 through 2025:
  1) On scroll into view, the gold Berkshire line draws itself smoothly across 60 years via stroke-dashoffset while the muted parchment S&P 500 line creeps underneath.
  2) Subtle milestone dots sit directly on the curve (1972 See's, 1980 Age 50, 1988 Coca-Cola, 2006 Pledge, 2016 Apple).
  3) Moving the pointer or finger horizontally scrubs a delicate gold hairline across 1965–2025, updating a live editorial readout: Year, Buffett's Age, Berkshire value vs. S&P 500 value.
  4) A minimalist toggle [Linear Scale | Log Scale] lets visitors switch between the jaw-dropping exponential "hockey stick" (linear) and the hypnotic, steady 19.9% metronome slope (log). Finance enthusiasts and casual readers alike will play with it and share screenshots.

Vanilla HTML (insert inside #compound .wrap, above .calc):
  <div class="snowball-wrap reveal" id="snowballWrap">
    <div class="sb-top">
      <div class="sb-readout" id="sbReadout">
        <span class="sb-yr">2025 (Age 95)</span>
        <span class="sb-brk">Berkshire: <b>$6,088,896</b></span>
        <span class="sb-sp">S&amp;P 500: <b>$39,154</b></span>
      </div>
      <div class="sb-toggle" role="group" aria-label="Chart scale">
        <button type="button" class="active" data-scale="linear">Linear</button>
        <button type="button" data-scale="log">Log</button>
      </div>
    </div>
    <svg id="snowballSvg" viewBox="0 0 760 280" role="img" aria-label="Exponential growth of $100 in Berkshire Hathaway versus S&P 500 from 1965 to 2025">
      <g id="sbGrid"></g>
      <path id="sbSpPath" fill="none" stroke="#7d7460" stroke-width="1.6" stroke-dasharray="4 4"/>
      <path id="sbBrkArea" fill="url(#goldFade)" opacity=".28"/>
      <path id="sbBrkPath" fill="none" stroke="#c9a959" stroke-width="2.5" stroke-linecap="round"/>
      <g id="sbPins"></g>
      <line id="sbCross" y1="18" y2="246" stroke="#c9a959" stroke-opacity=".45" stroke-width="1" stroke-dasharray="3 3" visibility="hidden"/>
      <circle id="sbDot" r="4.5" fill="#f2ead6" stroke="#c9a959" stroke-width="2" visibility="hidden"/>
      <defs>
        <linearGradient id="goldFade" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#c9a959" stop-opacity=".6"/>
          <stop offset="100%" stop-color="#c9a959" stop-opacity="0"/>
        </linearGradient>
      </defs>
    </svg>
    <p class="sb-hint">Hover or drag across the 60-year curve to trace the snowball year by year.</p>
  </div>

Vanilla CSS addition:
  .snowball-wrap{max-width:760px;margin:0 auto 44px;border:1px solid #2f291d;background:#14110c;padding:22px 22px 16px;border-radius:3px}
  .sb-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:12px;font-size:14px}
  .sb-readout{display:flex;gap:16px;flex-wrap:wrap;align-items:baseline}
  .sb-yr{font-family:"Playfair Display",serif;color:#efe8d8;font-size:17px}
  .sb-brk{color:var(--gold-soft)} .sb-brk b{font-family:"Playfair Display",serif;font-size:18px}
  .sb-sp{color:#9a8f74}
  .sb-toggle{display:inline-flex;border:1px solid #3a3425;border-radius:2px;overflow:hidden}
  .sb-toggle button{background:transparent;color:#a99e83;border:0;padding:5px 12px;font:inherit;font-size:12px;letter-spacing:.12em;text-transform:uppercase;cursor:pointer}
  .sb-toggle button.active{background:var(--gold);color:#14100a;font-weight:600}
  #snowballSvg{width:100%;height:auto;display:block;touch-action:pan-y;cursor:crosshair}
  .sb-hint{text-align:center;font-size:12.5px;color:#8a7f66;margin-top:8px}

Vanilla JS implementation:
  (function initSnowball(){
    var svg = document.getElementById('snowballSvg');
    if(!svg) return;
    var W=760, H=280, P={l:18,r:18,t:20,b:34}, years=60;
    var brkRate = Math.pow(60888.96, 1/years) - 1; // ~19.99% implied over 60y
    var spRate  = Math.pow(391.54,   1/years) - 1; // ~10.46% implied over 60y
    var pts = Array.from({length: years+1}, function(_, i){
      return { yr: 1965+i, age: 35+i, brk: 100*Math.pow(1+brkRate,i), sp: 100*Math.pow(1+spRate,i) };
    });
    var milestones = [
      {i:7, lbl:"1972 See's"}, {i:15, lbl:"Age 50"},
      {i:23, lbl:"1988 Coke"}, {i:41, lbl:"2006 Pledge"}, {i:51, lbl:"2016 Apple"}
    ];
    var scale = 'linear', drawn = false;
    var maxV = pts[years].brk, logMin = Math.log10(100), logMax = Math.log10(maxV);
    function xOf(i){ return P.l + (i/years)*(W - P.l - P.r); }
    function yOf(v){
      var t = scale==='log' ? (Math.log10(v)-logMin)/(logMax-logMin) : (v-100)/(maxV-100);
      return (H - P.b) - t*(H - P.t - P.b);
    }
    var brkPath = document.getElementById('sbBrkPath'), spPath = document.getElementById('sbSpPath');
    var brkArea = document.getElementById('sbBrkArea'), pinsG = document.getElementById('sbPins');
    var gridG = document.getElementById('sbGrid'), cross = document.getElementById('sbCross'), dot = document.getElementById('sbDot');
    var readout = document.getElementById('sbReadout');

    function renderChart(animate){
      var dBrk = pts.map(function(p,i){ return (i?'L':'M')+xOf(i).toFixed(1)+','+yOf(p.brk).toFixed(1); }).join(' ');
      var dSp  = pts.map(function(p,i){ return (i?'L':'M')+xOf(i).toFixed(1)+','+yOf(p.sp).toFixed(1); }).join(' ');
      brkPath.setAttribute('d', dBrk);
      spPath.setAttribute('d', dSp);
      brkArea.setAttribute('d', dBrk + ' L'+xOf(years).toFixed(1)+','+(H-P.b)+' L'+xOf(0).toFixed(1)+','+(H-P.b)+' Z');
      gridG.innerHTML = [1965,1980,1995,2010,2025].map(function(yr){
        var x = xOf(yr-1965).toFixed(1);
        return '<line x1="'+x+'" y1="'+P.t+'" x2="'+x+'" y2="'+(H-P.b)+'" stroke="#241f15"/>'
             + '<text x="'+x+'" y="'+(H-12)+'" fill="#7d725b" font-size="11" text-anchor="middle" font-family="Be Vietnam Pro,sans-serif">'+yr+'</text>';
      }).join('');
      pinsG.innerHTML = milestones.map(function(m){
        var p = pts[m.i], x = xOf(m.i).toFixed(1), y = yOf(p.brk).toFixed(1);
        return '<circle cx="'+x+'" cy="'+y+'" r="3" fill="#14110c" stroke="#c9a959" stroke-width="1.5"/>'
             + '<text x="'+x+'" y="'+(y-10)+'" fill="#bfb497" font-size="10.5" text-anchor="middle" font-family="Be Vietnam Pro,sans-serif">'+m.lbl+'</text>';
      }).join('');
      if(animate && !reduceMotion){
        var len = brkPath.getTotalLength();
        brkPath.style.transition = 'none';
        brkPath.style.strokeDasharray = len;
        brkPath.style.strokeDashoffset = len;
        brkPath.getBoundingClientRect();
        brkPath.style.transition = 'stroke-dashoffset 1.9s cubic-bezier(.22,.8,.22,1)';
        brkPath.style.strokeDashoffset = '0';
      } else {
        brkPath.style.transition = 'none';
        brkPath.style.strokeDasharray = 'none';
      }
    }
    function scrub(clientX){
      var rect = svg.getBoundingClientRect();
      var rel = ((clientX - rect.left) / rect.width) * W;
      var i = Math.max(0, Math.min(years, Math.round(((rel - P.l)/(W - P.l - P.r))*years)));
      var p = pts[i], x = xOf(i), y = yOf(p.brk);
      cross.setAttribute('x1', x); cross.setAttribute('x2', x); cross.setAttribute('visibility','visible');
      dot.setAttribute('cx', x); dot.setAttribute('cy', y); dot.setAttribute('visibility','visible');
      readout.innerHTML = '<span class="sb-yr">'+p.yr+' (Age '+p.age+')</span>'
        + '<span class="sb-brk">Berkshire: <b>'+fmt(p.brk)+'</b></span>'
        + '<span class="sb-sp">S&amp;P 500: <b>'+fmt(p.sp)+'</b></span>';
    }
    svg.addEventListener('pointermove', function(e){ scrub(e.clientX); });
    svg.addEventListener('pointerdown', function(e){ scrub(e.clientX); });
    document.querySelectorAll('.sb-toggle button').forEach(function(b){
      b.addEventListener('click', function(){
        scale = b.dataset.scale;
        document.querySelectorAll('.sb-toggle button').forEach(function(x){ x.classList.toggle('active', x===b); });
        renderChart(false);
      });
    });
    renderChart(false);
    if('IntersectionObserver' in window){
      var sio = new IntersectionObserver(function(es){
        if(es[0].isIntersecting && !drawn){ drawn=true; renderChart(true); sio.disconnect(); }
      }, {threshold:.35});
      sio.observe(svg);
    }
  })();

Bonus synergy: You can also embed a small 140px-tall live sparkline inside .calc that redraws on every slider input (comparing the visitor's rate in gold vs. Berkshire's 19.9% in dashed gold) so dragging the "Years" slider visibly bends the snowball right beneath their thumb.

----------------------------------------------------------------------
SIGNATURE EFFECT 3: "KEEPSAKE TRIBUTE CARD" — Client-Side Editorial Card Generator (PNG Download + Native Share)
----------------------------------------------------------------------
Concept & emotional payoff:
  Because the page is a static GitHub Pages memorial with a localStorage-only guestbook, visitors' tributes currently live only in their own browser — nobody else sees them, and there is no effortless way to share a favorite quote or personal tribute on X, LinkedIn, Instagram Stories, or WhatsApp.
  Give every quote in #quotes AND every guestbook entry a subtle, dignified "Create Keepsake Card" trigger. Clicking it renders a crisp 1200x630 (or 1080x1350) editorial memorial card entirely client-side on an offscreen <canvas>:
  - Deep archival charcoal background (#100d09) with fine double hairline brass border (#c9a959)
  - Subtle circular/framed sepia portrait from the already-loaded same-origin img (assets/buffett-portrait.jpg), gracefully falling back to an engraved "W · B" gold monogram if opened offline via file://
  - The chosen Buffett quote or the visitor's own tribute + signature, set in Playfair Display (awaited via document.fonts.ready)
  - Quiet colophon at the bottom: "WARREN BUFFETT · 1930–2026 · muse-kien.github.io/warren-buffett-tribute"
  - Clean modal preview with two buttons: "Download PNG" and "Share Card" (uses navigator.share({ files }) on mobile where supported, falling back to PNG download).

Vanilla HTML addition (before </footer>):
  <div class="card-modal" id="cardModal" hidden role="dialog" aria-modal="true" aria-labelledby="cardModalTitle">
    <div class="card-dialog">
      <div class="card-head">
        <span id="cardModalTitle">Memorial Keepsake Card</span>
        <button type="button" id="cardClose" aria-label="Close">×</button>
      </div>
      <img id="cardPreview" alt="Generated Warren Buffett memorial keepsake card">
      <div class="card-actions">
        <a id="cardDownload" download="warren-buffett-tribute.png">Download PNG</a>
        <button type="button" id="cardShare" hidden>Share</button>
      </div>
    </div>
  </div>

Vanilla CSS addition:
  .share-mini{display:inline-block;margin-top:12px;background:transparent;border:1px solid var(--line);color:var(--muted);padding:4px 12px;font:inherit;font-size:12px;letter-spacing:.12em;text-transform:uppercase;cursor:pointer;border-radius:2px;transition:all .2s}
  .share-mini:hover{border-color:var(--gold);color:var(--gold)}
  .card-modal{position:fixed;inset:0;z-index:200;background:rgba(10,8,5,.82);backdrop-filter:blur(6px);display:grid;place-items:center;padding:20px}
  .card-modal[hidden]{display:none}
  .card-dialog{background:#171410;border:1px solid #3a3425;max-width:640px;width:100%;padding:20px;border-radius:3px;color:#efe8d8}
  .card-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;font-family:"Playfair Display",serif;font-size:19px}
  .card-head button{background:none;border:0;color:#a99e83;font-size:26px;line-height:1;cursor:pointer}
  #cardPreview{width:100%;display:block;border:1px solid #2f291d}
  .card-actions{display:flex;gap:12px;justify-content:flex-end;margin-top:16px}
  .card-actions a,.card-actions button{background:var(--gold);color:#14100a;border:0;padding:10px 20px;font:inherit;font-size:14px;font-weight:600;text-decoration:none;border-radius:2px;cursor:pointer}

Vanilla JS implementation (self-contained, zero libraries):
  function wrapLines(ctx, text, maxW){
    var words = text.split(/\s+/), lines = [], line = '';
    words.forEach(function(w){
      var test = line ? line + ' ' + w : w;
      if(ctx.measureText(test).width > maxW && line){ lines.push(line); line = w; }
      else line = test;
    });
    if(line) lines.push(line);
    return lines.slice(0, 6);
  }

  function openKeepsake(quoteText, attribution){
    var ready = (document.fonts && document.fonts.ready) ? document.fonts.ready : Promise.resolve();
    ready.then(function(){
      var c = document.createElement('canvas'); c.width = 1200; c.height = 630;
      var ctx = c.getContext('2d');
      // Archival charcoal ground + subtle candle warmth
      ctx.fillStyle = '#100d09'; ctx.fillRect(0,0,1200,630);
      var glow = ctx.createRadialGradient(220,315,20,220,315,420);
      glow.addColorStop(0,'rgba(201,169,89,.16)'); glow.addColorStop(1,'rgba(16,13,9,0)');
      ctx.fillStyle = glow; ctx.fillRect(0,0,1200,630);
      // Double gold frame
      ctx.strokeStyle = '#6f5925'; ctx.lineWidth = 1.5; ctx.strokeRect(28,28,1144,574);
      ctx.strokeStyle = 'rgba(201,169,89,.35)'; ctx.lineWidth = 1; ctx.strokeRect(36,36,1128,558);
      // Left portrait (same-origin safe; monogram fallback on file://)
      var img = document.querySelector('.portrait img');
      var drewImg = false;
      try {
        if(img && img.complete && img.naturalWidth){
          ctx.save();
          ctx.beginPath(); ctx.rect(84,115,250,360); ctx.clip();
          ctx.filter = 'sepia(22%) contrast(104%)';
          var scale = Math.max(250/img.naturalWidth, 360/img.naturalHeight);
          var dw = img.naturalWidth*scale, dh = img.naturalHeight*scale;
          ctx.drawImage(img, 84+(250-dw)/2, 115+(360-dh)/2, dw, dh);
          ctx.restore();
          ctx.strokeStyle = '#7a642e'; ctx.lineWidth = 1.5; ctx.strokeRect(84,115,250,360);
          drewImg = true;
        }
      } catch(e){ drewImg = false; }
      var textX = drewImg ? 386 : 110, maxW = drewImg ? 730 : 980;
      // Kicker
      ctx.fillStyle = '#c9a959'; ctx.font = '500 15px "Be Vietnam Pro",sans-serif';
      ctx.fillText('IN MEMORIAM  ·  WARREN BUFFETT (1930–2026)', textX, 148);
      // Quote / tribute text
      ctx.fillStyle = '#efe8d8'; ctx.font = 'italic 500 36px "Playfair Display",Georgia,serif';
      var lines = wrapLines(ctx, quoteText, maxW);
      lines.forEach(function(ln, idx){ ctx.fillText(ln, textX, 224 + idx*50); });
      // Attribution & colophon
      ctx.fillStyle = '#c9a959'; ctx.font = '400 18px "Be Vietnam Pro",sans-serif';
      ctx.fillText('— ' + attribution, textX, 250 + lines.length*50);
      ctx.fillStyle = '#7f755e'; ctx.font = '400 14px "Be Vietnam Pro",sans-serif';
      ctx.fillText('muse-kien.github.io/warren-buffett-tribute', textX, 552);

      var url;
      try { url = c.toDataURL('image/png'); } catch(e){ return; }
      var modal = document.getElementById('cardModal');
      document.getElementById('cardPreview').src = url;
      document.getElementById('cardDownload').href = url;
      var shareBtn = document.getElementById('cardShare');
      if(navigator.canShare && c.toBlob){
        c.toBlob(function(blob){
          var f = new File([blob], 'warren-buffett-tribute.png', {type:'image/png'});
          if(navigator.canShare({files:[f]})){
            shareBtn.hidden = false;
            shareBtn.onclick = function(){ navigator.share({title:'Warren Buffett (1930–2026)', files:[f]}).catch(function(){}); };
          }
        });
      }
      modal.hidden = false;
    });
  }

  // Attach to each quote in #quotes:
  document.querySelectorAll('#quotes .quote').forEach(function(q){
    var text = q.querySelector('.en').textContent.trim();
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'share-mini'; b.textContent = 'Save as Keepsake Card';
    b.addEventListener('click', function(){ openKeepsake(text, 'Warren Buffett'); });
    q.appendChild(b);
  });
  // Also wire modal close (click backdrop, × button, or Escape) and add the same button
  // inside each rendered guestbook .entry using openKeepsake('“'+t.text+'”', t.name + ' · Memorial Guestbook').

======================================================================
SCORE & RANKED TOP 3 ACTIONS
======================================================================

SCORE: 5/10

TOP 3 ACTIONS (RANKED BY IMPACT):
1. Implement Signature Effect 1 ("Lighting the Vigil") + fix the crooked desktop candle alignment and unguarded localStorage crash — this fixes two real bugs while turning the hero's first interactive moment into an unforgettable, dignified emotional centerpiece.
2. Implement Signature Effect 3 ("Keepsake Tribute Card" client-side PNG generator) on quotes and guestbook entries — turns an isolated localStorage guestbook and static quote list into organic, frame-worthy social shares back to the memorial with zero backend.
3. Implement Signature Effect 2 ("The Snowball Curve" interactive self-drawing SVG chart with Linear/Log toggle) + add @media (prefers-reduced-motion: reduce) — corrects the misleading 4% vs. 0.64% bar ratio and gives visitors a tactile, memorable experience of Buffett's 60-year compounding thesis.
