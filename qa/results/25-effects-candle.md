# Agent 25/40 — lens: effects-candle — model: gemini-4-neon-high

# QA/QC Review — Lens: `effects-candle` (Agent 25 of 40)

The hero candle is the emotional centerpiece of the tribute, positioned directly beneath Buffett’s epitaph against the dark `#100d09` background. Right now, however, it reads as a minimal placeholder: misaligned on desktop, visibly glowing before it is lit, unguarded against storage errors, and lacking the quiet ritual weight a memorial deserves.

---

## CONFIRMED ISSUES (Visible in Source)

### 1. Desktop Geometry Misalignment: Flame Overhangs a 3px Stick
**Quoted CSS:**
```css
.flame{width:16px;height:16px;...}
@media(max-width:820px){.flame{margin:0 auto}}
...
.candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
@media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}
```
**Problem:** Above `820px`, both elements are block-level and left-aligned. The 16px flame centers at `x = 8px`, while the 3px stick sits at `x = 0–3px` — flush against the flame’s left edge instead of beneath its center. A 3px stick also resembles a pin rather than a wax candle, and `margin-top: 2px` creates a floating gap with no wick.
**Fix:** Wrap the flame, wick, and candle body inside a centered inline-flex column (`.candle-vessel`) with a real taper width (`12px × 44px`) and a `1.5px × 6px` wick so alignment is mathematically locked at every viewport width.

### 2. Unlit Candle Displays a Faint Ghost Flame
**Quoted CSS:**
```css
.flame{...;opacity:.16;transform:scale(.72);transition:all .8s ease}
```
**Problem:** Before the visitor clicks, a dim yellow orb (`opacity: .16`) already hovers over the unlit stick. That undermines the before/after moment of lighting a candle in a dark room.
**Fix:** Set the unlit flame to `opacity: 0; transform: scale(.25) translateY(4px); pointer-events: none;` and reveal only the dark charred wick until lit.

### 3. Pendulum Flicker with Wrong Pivot (`transform-origin`)
**Quoted CSS:**
```css
.candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
@keyframes flick{0%,100%{transform:scale(1) rotate(-1.4deg)}50%{transform:scale(1.07) rotate(1.4deg)}}
```
**Problem:** Default `transform-origin` is `50% 50%`, so the bottom of the flame swings sideways off the wick like a metronome. A symmetric 0%/50%/100% loop at 2.6s looks robotic rather than like a live draft.
**Fix:** Anchor `transform-origin: 50% 92%;` and use an irregular multi-stop keyframe cycle (e.g., 0%, 18%, 37%, 54%, 76%, 100%) varying `scaleX`, `scaleY`, and tiny asymmetric lean angles (`-1.2deg` to `+1.6deg`), paired with a separate out-of-phase halo pulse so the rhythm never feels looping.

### 4. Unguarded `localStorage` Can Crash the Entire Page Script
**Quoted JS:**
```js
function renderCandle(){
  if(localStorage.getItem('wb_candle')==='1'){
    zone.classList.add('lit');btn.textContent='Your candle is lit';
    msg.textContent='You have lit a candle in his memory. Thank you.';
  }
}
btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
renderCandle();
```
**Problem:** Unlike the guestbook (`try{return JSON.parse(localStorage.getItem(KEY))||[]}catch(e){return[]}`), the candle accesses `localStorage` without `try/catch`. In privacy-hardened browsers, sandboxed iframes, or quota-exceeded sessions, `renderCandle()` throws on page load and aborts the rest of the IIFE — breaking the compounding bars, calculator, and guestbook.
**Fix:** Wrap both `getItem` and `setItem` in safe storage helpers with an in-memory fallback so the candle still lights smoothly even when persistence is unavailable.

### 5. No `prefers-reduced-motion` Respect
**Quoted CSS:**
```css
.candle-zone.lit .flame{...;animation:flick 2.6s ease-in-out infinite}
```
**Problem:** Continuous infinite flame animation runs regardless of OS accessibility settings.
**Fix:** Add:
```css
@media (prefers-reduced-motion: reduce) {
  .candle-zone.lit .flame,
  .candle-zone.lit .flame-halo,
  .hero.candle-lit::before { animation: none !important; transition-duration: .01ms !important; }
}
```

### 6. Dead-End Button State & Missing Accessibility Semantics
**Quoted HTML & JS:**
```html
<button id="candleBtn" type="button">Light a candle in his memory</button>
<div id="candleMsg"></div>
```
```js
btn.textContent='Your candle is lit';
```
**Problem:** Once lit, `#candleBtn` retains interactive hover styles (`#candleBtn:hover{background:var(--gold);color:#14100a}`), has no `aria-pressed`, and clicking it again silently re-writes `'1'` with zero response. `#candleMsg` has no `aria-live="polite"`, so screen-reader users never hear the confirmation.
**Fix:** Add `aria-pressed="false"` to `#candleBtn` (toggling to `"true"`), add `role="status" aria-live="polite"` to `#candleMsg`, and make subsequent clicks perform a gentle, quiet action ("Send a quiet moment" — pulsing the glow and releasing 3 slow embers) rather than acting like a dead button.

### 7. Boolean-Only Persistence Discards Temporal Memory
**Quoted JS:**
```js
localStorage.setItem('wb_candle','1');
```
**Problem:** Storing `'1'` throws away *when* the visitor lit the candle, blocking anniversary relighting, elapsed-time messaging, or a personal vigil record.
**Fix:** Store a compact JSON payload (with backwards-compatible migration from `'1'`): `{"litAt":"2026-12-02T...","lastRelit":"2026-12-02","count":1}`.

---

## SUGGESTIONS (Elevating the Candle)

1. **Ambient Room Glow (High Impact, Near-Zero Cost):**
   Lighting a candle in a dark room should change the room, not just a 16px dot. Toggling `.candle-lit` on `<header class="hero">` can fade in a wide, warm radial candlelight wash (`rgba(255, 186, 78, 0.11)` tapering to transparent over `520px`) behind the text and gently warm the portrait border (`border-color: #7c6434; box-shadow: 0 0 42px rgba(255, 183, 64, .12)`).

2. **Sparse Particle Embers (Tasteful Restraint):**
   Use a tiny, positioned `<canvas>` (`120×140px`) directly above the wick with a strict cap of 12 particles. On ignition, release 6–7 tiny warm golden embers (`1–2px`, alpha fading over 2.2s with gentle sinusoidal drift). Once settled, emit at most 1 slow ember every 1.8–3.5 seconds. Pause the `requestAnimationFrame` loop whenever the hero scrolls out of view (`IntersectionObserver`), the tab is hidden (`visibilitychange`), or `prefers-reduced-motion` is active. No sparks shower, no campfire noise.

3. **Wall of Candles (Honest Static-Site Design):**
   Because this is a static GitHub Pages site with no backend, **do not fabricate a fake "14,283 candles lit" counter** — Buffett’s entire ethos is honesty. Instead, build a **Vigil Shelf** at the bottom of the hero or above the guestbook combining:
   - **Six Named Milestone Candles** clearly labeled *"Lights from a 96-year life"* (e.g., *Omaha · 1930*, *Graham · 1951*, *Berkshire · 1965*, *Charlie · 1924–2023*, *The Pledge · 2006*, *Farewell · Dec 2026*) — miniature softly flickering CSS tapers with tooltips.
   - **Your Candle(s)** alongside them: your own lit taper (with date lit) plus one quiet miniature taper for each tribute entry stored in `wb_tributes`. If the owner ever adds a tiny Cloudflare Worker later, a single optional `fetch()` can append a real global count without changing the visual language.

4. **Anniversary Relighting (Calendar-Aware Ceremony):**
   Check the visitor’s local month/day against three meaningful Buffett dates:
   - **Aug 30** — Birthday (*"August 30 — honoring Warren Buffett’s birthday. Relight your candle?"*)
   - **Dec 1** — Passing Anniversary (*"December 1 — [N] year(s) in memory of Warren Buffett. Relight your candle?"*)
   - **Nov 28** — Charlie Munger’s Passing (*"November 28 — remembering Warren and Charlie together."*)
   If the visitor previously lit a candle on an earlier date and returns on one of these dates (not yet relit today), display the candle in a gentle **resting ember** state (warm dim wick glow) with a *"Relight for today’s remembrance"* button. Relighting logs the date and increments their personal vigil count (*"Lit 2 times — first on Dec 2, 2026"*).

5. **Sound-Free Ceremony (The Best Overall Elevation):**
   Sound is intrusive on a memorial page (especially in offices or quiet rooms). A choreographed, **100% silent 2-second lighting ceremony** — combining wick catch, flame bloom, ambient room warmth, sparse rising embers, a brief quiet breath of light over the epitaph, and calendar-aware relighting — delivers genuine reverence without a single external asset, audio file, or backend call.

---

## DETAILED SPEC FOR THE BEST ONE: The Sound-Free Candlelight Ceremony

### Design Intent
Replace the instant `opacity` toggle with a **4-beat silent ritual** that feels like striking a match in a quiet study and watching the room soften around Buffett’s portrait:

1. **Beat 1 — Wick Catch (0–320ms):** Clicking the button (or pressing Space/Enter) ignites a pinpoint golden spark at the tip of the charred wick. The button subtly softens its border.
2. **Beat 2 — Flame Bloom & Embers (320–1200ms):** A 3-layer flame (outer amber glow, warm gold teardrop, white-blue inner core anchored at `transform-origin: 50% 92%`) rises smoothly from the wick. Six sparse, slow golden embers drift upward on a local `120×140px` canvas and dissolve.
3. **Beat 3 — Room Warmth (400–1900ms):** Adding `.candle-lit` to `<header class="hero">` washes the dark backdrop with a wide radial candlelight gradient and softly illuminates the gold frame around `assets/buffett-portrait.jpg` and the epitaph quote.
4. **Beat 4 — Stillness & Return Memory (1900ms+):** A live-region status line fades in (`"Lit on December 2, 2026 — burning quietly in his memory."`). Subsequent clicks on the button (*"Pause a moment in his memory"*) trigger a subtle 1.4s breathing pulse of warmth and 3 slow rising embers. Returning on **Aug 30**, **Nov 28**, or **Dec 1** transitions the candle to a resting-ember state inviting an **anniversary relight**.

### Performance, Accessibility & Footprint Budget
- **Zero dependencies, zero audio, zero network calls.**
- **Canvas lifecycle:** `requestAnimationFrame` runs *only* while `.candle-zone` is lit, visible in viewport (`IntersectionObserver`), tab is active (`visibilitychange`), and `prefers-reduced-motion` is not `reduce`. Hard cap: 12 particles.
- **Reduced motion:** Instant warm lit state + static ambient glow, zero flicker loop, zero canvas animation.
- **Screen readers:** `aria-pressed` on the button, `role="status" aria-live="polite"` on `#candleMsg`, `aria-hidden="true"` on visual candle & canvas.
- **Storage resilience:** Safe `try/catch` wrapper with seamless migration from legacy `wb_candle === '1'`.

### Exact Replacement Code

#### 1. HTML (replace `.candle-zone` inside `<header class="hero" id="top">`)
```html
      <div class="candle-zone" id="candleZone">
        <div class="candle-stage" aria-hidden="true">
          <canvas class="ember-canvas" id="emberCanvas" width="120" height="140"></canvas>
          <div class="candle-vessel">
            <div class="flame-wrap">
              <div class="flame-halo"></div>
              <div class="flame-outer"></div>
              <div class="flame-core"></div>
            </div>
            <div class="candle-wick"></div>
            <div class="candle-body"></div>
            <div class="candle-base"></div>
          </div>
        </div>
        <button id="candleBtn" type="button" aria-pressed="false">Light a candle in his memory</button>
        <div id="candleMsg" role="status" aria-live="polite"></div>
      </div>
```

#### 2. CSS (replace `.candle-zone` through `#candleMsg` rules, and add `.hero::before` warmth)
```css
  /* Ambient candlelight wash across the hero */
  .hero::before{
    content:"";position:absolute;inset:0;pointer-events:none;opacity:0;
    background:radial-gradient(620px circle at 58% 66%,rgba(255,186,78,.13) 0%,rgba(218,148,48,.05) 38%,rgba(16,13,9,0) 72%);
    transition:opacity 1.8s ease;
  }
  .hero.candle-lit::before{opacity:1}
  .hero.candle-lit .portrait img{
    border-color:#7c6533;
    box-shadow:0 0 44px rgba(255,183,64,.12);
    transition:border-color 1.6s ease,box-shadow 1.6s ease,filter 1.6s ease;
    filter:sepia(.16) contrast(1.03) brightness(1.03);
  }
  .hero.candle-lit .epitaph{color:#efe7d3;transition:color 1.6s ease}

  /* Candle assembly (centered on both desktop and mobile) */
  .candle-zone{margin-top:34px;position:relative;z-index:1}
  .candle-stage{position:relative;width:120px;height:96px;display:flex;align-items:flex-end;justify-content:center}
  @media(max-width:820px){.candle-stage{margin:0 auto}}
  .ember-canvas{position:absolute;left:0;bottom:42px;width:120px;height:140px;pointer-events:none}
  .candle-vessel{display:flex;flex-direction:column;align-items:center;position:relative}

  /* Multi-layer flame anchored to wick tip */
  .flame-wrap{position:relative;width:24px;height:36px;margin-bottom:-2px;pointer-events:none}
  .flame-halo{
    position:absolute;left:50%;bottom:2px;width:72px;height:72px;margin-left:-36px;border-radius:50%;
    background:radial-gradient(circle,rgba(255,188,76,.42) 0%,rgba(245,148,34,.14) 45%,rgba(245,148,34,0) 72%);
    opacity:0;transform:scale(.3);transition:opacity 1.2s ease,transform 1.2s ease;
  }
  .flame-outer{
    position:absolute;left:50%;bottom:0;width:16px;height:28px;margin-left:-8px;
    border-radius:50% 50% 48% 48%/66% 66% 34% 34%;
    background:radial-gradient(ellipse at 50% 76%,#fff8e0 0%,#ffd76a 38%,#f2931e 74%,rgba(242,147,30,0) 100%);
    transform-origin:50% 92%;opacity:0;transform:scale(.2) translateY(5px);
    transition:opacity .85s cubic-bezier(.2,.8,.2,1),transform .85s cubic-bezier(.2,.8,.2,1);
  }
  .flame-core{
    position:absolute;left:50%;bottom:2px;width:6px;height:12px;margin-left:-3px;
    border-radius:50% 50% 45% 45%/65% 65% 35% 35%;
    background:radial-gradient(ellipse at 50% 82%,rgba(140,185,255,.55) 0%,#fffdf2 48%,rgba(255,244,200,0) 100%);
    transform-origin:50% 92%;opacity:0;transform:scale(.2);
    transition:opacity .9s ease .15s,transform .9s ease .15s;
  }

  /* Resting-ember state (anniversary relight prompt) */
  .candle-zone.ember .candle-wick::after{
    content:"";position:absolute;top:-2px;left:-1.5px;width:4.5px;height:4.5px;border-radius:50%;
    background:#ffae42;box-shadow:0 0 8px 2px rgba(255,160,48,.7);animation:emberPulse 2.4s ease-in-out infinite;
  }

  /* Lit state */
  .candle-zone.lit .flame-halo{opacity:1;transform:scale(1);animation:haloBreathe 3.8s ease-in-out infinite}
  .candle-zone.lit .flame-outer{opacity:1;transform:scale(1);animation:flameFlicker 3.1s ease-in-out infinite}
  .candle-zone.lit .flame-core{opacity:.95;transform:scale(1);animation:flameFlicker 2.3s ease-in-out infinite reverse}

  /* Quiet breathing pulse when revisiting a lit candle */
  .candle-zone.pulse .flame-halo{transform:scale(1.28);opacity:1}

  @keyframes flameFlicker{
    0%,100%{transform:scaleX(1) scaleY(1) rotate(-1deg)}
    18%{transform:scaleX(.96) scaleY(1.05) rotate(.8deg)}
    37%{transform:scaleX(1.03) scaleY(.97) rotate(-1.4deg)}
    58%{transform:scaleX(.97) scaleY(1.07) rotate(1.5deg)}
    79%{transform:scaleX(1.02) scaleY(.99) rotate(-.6deg)}
  }
  @keyframes haloBreathe{
    0%,100%{opacity:.88;transform:scale(.96)}
    50%{opacity:1;transform:scale(1.08)}
  }
  @keyframes emberPulse{
    0%,100%{opacity:.55;transform:scale(.9)}
    50%{opacity:1;transform:scale(1.15)}
  }

  /* Wick, wax body, and subtle dish */
  .candle-wick{position:relative;width:1.5px;height:6px;background:linear-gradient(#2c261d,#5a4d3b);border-radius:1px}
  .candle-body{
    width:13px;height:42px;border-radius:3px 3px 1px 1px;
    background:linear-gradient(90deg,#cfc3a4 0%,#f2ead5 38%,#dfd4b8 78%,#b3a584 100%);
    box-shadow:inset 0 2px 3px rgba(255,255,255,.35),inset 0 -4px 6px rgba(16,13,9,.35);
    transition:box-shadow 1.2s ease;
  }
  .candle-zone.lit .candle-body{
    box-shadow:inset 0 6px 8px rgba(255,190,82,.45),inset 0 -4px 6px rgba(16,13,9,.35);
  }
  .candle-base{width:28px;height:3px;border-radius:50%;background:radial-gradient(ellipse,#594c2e,#251f14 75%,transparent)}

  #candleBtn{
    margin-top:18px;background:transparent;color:#efe8d8;border:1px solid var(--gold);
    padding:12px 28px;font:inherit;font-size:15px;letter-spacing:.06em;cursor:pointer;
    border-radius:2px;transition:background .25s,color .25s,border-color .4s,opacity .3s;
  }
  #candleBtn:hover{background:var(--gold);color:#14100a}
  .candle-zone.lit #candleBtn{border-color:#5f4f28;color:#d6caa9}
  .candle-zone.lit #candleBtn:hover{border-color:var(--gold-soft);background:rgba(168,133,47,.16);color:#efe8d8}
  #candleMsg{margin-top:12px;font-size:14px;color:#bdb193;min-height:22px;transition:opacity .6s ease}

  @media (prefers-reduced-motion:reduce){
    .hero::before,.hero.candle-lit .portrait img,.flame-halo,.flame-outer,.flame-core{transition:none!important}
    .candle-zone.lit .flame-halo,.candle-zone.lit .flame-outer,.candle-zone.lit .flame-core,
    .candle-zone.ember .candle-wick::after{animation:none!important}
  }
```

#### 3. JavaScript (replace `// ---- Candle (persisted per visitor) ----` block)
```js
  // ---- Candle: Sound-Free Ceremony, Embers & Anniversary Relighting ----
  var hero=document.querySelector('.hero');
  var zone=document.getElementById('candleZone'),btn=document.getElementById('candleBtn'),msg=document.getElementById('candleMsg');
  var canvas=document.getElementById('emberCanvas'),ctx=canvas&&canvas.getContext?canvas.getContext('2d'):null;
  var reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var CKEY='wb_candle_v2',LEGACY_KEY='wb_candle';
  var memState=null,embers=[],rafId=null,lastEmit=0,inView=true;

  function todayKey(d){
    return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
  }
  function fmtDate(iso){
    try{return new Date(iso).toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'})}catch(e){return ''}
  }
  function getSpecialDay(d){
    var m=d.getMonth()+1,day=d.getDate(),yr=d.getFullYear();
    if(m===8&&day===30)return{kind:'birthday',label:'August 30 — honoring his '+(yr-1930)+'th birthday',cta:'Relight for his birthday'};
    if(m===12&&day===1&&yr>2026){
      var yrs=yr-2026;
      return{kind:'anniversary',label:'December 1 — '+yrs+(yrs===1?' year':' years')+' in memory of Warren Buffett',cta:'Relight for his anniversary'};
    }
    if(m===11&&day===28)return{kind:'charlie',label:'November 28 — remembering Warren and Charlie together',cta:'Relight for Warren & Charlie'};
    return null;
  }
  function readCandle(){
    if(memState)return memState;
    try{
      var raw=localStorage.getItem(CKEY);
      if(raw){memState=JSON.parse(raw);return memState;}
      if(localStorage.getItem(LEGACY_KEY)==='1'){
        var now=new Date();
        memState={litAt:now.toISOString(),lastRelit:todayKey(now),count:1};
        localStorage.setItem(CKEY,JSON.stringify(memState));
        return memState;
      }
    }catch(e){}
    return null;
  }
  function writeCandle(st){
    memState=st;
    try{localStorage.setItem(CKEY,JSON.stringify(st));}catch(e){}
  }

  // Sparse rising embers (hard-capped at 12 particles)
  function spawnEmber(burst){
    if(reduceMotion||!ctx||embers.length>=12)return;
    embers.push({
      x:60+(Math.random()-0.5)*(burst?10:5),
      y:132-(Math.random()*6),
      vx:(Math.random()-0.5)*0.18,
      vy:-(0.32+Math.random()*(burst?0.45:0.28)),
      r:0.8+Math.random()*1.2,
      life:0,
      maxLife:95+Math.random()*75,
      sway:Math.random()*Math.PI*2
    });
  }
  function tickEmbers(ts){
    if(!zone.classList.contains('lit')||!inView||document.hidden||reduceMotion){
      rafId=null;if(ctx)ctx.clearRect(0,0,canvas.width,canvas.height);return;
    }
    if(ts-lastEmit>2100+Math.random()*1600){spawnEmber(false);lastEmit=ts;}
    ctx.clearRect(0,0,canvas.width,canvas.height);
    for(var i=embers.length-1;i>=0;i--){
      var p=embers[i]; p.life++;
      p.x+=p.vx+Math.sin(p.sway+p.life*0.05)*0.14;
      p.y+=p.vy;
      var t=p.life/p.maxLife;
      var a=t<0.18?(t/0.18):Math.max(0,1-(t-0.18)/0.82);
      ctx.fillStyle='rgba(255,204,102,'+(a*0.78).toFixed(3)+')';
      ctx.beginPath();ctx.arc(p.x,p.y,p.r*(1-t*0.4),0,Math.PI*2);ctx.fill();
      if(p.life>=p.maxLife)embers.splice(i,1);
    }
    rafId=requestAnimationFrame(tickEmbers);
  }
  function startEmbers(burstCount){
    if(reduceMotion||!ctx)return;
    for(var i=0;i<(burstCount||0);i++)spawnEmber(true);
    if(!rafId)rafId=requestAnimationFrame(tickEmbers);
  }

  function renderCandle(justLit){
    var st=readCandle(),now=new Date(),today=todayKey(now),special=getSpecialDay(now);
    if(!st){
      zone.classList.remove('lit','ember');hero.classList.remove('candle-lit');
      btn.setAttribute('aria-pressed','false');
      btn.textContent=special?special.cta:'Light a candle in his memory';
      msg.textContent=special?special.label:'';
      return;
    }
    // Anniversary resting-ember state if lit previously, not yet relit on today's special date
    if(special&&st.lastRelit!==today){
      zone.classList.remove('lit');zone.classList.add('ember');hero.classList.remove('candle-lit');
      btn.setAttribute('aria-pressed','false');
      btn.textContent=special.cta;
      msg.textContent=special.label+' · First lit '+fmtDate(st.litAt)+'.';
      return;
    }
    zone.classList.remove('ember');zone.classList.add('lit');hero.classList.add('candle-lit');
    btn.setAttribute('aria-pressed','true');
    btn.textContent='Pause a moment in his memory';
    var dateTxt=fmtDate(st.litAt);
    var suffix=st.count>1?' · Relit '+st.count+' times':'';
    msg.textContent=(justLit?'Your candle is lit. ':'Burning quietly since '+dateTxt+'. ')+
      (special?special.label:('Thank you for remembering him'+suffix+'.'));
    startEmbers(justLit?6:1);
  }

  btn.addEventListener('click',function(){
    var st=readCandle(),now=new Date(),today=todayKey(now),special=getSpecialDay(now);
    if(!st){
      writeCandle({litAt:now.toISOString(),lastRelit:today,count:1});
      renderCandle(true);
    }else if(special&&st.lastRelit!==today){
      writeCandle({litAt:st.litAt,lastRelit:today,count:(st.count||1)+1});
      renderCandle(true);
    }else{
      // Quiet breathing moment on an already-lit candle
      zone.classList.add('pulse');
      startEmbers(3);
      msg.textContent='A quiet moment held in his memory.';
      setTimeout(function(){zone.classList.remove('pulse');},1400);
    }
  });

  if('IntersectionObserver' in window&&zone){
    new IntersectionObserver(function(es){
      inView=es[0].isIntersecting;
      if(inView&&zone.classList.contains('lit'))startEmbers(0);
    },{threshold:0.05}).observe(zone);
  }
  document.addEventListener('visibilitychange',function(){
    if(!document.hidden&&inView&&zone.classList.contains('lit'))startEmbers(0);
  });
  renderCandle(false);
```

---

## SCORE: 4/10

## TOP 3 ACTIONS (Ranked)

1. **Implement the Sound-Free Candlelight Ceremony (fixed geometry + multi-layer flame + ambient hero/portrait glow + safe `localStorage`).** Immediately resolves all visual alignment, ghost-flame, flicker-pivot, reduced-motion, accessibility, and storage-crash bugs while transforming the hero into a genuinely moving silent ritual.
2. **Add Sparse, Viewport-Gated Rising Embers (`<canvas>` capped at 12 particles).** Gives the flame organic life and tactile reward on ignition and quiet revisit clicks without breaking solemnity or draining CPU/battery.
3. **Upgrade `wb_candle` Persistence to Support Anniversary Relighting (Aug 30, Nov 28, Dec 1) + an Honest Static Vigil Shelf.** Turns a one-time click into an annual memorial tradition and anchors the visitor’s candle alongside real milestones from Buffett’s 96-year life without faking a global counter.
