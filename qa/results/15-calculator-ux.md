# Agent 15/40 — lens: calculator-ux — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW (AGENT 15 OF 40) — LENS: CALCULATOR-UX
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, #compound / .calc)

Overview:
The calculator sits in the right place visually and runs instantaneously with zero dependencies, a clean dark-and-gold palette, and a sensible 60-year horizon ceiling. However, it suffers from confirmed math/copy contradictions in the Berkshire comparison line, a discrepancy with the bar chart immediately above it, a cramped 999-step linear amount slider, mobile layout/touch-target flaws, and missing semantic accessibility attributes.

================================================================
CONFIRMED ISSUES (VISIBLE IN SOURCE)
================================================================

1. Static HTML fallback for Berkshire comparison has wrong math and truncated copy
----------------------------------------------------------------
Quoted source (HTML):
  <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>

Quoted source (JS):
  cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";

Why it's a bug:
For the default inputs ($10,000, 10%, 30 years), $10,000 * 1.199^30 = $2,315,131 — NOT $2,375,704 (a $60,573 error; even 20.0% is $2,373,763). On first paint before JS executes, or for non-JS crawlers/readers, the page displays an incorrect dollar amount and omits the second half of the sentence that JS immediately injects.

Exact replacement (HTML):
  <div class="small" id="calcNote" aria-live="polite">At Berkshire's 19.9% pace over 30 years: $2,315,131 (232x your start).</div>


2. Live Berkshire comparison line contradicts itself ("the gap is not the rate. It's the decades.")
----------------------------------------------------------------
Quoted source (JS):
  cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";

Why it's a bug:
Three separate UX/logic failures happen here:
(a) At default ($10,000, 10%, 30 years), #calcOut shows $174,494 and #calcNote compares it "for the same period" at 19.9% ($2,315,131). Because both figures hold time constant at 30 years, 100% of that $2.14M gap is caused by the rate (19.9% vs 10%) — directly contradicting "the gap is not the rate. It's the decades."
(b) When the visitor slides Annual return to max (20%), #calcOut ($2,373,763 at 30 yrs) beats Berkshire's 19.9% ($2,315,131), yet #calcNote still prints the same copy as if Berkshire won via decades.
(c) When Years left untouched is 1 (e.g., $11,000 vs $11,990), referencing "the decades" makes no sense.

Exact replacement (JS):
Split the Berkshire rate comparison from a true time/decades comparison (see also Suggestion 1 for a live second note element #calcTime):
  var brk = a * Math.pow(1.199, y);
  var mult = Math.round(brk / a);
  var yrWord = y === 1 ? 'year' : 'years';
  if (Math.abs(+rRate.value - 19.9) < 0.05) {
    cNote.textContent = "Matches Berkshire's 19.9% historic pace (" + mult + "x over " + y + " " + yrWord + ").";
  } else if (+rRate.value > 19.9) {
    cNote.textContent = "Exceeds Berkshire's 19.9% pace (" + fmtSmart(brk) + " over " + y + " " + yrWord + ") — a feat almost no investor has sustained.";
  } else {
    cNote.textContent = "At Berkshire's 19.9% pace over " + y + " " + yrWord + ": " + fmtSmart(brk) + " (" + mult + "x your start).";
  }
  cTime.textContent = y >= 20
    ? "Wait 10 years (" + (y - 10) + " yrs) and your result drops to " + fmtSmart(a * Math.pow(1 + r, y - 10)) + " — time is the real multiplier."
    : "Add 10 more years (" + (y + 10) + " yrs) at " + (+rRate.value) + "% and it grows to " + fmtSmart(a * Math.pow(1 + r, y + 10)) + " — time is the real multiplier.";


3. $729,066 discrepancy between the bar chart above and the calculator below at $100 / 60 years
----------------------------------------------------------------
Quoted source (HTML):
  <h2>$100, Left Alone for 60 Years</h2>
  ...
  <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
  ...
  <p class="note">Per Berkshire Hathaway's annual reports: per-share market value rose 5,502,284% from 1964–2024 (S&amp;P 500: 39,054%) — about 19.9% compounded annually for six decades — and kept growing through 2025, his final year.</p>

Why it's a problem:
Because the bar section headlines "$100, Left Alone for 60 Years" = "$6,088,896", the natural first test a curious visitor runs on the calculator right below is setting $100 and 60 years. Doing so yields "At Berkshire's 19.9% for the same period: $5,359,830" — $729,066 lower than the bar chart inches above (due to 19.9% being rounded from ~19.946% over 1964–2024 plus 2025 making 61 years).

Exact fix:
Clarify the 61-year / rounded-rate nuance in the section note or comparison note, e.g. replace the bar note's end or add a clarification:
  "...from 1964–2024 (19.95% annualized; $5,502,384 on $100) and reached $6,088,896 through 2025 (61 years)."
And in the calculator, provide a preset button "$100 · 60 yrs" so visitors can bridge the chart and calculator cleanly without suspecting broken math.


4. Amount slider uses 999 linear $100 steps ($100–$100,000); rate slider cannot hit 19.9%
----------------------------------------------------------------
Quoted source (HTML):
  <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
  ...
  <input type="range" id="rRate" min="1" max="20" step="0.5" value="10">

Why it's a problem:
(a) On #rAmt, 999 stops of $100 compress the entire beginner-relevant range ($100 to $10,000) into the leftmost 10% of the slider track. On a ~260px mobile slider, each step is ~0.26px wide, making it very hard to land cleanly on $100, $500, $1,000, $5,000, or $10,000.
(b) On #rRate, step="0.5" skips from 19.5% straight to 20%, making it impossible to dial in Berkshire's benchmark 19.9%.

Exact replacement:
Map #rAmt to a curated 18-stop array so everyday amounts occupy >60% of the slider track, and allow 0.1% steps (or 0.5% with a preset) on #rRate:

HTML:
  <input type="range" id="rAmt" min="0" max="17" step="1" value="10" aria-valuetext="$10,000">
  ...
  <input type="range" id="rRate" min="1" max="20" step="0.1" value="10">

JS:
  var AMTS = [100,250,500,1000,1500,2000,2500,3000,5000,7500,10000,15000,20000,25000,35000,50000,75000,100000];
  // Inside calc():
  var a = AMTS[+rAmt.value];
  rAmt.setAttribute('aria-valuetext', fmtFull(a));


5. Mobile horizontal overflow/cramping on 10-digit outputs and missing mobile padding rule
----------------------------------------------------------------
Quoted source (CSS):
  .wrap{max-width:1060px;margin:0 auto;padding:0 24px}
  ...
  .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
  ...
  .calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(34px,5.4vw,50px);font-weight:700;color:#f2ead6}

Why it's a problem:
On a 320px–375px phone viewport, .wrap (48px) + .calc (60px) consumes 108px of horizontal space, leaving only 212px–267px inside .calc. When sliders approach max ($100,000, 20%, 60 yrs), fmt() returns "$5,634,751,435" (14 characters). At the clamped minimum font-size of 34px in bold Playfair Display, that string exceeds 212px–250px and overflows or awkwardly breaks inside the bordered box. Additionally, .calc .result .small has no top spacing beneath .big.

Exact replacement (CSS + JS):
  .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
  .calc .result{text-align:center;margin-top:20px;padding-top:18px;border-top:1px solid #2b261b}
  .calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(28px,6vw,50px);font-weight:700;color:#f2ead6;font-variant-numeric:tabular-nums;line-height:1.15;overflow-wrap:anywhere}
  .calc .result .small{color:#a99e83;font-size:14.5px;margin-top:8px;font-variant-numeric:tabular-nums}
  @media(max-width:600px){.calc{padding:22px 18px 20px}}

JS formatting helper (keeps numbers readable up to $9.99M and compact above $10M):
  function fmtFull(n){return '$'+Math.round(n).toLocaleString('en-US')}
  function fmtSmart(n){
    if(n>=1e9) return '$'+(n/1e9).toFixed(2)+'B';
    if(n>=1e7) return '$'+(n/1e6).toFixed(2)+'M';
    return fmtFull(n);
  }


6. Undersized mobile range slider touch targets and missing label flex wrap/gap
----------------------------------------------------------------
Quoted source (CSS):
  .calc label{display:flex;justify-content:space-between;font-size:15px;color:#ddd3ba}
  .calc label output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft)}
  .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px}

Why it's a problem:
(a) Native range inputs render ~16–20px tall without custom sizing — well short of the 44px recommended touch target on mobile, causing fat-finger misses and accidental scrolling when trying to grab the thumb.
(b) Unlike .bar-row .bar-lbl earlier in the stylesheet (which uses gap:12px;flex-wrap:wrap), .calc label has no gap, align-items, or flex-wrap, and output lacks tabular-nums, causing horizontal jitter during dragging.

Exact replacement (CSS):
  .calc label{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;font-size:15px;color:#ddd3ba}
  .calc label output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft);font-variant-numeric:tabular-nums}
  .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:4px;min-height:36px;cursor:pointer;background:transparent;-webkit-appearance:none;appearance:none}
  .calc input[type=range]::-webkit-slider-runnable-track{height:6px;background:#2a251b;border-radius:3px}
  .calc input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;border-radius:50%;background:var(--gold-soft);border:2px solid #171410;margin-top:-9px;box-shadow:0 0 0 8px transparent}
  .calc input[type=range]::-moz-range-track{height:6px;background:#2a251b;border-radius:3px}
  .calc input[type=range]::-moz-range-thumb{width:24px;height:24px;border-radius:50%;background:var(--gold-soft);border:2px solid #171410}


7. Broken accessibility wiring on labels, outputs, and live result region
----------------------------------------------------------------
Quoted source (HTML):
  <div class="ctl">
    <label>Starting amount <output id="oAmt">$10,000</output></label>
    <input type="range" id="rAmt" min="100" max="100000" step="100" value="10000">
  </div>
  <div class="ctl">
    <label>Annual return <output id="oRate">10%</output></label>
    <input type="range" id="rRate" min="1" max="20" step="0.5" value="10">
  </div>
  <div class="ctl">
    <label>Years left untouched <output id="oYrs">30 years</output></label>
    <input type="range" id="rYrs" min="1" max="60" step="1" value="30">
  </div>
  <div class="result">
    <div class="big" id="calcOut">$174,494</div>
    <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
  </div>

Why it's a bug:
None of the <label> elements wrap their <input> or specify for="...", and none of the <output> elements specify for="...". Screen readers do not associate the label text with the range control, tapping the label text does not focus the slider, and #calcOut / #calcNote lack aria-live="polite" so dynamic updates go unannounced.

Exact replacement (HTML):
  <div class="ctl">
    <label for="rAmt">Starting amount <output id="oAmt" for="rAmt">$10,000</output></label>
    <input type="range" id="rAmt" min="0" max="17" step="1" value="10" aria-valuetext="$10,000">
  </div>
  <div class="ctl">
    <label for="rRate">Annual return <output id="oRate" for="rRate">10.0%</output></label>
    <input type="range" id="rRate" min="1" max="20" step="0.1" value="10">
  </div>
  <div class="ctl">
    <label for="rYrs">Years left untouched <output id="oYrs" for="rYrs">30 years</output></label>
    <input type="range" id="rYrs" min="1" max="60" step="1" value="30">
  </div>
  <div class="result" aria-live="polite">
    <div class="big" id="calcOut">$174,494</div>
    <div class="small" id="calcNote">At Berkshire's 19.9% pace over 30 years: $2,315,131 (232x your start).</div>
    <div class="small" id="calcTime">Wait 10 years (20 yrs) and your result drops to $67,275 — time is the real multiplier.</div>
  </div>


8. Terminology mismatch: "Compound Interest" vs. equity compounding
----------------------------------------------------------------
Quoted source (HTML):
  <h3>Try His Favorite Machine: Compound Interest</h3>

Why it's minor but imprecise:
The section is titled "The Power of Compounding", and Buffett's wealth came from equity/business compounding rather than fixed-rate interest. Calling it "Compound Growth" or "The Compounding Snowball" aligns with the rest of the section and avoids confusing beginners into thinking 10–19.9% is an interest rate.

Exact replacement (HTML):
  <h3>Try His Favorite Machine: The Compounding Snowball</h3>


================================================================
SUGGESTIONS (EDUCATIONAL PUNCH, UX & TASTEFUL EFFECTS)
================================================================

1. Add a tasteful live SVG "Snowball Curve" inside .calc (zero dependencies)
----------------------------------------------------------------
Why it helps:
Numbers alone hide the hockey-stick inflection point that makes compounding emotionally visceral. A quiet, editorial gold-on-obsidian inline SVG line chart right above #calcOut — showing your flat principal baseline vs. your exponential growth curve (plus a shaded final third showing where most of the money arrives) — updates smoothly at 60fps as you drag any slider and makes the "snowball" metaphor instantly visible without clutter.

Concrete implementation:
Add inside .result before #calcOut:
  <svg id="calcChart" viewBox="0 0 360 96" width="100%" height="96" aria-hidden="true" style="display:block;max-width:460px;margin:4px auto 14px">
    <line id="baseLine" x1="8" y1="86" x2="352" y2="86" stroke="#3a3425" stroke-dasharray="3 4" stroke-width="1"/>
    <path id="curveArea" fill="rgba(201,169,89,0.14)" d=""/>
    <path id="curvePath" fill="none" stroke="#c9a959" stroke-width="2.2" stroke-linecap="round" d=""/>
    <circle id="curveEnd" cx="352" cy="10" r="3.5" fill="#f2ead6"/>
  </svg>

And in calc():
  var w = 344, h = 76, ox = 8, oy = 86;
  var finalVal = a * Math.pow(1 + r, y);
  var span = Math.max(finalVal - a, 1);
  var pts = [];
  for (var i = 0; i <= 24; i++) {
    var t = (i / 24) * y;
    var v = a * Math.pow(1 + r, t);
    var px = ox + (i / 24) * w;
    var py = oy - ((v - a) / span) * h;
    pts.push(px.toFixed(1) + ',' + py.toFixed(1));
  }
  var pathD = 'M' + pts.join(' L');
  document.getElementById('curvePath').setAttribute('d', pathD);
  document.getElementById('curveArea').setAttribute('d', pathD + ' L' + (ox + w) + ',' + oy + ' L' + ox + ',' + oy + ' Z');
  var last = pts[pts.length - 1].split(',');
  document.getElementById('curveEnd').setAttribute('cx', last[0]);
  document.getElementById('curveEnd').setAttribute('cy', last[1]);


2. Add one-tap Scenario Preset chips (including the "$100 · 60 yrs" headline bridge)
----------------------------------------------------------------
Why it helps:
On mobile especially, preset buttons make exploration immediate and tie the calculator directly to the timeline, bars, and Buffett's life:
- "$100 · 60 yrs (The Headline)" -> $100, 10.5% (S&P 500 historical) or 19.9% (Berkshire)
- "Typical Career ($10k · 10% · 30 yrs)" -> default
- "Buffett's Engine ($10k · 19.9% · 60 yrs)" -> shows $535.98M to demonstrate how rare 19.9% + 60 yrs truly is
- "Rule of 72 (10% · 7 yrs)" -> shows money roughly doubling (~$19,487)

Concrete HTML/CSS/JS snippet:
  <div class="presets" role="group" aria-label="Example scenarios">
    <button type="button" data-amt="0" data-rate="19.9" data-yrs="60">$100 · 60 yrs (Berkshire)</button>
    <button type="button" data-amt="10" data-rate="10" data-yrs="30">$10k · 30 yrs (S&amp;P pace)</button>
    <button type="button" data-amt="10" data-rate="19.9" data-yrs="60">$10k · 60 yrs (19.9%)</button>
  </div>

CSS:
  .calc .presets{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-bottom:22px}
  .calc .presets button{background:#1d1912;color:#cfc4a4;border:1px solid #3a3425;padding:7px 12px;font:inherit;font-size:13px;border-radius:2px;cursor:pointer;transition:border-color .2s,color .2s}
  .calc .presets button:hover,.calc .presets button.active{border-color:var(--gold);color:var(--gold-soft)}


3. Show a Principal vs. Compounding Profit breakdown line right under #calcOut
----------------------------------------------------------------
Why it helps:
At default ($10,000 -> $174,494 over 30 years), showing "$10,000 planted + $164,494 grown by time (94% of total)" drives home why Buffett said "never interrupt the snowball" far more powerfully than a bare number.

Concrete JS addition:
  var profit = total - a;
  var share = Math.round((profit / total) * 100);
  // Display in a small muted line under #calcOut:
  cBreak.textContent = fmtSmart(a) + ' invested + ' + fmtSmart(profit) + ' compounding (' + share + '% earned by patience)';


4. Add subtle range-endpoint captions ("$100" / "$100k", "1%" / "20%", "1 yr" / "60 yrs") and rate format consistency
----------------------------------------------------------------
Why it helps:
Without endpoint hints, mobile users don't know how close they are to the maximum until they hit a wall, and oRate flips between "10%" and "10.5%". Rendering (+rRate.value).toFixed(1)+'%' (with tabular-nums) plus a faint 12px min/max row under each slider grounds the controls.


5. Optional "After-50" / "Final Decade" Buffett-fact callout when Years >= 30
----------------------------------------------------------------
Why it helps:
In Lesson III, the page notes: "He built the vast majority of his fortune after age 50." Adding a dynamic insight when y >= 30 — e.g., at 10% over 30 years, 65% of all profits arrive in the last 10 years — turns that biographical trivia into a live personal proof.


================================================================
SCORE: 5/10
================================================================

TOP 3 ACTIONS (RANKED):
1. Fix the Berkshire comparison logic and static HTML math error: correct $2,375,704 to $2,315,131 in HTML, separate the rate benchmark from a real time-delay comparison ("Wait 10 years -> $67,275" vs "Add 10 years"), and clarify the $100 / 60-year ($5.36M vs $6.09M) discrepancy with the bar chart above.
2. Overhaul slider steps, mobile touch targets, and number overflow: replace the 999-step linear amount slider with a curated 18-stop scale, add 0.1% rate resolution (or a 19.9% preset), style 24px slider thumbs with >=36–44px hit area, reduce mobile padding on .calc, add tabular-nums and smart $10M+/$1B+ formatting, and wire <label for>/<output for>/aria-live="polite".
3. Add the live inline SVG "Snowball Curve" + scenario preset chips + principal-vs-compounding breakdown so the calculator visually delivers the educational punch promised by the section.
