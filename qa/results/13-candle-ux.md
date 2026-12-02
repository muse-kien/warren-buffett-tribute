# Agent 13/40 — lens: candle-ux — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: candle-ux (Agent 13 of 40)
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html)

================================================================
1. CONFIRMED ISSUES (VISIBLE IN SOURCE)
================================================================

[C1] Desktop flame/stick misalignment, spindly proportions, and pre-lit ghost flame
----------------------------------------------------------------
Quoted code (CSS):
  .flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(circle at 50% 78%,#fff6d8 0 18%,#ffd76a 42%,#f59d23 74%,rgba(245,157,35,0) 76%);opacity:.16;transform:scale(.72);transition:all .8s ease}
  @media(max-width:820px){.flame{margin:0 auto}}
  .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
  @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}

Why it is a bug:
- On viewports > 820px, both .flame (16px wide) and .candle-stick (3px wide) are left-aligned blocks at x=0 inside .candle-zone. The center of the flame sits at x=8px while the center of the stick sits at x=1.5px, leaving the flame hanging 6.5px off-center to the right of the candle body. (They only align on mobile <= 820px where margin:0 auto is added.)
- A 3px-wide .candle-stick reads like a thin line or matchstick rather than a memorial candle, has no wick, and leaves a floating 2px gap below the flame.
- Setting opacity:.16 on the unlit .flame leaves a dim orange ghost flame hovering over an unlit candle instead of showing a dark unlit wick.

Exact replacement (HTML + CSS):
HTML:
  <div class="candle-zone" id="candleZone">
    <div class="candle-vessel" aria-hidden="true">
      <div class="flame"></div>
      <div class="wick"></div>
      <div class="candle-stick"></div>
      <div class="candle-dish"></div>
    </div>
    <div class="candle-actions">
      <button id="candleBtn" type="button" aria-pressed="false">Light a candle in his memory</button>
      <button id="candleShareBtn" type="button" hidden>Share this tribute</button>
      <button id="candleDimBtn" type="button" class="candle-subtle" hidden>Extinguish</button>
    </div>
    <div id="candleMsg" role="status" aria-live="polite"></div>
  </div>

CSS:
  .candle-zone{margin-top:20px}
  .candle-vessel{position:relative;display:inline-flex;flex-direction:column;align-items:center;padding-top:24px;min-width:32px}
  .flame{position:relative;width:14px;height:22px;border-radius:50% 50% 48% 48%/66% 66% 34% 34%;background:radial-gradient(circle at 50% 74%,#fffbe8 0 22%,#ffd76a 48%,#f08a1d 82%,rgba(240,138,29,0) 100%);transform-origin:50% 90%;opacity:0;transform:scale(.2);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.9,.3,1);pointer-events:none}
  .wick{width:2px;height:6px;background:#3a3124;border-radius:1px 1px 0 0;margin-top:-2px;transition:background .6s ease}
  .candle-zone.lit .wick{background:linear-gradient(#ffcf70,#4a3319)}
  .candle-stick{width:14px;height:42px;border-radius:2px 2px 1px 1px;background:linear-gradient(90deg,#d8ceb4,#f1e8d2 45%,#b9ac8c);box-shadow:inset 0 2px 3px rgba(0,0,0,.18);transition:box-shadow 1s ease}
  .candle-zone.lit .candle-stick{box-shadow:inset 0 6px 8px rgba(255,198,92,.45),0 0 12px rgba(255,183,64,.12)}
  .candle-dish{width:28px;height:3px;background:linear-gradient(90deg,#5e4a20,var(--gold),#5e4a20);border-radius:2px;margin-top:1px}


[C2] Animation clash on ignition and missing prefers-reduced-motion support
----------------------------------------------------------------
Quoted code (CSS):
  .flame{...transform:scale(.72);transition:all .8s ease}
  .candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
  @keyframes flick{0%,100%{transform:scale(1) rotate(-1.4deg)}50%{transform:scale(1.07) rotate(1.4deg)}}

Why it is a bug:
- Because @keyframes flick animates transform starting immediately (0s delay), the browser's CSS animation overrides the .8s transform transition the instant .lit is added. The flame jumps directly from scale(.72) to scale(1) rotate(-1.4deg) instead of blooming smoothly.
- box-shadow:0 0 34px 12px on the small .flame box produces a tight, slightly clipped sphere rather than a soft radial halo.
- Neither @keyframes flick nor .reveal / .fill respects prefers-reduced-motion: reduce.

Exact fix (CSS):
  .flame::after{content:"";position:absolute;left:50%;top:55%;width:72px;height:72px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,190,74,.38) 0%,rgba(255,160,48,.12) 45%,rgba(255,160,48,0) 72%);opacity:0;transition:opacity 1.1s ease;pointer-events:none}
  .candle-zone.lit .flame{opacity:1;transform:scale(1);animation:flick 2.8s ease-in-out .9s infinite}
  .candle-zone.lit .flame::after{opacity:1}
  @keyframes flick{0%,100%{transform:scale(1) rotate(-1.2deg)}35%{transform:scale(1.04,.97) rotate(1.1deg)}70%{transform:scale(.98,1.06) rotate(-.6deg)}}
  @media(prefers-reduced-motion:reduce){
    .candle-zone.lit .flame{animation:none}
    .flame,.flame::after,.hero::before,.portrait img,.reveal,.fill{transition:none}
  }
(Delaying flick by .9s lets the ignition transform transition finish before the flicker loop begins.)


[C3] Post-light dead button: #candleBtn remains clickable with zero feedback
----------------------------------------------------------------
Quoted code (HTML + JS + CSS):
  #candleBtn:hover{background:var(--gold);color:#14100a}
  <button id="candleBtn" type="button">Light a candle in his memory</button>
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });

Why it is a bug:
- After lighting, #candleBtn looks and hovers like an active gold CTA button ("Your candle is lit"), yet clicking it again does literally nothing—it overwrites '1' with '1' and sets identical text. There is also no way to extinguish/re-light it or take a follow-up action.

Exact fix (JS, paired with the C1 HTML/CSS):
- Morph #candleBtn into a purposeful next step once lit ("Candle lit · Leave a tribute" which smoothly scrolls to #guestbook and focuses #gName), while revealing "Share this tribute" and a quiet "Extinguish" control. See full JS replacement under C5.


[C4] Accessibility omissions on the candle widget
----------------------------------------------------------------
Quoted code (HTML + CSS):
  <div class="candle-zone" id="candleZone">
    <div class="flame"></div>
    <div class="candle-stick"></div>
    <button id="candleBtn" type="button">Light a candle in his memory</button>
    <div id="candleMsg"></div>
  </div>

Why it is a bug:
- #candleMsg has no aria-live="polite" or role="status", so screen-reader users receive no spoken confirmation when lighting the candle.
- #candleBtn lacks aria-pressed so assistive tech cannot convey unlit vs. lit state.
- .flame and .candle-stick are decorative visual elements lacking aria-hidden="true".
- No explicit :focus-visible style is defined for #candleBtn against the #100d09 dark hero background.

Exact fix:
- Add aria-hidden="true" to .candle-vessel, aria-pressed="false" (toggled dynamically) to #candleBtn, and role="status" aria-live="polite" to #candleMsg (as shown in C1 HTML).
- Add CSS:
  .candle-actions{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:18px}
  @media(max-width:820px){.candle-actions{justify-content:center}}
  #candleBtn:focus-visible,#candleShareBtn:focus-visible,#candleDimBtn:focus-visible{outline:2px solid var(--gold-soft);outline-offset:3px}
  .candle-zone.lit #candleBtn{border-color:rgba(201,169,89,.45);color:var(--gold-soft);background:rgba(168,133,47,.1)}
  #candleShareBtn{background:var(--gold);color:#14100a;border:1px solid var(--gold);padding:12px 22px;font:inherit;font-size:14.5px;font-weight:500;letter-spacing:.04em;cursor:pointer;border-radius:2px;transition:background .25s,border-color .25s}
  #candleShareBtn:hover{background:var(--gold-soft);border-color:var(--gold-soft)}
  .candle-subtle{background:none;border:0;color:#8d8268;font:inherit;font-size:13.5px;cursor:pointer;padding:6px 4px;text-decoration:underline;text-underline-offset:4px}
  .candle-subtle:hover{color:#cfc4a4}


[C5] Unguarded localStorage access can crash the entire page script
----------------------------------------------------------------
Quoted code (JS):
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      ...
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
  renderCandle();

Why it is a bug:
- Unlike load() in the guestbook below, renderCandle() calls localStorage.getItem('wb_candle') without try/catch, and executes immediately inside the single page-level IIFE before the compound calculator and guestbook are initialized. In browsers or embedded webviews where storage access throws SecurityError, renderCandle() aborts the entire <script>, breaking the sliders and guestbook too. (Note: guestbook submit's localStorage.setItem(KEY, ...) is similarly unguarded.)
- Storing only the bare string '1' discards useful personal persistence such as when the candle was lit, and has no fallback state if storage is disabled (the button should still light the candle in memory for the current session even if persistence fails).

Exact replacement (JS):
  function readStore(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function writeStore(k,v){try{localStorage.setItem(k,v);return true}catch(e){return false}}
  function removeStore(k){try{localStorage.removeItem(k);return true}catch(e){return false}}

  var CANDLE_KEY='wb_candle',memCandle=null,shareTimer=null;
  var hero=document.getElementById('top'),
      zone=document.getElementById('candleZone'),
      btn=document.getElementById('candleBtn'),
      shareBtn=document.getElementById('candleShareBtn'),
      dimBtn=document.getElementById('candleDimBtn'),
      msg=document.getElementById('candleMsg');

  function getCandleState(){
    var raw=readStore(CANDLE_KEY);
    if(raw==='1')return {lit:true,litAt:null};
    if(raw){
      try{var p=JSON.parse(raw);if(p&&p.lit)return p;}catch(e){}
    }
    return memCandle;
  }
  function fmtCandleDate(iso){
    if(!iso)return '';
    var d=new Date(iso);
    return isNaN(d.getTime())?'':d.toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'});
  }
  function renderCandle(){
    var state=getCandleState(),isLit=!!state;
    zone.classList.toggle('lit',isLit);
    if(hero)hero.classList.toggle('candle-lit',isLit);
    btn.setAttribute('aria-pressed',isLit?'true':'false');
    shareBtn.hidden=!isLit;
    dimBtn.hidden=!isLit;
    if(isLit){
      var dt=fmtCandleDate(state.litAt);
      btn.textContent='Candle lit · Leave a tribute';
      msg.textContent=dt
        ? 'Your candle is burning in his memory (lit '+dt+').'
        : 'Your candle is burning in his memory. Thank you.';
    } else {
      btn.textContent='Light a candle in his memory';
      msg.textContent='';
    }
  }
  btn.addEventListener('click',function(){
    if(getCandleState()){
      var gb=document.getElementById('guestbook'),gn=document.getElementById('gName');
      if(gb)gb.scrollIntoView({behavior:'smooth'});
      if(gn)setTimeout(function(){gn.focus({preventScroll:true});},450);
      return;
    }
    var state={lit:true,litAt:new Date().toISOString()};
    memCandle=state;
    writeStore(CANDLE_KEY,JSON.stringify(state));
    renderCandle();
  });
  dimBtn.addEventListener('click',function(){
    memCandle=null;
    removeStore(CANDLE_KEY);
    renderCandle();
  });
  renderCandle();
  window.addEventListener('storage',function(ev){if(ev.key===CANDLE_KEY)renderCandle();});


[C6] Relative og:image breaks link previews when the candle/memorial is shared
----------------------------------------------------------------
Quoted code (HTML <head>):
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/buffett-portrait.jpg">

Why it is a bug:
- Open Graph og:image requires an absolute HTTPS URL; many social crawlers and messaging apps ignore relative paths like assets/buffett-portrait.jpg, stripping Warren's portrait when a visitor shares the page after lighting a candle. og:url, image dimensions, and twitter:card are also omitted.

Exact replacement (HTML <head>):
  <link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
  <meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
  <meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
  <meta property="og:type" content="website">
  <meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
  <meta property="og:image:width" content="798">
  <meta property="og:image:height" content="1153">
  <meta property="og:image:alt" content="Portrait of Warren Buffett in Omaha, 2010">
  <meta name="twitter:card" content="summary_large_image">


[C7] Guestbook copy promises candle+message continuity, but the two are disconnected
----------------------------------------------------------------
Quoted code (HTML + JS):
  <p>Your words are saved in this browser, so every time you return, your candle and your message to him are still here.</p>
  ...
  list.unshift({name:name,text:text,date:new Date().toLocaleString('en-US')});
  localStorage.setItem(KEY,JSON.stringify(list.slice(0,100)));

Why it is an issue:
- Signing the guestbook does not acknowledge whether your candle is lit, and your candle is not tied to your tribute entries—making the paired promise feel bolted on rather than unified. Also, localStorage.setItem here lacks try/catch.


================================================================
2. SUGGESTIONS (MAKING THE CANDLE THE SIGNATURE MOMENT)
================================================================

[S1] "Warm the Room": Let the candle illuminate the Hero and Portrait
Right now, lighting the candle only flips a 16x16 div. Because .hero uses dark #100d09 and sits right beside Buffett's portrait, turning the click into an atmospheric shift makes the candle feel monumental with ~10 lines of CSS:
  .hero::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;background:radial-gradient(circle at 46% 62%,rgba(232,168,56,.16) 0%,rgba(201,169,89,.06) 34%,rgba(16,13,9,0) 68%);transition:opacity 1.4s ease}
  .hero.candle-lit::before{opacity:1}
  .hero .wrap{position:relative;z-index:1}
  .portrait img{transition:box-shadow 1.4s ease,filter 1.4s ease}
  .hero.candle-lit .portrait img{filter:sepia(.14) contrast(1.03) brightness(1.03);box-shadow:0 0 44px rgba(218,165,68,.18)}
When the visitor lights the candle, warm amber light slowly washes across the dark background and catches the gold border of Warren's 2010 Omaha portrait. Quiet, dignified, zero clutter.

[S2] Zero-backend Shareability ("Share This Tribute" + Optional Keepsake Card)
Add a "Share this tribute" button revealed only once the candle is lit (already wired in C1/C5), using navigator.share on mobile and clipboard copy on desktop:
  shareBtn.addEventListener('click',function(){
    var url=(location.protocol.indexOf('http')===0)?(location.origin+location.pathname+'#candleZone'):'https://muse-kien.github.io/warren-buffett-tribute/#candleZone';
    var text='I lit a candle in memory of Warren Buffett (1930–2026). “Someone’s sitting in the shade today because someone planted a tree a long time ago.”';
    if(navigator.share){
      navigator.share({title:'Warren Buffett (1930–2026) — A Memorial Tribute',text:text,url:url}).catch(function(){});
      return;
    }
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(text+' '+url).then(function(){
        msg.textContent='Tribute message and link copied to clipboard.';
        clearTimeout(shareTimer);
        shareTimer=setTimeout(renderCandle,3200);
      }).catch(function(){msg.textContent='Share this link: '+url;});
    } else {
      msg.textContent='Share this link: '+url;
    }
  });
Optional stretch enhancement: add a client-side Canvas-generated keepsake PNG download ("Save candle card") rendering the lit candle, "1930 — 2026", and a chosen quote on #100d09 parchment/gold—giving visitors something tangible to post on LinkedIn or X without any backend.

[S3] Unify the Candle and the Memorial Guestbook
In the guestbook submit handler, record whether the visitor has lit a candle (candle: !!getCandleState()) and use writeStore(KEY, ...) safely. In render(), display a subtle amber candle emblem next to entries written by candle-lighters, and offer an optional checkbox in #guestForm ("Also light a candle with my tribute" when unlit) so the two personal acts reinforce each other.

[S4] Maintain Omaha Restraint (What to Avoid)
Do NOT add a fake or simulated global candle counter (e.g., hardcoded base + Math.random()), sound effects, or share popups/modals. A real counter would require a small backend (like Cloudflare Workers KV or Supabase), and faking grief metrics undermines the honesty that defines Buffett's own letters.

================================================================
SCORE & TOP 3 ACTIONS
================================================================

SCORE: 4/10

TOP 3 ACTIONS (RANKED):
1. Fix the candle geometry, ignition choreography, and dead post-click button (C1 + C2 + C3 + C4): center the flame over a proper wick/pillar/dish, delay the flicker animation so ignition blooms smoothly, guard with prefers-reduced-motion, add aria-pressed/aria-live, and turn the lit button into a smooth jump to the guestbook with an Extinguish option.
2. Elevate the click into the page's signature moment with "Warm the Room" ambient lighting (S1) and safe, timestamped localStorage persistence (C5) so lighting the candle illuminates the portrait and hero while never risking a script crash when storage is restricted.
3. Unlock shareability end-to-end (C6 + S2): fix og:image to the full absolute HTTPS URL with dimensions and twitter:card, and add a clean "Share this tribute" action (Web Share API + clipboard fallback) right beside the lit candle.
