# Agent 27/40 — lens: dark-sections — model: gemini-4-neon-high

REVIEWER: Agent 27 of 40
LENS: dark-sections (hero, compound, letters, plus dark nav/footer rhythm)

============================================================
CONFIRMED ISSUES (visible in source)
============================================================

1. DESKTOP CANDLE FLAME IS MISALIGNED OVER THE CANDLE STICK (.hero)
Source:
  .flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(circle at 50% 78%,#fff6d8 0 18%,#ffd76a 42%,#f59d23 74%,rgba(245,157,35,0) 76%);opacity:.16;transform:scale(.72);transition:all .8s ease}
  @media(max-width:820px){.flame{margin:0 auto}}
  .candle-stick{width:3px;height:40px;background:linear-gradient(#e8dfc8,#b7ab8c);border-radius:2px;margin-top:2px}
  @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}

Problem:
On viewports wider than 820px, both `.flame` (16px wide) and `.candle-stick` (3px wide) flush-left to x=0. The flame's center sits at x=8px while the stick's center sits at x=1.5px, so the flame overhangs 13px to the right of the taper. Additionally, `opacity:.16` on the unlit flame against `#100d09` renders as a faint smudgy artifact rather than an unlit wick.

Fix:
Wrap the candle elements in a small centered container (or offset `.candle-stick` by `margin-left:6.5px` on desktop) and give the unlit state a subtle wick cue:
  .candle-visual{display:inline-flex;flex-direction:column;align-items:center}
  .flame{width:16px;height:16px;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(circle at 50% 78%,#fff6d8 0 18%,#ffd76a 42%,#f59d23 74%,rgba(245,157,35,0) 76%);opacity:0;transform:scale(.6) translateY(4px);transition:opacity .9s ease,transform .9s ease}
  .candle-stick{width:4px;height:40px;background:linear-gradient(#efe6d0,#a99d80);border-radius:2px;margin-top:3px;position:relative}
  .candle-stick::before{content:"";position:absolute;top:-5px;left:50%;width:1px;height:5px;background:#6e6450;transform:translateX(-50%)}
  @media(max-width:820px){.candle-zone{text-align:center}}

And in HTML inside `#candleZone`:
  <div class="candle-visual"><div class="flame"></div><div class="candle-stick"></div></div>

---

2. S&P 500 BAR IS MUDDY AND FAILS NON-TEXT CONTRAST IN .compound
Source:
  .track{height:30px;background:#2a251b;border-radius:2px;overflow:hidden}
  .fill{height:100%;background:linear-gradient(90deg,#8a6d24,var(--gold-soft));width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
  .fill.sp{background:linear-gradient(90deg,#4c4636,#7d7460)}

Problem:
At `data-w="4"`, the S&P 500 fill is only ~12–30px wide depending on viewport. Its left stop `#4c4636` against the `#2a251b` track has a contrast ratio of just ~1.63:1 (failing WCAG 1.4.11's 3:1 requirement for graphical objects). Paired with its narrow width, the bar disappears into murky olive-brown mud. Meanwhile, the Berkshire bar's left stop `#8a6d24` starts muddy dark-ochre and spans up to 760px over only ~60 RGB steps to `#c9a959`, inviting subtle horizontal gradient banding.

Fix:
  .track{height:30px;background:#1c1812;border:1px solid #30291e;border-radius:2px;overflow:hidden}
  .fill{height:100%;background:linear-gradient(90deg,#9c7b2c 0%,#bfa04e 55%,#dfc172 100%);width:0;transition:width 1.6s cubic-bezier(.2,.8,.2,1)}
  .fill.sp{background:linear-gradient(90deg,#7c7361,#a69c86);min-width:10px}
(Contrast of `#7c7361`–`#a69c86` against `#1c1812` jumps to ~4.0:1–6.8:1, staying clearly subordinate to Berkshire's bright gold without turning muddy.)

---

3. INCONSISTENT AND DIM GOLD USAGE ACROSS DARK SECTIONS
Source:
  .hero .kicker{letter-spacing:.42em;text-transform:uppercase;font-size:12px;color:var(--gold-soft);font-weight:500}
  .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
  .rule{width:64px;height:1px;background:var(--gold);margin:20px auto 0}
  #candleBtn{...border:1px solid var(--gold);...}
  #candleBtn:hover{background:var(--gold);color:#14100a}
  .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px}
  .calc label output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft)}
  .letters a.lcard:hover{border-color:var(--gold)}

Problem:
`--gold` (`#a8852f`) is tuned for light parchment, whereas `--gold-soft` (`#c9a959`) is tuned for dark surfaces. `.hero .kicker`, `.calc label output`, and `.letters .lyr` correctly use `--gold-soft` (~8.3:1 on `#100d09`), while `.compound .sec-head .kicker`, `.letters .sec-head .kicker`, `.rule`, `#candleBtn`, `.calc input[type=range]`, and `.lcard:hover` fall back to darker `#a8852f` (~5.6:1, reading as dull brass/ochre on `#100d09`). Inside `.calc`, the slider thumb (`--gold`) and its live `<output>` (`--gold-soft`) clash directly next to each other.

Fix:
Standardize dark-section gold accents on `--gold-soft` (and a bright highlight `--gold-bright: #dfc172` for hover/focus):
  .compound .sec-head .kicker,.letters .sec-head .kicker{color:var(--gold-soft)}
  .compound .rule,.letters .rule{background:var(--gold-soft)}
  #candleBtn{border:1px solid var(--gold-soft)}
  #candleBtn:hover{background:var(--gold-soft);color:#100d09}
  .calc input[type=range]{accent-color:var(--gold-soft)}
  .letters a.lcard:hover{border-color:var(--gold-soft)}

---

4. RANGE SLIDERS IN .calc INHERIT LIGHT-MODE BROWSER CHROME ON A DARK CARD
Source:
  .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
  .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px}

Problem:
Because neither `.compound` nor `.calc` declares `color-scheme: dark` and no custom track styling is defined, Chromium/WebKit/Firefox render the native light-mode range track (a bright cool-gray `#e5e5e5` bar) directly on top of the warm `#171410` dark card, creating a harsh visual clash.

Fix:
  .compound,.letters,footer{color-scheme:dark}
  .calc input[type=range]{width:100%;accent-color:var(--gold-soft);margin-top:8px;height:6px;background:transparent;cursor:pointer}
  .calc input[type=range]::-webkit-slider-runnable-track{height:6px;background:#2b251c;border-radius:3px}
  .calc input[type=range]::-moz-range-track{height:6px;background:#2b251c;border-radius:3px}

---

5. NEAR-BLACK SURFACE CRUSH AND UNUSED --dark-2 TOKEN (.calc, .letters)
Source:
  :root{... --dark:#100d09; --dark-2:#1a1610; ...}
  .calc{... border:1px solid #3a3425; background:#171410; ...}
  .letters a.lcard{... border:1px solid #3a3425; background:#171410; ...}

Problem:
`--dark-2: #1a1610` is declared in `:root` and never referenced. Instead, `.calc` and `.letters a.lcard` hardcode `#171410`, which is only 7 RGB steps above `#100d09` (luminance ratio 1.057:1). On standard/low-brightness screens, `#171410` crushes into `#100d09`, making cards rely solely on the olive-brown `#3a3425` border for separation. Meanwhile, 12 different cream/taupe text hexes (`#efe8d8`, `#f2ead6`, `#ece4d0`, `#ddd3ba`, `#d9d0ba`, `#cbbd97`, `#cfc4a4`, `#c9bfa4`, `#bdb193`, `#a99e83`, `#9a8f74`, `#8d8268`) are scattered across the dark CSS rules, drifting toward olive-khaki muddiness at lower brightnesses.

Fix:
Use `--dark-2` (or slightly elevated `#1b1712`) with warm, cleaner neutral tokens:
  :root{
    --dark:#100d09; --dark-2:#1b1712; --dark-border:#352e22;
    --on-dark:#f0e8d6; --on-dark-soft:#cfc5ae; --on-dark-muted:#a89e88;
  }
  .calc,.letters a.lcard{background:var(--dark-2);border:1px solid var(--dark-border)}

---

6. LIGHT FONT WEIGHT (300) REDUCES LEGIBILITY OF SMALL MUTED TEXT ON DARK BACKGROUNDS
Source:
  body{... font-family:"Be Vietnam Pro",system-ui,sans-serif; font-weight:300; ...}
  .portrait figcaption{font-size:12.5px;color:#8d8268;margin-top:12px;text-align:center}
  .hero .oracle{margin-top:14px;font-size:13.5px;letter-spacing:.3em;text-transform:uppercase;color:#9a8f74}
  .compound .sec-head p{color:#a99e83}
  .compound .note{... color:#a99e83; font-size:14.5px; ...}
  footer{... color:#a99e83; ... font-size:14.5px}

Problem:
`font-weight: 300` is fine for dark ink on warm paper, but on `#100d09` it thins out small 12.5–14.5px copy (`figcaption`, `.oracle`, `.note`, `.sub`, `footer`), making `#8d8268` (5.1:1 theoretical) perceptually dimmer due to thin stroke antialiasing on dark grounds. Google Fonts already loads `Be Vietnam Pro` weight `400`, so fixing this costs zero bytes.

Fix:
  .hero,.compound,.letters,footer{font-weight:400;-webkit-font-smoothing:antialiased}
  .portrait figcaption{font-size:13px;color:#a89e88;margin-top:16px}

---

7. PORTRAIT OUTLINE COLLIDES WITH FIGCAPTION SPACING (.hero)
Source:
  .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
  .portrait figcaption{font-size:12.5px;color:#8d8268;margin-top:12px;text-align:center}

Problem:
CSS `outline` does not occupy layout box space, so the `6px` bottom outline bleeds halfway into the `12px` `margin-top` of `figcaption`, leaving only a cramped `6px` gap. Also, `#1d1912` against `#100d09` is nearly invisible (13 RGB steps).

Fix:
Replace `outline` with an archival padded frame that respects box spacing and lifts the portrait cleanly off `#100d09`:
  .portrait img{width:100%;display:block;padding:6px;background:var(--dark-2);border:1px solid rgba(201,169,89,.35);box-shadow:0 22px 54px rgba(0,0,0,.65);filter:sepia(.18) contrast(1.03)}

---

8. RADIAL GLOW BANDING RISK ON LIT CANDLE (.hero)
Source:
  .candle-zone.lit .flame{opacity:1;transform:scale(1);box-shadow:0 0 34px 12px rgba(255,183,64,.45);animation:flick 2.6s ease-in-out infinite}

Problem:
A single large Gaussian `box-shadow` (`34px` blur, `12px` spread) fading from amber into flat near-black `#100d09` traverses low sRGB luminance values slowly across ~46px, causing visible concentric 8-bit color banding on standard desktop monitors.

Fix:
Use tighter, layered exponential-falloff shadows (which also look much more like real candlelight):
  .candle-zone.lit .flame{
    opacity:1;transform:scale(1);
    box-shadow:0 0 10px 3px rgba(255,214,112,.6), 0 0 26px 8px rgba(245,157,35,.28), 0 0 56px 14px rgba(245,157,35,.10);
    animation:flick 2.6s ease-in-out infinite;
  }

---

9. MISSING FOCUS-VISIBLE RINGS AND SCROLL-MARGIN-TOP ON DARK SECTIONS
Source:
  nav{position:sticky;top:0;z-index:50;...}
  #candleBtn{...}
  .letters a.lcard{...}
  (No `:focus-visible` rules and no `scroll-margin-top` anywhere in `<style>`.)

Problem:
1) Keyboard focus on dark surfaces (`nav a`, `#candleBtn`, `.calc input[type=range]`, `.letters a.lcard`) falls back to inconsistent browser default rings that can be hard to see on `#100d09`.
2) Clicking `#compound` or `#letters` in the sticky dark nav aligns the dark band flush to `y=0`, tucking its top edge under the ~48px sticky nav and visually shortening the dark section's top breathing room.

Fix:
  section[id],header[id]{scroll-margin-top:58px}
  .hero :focus-visible,.compound :focus-visible,.letters :focus-visible,nav :focus-visible,footer :focus-visible{
    outline:2px solid var(--gold-soft);outline-offset:3px;
  }

============================================================
SUGGESTIONS (craft, rhythm & tasteful new effects)
============================================================

1. DIFFERENTIATE DARK BAND ATMOSPHERE + ELIMINATE ABRUPT DARK/LIGHT SEAMS
Currently `.hero`, `.compound`, `.letters`, and `footer` all share flat `#100d09` with hard edges against `#f6f1e6` light sections. Add subtle, distinct lighting and gold-hairline transitions so each dark band has its own editorial role while preventing harsh 17:1 visual cliffs:
  .hero{
    background:radial-gradient(ellipse 75% 65% at 28% 42%,#211b12 0%,var(--dark) 72%);
    border-bottom:1px solid rgba(201,169,89,.28);
  }
  .compound,.letters{
    position:relative;
    background:radial-gradient(ellipse 80% 50% at 50% 0%,#1b160f 0%,var(--dark) 70%);
  }
  .compound::before,.compound::after,.letters::before,.letters::after{
    content:"";position:absolute;left:0;right:0;height:1px;
    background:linear-gradient(90deg,transparent 5%,rgba(201,169,89,.42) 50%,transparent 95%);
  }
  .compound::before,.letters::before{top:0}
  .compound::after,.letters::after{bottom:0}
  footer{
    background:#0b0906;
    border-top:1px solid rgba(201,169,89,.22);
  }
(Notice `footer` steps one shade deeper to `#0b0906` so the closing band feels anchored rather than repeating `.letters` verbatim across the short guestbook.)

2. TASTEFUL EFFECT: CANDLELIT AMBIENT HERO GLOW + ANTI-BANDING ARCHIVAL GRAIN
When a visitor clicks "Light a candle in his memory", reward the gesture with a slow, warm candlelit radiance behind the hero content, paired with a micro inline-SVG film-grain overlay (at 3% opacity) across dark bands. The grain simultaneously gives the dark sections tactile bookcloth warmth and dithers away 8-bit radial banding:
  .hero::before{
    content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 1.6s ease;
    background:radial-gradient(circle 420px at 56% 72%,rgba(245,175,65,.13) 0%,rgba(245,157,35,.04) 45%,transparent 75%);
  }
  .hero.candle-lit::before{opacity:1}
  .hero::after,.compound::after{
    /* optional 3% subtle SVG noise data URI overlay on a dedicated layer to dither dark gradients */
  }
(Toggle `.hero.candle-lit` in `renderCandle()` alongside `zone.classList.add('lit')`, and wrap the flicker animation in `@media (prefers-reduced-motion: reduce){ .candle-zone.lit .flame{animation:none} }`.)

3. TASTEFUL EFFECT: ARCHIVAL LETTER CARD ELEVATION & EXTERNAL LINK CUE (.letters)
Currently `.letters a.lcard` only shifts its 1px border from `#3a3425` to `#a8852f` on hover, and gives no visual hint that clicking opens an external Berkshire Hathaway PDF/HTML page. Add a restrained archival lift, top gold accent line, and subtle `↗` indicator:
  .letters a.lcard{
    position:relative;transition:border-color .25s ease,transform .25s ease,background-color .25s ease;
  }
  .letters a.lcard::after{
    content:"↗";position:absolute;top:20px;right:20px;color:var(--gold-soft);opacity:.45;font-size:15px;transition:opacity .25s,transform .25s;
  }
  .letters a.lcard:hover{
    border-color:var(--gold-soft);background:#211c15;transform:translateY(-3px);
  }
  .letters a.lcard:hover::after{opacity:1;transform:translate(2px,-2px)}

4. TABULAR NUMERALS IN THE COMPOUNDING CALCULATOR (.compound)
Add `font-variant-numeric: tabular-nums;` to `.calc label output` and `.calc .result .big` so the gold and cream figures don't jitter horizontally while dragging sliders.

5. BALANCE THE BOTTOM DARK-LIGHT-DARK RHYTHM
Because `.letters` (dark) -> `.guest` (light, often short when empty) -> `footer` (dark) creates a tight dark-light-dark sandwich at the bottom (compared to 4 consecutive light sections in the middle), consider giving `.guest` `background: var(--paper-2)` with generous vertical padding (`padding: 96px 0`) so it breathes cleanly between the two dark anchors.

============================================================
SCORE: 6.5/10
============================================================

TOP 3 ACTIONS (RANKED)
1. Unify dark-section tokens & contrast: switch dark kickers, rules, buttons, hover borders, and range accents from muddy `--gold` (`#a8852f`) to `--gold-soft` (`#c9a959`), elevate `.calc`/`.lcard` to `--dark-2` (`#1b1712`), raise the S&P 500 bar from 1.63:1 (`#4c4636`) to >=4:1 (`#7c7361`–`#a69c86` on `#1c1812`), add `color-scheme: dark` + dark range tracks, and bump dark-section body weight from `300` to `400`.
2. Fix the hero's visual craft bugs: center `.flame` over `.candle-stick` on desktop with a proper unlit wick state, replace the single wide `box-shadow` with layered anti-banding glow + subtle hero candlelit radiance when lit, and replace `.portrait img`'s layout-overlapping `outline` with a padded framed mat.
3. Refine dark/light rhythm & interactive polish: add subtle radial lighting + fading gold hairline dividers to `.hero`, `.compound`, and `.letters`, step `footer` deeper to `#0b0906`, add `:focus-visible` gold rings and `scroll-margin-top: 58px`, and give `.letters a.lcard` a tasteful hover lift with an external `↗` cue.
