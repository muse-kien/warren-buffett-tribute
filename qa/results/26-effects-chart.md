# Agent 26/40 — lens: effects-chart — model: gemini-4-neon-high

# QA/QC Review — Lens: `effects-chart` (Agent 26 of 40)

Focus: The `#compound` chart, animated counters, draw-on line chart vs. bars, and year-by-year snowball calculator visualization.

---

## CONFIRMED ISSUES (Visible in Source)

### 1. Visual Scale Distortion on the S&P 500 Bar (6.2x Exaggeration)
**Quoted source:**
```html
<div class="bar-row">
  <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
  <div class="track"><div class="fill" data-w="100"></div></div>
</div>
<div class="bar-row">
  <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
  <div class="track"><div class="fill sp" data-w="4"></div></div>
</div>
```
**Problem:** `$39,154 / $6,088,896 = 0.64%`, not `4%`. Setting `data-w="4"` inflates the S&P 500 bar by **6.2×** with no "not to scale" disclosure. Worse, at true scale (`0.64%`), the bar shrinks to ~4.9px on desktop (~2px on mobile) — proving that two linear horizontal bars are the wrong chart type for a 155:1 exponential ratio.

**Immediate fix (if keeping bars temporarily):** Set `data-w="0.64"` with `min-width: 4px` and add an explicit scale note, OR replace the two bars with a draw-on line chart featuring a **Linear / Log** toggle (spec below).

---

### 2. Apples-to-Oranges Date Mismatch Between Berkshire and S&P 500 Figures
**Quoted source:**
```html
<h2>$100, Left Alone for 60 Years</h2>
...
<div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
...
<div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
...
<p class="note">Per Berkshire Hathaway's annual reports: per-share market value rose 5,502,284% from 1964–2024 (S&amp;P 500: 39,054%) — about 19.9% compounded annually for six decades — and kept growing through 2025, his final year.</p>
```
**Problem:** `$100 × (1 + 390.54) = $39,154` is the **1964–2024** S&P 500 figure, while `$6,088,896` reflects Berkshire updated through **2025** (versus `$5,502,384` for 1964–2024). Comparing Berkshire through 2025 against the S&P 500 frozen at 2024 quietly omits a full year of S&P 500 returns.

**Fix:** Align both series to the exact same cutoff date and cite it in the subheading — either both audited 1964–2024 (`$5,502,384` vs. `$39,154` per the 2024 Annual Report), or both updated through Dec 31, 2025 (`$6,088,896` vs. the matching 1964–2025 S&P 500 total-return figure).

---

### 3. `IntersectionObserver` Observes Zero-Width `.fill` Elements
**Quoted source:**
```css
.fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
```
```js
var fills=document.querySelectorAll('.fill');
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.style.width=e.target.dataset.w+'%';io.unobserve(e.target);}})},{threshold:.35});
  fills.forEach(function(f){io.observe(f)});
}
```
**Problem:** `.fill` starts at `width: 0` (0px² bounding box). Observing a zero-area element with `threshold: .35` triggers inconsistent `intersectionRatio` calculations across engines and can stall or mis-fire.

**Exact replacement:** Observe `.bars` (which has real dimensions) instead of `.fill`:
```js
var barsWrap = document.querySelector('.bars');
var fills = document.querySelectorAll('.fill');
if (barsWrap && 'IntersectionObserver' in window) {
  var io = new IntersectionObserver(function(es) {
    if (es[0].isIntersecting) {
      fills.forEach(function(f) { f.style.width = f.dataset.w + '%'; });
      io.disconnect();
    }
  }, { threshold: 0.35 });
  io.observe(barsWrap);
} else {
  fills.forEach(function(f) { f.style.width = f.dataset.w + '%'; });
}
```

---

### 4. Calculator Static HTML Fallback Disagrees with JS Output & Contradictory Note Logic
**Quoted source:**
```html
<div class="result">
  <div class="big" id="calcOut">$174,494</div>
  <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
</div>
```
```js
cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";
```
**Problems (three distinct bugs):**
1. **Static vs. runtime mismatch:** `$10,000 × 1.199^30 = $2,315,155`, NOT `$2,375,704` (which is roughly `20%`). The DOM flashes from `$2,375,704` to `$2,315,155` on load.
2. **Mathematically inverted copy:** Comparing `$174,494` (at 10% for 30y) against `$2,315,155` (at 19.9% for 30y) holds the decades **constant** and changes **only the rate** — so saying *"the gap is not the rate. It's the decades."* directly contradicts the numbers right next to it.
3. **Broken edge cases:** When the user drags `Annual return` to `20%` (higher than Berkshire) or `Years` to `1 year`, the note still claims there is a Berkshire gap caused by "the decades."

**Exact fix:** Update static HTML to `$2,315,155` and make `cNote` genuinely illustrate *time* (comparing the user's own rate with +10 years, or showing how much of their ending wealth arrives in the final 10 years):
```js
var val = a * Math.pow(1 + r, y);
var brk = a * Math.pow(1.199, y);
var last10 = y > 10 ? Math.round((1 - Math.pow(1 + r, -10)) * 100) : null;
cNote.textContent = (last10 !== null && r > 0)
  ? last10 + '% of this arrives in the final 10 years alone. At Berkshire’s 19.9% over ' + y + ' years: ' + fmtCompact(brk) + '.'
  : 'At Berkshire’s 19.9% over ' + y + (y === 1 ? ' year: ' : ' years: ') + fmtCompact(brk) + '.';
```

---

### 5. Missing `tabular-nums`, Mobile Overflow at Max Slider Values, Unbound `<label>`s, and No `prefers-reduced-motion`
**Quoted source:**
```css
.calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(34px,5.4vw,50px);font-weight:700;color:#f2ead6}
```
```html
<div class="ctl">
  <label>Starting amount <output id="oAmt">$10,000</output></label>
  <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
</div>
```
**Problems:**
1. **Horizontal jitter:** Playfair Display lacks `font-variant-numeric: tabular-nums lining-nums` on `.calc .result .big`, `.calc label output`, `.bar-row .bar-lbl b`, and `.stat .num`, so dragging sliders or animating counters causes horizontal wiggle.
2. **Mobile overflow:** At `$100,000`, `20%`, `60 years`, `fmt()` outputs `$5,634,751,435` (14 characters). At 34px+ inside `.calc` (`padding: 30px`), it overflows 320–375px screens.
3. **Accessibility:** `<label>` elements omit `for="rAmt"`, `for="rRate"`, `for="rYrs"` (and `<output>` omits `for`), leaving screen readers with unlabeled sliders. `#calcOut` lacks `aria-live="polite"`.
4. **Motion sensitivity:** No `@media (prefers-reduced-motion: reduce)` rule exists for `.fill`, `.reveal`, or `.flame`.

**Exact fix:**
```css
.stat .num, .bar-row .bar-lbl b, .calc label output, .calc .result .big {
  font-variant-numeric: tabular-nums lining-nums;
}
.calc .result .big {
  font-size: clamp(30px, 5.2vw, 50px);
  overflow-wrap: anywhere;
}
@media (prefers-reduced-motion: reduce) {
  .reveal, .fill, .flame { transition: none !important; animation: none !important; }
  .reveal { opacity: 1; transform: none; }
}
```
```html
<div class="ctl">
  <label for="rAmt">Starting amount <output id="oAmt" for="rAmt">$10,000</output></label>
  <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
</div>
<!-- Same pattern for rRate / rYrs; add aria-live="polite" on #calcOut -->
```
```js
function fmtCompact(n) {
  if (n >= 1e9) return '$' + (n / 1e9).toFixed(2) + 'B';
  if (n >= 1e7) return '$' + (n / 1e6).toFixed(2) + 'M';
  return '$' + Math.round(n).toLocaleString('en-US');
}
```

---

### 6. Zero Visual Feedback in the Calculator & Missing Compounding Curve Story
**Quoted source:** `.calc` renders only three `<input type="range">` controls and two text nodes (`#calcOut`, `#calcNote`).
**Problem:** Compounding is an *exponential shape* problem — human brains understand it visually, not from two static numbers. Neither the 2-bar section nor the calculator shows the signature "flat for 30 years, vertical for the last 20" snowball trajectory.

---

## SUGGESTIONS — Recommended Upgrade Spec (`effects-chart`)

All upgrades below require **zero external libraries**, fit inside the single `index.html` (~5–6 KB uncompressed), and match the existing dark editorial palette (`#100d09`, `#c9a959`, Playfair Display).

### Upgrade 1: Replace the Two Static Bars with a Draw-On SVG Line Chart (1964–2024/25) + Linear/Log Toggle
Replace `.bars` with an interactive inline `<svg>` showing Berkshire Hathaway vs. S&P 500 growth of `$100` across six decades:

1. **Draw-on entrance (`stroke-dashoffset`):**
   - Observe the `<figure class="chart-wrap">` container (`threshold: 0.3`).
   - Animate Berkshire's gold path (`stroke: #c9a959`, `stroke-width: 2.5`) and S&P 500's muted stone path (`stroke: #7d7460`, `stroke-width: 1.75`, dashed) from `stroke-dashoffset: len` to `0` over `2.0s cubic-bezier(.22, 1, .36, 1)`.
   - Under `prefers-reduced-motion: reduce`, render paths immediately at `dashoffset: 0`.
2. **Synced Animated Counters (header readout above chart):**
   - While the line draws from 1964 to 2024/25, run a single `requestAnimationFrame` loop (`easeOutQuart`) that counts both headline figures up in lockstep from `$100` → `$5,502,384` (or aligned 2025 figure) and `$100` → `$39,154`, alongside a live year ticker (`1964 → 2024`).
   - Reuse the exact same `animateCount()` helper on the 6 `.stats .num` tiles in "The Legend, Quantified" (`96`, `60`, `$1.2T`, `$72B+`, `>99%`, `$31,500`) for cohesive motion language across the page.
3. **Linear vs. Log Scale Toggle (`Linear (The Shock)` | `Log Scale (The Consistency)`):**
   - **Linear (default):** Shows the visceral hockey-stick explosion after 1995 (Buffett's age 65+), with Berkshire's curve climbing cleanly off the baseline while the S&P 500 remains accurately scaled (no fake `4%` hack).
   - **Logarithmic:** Smoothly morphs the SVG paths (`d` interpolation or CSS opacity cross-fade) to log10 Y-axis ticks (`$100`, `$1k`, `$10k`, `$100k`, `$1M`, `$5M`). Both curves become clear upward diagonals, visually proving that a steady ~9.5% annual edge turns into a 140× chasm over 60 years.
4. **Quiet Editorial Milestone Pins + Hover/Touch Scrub:**
   - Plot 4 subtle gold dots along Berkshire's curve that fade in once the line passes them: `1972 See's`, `1988 Coke`, `1995 Age 65 (~$24k)`, `2016 Apple`. That `1995 (~$24k)` pin is the emotional centerpiece — visually proving >99% of the dollar gain happened *after* typical retirement age.
   - Pointer/touch move across the SVG snaps a 1px vertical hairline (`#3a3425`) to the nearest year and updates the top readout with Year, Buffett's Age, Berkshire value, S&P 500 value, and ratio (`141×`).

**Data footprint:** Only 61 annual points (or 13 five-year + key-milestone points, ~350 bytes of JS array) are needed to draw an authentic historical curve capturing the 1974 crash, 1987 dip, 1999–2000 resilience, 2008 drawdown, and 2016–2025 surge.

---

### Upgrade 2: Live Year-by-Year "Snowball" Visualizer Inside `.calc`
Embed a responsive `<svg id="snowballSvg" viewBox="0 0 640 220">` directly between the sliders and `#calcOut`, updated synchronously on every `input` event:

1. **Stacked Area Composition:**
   - **Bottom flat band (`#3a3425`):** Your original deposit (`a`) — visually showing how tiny the seed becomes.
   - **Rising gold area (`url(#goldGrad)` + `#c9a959` stroke):** Year-by-year compounded growth `a * (1 + r)^t` for `t = 0..y`.
   - **Ghost comparison curve (thin dashed `#7d7460`):** Plot the **same rate started 10 years later** (`t >= 10`, when `y > 12`) — OR toggle to compare **Berkshire's 19.9%**. Showing *"Waiting 10 years costs you $X"* visually delivers Buffett's thesis far better than static text.
2. **The Rolling Snowball Tip:**
   - Place a glowing gold `<circle>` at the curve's right endpoint (`t = y`), scaling its radius logarithmically (`r = Math.min(13, Math.max(4, Math.log10(finalVal / a + 1) * 4.2))`) with a soft `drop-shadow(0 0 8px rgba(201,169,89,.55))`. As you drag `Years` from 1 → 60, you literally watch the snowball roll up the curve and grow.
3. **One-Click Preset Pills Above the Sliders:**
   - `Index Investor ($10k · 10% · 30y)` | `Start at 20 ($1k · 10% · 60y)` | `Buffett's Runway ($100 · 19.9% · 60y)`
   - Clicking a preset smoothly tweens the sliders, snowball SVG, and `#calcOut` over 450ms (instant under reduced motion).
4. **Principal vs. Compounding Split Bar + "Final Decade" Callout:**
   - Right under `#calcOut`, show a crisp 6px two-tone bar (`Principal: 6%` | `Compounding: 94%`) plus the dynamic final-decade stat (`61% of your total arrives in the last 10 years`).

**Drop-in SVG generator sketch for `.calc` (~30 lines, zero dependencies):**
```js
function renderSnowball(a, r, y) {
  var W = 640, H = 200, padL = 12, padR = 18, padT = 22, padB = 26;
  var plotW = W - padL - padR, plotH = H - padT - padB;
  var pts = [], maxV = a * Math.pow(1 + r, y);
  for (var t = 0; t <= y; t++) pts.push(a * Math.pow(1 + r, t));

  var x = function(t) { return padL + (y ? (t / y) * plotW : 0); };
  var yPos = function(v) { return padT + plotH - (maxV ? (v / maxV) * plotH : 0); };

  var lineD = pts.map(function(v, t) {
    return (t ? 'L' : 'M') + x(t).toFixed(1) + ',' + yPos(v).toFixed(1);
  }).join(' ');
  var areaD = lineD + ' L' + x(y).toFixed(1) + ',' + (padT + plotH) + ' L' + x(0).toFixed(1) + ',' + (padT + plotH) + ' Z';
  var baseY = yPos(a).toFixed(1);
  var ballR = Math.min(13, Math.max(4, Math.log10(maxV / a + 1) * 4.2)).toFixed(1);

  // Delayed-by-10-years ghost curve (only when y > 12)
  var ghostD = '';
  if (y > 12) {
    for (var g = 10; g <= y; g++) {
      var gv = a * Math.pow(1 + r, g - 10);
      ghostD += (g === 10 ? 'M' : 'L') + x(g).toFixed(1) + ',' + yPos(gv).toFixed(1) + ' ';
    }
  }

  document.getElementById('sbBase').setAttribute('y', baseY);
  document.getElementById('sbBase').setAttribute('height', Math.max(1, (padT + plotH) - baseY));
  document.getElementById('sbArea').setAttribute('d', areaD);
  document.getElementById('sbLine').setAttribute('d', lineD);
  document.getElementById('sbGhost').setAttribute('d', ghostD);
  document.getElementById('sbBall').setAttribute('cx', x(y).toFixed(1));
  document.getElementById('sbBall').setAttribute('cy', yPos(maxV).toFixed(1));
  document.getElementById('sbBall').setAttribute('r', ballR);
}
```

---

### Upgrade 3: Reusable Animated Counter Utility (Respecting `prefers-reduced-motion`)
Use one tiny helper for both the chart readout and the 6 `.stats .num` blocks:
```js
function animateCount(el, from, to, ms, fmtFn) {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    el.textContent = fmtFn(to);
    return;
  }
  var t0 = performance.now();
  function frame(now) {
    var p = Math.min(1, (now - t0) / ms);
    var eased = 1 - Math.pow(1 - p, 4); // easeOutQuart
    el.textContent = fmtFn(from + (to - from) * eased);
    if (p < 1) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}
```
Keep durations tasteful (`1200ms` for `.stats`, `2000ms` synced with the line chart draw-on) so the page preserves its dignified memorial tone rather than feeling like a fintech landing page.

---

## SCORE & TOP 3 ACTIONS

**SCORE: 5/10**

**TOP 3 ACTIONS (Ranked):**
1. **Replace the 2 distorted bars (`data-w="4"` vs true `0.64%`) with a draw-on 1964–2024/25 SVG line chart featuring a Linear/Log scale toggle, synced animated counters, and aligned date cutoffs** — eliminates both the 6.2× visual exaggeration and the 2024-vs-2025 S&P data mismatch while turning the centerpiece section into a genuine "aha" visualization of compounding.
2. **Add a live year-by-year SVG "snowball" area chart + Principal/Compounding split + "Wait 10 Years" ghost curve inside `.calc`** — transforms the slider box from two lines of text into an interactive proof of Buffett's philosophy, while fixing the inverted `"not the rate"` copy and `$2,375,704` vs. `$2,315,155` static mismatch.
3. **Fix technical polish & accessibility across all numeric animations:** observe `.bars`/chart containers instead of 0px `.fill` elements, bind `<label for>` + `<output for>` + `aria-live="polite"`, add `font-variant-numeric: tabular-nums lining-nums`, add compact `$B/$M` formatting so mobile never overflows at `$5.63B`, and wrap all chart/counter animations in `@media (prefers-reduced-motion: reduce)`.
