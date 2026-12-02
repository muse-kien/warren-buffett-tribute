# Agent 23/40 — lens: effects-motion — model: gemini-4-neon-high

# QA/QC Review — Lens: `effects-motion` (Agent 23 of 40)

Overall tone assessment: The page's instincts are appropriately restrained—nothing is flashy or disrespectful. However, the existing motion implementation has several concrete technical defects (accessibility, alignment, layout thrashing, fragile scroll triggers, and numeric jitter) and misses opportunities for quiet, dignified motion craft suited to a memorial.

---

## CONFIRMED ISSUES (Visible in Source)

### 1. Zero `prefers-reduced-motion` Support (Accessibility Defect)
All animations, smooth scrolling, scroll reveals, and the infinite candle flicker run unconditionally, ignoring the user's OS reduced-motion preference (WCAG 2.3.3).

**Quoted source:**
```css
html{scroll-behavior:smooth}
.reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
.candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
.fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
```

**Exact fix:**
Add a `@media (prefers-reduced-motion: reduce)` block at the end of `<style>`:
```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .reveal, .reveal.in { opacity: 1; transform: none; transition: none; }
  .candle-zone.lit .flame,
  .candle-zone.lit .flame::after { animation: none; transition: none; }
  .fill { transition: none; }
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

### 2. `.reveal` Hides Almost the Entire Page Without JS or When Printed
Because `.reveal` defaults to `opacity: 0` unconditionally in CSS, almost every section below the hero becomes invisible if JavaScript fails, is blocked, or if a visitor prints/saves the tribute as PDF without first scrolling to the bottom.

**Quoted source:**
```css
.reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
.reveal.in{opacity:1;transform:none}
```

**Exact fix:**
Add a tiny inline script in `<head>` (before `<style>`) to mark JS availability, scope the hidden initial state to `.js`, and restore visibility for print:
```html
<script>document.documentElement.classList.add('js');</script>
```
```css
.js .reveal {
  opacity: 0;
  transform: translateY(14px);
  transition: opacity .85s cubic-bezier(.22, 1, .36, 1), transform .85s cubic-bezier(.22, 1, .36, 1);
}
.js .reveal.in { opacity: 1; transform: none; }
@media print {
  .js .reveal { opacity: 1 !important; transform: none !important; }
}
```

---

### 3. Candle Flame Misalignment on Desktop, Detached Rotation Pivot, Mechanical Flicker, and `transition: all`
Four concrete motion/visual bugs affect the memorial centerpiece:
1. **Desktop misalignment:** `.flame` is `16px` wide and `.candle-stick` is `3px` wide; above `820px`, both flush left (`x = 0`), placing the candle stick under the left edge of the flame instead of centered beneath it.
2. **Wrong pivot (`transform-origin`):** Default `50% 50%` rotates the flame around its middle, detaching its base from the wick.
3. **Robotic pendulum loop:** `@keyframes flick` is a symmetric 2-step oscillation (`-1.4deg` to `+1.4deg` every `2.6s`) with a completely frozen `box-shadow`, reading as mechanical rather than alive.
4. **`transition: all`:** Used on both `.flame` and `#candleBtn`, causing unintended property transitions and non-composited repaints.

**Quoted source:**
```css
.flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(circle at 50% 78%,#fff6d8 0 18%,#ffd76a 42%,#f59d23 74%,rgba(245,157,35,0) 76%);opacity:.16;transform:scale(.72);transition:all .8s ease}
@media(max-width:820px){.flame{margin:0 auto}}
.candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}
@keyframes flick{0%,100%{transform:scale(1) rotate(-1.4deg)}50%{transform:scale(1.07) rotate(1.4deg)}}
.candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
@media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}
#candleBtn{margin-top:20px;background:transparent;color:#efe8d8;border:1px solid var(--gold);padding:12px 28px;font:inherit;font-size:15px;letter-spacing:.06em;cursor:pointer;border-radius:2px;transition:all .25s}
```

**Exact fix:**
Wrap `.flame` and `.candle-stick` in a centered `.candle-figure`, anchor `transform-origin` to the wick (`50% 92%`), move the glow to a GPU-composited `::after` halo pulsing on a non-harmonic period (`4.3s` vs `3.1s`), and replace `transition: all` with explicit properties:
```html
<div class="candle-figure" aria-hidden="true">
  <div class="flame"></div>
  <div class="candle-stick"></div>
</div>
```
```css
.candle-figure {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}
.flame {
  position: relative;
  width: 14px;
  height: 20px;
  border-radius: 50% 50% 50% 50% / 64% 64% 36% 36%;
  background: radial-gradient(circle at 50% 76%, #fff9e6 0 22%, #ffd76a 48%, #f0951e 78%, rgba(240,149,30,0) 100%);
  opacity: .14;
  transform: scale(.65);
  transform-origin: 50% 92%;
  transition: opacity .9s ease, transform .9s cubic-bezier(.22, 1, .36, 1);
}
.flame::after {
  content: "";
  position: absolute;
  inset: -26px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255,190,82,.42) 0%, rgba(255,165,48,.12) 45%, transparent 72%);
  opacity: 0;
  transform: scale(.7);
  transition: opacity 1.2s ease, transform 1.2s ease;
  pointer-events: none;
}
.candle-zone.lit .flame {
  opacity: 1;
  transform: scale(1);
  animation: flameSway 3.1s ease-in-out infinite;
}
.candle-zone.lit .flame::after {
  opacity: 1;
  transform: scale(1);
  animation: haloBreathe 4.3s ease-in-out infinite;
}
@keyframes flameSway {
  0%, 100% { transform: scaleY(1) scaleX(1) rotate(-1.2deg); }
  22%      { transform: scaleY(1.06) scaleX(.96) rotate(.9deg); }
  47%      { transform: scaleY(.97) scaleX(1.03) rotate(-.5deg); }
  74%      { transform: scaleY(1.04) scaleX(.98) rotate(1.3deg); }
}
@keyframes haloBreathe {
  0%, 100% { opacity: .82; transform: scale(.96); }
  40%      { opacity: 1;   transform: scale(1.08); }
  70%      { opacity: .88; transform: scale(1.01); }
}
.candle-stick {
  width: 3px;
  height: 40px;
  background: linear-gradient(#e8dfc8, #b7ab8c);
  border-radius: 2px;
  margin-top: 1px;
}
#candleBtn {
  margin-top: 20px;
  background: transparent;
  color: #efe8d8;
  border: 1px solid var(--gold);
  padding: 12px 28px;
  font: inherit;
  font-size: 15px;
  letter-spacing: .06em;
  cursor: pointer;
  border-radius: 2px;
  transition: background-color .25s ease, color .25s ease, border-color .25s ease;
}
```

---

### 4. Compounding Bar Chart Animates `width` (Layout Thrashing) and Observes a Zero-Width Element
Animating `width` forces layout + paint on every frame. Worse, observing `.fill` while its `width` is `0` with `threshold: .35` is fragile (a `0 x 30` box has zero area), and observing each bar independently desynchronizes the comparison while giving the 4% bar the same `1.6s` duration as the 100% bar.

**Quoted source:**
```css
.fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
```
```html
<div class="track"><div class="fill" data-w="100"></div></div>
...
<div class="track"><div class="fill sp" data-w="4"></div></div>
```
```js
var fills=document.querySelectorAll('.fill');
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.style.width=e.target.dataset.w+'%';io.unobserve(e.target);}})},{threshold:.35});
  fills.forEach(function(f){io.observe(f)});
} else { fills.forEach(function(f){f.style.width=f.dataset.w+'%'}); }
```

**Exact fix:**
Give each `.fill` its target width upfront (or via `--w`), hide it via `transform: scaleX(0)` anchored left, observe the parent `.bars` container, and sequence the two bars so S&P 500 settles quickly before Berkshire sweeps across:
```html
<div class="bars" id="compoundBars">
  <div class="bar-row">
    <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
    <div class="track"><div class="fill brk" style="width:100%"></div></div>
  </div>
  <div class="bar-row">
    <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
    <div class="track"><div class="fill sp" style="width:1.2%;min-width:6px"></div></div>
  </div>
</div>
```
```css
.fill {
  height: 100%;
  background: linear-gradient(90deg, #8a6d24, var(--gold-soft));
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 1.8s cubic-bezier(.16, 1, .3, 1) .35s;
}
.fill.sp {
  background: linear-gradient(90deg, #4c4636, #7d7460);
  transition: transform .55s cubic-bezier(.22, 1, .36, 1) 0s;
}
.bars.grown .fill { transform: scaleX(1); }
```
```js
var bars = document.getElementById('compoundBars');
if (bars && 'IntersectionObserver' in window) {
  var bio = new IntersectionObserver(function (es) {
    if (es[0].isIntersecting) {
      bars.classList.add('grown');
      bio.disconnect();
    }
  }, { threshold: .3 });
  bio.observe(bars);
} else if (bars) {
  bars.classList.add('grown');
}
```
*(Note: `$39,154 / $6,088,896` is `0.64%`; using `width: 1.2%; min-width: 6px` keeps it visible without inflating it 6x like `data-w="4"` does.)*

---

### 5. Horizontal Numeric Jitter While Scrubbing the Compound Calculator
Playfair Display uses proportional figures by default. Dragging any of the three range sliders causes `#calcOut` and the `<output>` readouts to jitter left and right on every frame as digit widths change.

**Quoted source:**
```css
.calc label output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft)}
.calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(34px,5.4vw,50px);font-weight:700;color:#f2ead6}
```

**Exact fix:**
```css
.calc label output,
.calc .result .big,
.bar-row .bar-lbl b,
.stat .num {
  font-variant-numeric: lining-nums tabular-nums;
}
```

---

### 6. Abrupt Hover and Submission State Changes
Navigation links, the guestbook submit button, and newly posted guestbook tributes snap abruptly without transitions, breaking the calm, cohesive motion language of the rest of the page.

**Quoted source:**
```css
nav a{color:#cfc4a4;text-decoration:none;font-size:13.5px;letter-spacing:.18em;text-transform:uppercase}
nav a:hover{color:var(--gold-soft)}
.guest button{background:var(--gold);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
.guest button:hover{background:#93762a}
```

**Exact fix:**
```css
nav a { transition: color .22s ease; }
.guest button { transition: background-color .22s ease, transform .15s ease; }
.guest button:active { transform: translateY(1px); }
```
And when a visitor submits a tribute, pass a `justAdded` flag to `render(true)` and animate only the first entry:
```css
@keyframes entryArrive {
  from { opacity: 0; transform: translateY(8px); border-color: var(--gold); }
  to   { opacity: 1; transform: none; border-color: var(--line); }
}
.entry.just-added { animation: entryArrive .75s cubic-bezier(.22, 1, .36, 1) both; }
```

---

## SUGGESTIONS (Tasteful Memorial-Appropriate Additions)

### 1. Warm Ambient Light Wash When the Candle Is Lit (Ceremonial Payoff)
When a visitor clicks **Light a candle in his memory**, the hero's dark backdrop (`--dark`) stays completely unchanged. Adding a subtle, warm radial gradient on `.hero::after` that fades in over `1.6s` when the candle is lit—plus a one-shot ignition bloom on click—makes lighting the candle genuinely moving without adding visual clutter.

```css
.hero::after {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(circle at 58% 72%, rgba(201, 169, 89, .10) 0%, transparent 55%);
  opacity: 0;
  transition: opacity 1.8s ease;
  pointer-events: none;
}
.hero.candle-lit::after { opacity: 1; }
```
Toggle `document.querySelector('.hero').classList.add('candle-lit')` inside `renderCandle()`.

### 2. Subtle Sibling Stagger & Hairline `.rule` Draw-In
Currently all 6 lesson cards and 4 daily-life items fade in simultaneously, while `.lcard` (Letters) has no reveal at all. Adding a gentle `70ms` stagger across grid siblings and animating each section's gold `.rule` divider from the center out (`scaleX(0)` to `scaleX(1)`) feels like ink settling on archival stationery:
```css
.js .rule {
  transform: scaleX(0);
  transition: transform .9s cubic-bezier(.22, 1, .36, 1) .15s;
}
.js .sec-head.in .rule { transform: scaleX(1); }

.cards .card:nth-child(2), .day .item:nth-child(2), .lgrid .lcard:nth-child(2) { transition-delay: 70ms; }
.cards .card:nth-child(3), .day .item:nth-child(3), .lgrid .lcard:nth-child(3) { transition-delay: 140ms; }
.cards .card:nth-child(4), .day .item:nth-child(4), .lgrid .lcard:nth-child(4) { transition-delay: 210ms; }
.cards .card:nth-child(5) { transition-delay: 280ms; }
.cards .card:nth-child(6) { transition-delay: 350ms; }
```
*(Add `class="lcard reveal"` to the 4 letter links so all major sections share a consistent cadence.)*

### 3. Illuminated Timeline Markers as You Read His 96 Years
Each `.tl-item::before` circle is static today. Letting each timeline dot quietly fill with soft gold when `.tl-item.in` triggers (with a subtle radial halo transition over `0.6s`) marks the passage of his life from 1930 to 2026 as the visitor scrolls:
```css
.tl-item::before {
  transition: background-color .6s ease .2s, box-shadow .6s ease .2s;
}
.tl-item.in::before {
  background: var(--gold);
  box-shadow: 0 0 0 4px rgba(168, 133, 47, .18);
}
```

### 4. Quiet 2px Gold Reading-Progress Hairline Under the Sticky Nav
A hairline progress bar (`height: 2px; background: var(--gold-soft); opacity: .65; transform-origin: left; transform: scaleX(0)`) at the bottom edge of `<nav>`, updated via `requestAnimationFrame` on scroll (or CSS `animation-timeline: scroll()` where supported), gives longform readers a calm sense of place across a 10-section memorial.

### 5. Live Compounding Curve Inside the Calculator
Inside `.calc`, a minimal inline SVG curve (`stroke: var(--gold-soft)`, ~120px tall) showing the user's chosen curve against Berkshire's 19.9% curve as they drag the sliders would visualize the "snowball" far better than text alone—zero external dependencies, ~20 lines of JS.

---

## What to NEVER Add on a Memorial Page

1. **No celebratory particles, confetti, or sparkles** when lighting the candle or signing the guestbook—deeply discordant on an obituary/memorial.
2. **No animated odometer / slot-machine number count-ups** on `96` years, `$1.2 trillion`, or `$72B+`—spinning someone's lifespan like a casino counter or SaaS vanity metric undermines solemnity.
3. **No financial gimmicks**—no scrolling stock tickers, rising green arrows, floating coins, or candlestick animations; this honors a human life and philosophy, not a brokerage dashboard.
4. **No bouncy, elastic, or spring-overshoot easing** (`cubic-bezier` values > 1, `bounce`, `rubberBand`)—playful physics feels disrespectful. Always use smooth, damped deceleration (`cubic-bezier(.22, 1, .36, 1)`).
5. **No scroll-jacking, artificial smooth-scroll libraries, or heavy multi-layer parallax**—disorients readers (especially older admirers of Buffett) and triggers vestibular discomfort.
6. **No theatrical hero preloader or `opacity: 0` curtain-raise on the portrait**—his portrait, name, and dates (`1930 — 2026`) should greet visitors immediately at first paint.
7. **No autoplay background music, cursor trails, 3D card flips, or additional infinite loops**—the lit candle should be the *only* continuous motion on the entire page, and even it must pause under `prefers-reduced-motion: reduce`.

---

SCORE: 5/10

## TOP 3 Actions (Ranked)

1. **Add `@media (prefers-reduced-motion: reduce)` and gate `.reveal` behind `.js` + `@media print`** — fixes the primary accessibility violation and guarantees the memorial never renders blank without JS or when printed.
2. **Rebuild the candle flame and lighting ritual** — wrap `.flame` and `.candle-stick` in a centered `.candle-figure`, anchor `transform-origin` at the wick, replace the 2-step metronome with a dual-layer organic flame + breathing halo + subtle hero warm glow, and remove `transition: all`.
3. **Refactor the compounding bar animation to GPU-composited `scaleX()` observed on `.bars` (plus `tabular-nums` on the calculator)** — eliminates the fragile zero-width `IntersectionObserver` trigger, stops layout thrashing, choreographs the S&P 500 vs. Berkshire reveal, and removes live-scrubbing numeric jitter.
