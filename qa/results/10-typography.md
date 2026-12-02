# Agent 10/40 — lens: typography — model: gemini-4-hydrogen-xhigh

TYPOGRAPHY QA/QC REVIEW (Agent 10 of 40)
Lens: Typography (Playfair Display + Be Vietnam Pro pairing, line lengths, letter-spacing on kickers, numeric styling, quote styling)

==================================================
CONFIRMED ISSUES (visible in index.html source)
==================================================

1. Weight mismatch and wasted Google Fonts variants across the Playfair Display + Be Vietnam Pro pairing
Criticized code:
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,900;1,500;1,600&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">
  body{background:var(--paper);color:var(--ink);font-family:"Be Vietnam Pro",system-ui,sans-serif;font-weight:300;line-height:1.75;font-size:17px}
  nav .brand{font-family:"Playfair Display",serif;font-size:17px;letter-spacing:.04em;text-transform:none;color:#efe8d8}
  .hero .years{font-family:"Playfair Display",serif;...}
  .hero .epitaph{...font-style:italic;font-family:"Playfair Display",serif}
  .farewell blockquote{font-family:"Playfair Display",serif;...font-style:italic;...}
  .calc label output{font-family:"Playfair Display",serif;...}
  .card .no{font-family:"Playfair Display",serif;...}
  .quote .en{font-family:"Playfair Display",serif;...font-style:italic;...}
  .letters .lyr{font-family:"Playfair Display",serif;...}
  .entry .nm{font-family:"Playfair Display",serif;...}
  footer .big{font-family:"Playfair Display",serif;...font-style:italic;...}

Problems:
- All 10 Playfair Display selectors above omit font-weight, so they inherit font-weight:300 from body. Google Fonts only requests Playfair Display 0,500;0,700;0,900;1,500;1,600 (neither 300 nor 400 is loaded), forcing weight snapping up to 500.
- Playfair Display 1,600 (italic 600) is downloaded in the stylesheet link and never referenced anywhere in CSS.
- Be Vietnam Pro 400 is downloaded and never applied anywhere because body forces 300 globally. Weight 300 at 12.5px-14.5px (figcaption, .entry .dt, nav a, .hero .oracle, #candleMsg, .compound .note, .calc .sub, footer) is too thin, especially light text on dark #100d09 sections.

Exact fix:
Update the Google Fonts link to drop unused Playfair 1,600 and Be Vietnam Pro 300, add Playfair 0,400 and 1,400, and set body to weight 400:
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,700;0,900;1,400;1,500&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
  body{background:var(--paper);color:var(--ink);font-family:var(--font-sans);font-weight:400;line-height:1.7;font-size:17px}
And give non-quote UI Playfair elements an explicit loaded weight where medium contrast is wanted:
  nav .brand,.hero .years,.calc label output,.card .no,.letters .lyr,.entry .nm{font-weight:500}

2. Inconsistent serif fallback stack across 14 rules
Criticized code:
  h1,h2,h3,.serif{font-family:"Playfair Display",Georgia,serif}
  versus nav .brand, .hero .years, .hero .epitaph, .farewell blockquote, .stat .num, .tl-year, .bar-row .bar-lbl b, .calc label output, .calc .result .big, .card .no, .quote .en, .letters .lyr, .entry .nm, footer .big — all 14 write font-family:"Playfair Display",serif without Georgia.

Exact fix:
Define font variables in :root and use them everywhere:
  :root{
    --font-serif:"Playfair Display",Georgia,serif;
    --font-sans:"Be Vietnam Pro",system-ui,sans-serif;
    ...
  }
Replace every "Playfair Display",serif and "Playfair Display",Georgia,serif with var(--font-serif), and body with var(--font-sans).

3. Missing numeric styling (tabular-nums and lining-nums) across financial data and live calculator outputs
Criticized code:
  font-variant-numeric does not appear anywhere in <style>.
  Affected elements:
  .hero .years{font-family:"Playfair Display",serif;...} (1930 — 2026)
  .stat .num{font-family:"Playfair Display",serif;font-size:40px;font-weight:700} (96, 60, $1.2 trillion, $72B+, >99%, $31,500)
  .tl-year{font-family:"Playfair Display",serif;font-size:24px;font-weight:700;color:var(--gold)}
  .bar-row .bar-lbl b{font-family:"Playfair Display",serif;font-size:19px} ($6,088,896, ≈ $39,154)
  .calc label output{font-family:"Playfair Display",serif;font-size:18px;color:var(--gold-soft)}
  .calc .result .big{font-family:"Playfair Display",serif;font-size:clamp(34px,5.4vw,50px);font-weight:700;color:#f2ead6}
  .calc .result .small{color:#a99e83;font-size:14.5px}
  .letters .lyr{font-family:"Playfair Display",serif;font-size:26px;color:var(--gold-soft)}

Problems:
- Without tabular-nums, dragging #rAmt, #rRate, or #rYrs rapidly changes digit widths inside centered #calcOut, #calcNote, and flex-justified <output> labels, causing horizontal jitter on every slider step.
- Playfair Display defaults to proportional oldstyle (text) figures, creating uneven digit baselines next to $, >, %, B, ≈, and capital letters in stats, bars, timelines, and letters.

Exact fix:
  .hero .years,.stat .num,.tl-year,.bar-row .bar-lbl b,.calc,.letters .lyr,.entry .dt{font-variant-numeric:lining-nums tabular-nums}

4. Over-tracked kickers and off-center trailing letter-spacing
Criticized code:
  .hero .kicker{letter-spacing:.42em;text-transform:uppercase;font-size:12px;color:var(--gold-soft);font-weight:500}
  .hero .oracle{margin-top:14px;font-size:13.5px;letter-spacing:.3em;text-transform:uppercase;color:#9a8f74}
  .sec-head .kicker{letter-spacing:.38em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
  nav a{color:#cfc4a4;text-decoration:none;font-size:13.5px;letter-spacing:.18em;text-transform:uppercase}
  .quote::after{content:"· · ·";display:block;color:var(--gold);margin-top:22px;letter-spacing:.5em}

Problems:
- CSS letter-spacing appends tracking after the final glyph. On centered .sec-head .kicker (.38em), centered .quote::after (.5em), and mobile-centered <=820px .hero .kicker (.42em) / .hero .oracle (.3em), trailing space nudges text slightly left of the centered heading and .rule below it.
- .38em-.42em tracking at 12px blurs word boundaries in multi-word kickers ("THE POWER OF COMPOUNDING", "THE MAN BEHIND THE MONEY") and risks wrapping on narrow mobile screens.
- .hero .oracle inherits 300 weight with .3em tracking at 13.5px, making it look washed out; nav a at .18em with 300 weight is similarly sparse.

Exact fix:
  .hero .kicker{letter-spacing:.26em;text-transform:uppercase;font-size:12px;color:var(--gold-soft);font-weight:500}
  .hero .oracle{margin-top:14px;font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:#9a8f74;font-weight:500}
  .sec-head .kicker{letter-spacing:.24em;padding-left:.24em;text-transform:uppercase;font-size:12px;color:var(--gold);font-weight:600}
  nav a{color:#cfc4a4;text-decoration:none;font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:400}
  @media(max-width:820px){.hero .kicker{padding-left:.26em}.hero .oracle{padding-left:.22em}}
  .quote::after{content:"···" / "";display:block;color:var(--gold);margin-top:22px;letter-spacing:.5em;padding-left:.5em}

5. Excessive line lengths (measure) on prose/notes and missing line-height resets on display elements
Criticized code:
  .farewell .who{text-align:center;margin-top:20px;color:var(--muted);font-size:15px;max-width:760px;margin-left:auto;margin-right:auto}
  .timeline{position:relative;max-width:820px;margin:0 auto}
  .compound .note{text-align:center;color:#a99e83;font-size:14.5px;max-width:660px;margin:8px auto 0}
  .calc .sub{text-align:center;color:#a99e83;font-size:14.5px;margin-bottom:24px} (inside .calc max-width:760px, 700px inner width)
  footer .src{max-width:780px;margin:16px auto 0;line-height:1.9} (at 14.5px)
  .sec-head h2{font-size:clamp(30px,4.6vw,44px);font-weight:700;margin-top:10px}
  .stat .num{font-family:"Playfair Display",serif;font-size:40px;font-weight:700}
  .hero .epitaph{max-width:560px;margin:26px 0 0;font-size:19px;color:#d9d0ba;font-style:italic;font-family:"Playfair Display",serif}
  footer .big{font-family:"Playfair Display",serif;font-size:22px;color:#efe8d8;font-style:italic;max-width:760px;margin:0 auto}

Problems:
- .farewell .who (760px at 15px), .compound .note (660px at 14.5px), .calc .sub (700px at 14.5px), .tl-item p (756px at 17px), and footer .src (780px at 14.5px) reach ~90-110 characters per line, exceeding comfortable ~55-75ch readability. footer .src combines that wide measure with line-height:1.9.
- .sec-head h2, h3, .stat .num, .tl-year, .calc .result .big, .letters .lyr, .hero .epitaph, and footer .big all inherit body's line-height:1.75. When a heading wraps on mobile or "$1.2 trillion" wraps inside .stat .num, 1.75 produces a 70px-77px line box gap.

Exact fix:
  .farewell .who{max-width:62ch;margin-left:auto;margin-right:auto;text-align:center;margin-top:20px;color:var(--muted);font-size:15px}
  .timeline{position:relative;max-width:720px;margin:0 auto}
  .tl-item p{color:var(--ink-soft);max-width:60ch}
  .compound .note{text-align:center;color:#a99e83;font-size:14.5px;max-width:58ch;margin:8px auto 0}
  .calc .sub{text-align:center;color:#a99e83;font-size:14.5px;max-width:54ch;margin:0 auto 24px}
  footer .src{max-width:64ch;margin:16px auto 0;line-height:1.65}
  h2,h3{line-height:1.2}
  .stat .num,.tl-year,.calc .result .big,.letters .lyr{line-height:1.15}
  .hero .epitaph,footer .big{line-height:1.45}

6. Mixed straight ASCII apostrophes inside curly-quoted typography, inconsistent date dashes, and non-semantic quote markup
Criticized code:
- Straight apostrophes mixed with curly quotes in Playfair italic quotes and prose:
  .hero .epitaph: “Someone's sitting in the shade today because someone planted a tree a long time ago.”
  LESSON IV: “It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price.”
  2016: “didn't understand tech” and Berkshire's
  A Day in His Life: “Read 500 pages like this every day. That's how knowledge builds up, like compound interest.”, McDonald's, world's
  Warren & Charlie: “Warren, you're doing something dumb”
  #quotes: “Someone's...”, “...you'll do things differently.”, “If you don't find a way...”
  Plus timeline/notes/script: Graham's, See's, Munger's, world's, Hathaway's, Buffett's, and JS string "At Berkshire's 19.9% for the same period: ... It's the decades."
- Non-semantic #quotes markup with leftover .en class:
  <div class="quote reveal"><div class="en">“Price is what you pay. Value is what you get.”</div></div>
- Mixed date-range dashes:
  <title> and nav .brand: 1930–2026 (unspaced en-dash)
  .hero .years and #life kicker: 1930 — 2026 (spaced em-dash)
  .stat .lbl / .compound .note: 1965–2025 / 1964–2024 (unspaced en-dash)
  footer .src: August 30, 1930 – December 1, 2026 (spaced en-dash)

Exact fix:
- Replace every straight apostrophe ' in visible copy and the JS #calcNote string with ’ (&rsquo;).
- Convert each item in #quotes to semantic <blockquote>:
  <blockquote class="quote reveal"><p>“Price is what you pay. Value is what you get.”</p></blockquote>
  and rename CSS .quote .en to .quote p.
- Standardize .hero .years and the #life kicker to en-dash:
  <div class="years">1930–2026</div>
  <div class="kicker">1930–2026</div>

7. Guestbook inputs inheriting light font-weight
Criticized code:
  .guest input,.guest textarea{background:#fffdf8;border:1px solid var(--line);color:var(--ink);padding:13px 16px;font:inherit;font-size:15.5px;border-radius:2px;width:100%}

Problem:
Inheriting font-weight:300 and line-height:1.75 from body leaves entered text and dimmed placeholder text unnecessarily faint.

Exact fix:
Add font-weight:400;line-height:1.5; to .guest input,.guest textarea.


==================================================
SUGGESTIONS (tasteful enhancements & polish)
==================================================

1. Editorial broadsheet drop cap on "Warren & Charlie"
A restrained serif drop cap evokes classic annual reports and obituary essays:
  .friend .cols>div:first-child p:first-of-type::first-letter{
    font-family:var(--font-serif);font-size:3.1em;font-weight:700;
    float:left;line-height:.85;padding:4px 10px 0 0;color:var(--gold);
  }

2. Balanced line wrapping, hanging punctuation, and subtle quote framing
Prevent single-word orphans on centered quotes and display headings, hang opening/closing quote marks in supporting browsers, and add gentle gold hairline framing on #quotes:
  h1,h2,.hero .epitaph,.farewell blockquote,.quote p,footer .big{text-wrap:balance}
  p,.tl-item p,.card p,.friend p{text-wrap:pretty}
  .farewell blockquote,.quote p{hanging-punctuation:first last}
  .quote{position:relative;max-width:740px;margin:0 auto 44px;text-align:center}

3. Source attribution lines under #quotes
Right now #quotes presents seven unattributed quotes in isolation. Adding a subtle <cite> or <figcaption> underneath (e.g., "Berkshire Hathaway Shareholder Letter, 2008" or "Annual Meeting") in 12.5px tracked uppercase var(--muted) gives editorial authority and varies the typographic rhythm of that section.

4. Word-spacing and fluid stat sizing
- Add word-spacing:.08em on .hero .kicker, .sec-head .kicker, and .hero .oracle so spaces between words stay unmistakably wider than the .22em-.26em letter-spacing inside words.
- Change .stat .num from fixed font-size:40px to clamp(28px,3.6vw,40px) so "$1.2 trillion" fits cleanly on one line inside the 210px-minmax grid without wrapping across lines.
- Add text-underline-offset:.22em;text-decoration-thickness:1px on a for cleaner serif/sans underline clearance.

SCORE: 6/10

TOP 3 ACTIONS (ranked):
1. Fix the font weight mapping and fallback stack: load Playfair Display 0,400 and 1,400 (drop unused 1,600), switch body from Be Vietnam Pro 300 to 400 (and guestbook inputs to 400), unify "Playfair Display",Georgia,serif via :root custom properties, and set explicit line-height (1.15-1.45) on headings, stats, epitaph, and footer quote.
2. Add font-variant-numeric: lining-nums tabular-nums across .hero .years, .stat .num, .tl-year, .bar-row .bar-lbl b, .calc, .letters .lyr, and .entry .dt to eliminate slider-drag jitter in the calculator and level out numerals beside currency and percentage glyphs.
3. Tighten kicker tracking (.24em-.26em with matching padding-left centering compensation), constrain wide small-text measures (.farewell .who, .compound .note, .calc .sub, .timeline, footer .src) to 54ch-64ch, and standardize typography in quotes (typographic ’ apostrophes throughout, en-dashes on year ranges, semantic <blockquote> in #quotes, and text-wrap: balance).
