# Agent 11/40 — lens: color-contrast — model: gemini-4-hydrogen-xhigh

COLOR-CONTRAST QA/QC REVIEW (AGENT 11 OF 40)
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html)
Lens: Color palette & WCAG 2.1 AA contrast audit (ink/ivory/gold memorial palette)

------------------------------------------------------------
PART 1: FULL TEXT & UI CONTRAST AUDIT (SOURCE INVENTORY)
------------------------------------------------------------
WCAG 2.1 AA thresholds:
- Normal text (< 24px regular, or < 18.66px bold): >= 4.5:1
- Large text (>= 24px regular, or >= 18.66px bold): >= 3.0:1
- Non-text UI boundaries & data graphics (SC 1.4.11): >= 3.0:1

Passing pairs (AA or AAA):
- body, .stat .num, .tl-item h3, .card h3, .day .item h3, .friend h3, .quote .en, .guest input/textarea text (#17130c on #f6f1e6 / #efe7d6 / #fbf8f1 / #fffdf8): 15.04:1 to 18.20:1 (PASS)
- .farewell blockquote, .tl-item p, .card p, .day .item p, .friend p, .entry .tx (#3d362a on #f6f1e6 / #efe7d6 / #fbf8f1): 9.70:1 to 11.25:1 (PASS)
- .stat .lbl, .sec-head p, .empty-note (#6f6450 on #f6f1e6): 5.16:1 (PASS)
- .entry .dt (#6f6450 on #fbf8f1): 5.48:1 (PASS)
- .farewell .who (#6f6450 on #efe7d6, 15px weight 300): 4.72:1 (PASS, slim margin)
- nav .brand (#efe8d8 on rgba(16,13,9,.92) over #f6f1e6): ~13.1:1 (PASS)
- nav a (#cfc4a4 on rgba(16,13,9,.92) over #f6f1e6): ~9.2:1; nav a:hover (#c9a959): ~7.1:1 (PASS)
- .hero h1, #candleBtn default, footer .big (#efe8d8 on #100d09): 15.88:1 (PASS)
- .hero .years (#cbbd97 on #100d09): 10.40:1 (PASS)
- .hero .epitaph (#d9d0ba on #100d09): ~12.6:1 (PASS)
- .hero .kicker, footer a (#c9a959 on #100d09): 8.59:1 (PASS)
- .hero .oracle (#9a8f74 on #100d09): 6.05:1 (PASS)
- .portrait figcaption (#8d8268 on #100d09, 12.5px weight 300): 5.10:1 (PASS, borderline thin)
- #candleMsg (#bdb193 on #100d09): 9.11:1 (PASS)
- #candleBtn:hover (#14100a on #a8852f): 5.47:1 (PASS)
- .compound/.letters h2 (#f2ead6 on #100d09): > 16:1 (PASS)
- .compound/.letters p, .compound .note, footer (#a99e83 on #100d09): 7.30:1 (PASS)
- .compound .bar-lbl, .letters a.lcard (#ece4d0 on #100d09 / #171410): 15.30:1 / 14.49:1 (PASS)
- .calc .sub, .calc .result .small (#a99e83 on #171410): 6.91:1 (PASS)
- .calc label output, .letters .lyr (#c9a959 on #171410): 8.13:1 (PASS)
- .letters .lt (#c9bfa4 on #171410): ~9.8:1 (PASS)
- .tl-year (#a8852f on #f6f1e6, 24px bold): 3.08:1 (PASS large text only, +0.08 margin)
- .compound .sec-head .kicker, .letters .sec-head .kicker (#a8852f on #100d09): 5.59:1 (PASS, but inconsistent token)

Failing pairs (see CONFIRMED ISSUES below):
- .sec-head .kicker inside .day (#a8852f on #efe7d6, 12px): 2.82:1 (FAIL AA)
- .sec-head .kicker on --paper and global `a` (#a8852f on #f6f1e6): 3.08:1 (FAIL AA normal text)
- .card .no (15px weight 300) and .entry .nm (18px weight 400) (#a8852f on #fbf8f1): 3.27:1 (FAIL AA)
- .guest button (#fff on #a8852f, 17px weight 600): 3.46:1 (FAIL AA)
- .guest button:hover (#fff on #93762a): 4.32:1 (FAIL AA)
- .guest input / textarea border (#d8cdb4 on #f6f1e6 / #fffdf8): 1.40:1 / 1.55:1 (FAIL 1.4.11)
- .fill.sp S&P 500 bar start (#4c4636 on #2a251b): 1.62:1 (FAIL 1.4.11)

------------------------------------------------------------
PART 2: CONFIRMED ISSUES (VISIBLE IN SOURCE)
------------------------------------------------------------

1. --gold (#a8852f) fails WCAG AA across light-background text, links, and the guestbook button
   Source:
     :root{
       --ink:#17130c; --ink-soft:#3d362a; --paper:#f6f1e6; --paper-2:#efe7d6;
       --gold:#a8852f; --gold-soft:#c9a959; --line:#d8cdb4; --dark:#100d09; --dark-2:#1a1610;
       --muted:#6f6450;
     }
     a{color:var(--gold)}
     .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
     .card .no{font-family:"Playfair Display",serif;color:var(--gold);font-size:15px;letter-spacing:.24em}
     .guest button{background:var(--gold);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
     .guest button:hover{background:#93762a}
     .entry .nm{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold)}

   Problem:
   #a8852f (relative luminance 0.2531) sits too close to the midpoint to pair with ivory or white.
   - In .day ("A Day in His Life"), .sec-head .kicker (12px) sits on --paper-2 (#efe7d6): 2.82:1 (fails even large-text 3:1).
   - On --paper (#f6f1e6), global `a` and .sec-head .kicker give 3.08:1 (fails 4.5:1), and .tl-year (24px bold) passes large-text 3.0:1 by only 0.08.
   - On #fbf8f1, .card .no (15px weight 300) and .entry .nm (18px weight 400, below the 24px regular / 18.66px bold threshold) give 3.27:1 (fail 4.5:1).
   - On .guest button ("Sign the guestbook", 17px weight 600), #fff on #a8852f gives 3.46:1, and even :hover (#fff on #93762a) only reaches 4.32:1 — both fail 4.5:1.

   Fix (split --gold by surface role; keep --gold: #a8852f only for dark-bg borders, rules, and #candleBtn:hover with #14100a ink):
     :root{
       ...
       --gold:#a8852f; --gold-ink:#7c5e16; --gold-ink-hover:#6b5012; --gold-soft:#c9a959;
       ...
     }
     a{color:var(--gold-ink)}
     .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold-ink);font-weight:600}
     .tl-year{font-family:"Playfair Display",serif;font-size:24px;font-weight:700;color:var(--gold-ink)}
     .card .no{font-family:"Playfair Display",serif;color:var(--gold-ink);font-size:15px;letter-spacing:.24em}
     .guest button{background:var(--gold-ink);color:#fff;border:0;padding:14px;font:inherit;font-weight:600;letter-spacing:.05em;cursor:pointer;border-radius:2px}
     .guest button:hover{background:var(--gold-ink-hover)}
     .entry .nm{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-ink)}
   Verified contrast with #7c5e16 (L=0.1235) and #6b5012 (L=0.0891):
   - #7c5e16 on #efe7d6: 4.92:1 | on #f6f1e6: 5.37:1 | on #fbf8f1: 5.71:1
   - #fff on #7c5e16: 6.05:1 | #fff on #6b5012: 7.55:1

2. Dark-section kickers (.compound and .letters) lack a --gold-soft override
   Source:
     .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
     .compound .sec-head h2{color:#f2ead6}.compound .sec-head p{color:#a99e83}
     .letters .sec-head h2{color:#f2ead6}.letters .sec-head p{color:#a99e83}

   Problem:
   Unlike .hero .kicker{...color:var(--gold-soft)}, .compound and .letters override h2 and p but omit .kicker. They fall back to var(--gold) (#a8852f, 5.59:1 on #100d09) instead of var(--gold-soft) (#c9a959, 8.59:1), and darkening --gold without fixing this selector would drop dark kickers to 3.20:1 (failing AA).

   Fix:
     .compound .sec-head .kicker,.letters .sec-head .kicker{color:var(--gold-soft)}

3. Guestbook input borders and unset placeholders fail WCAG contrast
   Source:
     .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line);color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}

   Problem:
   - Border var(--line) (#d8cdb4) gives 1.40:1 against --paper (#f6f1e6) and 1.55:1 against #fffdf8, while #fffdf8 vs #f6f1e6 is 1.11:1. That fails WCAG 1.4.11 (3.0:1 required for interactive field boundaries).
   - No ::placeholder rule is defined, leaving browsers to apply default low-contrast placeholder text (often ~3.9:1 on #fffdf8 in Chromium/Firefox).

   Fix (keep --line for decorative hairlines, add --line-strong for form controls):
     :root{ ... --line:#d8cdb4; --line-strong:#8d8169; ... }
     .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line-strong);color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}
     .guest input::placeholder,.guest textarea::placeholder{color:var(--muted);opacity:1}
   Verified contrast: #8d8169 is 3.40:1 vs #f6f1e6 and 3.77:1 vs #fffdf8 (passes 1.4.11); --muted (#6f6450, or refined #635946 below) at opacity:1 is 5.72:1 (6.50:1 with #635946) on #fffdf8.

4. S&P 500 comparison bar fill fails WCAG 1.4.11 non-text contrast against its track
   Source:
     .track{height:30px;background:#2a251b;border-radius:2px;overflow:hidden}
     .fill.sp{background:linear-gradient(90deg,#4c4636,#7d7460)}

   Problem:
   The left stop #4c4636 against track #2a251b has only 1.62:1 contrast. Because the S&P 500 bar is only 4% wide (data-w="4"), almost the entire left half of the data bar falls below the 3.0:1 graphical contrast threshold.

   Fix:
     .fill.sp{background:linear-gradient(90deg,#7a715d,#9a8f74)}
   Verified contrast vs #2a251b: #7a715d = 3.15:1, #9a8f74 = 4.75:1 (passes 1.4.11 while staying visually distinct from the gold Berkshire bar, whose start #8a6d24 vs #2a251b is 3.11:1).

5. Unpaired dark-surface tokens, unused --dark-2, and thin weight-300 muted text with tight margins
   Source:
     :root{ ... --dark:#100d09; --dark-2:#1a1610; --muted:#6f6450; }
     .portrait figcaption{font-size:12.5px;color:#8d8268;margin-top:12px;text-align:center}
     .farewell .who{text-align:center;margin-top:20px;color:var(--muted);font-size:15px;max-width:760px;margin-left:auto;margin-right:auto}
     .calc{max-width:760px;margin:56px auto 0;border:1px solid #3a3425;background:#171410;padding:30px 30px 26px;border-radius:3px}
     .letters a.lcard{display:block;border:1px solid #3a3425;background:#171410;padding:24px 22px;border-radius:3px;text-decoration:none;color:#ece4d0;transition:border-color .25s}

   Problem:
   - --dark-2 (#1a1610) is declared in :root and never used; .calc and .lcard hardcode #171410 alongside 13+ un-tokenized dark text hexes (#efe8d8, #f2ead6, #ece4d0, #ddd3ba, #d9d0ba, #cfc4a4, #cbbd97, #c9bfa4, #bdb193, #a99e83, #9a8f74, #8d8268, #14100a).
   - .farewell .who (#6f6450 on #efe7d6 = 4.72:1) and .portrait figcaption (#8d8268 on #100d09 = 5.10:1) have slim AA margins while rendered in Be Vietnam Pro font-weight: 300 at 15px and 12.5px.

   Fix:
   Tokenize the dark palette in :root and tighten light/dark muted contrast:
     :root{
       --ink:#17130c; --ink-soft:#3d362a;
       --paper:#f6f1e6; --paper-2:#efe7d6; --card:#fbf8f1;
       --gold:#a8852f; --gold-ink:#7c5e16; --gold-ink-hover:#6b5012; --gold-soft:#c9a959;
       --line:#d8cdb4; --line-strong:#8d8169; --muted:#635946;
       --dark:#100d09; --dark-2:#171410; --dark-line:#3a3425;
       --ivory:#efe8d8; --ivory-soft:#c9bfa4; --dark-muted:#a99e83;
     }
     .portrait figcaption{font-size:12.5px;color:var(--dark-muted);margin-top:12px;text-align:center}
     .calc{max-width:760px;margin:56px auto 0;border:1px solid var(--dark-line);background:var(--dark-2);padding:30px 30px 26px;border-radius:3px}
     .letters a.lcard{display:block;border:1px solid var(--dark-line);background:var(--dark-2);padding:24px 22px;border-radius:3px;text-decoration:none;color:var(--ivory);transition:border-color .25s}
   Verified contrast: --muted (#635946) raises .farewell .who to 5.60:1 and --paper muted text to 6.12:1; --dark-muted (#a99e83) raises .portrait figcaption to 7.30:1.

6. Missing explicit :focus-visible contrast rules and color-scheme on dark range control
   Source:
     (No :focus or :focus-visible rules anywhere in <style>.)
     .calc input[type=range]{width:100%;accent-color:var(--gold);margin-top:6px}

   Problem:
   Keyboard focus relies on browser-default outlines (which frequently fail 3:1 contrast against #100d09, #171410, or #7c5e16/#a8852f), and without color-scheme: dark on .calc, light-mode browsers can render a light-gray range track behind the gold thumb.

   Fix:
     :focus-visible{outline:2px solid var(--gold-ink);outline-offset:3px}
     nav :focus-visible,.hero :focus-visible,.compound :focus-visible,.letters :focus-visible,footer :focus-visible{outline-color:var(--gold-soft)}
     .calc{color-scheme:dark;...}

------------------------------------------------------------
PART 3: SUGGESTIONS (ENHANCEMENTS & TASTEFUL EFFECTS)
------------------------------------------------------------

1. Warm Candlelight Glow Effect (Contrast-Safe)
   When .candle-zone.lit is active, add a subtle warm radial aura around the candle and hero backdrop without washing out text contrast:
     .hero::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 60% 72%,rgba(201,169,89,.11),transparent 52%);opacity:0;transition:opacity 1.2s ease;pointer-events:none}
     .hero:has(.candle-zone.lit)::before{opacity:1}
   At 11% gold opacity over #100d09 (blended bg stays below L=0.013), #efe8d8 still clears ~13.7:1. Gate the transition and flame flicker animation inside @media(prefers-reduced-motion:reduce) so reduced-motion users keep a steady lit state.

2. High-Contrast Media Query (@media (prefers-contrast: more))
   Add a lightweight 8-line block in :root for users requesting increased contrast:
     @media(prefers-contrast:more){
       :root{--ink:#000;--ink-soft:#17130c;--muted:#4a4233;--gold-ink:#5c450d;--line:#8d8169;--dark:#000;--dark-muted:#cfc4a4;--gold-soft:#e3c574}
       nav{background:#000}
     }
   This preserves the memorial palette while pushing body text near 18:1+, borders over 3:1, and solid nav backing.

3. Harmonized Text Selection & Letter-Card Hover Affordance
   Add `::selection{background:var(--gold-soft);color:var(--dark)}` (7.65:1 contrast, replacing OS default bright blue that clashes with warm ivory/obsidian) and pair `.letters a.lcard:hover` with a subtle `transform:translateY(-2px);background:#1d1912` alongside `border-color:var(--gold)` so keyboard and pointer hover states read clearly.

4. Portrait Caption & Obituary Contact Link
   In `.farewell .who`, `rememberingwarren@brka.com` is plain text; turning it into `<a href="mailto:rememberingwarren@brka.com">rememberingwarren@brka.com</a>` works cleanly once `a{color:var(--gold-ink)}` is fixed (giving 4.92:1 on `--paper-2`, plus default underline to avoid relying on color alone for inline links).

------------------------------------------------------------
SCORE: 6/10
(Strong ink-on-ivory and ivory-on-obsidian reading contrast across body prose, dragged down by systemic AA failures of --gold on light surfaces and the white-on-gold submit button, plus 1.4.11 non-text failures on form borders and the S&P 500 bar.)

TOP 3 ACTIONS (RANKED):
1. Introduce --gold-ink (#7c5e16) / --gold-ink-hover (#6b5012) in :root and swap light-surface gold text, links, .card .no, .entry .nm, and .guest button to it (fixes all 2.82:1–4.32:1 text and CTA AA failures at once).
2. Explicitly scope .compound .sec-head .kicker and .letters .sec-head .kicker to var(--gold-soft), and consolidate all 13+ hardcoded dark hexes + unused --dark-2 into clean semantic :root tokens (raising --muted to #635946 and .portrait figcaption to #a99e83).
3. Fix WCAG 1.4.11 non-text contrast and focus visibility: add --line-strong (#8d8169) and styled ::placeholder on .guest input/textarea, brighten .fill.sp to linear-gradient(90deg,#7a715d,#9a8f74), add color-scheme:dark on .calc, and add surface-aware :focus-visible outlines.
