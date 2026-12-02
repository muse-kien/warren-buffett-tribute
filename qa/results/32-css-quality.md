# Agent 32/40 — lens: css-quality — model: gemini-4-neon-xhigh

QA/QC REVIEW — LENS: css-quality (Agent 32 of 40)
Target: https://muse-kien.github.io/warren-buffett-tribute/ (single-file index.html)

Summary Assessment:
The stylesheet is admirably lean (~6.6 KB uncompressed, zero external CSS frameworks, zero !important overrides) and establishes a cohesive warm-editorial aesthetic. However, as a single-file stylesheet it suffers from an incomplete token system, heavy rule/color/font duplication, dead selectors and tokens, fragmented media queries, mixed specificity patterns (IDs, overqualified selectors, one inline style), and several concrete CSS layout/usability bugs directly visible in the source.

======================================================================
CONFIRMED ISSUES (Visible in Source)
======================================================================

1. Dead Token & Dead/Redundant CSS Rules
----------------------------------------
a) Unused custom property `--dark-2`:
   Quoted source:
     :root{
       --ink:#17130c; --ink-soft:#3d362a; --paper:#f6f1e6; --paper-2:#efe7d6;
       --gold:#a8852f; --gold-soft:#c9a959; --line:#d8cdb4; --dark:#100d09; --dark-2:#1a1610;
       --muted:#6f6450;
     }
   Issue: `--dark-2` is never referenced anywhere, while `.calc` and `.letters a.lcard` both hardcode `background:#171410`.
   Fix: Align `--dark-2:#171410;` (or keep `#1a1610`) and replace both hardcoded backgrounds with `background:var(--dark-2);`.

b) Dead utility selector `.serif`:
   Quoted source:
     h1,h2,h3,.serif{font-family:"Playfair Display",Georgia,serif}
   Issue: `.serif` is never used in any HTML markup or JS template string.
   Fix: Remove `.serif` (or actively apply it to serif elements instead of repeating `font-family` 14 times — see Issue #2).

c) Redundant no-op rule `.guest .sec-head p`:
   Quoted source:
     .sec-head p{color:var(--muted);max-width:640px;margin:12px auto 0}
     ...
     .guest .sec-head p{color:var(--muted)}
   Issue: `.sec-head p` already sets `color:var(--muted)` and `.guest` never overrides it. This rule does nothing except inflate specificity to (0,2,1).
   Fix: Delete `.guest .sec-head p{color:var(--muted)}` entirely.

d) Redundant initial value `outline-offset:0`:
   Quoted source:
     .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
   Issue: `0` is the CSS initial value of `outline-offset`.
   Fix: Remove `outline-offset:0;`.

e) Redundant margin longhands in `.farewell .who`:
   Quoted source:
     .farewell .who{text-align:center;margin-top:20px;color:var(--muted);font-size:15px;max-width:760px;margin-left:auto;margin-right:auto}
   Fix: Consolidate to `margin:20px auto 0;` (matching `.sec-head p`).

2. Massive Font-Stack Duplication & Inconsistent Fallbacks
----------------------------------------------------------
Quoted source:
  h1,h2,h3,.serif{font-family:"Playfair Display",Georgia,serif}
  nav .brand{font-family:"Playfair Display",serif;...}
  .hero .years{font-family:"Playfair Display",serif;...}
  .hero .epitaph{...font-family:"Playfair Display",serif}
  .farewell blockquote{font-family:"Playfair Display",serif;...}
  .stat .num{font-family:"Playfair Display",serif;...}
  .tl-year{font-family:"Playfair Display",serif;...}
  .bar-row .bar-lbl b{font-family:"Playfair Display",serif;...}
  .calc label output{font-family:"Playfair Display",serif;...}
  .calc .result .big{font-family:"Playfair Display",serif;...}
  .card .no{font-family:"Playfair Display",serif;...}
  .quote .en{font-family:"Playfair Display",serif;...}
  .letters .lyr{font-family:"Playfair Display",serif;...}
  .entry .nm{font-family:"Playfair Display",serif;...}
  footer .big{font-family:"Playfair Display",serif;...}

Issue: `"Playfair Display"` is repeated 15 times. Worse, the base rule includes `Georgia` as a fallback while all 14 subsequent declarations omit `Georgia` and drop straight to generic `serif` (Times New Roman), causing mismatched typography while webfonts load or if Google Fonts is blocked.

Exact replacement:
  :root {
    --font-sans: "Be Vietnam Pro", system-ui, -apple-system, sans-serif;
    --font-serif: "Playfair Display", Georgia, serif;
  }
  body { font-family: var(--font-sans); ... }
  h1, h2, h3, .serif { font-family: var(--font-serif); }
  /* Replace all 14 repeated declarations with font-family: var(--font-serif); or add class="serif" in HTML. */

3. Color Drift & Broken Token Discipline (20+ Hardcoded Theme Colors)
---------------------------------------------------------------------
Quoted source (representative instances):
  nav{...background:rgba(16,13,9,.92);...border-bottom:1px solid #2c2618}
  nav a{color:#cfc4a4;...}
  nav .brand{...color:#efe8d8}
  .hero{background:var(--dark);color:#efe8d8;...}
  .portrait figcaption{...color:#8d8268;...}
  .hero .years{...color:#cbbd97;...}
  .hero .epitaph{...color:#d9d0ba;...}
  .hero .oracle{...color:#9a8f74}
  #candleBtn:hover{background:var(--gold);color:#14100a}
  #candleMsg{...color:#bdb193;...}
  .compound{background:var(--dark);color:#ece4d0}
  .compound .sec-head h2{color:#f2ead6}.compound .sec-head p{color:#a99e83}
  .calc{...border:1px solid #3a3425;background:#171410;...}
  .calc label{...color:#ddd3ba}
  .card{border:1px solid var(--line);background:#fbf8f1;...}
  .letters a.lcard{...border:1px solid #3a3425;background:#171410;...color:#ece4d0;...}
  .letters .lt{...color:#c9bfa4;...}
  .guest input,.guest textarea{background:#fffdf8;...}
  .guest button:hover{background:#93762a}
  .entry{border:1px solid var(--line);background:#fbf8f1;...}

Issue: Dark sections have ZERO color tokens for text, borders, or cards. As a result, the stylesheet has drifted into 12 nearly identical hardcoded warm-beige/taupe shades on dark backgrounds (`#f2ead6`, `#efe8d8`, `#ece4d0`, `#ddd3ba`, `#d9d0ba`, `#cfc4a4`, `#cbbd97`, `#c9bfa4`, `#bdb193`, `#a99e83`, `#9a8f74`, `#8d8268`), plus hardcoded `#171410`, `#3a3425`, `#2c2618`, `#2a251b`, `#14100a`, `rgba(16,13,9,.92)`, and light-theme hardcodes `#fbf8f1`, `#fffdf8`, `#93762a`. Notably, `#a99e83` is copy-pasted 6 times.

Exact replacement tokens:
  :root {
    /* Light theme (default) */
    --bg: #f6f1e6;
    --bg-alt: #efe7d6;
    --surface: #fbf8f1;
    --surface-input: #fffdf8;
    --ink: #17130c;
    --ink-soft: #3d362a;
    --muted: #6f6450;
    --line: #d8cdb4;

    /* Dark theme */
    --dark: #100d09;
    --dark-2: #171410;
    --dark-line: #3a3425;
    --dark-track: #2a251b;
    --on-dark: #f2ead6;
    --on-dark-soft: #d9d0ba;
    --on-dark-muted: #a99e83;

    /* Brand accents */
    --gold: #a8852f;
    --gold-hover: #93762a;
    --gold-soft: #c9a959;
  }

4. Universal Box-Sizing Bug Misaligns Every Timeline Dot by 2px
---------------------------------------------------------------
Quoted source:
  *{margin:0;padding:0;box-sizing:border-box}
  ...
  .timeline::before{content:"";position:absolute;left:19px;top:6px;bottom:6px;width:1px;background:var(--line)}
  .tl-item::before{content:"";position:absolute;left:13px;top:9px;width:13px;height:13px;border-radius:50%;background:var(--paper);border:2px solid var(--gold)}

Issue: The universal selector `*` does NOT match `::before` or `::after` pseudo-elements. Consequently, `.tl-item::before` falls back to `box-sizing: content-box`, making its rendered diameter `13px + 2px + 2px = 17px`. Positioned at `left: 13px`, its center lands at `21.5px` while `.timeline::before` (`left: 19px`, width `1px`) is centered at `19.5px` — shifting every single timeline bullet 2px off-center to the right.

Exact replacement:
  *, *::before, *::after { box-sizing: border-box; }
  * { margin: 0; padding: 0; }
  /* Now .tl-item::before is 13px border-box -> center at 13 + 6.5 = 19.5px, dead-center on the line. */

5. Horizontal Overflow on Narrow Viewports (< 348px) in `.cards`
----------------------------------------------------------------
Quoted source:
  .wrap{max-width:1060px;margin:0 auto;padding:0 24px}
  ...
  .cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}

Issue: With 24px left/right padding on `.wrap`, inner width drops below 300px on viewports narrower than 348px (e.g., 320px phones or narrow split-screen windows). A bare `minmax(300px, 1fr)` forces horizontal overflow.

Exact replacement:
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 22px; }
  /* Apply the same defensive min(..., 100%) wrapper to .stats, .day .items, and .letters .lgrid. */

6. Sticky Navbar Covers Anchored Sections (Missing `scroll-padding-top`)
------------------------------------------------------------------------
Quoted source:
  html{scroll-behavior:smooth}
  nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.92);backdrop-filter:blur(8px);border-bottom:1px solid #2c2618}
  ...
  <section id="life" style="padding-top:20px">

Issue: There is no `scroll-padding-top` on `html` (or `scroll-margin-top` on `section[id]`). Clicking `#life` scrolls the section flush to `y = 0`, where the sticky navbar (~53px on desktop, ~100px+ wrapped on mobile) directly overlaps the section kicker ("1930 — 2026") and heading.

Exact replacement:
  html { scroll-behavior: smooth; scroll-padding-top: 68px; }
  @media (max-width: 820px) {
    html { scroll-padding-top: 112px; }
  }

7. Uncentered `.hero .epitaph` on Tablet/Mobile (608px–820px)
-------------------------------------------------------------
Quoted source:
  @media(max-width:820px){.hero .wrap{grid-template-columns:1fr;text-align:center}.hero .portrait{margin:0 auto}}
  ...
  .hero .epitaph{max-width:560px;margin:26px 0 0;font-size:19px;color:#d9d0ba;font-style:italic;font-family:"Playfair Display",serif}

Issue: Below 820px, `.hero .wrap` switches to `text-align:center` and centers `.portrait`, `.flame`, and `.candle-stick`, but `.hero .epitaph` retains `max-width:560px; margin:26px 0 0`. Between 608px and 820px, the 560px block sits flush-left while everything above and below it is centered.

Exact replacement (inside the consolidated `max-width: 820px` media query):
  .hero .epitaph { margin-inline: auto; }

8. Fragmented Media Queries & Inconsistent Breakpoints
------------------------------------------------------
Quoted source:
  @media(max-width:820px){.hero .wrap{grid-template-columns:1fr;text-align:center}.hero .portrait{margin:0 auto}}
  @media(max-width:820px){.flame{margin:0 auto}}
  @media(max-width:820px){.candle-stick{margin-left:auto;margin-right:auto}}
  ...
  @media(max-width:760px){.friend .cols{grid-template-columns:1fr}}

Issue: `@media(max-width:820px)` is duplicated three times within 14 lines, and a second arbitrary breakpoint `760px` is introduced just 60px away with no mobile spacing adjustments (fixed `section{padding:84px 0}` and `.calc{padding:30px 30px 26px}` stay oversized on 360px phones).

Exact replacement (single unified responsive section at the bottom of `<style>`):
  @media (max-width: 820px) {
    .hero .wrap { grid-template-columns: 1fr; text-align: center; }
    .hero .portrait, .hero .epitaph, .flame, .candle-stick { margin-inline: auto; }
    .friend .cols { grid-template-columns: 1fr; }
  }
  @media (max-width: 600px) {
    section { padding: 56px 0; }
    .hero { padding: 56px 20px 64px; }
    .calc { padding: 22px 18px; }
  }

9. Exact Block Duplication Across Sections & Cards
--------------------------------------------------
Quoted source:
  .farewell{background:var(--paper-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
  .day{background:var(--paper-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}

  .compound{background:var(--dark);color:#ece4d0}
  .compound .sec-head h2{color:#f2ead6}.compound .sec-head p{color:#a99e83}
  .letters{background:var(--dark);color:#ece4d0}
  .letters .sec-head h2{color:#f2ead6}.letters .sec-head p{color:#a99e83}

  .card{border:1px solid var(--line);background:#fbf8f1;padding:30px 28px;border-radius:3px}
  .entry{border:1px solid var(--line);background:#fbf8f1;padding:20px 22px;border-radius:3px}

  .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
  .letters a.lcard{display:block;border:1px solid #3a3425;background:#171410;padding:24px 22px;border-radius:3px;...}

Issue: Identical band and surface rules are copy-pasted across unrelated section classes instead of using shared theme/surface modifiers.

Exact replacement:
  .band-tinted {
    background: var(--bg-alt);
    border-block: 1px solid var(--line);
  }
  .band-dark {
    background: var(--dark);
    color: var(--on-dark);
  }
  .band-dark .sec-head h2 { color: var(--on-dark); }
  .band-dark .sec-head p  { color: var(--on-dark-muted); }
  .surface-light { border: 1px solid var(--line); background: var(--surface); border-radius: 3px; }
  .surface-dark  { border: 1px solid var(--dark-line); background: var(--dark-2); border-radius: 3px; }

10. Inline Style Escape Hatch & Inconsistent Section Spacing
------------------------------------------------------------
Quoted source:
  <section id="life" style="padding-top:20px">

Issue: The sole inline `style` in the entire document introduces specificity (1,0,0,0), preventing media queries from adjusting `#life` padding without `!important`. It is also inconsistent: `.friend` followed by `#quotes` are likewise two consecutive `--paper` sections, yet they still produce a 168px gap (`84px + 84px`).

Exact replacement:
  Remove `style="padding-top:20px"` from HTML and add a reusable modifier or sibling rule in CSS:
  .sec-tight-top { padding-top: 20px; }
  /* Or automatically handle consecutive plain bands: */
  .band-plain + .band-plain { padding-top: 20px; }

11. Specificity Inconsistency (IDs, Overqualified Selectors, Bare Globals)
--------------------------------------------------------------------------
Quoted source:
  #candleBtn{...}
  #candleBtn:hover{...}
  #candleMsg{...}
  .letters a.lcard{...}
  .letters a.lcard:hover{...}
  nav{position:sticky;...}
  section{padding:84px 0}
  footer{background:var(--dark);...}

Issue:
- `#candleBtn` (1,0,0) and `#candleMsg` (1,0,0) mix JS ID hooks with styling in a stylesheet that otherwise uses classes (`.candle-zone`, `.flame`, `.candle-stick`).
- `.letters a.lcard` (0,2,1) and `.letters a.lcard:hover` (0,3,1) are unnecessarily overqualified; `.lcard` is already unique.
- Bare `nav`, `section`, `footer` selectors apply page-shell rules globally (e.g., adding an inline `<footer>` inside a `<blockquote>` or a `<nav>` in the page footer would unexpectedly inherit sticky positioning or dark padding).

Exact replacement:
  Add classes `.site-nav`, `.band`, `.site-footer`, `.candle-btn`, `.candle-msg` in HTML, keep IDs strictly for JS (`id="candleBtn"`), and flatten selectors to (0,1,0):
  .candle-btn { ... }
  .candle-btn:hover { ... }
  .candle-msg { ... }
  .lcard { ... }
  .lcard:hover { border-color: var(--gold); }

12. `transition: all` Anti-Pattern
----------------------------------
Quoted source:
  .flame{...transition:all .8s ease}
  #candleBtn{...transition:all .25s}

Issue: `transition: all` tracks every animatable property, hurts paint/compositing predictability, and causes unintended animations during viewport resizes (e.g., crossing 820px transitions `.flame` margins over 0.8s).

Exact replacement:
  .flame { ... transition: opacity .8s ease, transform .8s ease, box-shadow .8s ease; }
  .candle-btn { ... transition: background-color .25s ease, color .25s ease, border-color .25s ease; }

13. Missing `prefers-reduced-motion`, `:focus-visible`, and Print Fallbacks
---------------------------------------------------------------------------
Quoted source:
  html{scroll-behavior:smooth}
  .reveal{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}
  .candle-zone.lit .flame{...animation:flick 2.6s ease-in-out infinite}
  .fill{...transition:width 1.6s cubic-bezier(.2,.8,.2,1)}

Issue:
- No `@media (prefers-reduced-motion: reduce)` rule anywhere; smooth scroll, reveal transforms, 1.6s bar transitions, and infinite flame flicker run unconditionally.
- No `:focus-visible` styling anywhere in the stylesheet despite custom `:hover` styles on every interactive control (`nav a`, `#candleBtn`, `.lcard`, `.guest button`, inputs).
- No `@media print` rules; printing the tribute before scrolling to the bottom leaves unrevealed `.reveal` sections permanently invisible (`opacity: 0`) and prints giant black dark-section blocks.

Exact replacement:
  :focus-visible {
    outline: 2px solid var(--gold-soft);
    outline-offset: 3px;
  }
  @media (prefers-reduced-motion: reduce) {
    html { scroll-behavior: auto; }
    .reveal { opacity: 1; transform: none; transition: none; }
    .flame, .fill, .candle-btn, .lcard { transition: none; animation: none; }
  }
  @media print {
    .site-nav, .candle-zone, .calc, .guest form { display: none; }
    .reveal { opacity: 1; transform: none; }
    body, .hero, .compound, .letters, footer { background: #fff; color: #111; }
  }

14. Unwrapped User Input Risk in Guestbook Entries
--------------------------------------------------
Quoted source:
  .entry .tx{color:var(--ink-soft);margin-top:4px;white-space:pre-wrap}

Issue: `white-space: pre-wrap` without `overflow-wrap` allows a visitor pasting a long URL or unbroken string to force `.entry` wider than `.entries`, breaking mobile layout.

Exact replacement:
  .entry .nm, .entry .tx { overflow-wrap: anywhere; }

15. Missing `-webkit-backdrop-filter` & Maintainability Structure
-----------------------------------------------------------------
Quoted source:
  nav{position:sticky;top:0;z-index:50;background:rgba(16,13,9,.92);backdrop-filter:blur(8px);border-bottom:1px solid #2c2618}
  ...
  .compound .sec-head h2{color:#f2ead6}.compound .sec-head p{color:#a99e83}
  .letters .sec-head h2{color:#f2ead6}.letters .sec-head p{color:#a99e83}

Issue:
- `backdrop-filter` lacks `-webkit-backdrop-filter: blur(8px);` for older Safari versions (unprefixed only in Safari 18+).
- Maintainability: 70+ minified single-line rules are dumped under a single `/* ---------- SECTIONS ---------- */` comment with zero blank lines between logical components and multiple rules concatenated onto the same line.
- Typography sizing uses 21 ad-hoc pixel values including half-pixels (`12px`, `12.5px`, `13px`, `13.5px`, `14px`, `14.5px`, `15px`, `15.5px`, `16px`, `17px`, `18px`, `19px`, `20px`, `21px`, `22px`, `23px`, `24px`, `26px`, `30px`, `40px`), ignoring user root font-size settings.

Exact replacement:
  - Add `-webkit-backdrop-filter: blur(8px);` before `backdrop-filter: blur(8px);` and derive nav transparency from `--dark` via `color-mix(in srgb, var(--dark) 92%, transparent)` (with `rgba(16,13,9,.92)` fallback first).
  - Organize the single-file stylesheet with `@layer reset, tokens, base, layout, components, utilities;` and clear comment banners per section, one rule per block.
  - Consolidate the 21 pixel font sizes into a `rem` scale (`--text-xs` through `--text-3xl`).

======================================================================
SUGGESTIONS (Enhancements & Tasteful Pure-CSS Effects)
======================================================================

1. Progressive-Enhancement Gate for `.reveal`
   Currently `.reveal { opacity: 0; }` hides most of the page if JS fails or is disabled. Add `document.documentElement.classList.add('js')` in `<head>` and scope the hidden initial state to `.js .reveal { opacity: 0; transform: translateY(22px); }` so the page degrades gracefully to 100% visible content without JS.

2. Editorial Typography Polish (`tabular-nums` & `text-wrap: balance`)
   - Add `font-variant-numeric: tabular-nums;` to `.stat .num`, `.bar-row .bar-lbl b`, `.calc label output`, and `.calc .result .big` so slider-driven numbers stop jittering horizontally while dragging.
   - Add `text-wrap: balance;` to `h1, h2, h3, .farewell blockquote, .quote .en, footer .big` to eliminate awkward single-word orphan lines on centered headings and quotes.
   - Set `color-scheme: light;` on `:root` and `color-scheme: dark;` on `.band-dark` so native form controls (such as the range sliders in `.calc`) harmonize with dark sections.

3. Tasteful Pure-CSS Effects Fitting a Memorial Page
   a) Ambient Candlelight Radial Glow (CSS custom property + `:has()`):
      When `.candle-zone.lit` is active, cast a subtle, slow-breathing warm radial aura across the `.hero` backdrop without extra markup or JS:
        .hero::after {
          content: "";
          position: absolute;
          inset: 0;
          pointer-events: none;
          background: radial-gradient(circle at 60% 78%, rgba(255, 191, 86, .14), transparent 55%);
          opacity: 0;
          transition: opacity 1.4s ease;
        }
        .hero:has(.candle-zone.lit)::after { opacity: 1; }
   b) Hairline Gold Reading Progress Indicator (modern CSS scroll-driven animation with graceful no-op fallback):
        @supports (animation-timeline: scroll()) {
          .site-nav::after {
            content: "";
            position: absolute;
            left: 0; right: 0; bottom: -1px;
            height: 2px;
            background: linear-gradient(90deg, var(--gold), var(--gold-soft));
            transform-origin: left;
            scale: 0 1;
            animation: read-progress linear both;
            animation-timeline: scroll(root);
          }
          @keyframes read-progress { to { scale: 1 1; } }
        }
   c) Subtle Elevation & Gold Accent Reveal on `.lcard` and `.card`:
      Add a restrained `transition: border-color .25s ease, transform .25s ease, box-shadow .25s ease;` with `transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,.18);` on `.lcard:hover` (respecting `prefers-reduced-motion`).

4. Unify `.hero .kicker` and `.sec-head .kicker`
   Currently `.hero .kicker` uses `letter-spacing:.42em; font-weight:500` while `.sec-head .kicker` uses `letter-spacing:.38em; font-weight:600`. Extract a shared `.kicker` base rule (`font-size: .75rem; letter-spacing: .38em; text-transform: uppercase; font-weight: 600; color: var(--gold);`) and override only `color: var(--gold-soft);` inside `.band-dark .kicker`.

======================================================================
SCORE & TOP 3 ACTIONS
======================================================================

SCORE: 6/10

TOP 3 ACTIONS (Ranked by Impact):
1. Fix the confirmed CSS layout, overflow, and accessibility bugs first: change the reset to `*, *::before, *::after { box-sizing: border-box }` (fixing the 2px off-center timeline dots), add `scroll-padding-top` for the sticky navbar, wrap grid tracks in `min(300px, 100%)` to stop `<348px` overflow, center `.hero .epitaph` at `<=820px`, add `overflow-wrap: anywhere` to guestbook text, and add `:focus-visible`, `@media (prefers-reduced-motion: reduce)`, and `@media print`.
2. Complete and enforce the design-token and band-theming system: collapse the 12 drifted dark-theme hex codes, unused `--dark-2`, and 15 repeated `"Playfair Display"` font declarations into semantic `:root` tokens (including a unified `rem` type scale), replace duplicated dark/tinted/card rules with `.band-dark`, `.band-tinted`, and `.surface-*` classes, and delete dead/redundant rules (`.serif`, `.guest .sec-head p`, `outline-offset:0`, and inline `style="padding-top:20px"`).
3. Restructure the single-file stylesheet for long-term maintainability: wrap styles in `@layer reset, tokens, base, layout, components, utilities`, flatten specificity (replace `#candleBtn`/`#candleMsg`, `.letters a.lcard`, and bare `nav`/`section`/`footer` selectors with flat class selectors), replace `transition: all` with explicit properties, consolidate the fragmented media queries, and layer in tasteful pure-CSS polish (`tabular-nums`, `text-wrap: balance`, and the warm ambient candlelight hero glow).
