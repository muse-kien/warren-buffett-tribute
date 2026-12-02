# Agent 21/40 — lens: credibility — model: gemini-4-carbon-medium

QA/QC REVIEW — AGENT 21 OF 40
LENS: Credibility & Sourcing (Factual Accuracy, Citations, Licensing, Link Quality, Reader Trust)
TARGET: https://muse-kien.github.io/warren-buffett-tribute/

Warren Buffett built a 60-year reputation on obsessive numerical precision, scrupulous attribution to his teachers and partners, and primary-source candor. Anyone visiting his memorial page—investors, financial journalists, Berkshire shareholders—will bring an unusually sharp eye for numbers, dates, quotes, and corporate details. Right now, the page's prose is warm and dignified, but several internal math contradictions, a Creative Commons license violation, an anachronistic shareholder-letter blurb, a dubious corporate email domain, an apocryphal viral quote, and zero outbound news/obituary links will immediately raise doubts for a skeptical reader.

======================================================================
PART 1: CONFIRMED ISSUES (VISIBLE IN THE SOURCE)
======================================================================

1. INTERNAL MATH CONTRADICTION IN THE COMPOUNDING CHART & FOOTNOTE
----------------------------------------------------------------------
What a skeptical reader doubts: On a Warren Buffett tribute, the flagship compounding chart contradicts its own footnote right below it, compares mismatched time horizons, omits dividend reinvestment on the S&P 500, and uses an unlabeled non-linear bar width.

Criticized source (lines 247-257):
      <div class="bar-row">
        <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
        <div class="track"><div class="fill" data-w="100"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
        <div class="track"><div class="fill sp" data-w="4"></div></div>
      </div>
    </div>
    <p class="note">Per Berkshire Hathaway's annual reports: per-share market value rose 5,502,284% from 1964–2024 (S&amp;P 500: 39,054%) — about 19.9% compounded annually for six decades — and kept growing through 2025, his final year.</p>

Why it fails credibility:
- $100 growing by 39,054% (1964-2024) equals $100 * (1 + 390.54) = $39,154. That matches the S&P 500 bar.
- $100 growing by 5,502,284% (1964-2024) equals $100 * (1 + 55,022.84) = $5,502,384 — NOT $6,088,896. The $6,088,896 figure appears to tack on an extra year of Berkshire gains (~10.66% in 2025) while leaving the S&P 500 frozen at 2024's $39,154, comparing 61 years of Berkshire against 60 years of the S&P 500 under a heading that says "60 Years".
- In Berkshire's annual letter table, the 39,054% S&P 500 figure explicitly includes dividends reinvested; omitting "with dividends reinvested" looks like an unfair comparison until checked, when in reality including dividends makes Berkshire's victory even more credible.
- Visually, $39,154 / $5,502,384 is 0.71%, yet data-w="4" renders the S&P bar ~5.6x wider without stating the bar is enlarged for visibility.

Exact fix / replacement:
      <div class="bar-row">
        <div class="bar-lbl"><span>Berkshire Hathaway per-share market value (1964–2024)</span><b>$5,502,384</b></div>
        <div class="track"><div class="fill" data-w="100"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-lbl"><span>S&amp;P 500 with dividends reinvested (1964–2024)</span><b>$39,154</b></div>
        <div class="track"><div class="fill sp" data-w="1.5"></div></div>
      </div>
    </div>
    <p class="note">Source: <a href="https://www.berkshirehathaway.com/letters/2024ltr.pdf" target="_blank" rel="noopener">Berkshire Hathaway 2024 Annual Report (PDF)</a>. From 1964–2024, per-share market value rose 5,502,284% (19.9% compounded annually) vs. 39,054% (10.4% annually, dividends included) for the S&amp;P 500 — and grew further through 2025, his final year as CEO. (S&amp;P bar minimum width enlarged slightly so it remains visible.)</p>


2. WRONG STATIC MATH IN THE COMPOUND INTEREST CALCULATOR ($60,573 OFF)
----------------------------------------------------------------------
Criticized source (lines 272-273):
        <div class="big" id="calcOut">$174,494</div>
        <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>

Why it fails credibility:
For the default slider values ($10,000 at 10% for 30 years), $10,000 * (1.199)^30 is $2,315,131 — NOT $2,375,704 (which is roughly 20.003% compounded). On page load, JavaScript immediately overwrites $2,375,704 with $2,315,131 and appends extra text, causing a visible layout/number jump and leaving search crawlers and no-JS readers with erroneous math.

Exact fix / replacement:
        <div class="big" id="calcOut">$174,494</div>
        <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,315,131 — the gap is not the rate. It's the decades.</div>


3. CHRONOLOGICAL ERROR ON THE 2023 SHAREHOLDER LETTER ("EULOGY-IN-ADVANCE")
----------------------------------------------------------------------
Criticized source (line 331):
      <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener"><div class="lyr">2023</div><div class="lt">His eulogy-in-advance for Charlie Munger, and a masterclass on great businesses.</div></a>

Why it fails credibility:
As the page's own timeline states at line 235, Charlie Munger died on November 28, 2023. Berkshire's 2023 Annual Letter (2023ltr.pdf) was published on February 24, 2024 — nearly three months AFTER Munger's death. Its famous opening page ("Charlie Munger – The Architect of Berkshire Hathaway") was a posthumous tribute, not a "eulogy-in-advance."

Exact fix / replacement:
      <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener"><div class="lyr">2023 (PDF)</div><div class="lt">Published February 2024: his moving tribute to Charlie Munger as “the architect of Berkshire,” and a masterclass on great businesses.</div></a>


4. NON-COMPLIANT CC BY 2.0 PHOTO CREDIT & UNDISCLOSED IMAGE MODIFICATION
----------------------------------------------------------------------
Criticized source:
- Line 95 (CSS):
  .portrait img{width:100%;display:block;border:1px solid #4a3f24;outline:6px solid #1d1912;outline-offset:0;filter:sepia(.22) contrast(1.02)}
- Lines 178-179 (Hero):
      <img src="assets/buffett-portrait.jpg" alt="Warren Buffett in Omaha, 2010">
      <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
- Line 351 (Footer):
  Portrait: Aaron Friedman via Wikimedia Commons (CC BY 2.0).

Why it fails credibility and licensing:
1) Creative Commons Attribution 2.0 Generic (CC BY 2.0, Section 4b) legally requires including the URI/link to the license and source work, and indicating if changes were made (the page applies sepia/contrast color grading via CSS and serves a 798x1153 crop). Right now there is zero hyperlink to either Wikimedia Commons or the CC BY 2.0 deed.
2) Fact-check flag on photo date: Aaron Friedman's well-known Wikimedia Commons portrait ("Warren_Buffett_KU_visit.jpg") was uploaded to Flickr/Commons in 2010, but depicts Buffett during a University of Kansas student Q&A visit in Omaha in May 2005. Dating the sitting unconditionally to "Omaha, 2010" invites nitpicking from Commons editors and Buffett biographers.

Exact fix / replacement (Hero figure, lines 177-180):
    <figure class="portrait">
      <img src="assets/buffett-portrait.jpg" alt="Portrait of Warren Buffett speaking in Omaha" width="798" height="1153">
      <figcaption>Photo by <a href="https://commons.wikimedia.org/wiki/File:Warren_Buffett_KU_visit.jpg" target="_blank" rel="noopener">Aaron Friedman / Wikimedia Commons</a> (<a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="license noopener">CC BY 2.0</a>; cropped &amp; sepia-toned)</figcaption>
    </figure>


5. ZERO PRIMARY-SOURCE LINKS FOR OBITUARY/STATS & DUBIOUS "@brka.com" EMAIL
----------------------------------------------------------------------
Criticized source (lines 196-198 & lines 350-351):
    <blockquote>“Berkshire Hathaway and the Buffett family are deeply saddened to announce that Warren E. Buffett passed away peacefully on Tuesday, December 1, 2026, at the age of 96.”</blockquote>
    <p class="who">— Statement from Berkshire Hathaway, reported by Reuters, CNN and The Wall Street Journal, December 1–2, 2026. He had already handed the CEO role to Greg Abel at the start of 2026 and the chairmanship to his son Howard in September 2026 — leaving, in his own words, with the company in “wonderful hands.” Memorial messages: rememberingwarren@brka.com.</p>
...
  Sources: Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist, Berkshire Hathaway Annual Reports.

Why it fails credibility:
1) Suspicious email domain: Every authentic Berkshire Hathaway document linked in #letters resides on berkshirehathaway.com (and Berkshire's historic corporate email domain is berkshirehathaway.com, e.g., berkshire@berkshirehathaway.com). "brka.com" is a stock-ticker string, not Berkshire's corporate domain, and is presented with no link to an official berkshirehathaway.com press release verifying it. Any skeptical investor will suspect an AI hallucination or a phishing/squatted domain. Remove rememberingwarren@brka.com unless you link directly to an official berkshirehathaway.com press release PDF displaying that exact address.
2) Unlinked name-dropping: Naming "Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist" with zero hyperlinks is a textbook low-trust web pattern—especially for high-scrutiny claims like a verbatim death announcement, a September 2026 chairmanship handover to Howard Buffett, "$1.2 trillion" market cap, and "$72B+" lifetime giving.

Exact fix / replacement (lines 196-198):
    <blockquote cite="https://www.berkshirehathaway.com/news/2026news.html">“Berkshire Hathaway and the Buffett family are deeply saddened to announce that Warren E. Buffett passed away peacefully on Tuesday, December 1, 2026, at the age of 96.”</blockquote>
    <p class="who">— Statement from <a href="https://www.berkshirehathaway.com/news/2026news.html" target="_blank" rel="noopener">Berkshire Hathaway</a>, reported December 1–2, 2026. Having handed the CEO role to Greg Abel on January 1, 2026 and the chairmanship to his son Howard in September 2026, he left the company, in his own words, in “wonderful hands.”</p>

(Note: Link directly to the exact berkshirehathaway.com PDF release and the exact Reuters/WSJ obituary URLs once verified; only re-add a memorial email address if copied verbatim from an official berkshirehathaway.com PDF.)


6. APOCRYPHAL VIRAL QUOTE, UNATTRIBUTED GRAHAM QUOTE & TIMELINE OVERSTATEMENTS
----------------------------------------------------------------------
What a skeptical Buffett reader immediately spots:

A) Unverified viral quote in #quotes (line 320):
    <div class="quote reveal"><div class="en">“If you don't find a way to make money while you sleep, you will work until you die.”</div></div>
Why it fails: This is one of the internet's most notorious unsourced "Buffett" meme quotes; it never appears in any Berkshire Hathaway shareholder letter, annual meeting transcript, or authorized biography. Putting a viral motivational meme alongside authentic quotes taints the entire "In His Own Words" section.
Exact fix / replacement (replace with a famous, primary-source-verified Buffett quote and add citations):
    <div class="quote reveal"><div class="en">“Chains of habit are too light to be felt until they are too heavy to be broken.”</div><cite class="qsrc" style="display:block;margin-top:8px;font-size:13.5px;color:var(--muted);font-style:normal">Attributed favorite cited by Buffett at Berkshire Hathaway Annual Meetings &amp; University Lectures</cite></div>
(Or use his verified 1989 Shareholder Letter classic: “Time is the friend of the wonderful business, the enemy of the mediocre.” — 1989 Chairman's Letter.)

B) Unattributed Benjamin Graham maxim in Lesson IV (line 286):
      <div class="card reveal"><div class="no">LESSON IV</div><h3>Value, Not Price</h3><p>“It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price.” In the short run the market is a voting machine; in the long run, a weighing machine.</p></div>
Why it fails: Buffett always scrupulously credited his mentor Benjamin Graham for the "voting machine / weighing machine" metaphor (e.g., 1987 and 1993 letters).
Exact fix / replacement:
      <div class="card reveal"><div class="no">LESSON IV</div><h3>Value, Not Price</h3><p>“It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price.” As his teacher Ben Graham taught him: in the short run the market is a voting machine; in the long run, a weighing machine.</p></div>

C) Anachronistic title for Howard Buffett in 1930 (line 223):
      <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3><p>Warren Edward Buffett is born on August 30, 1930, in Omaha, Nebraska, in the depths of the Great Depression — the son of Congressman Howard Buffett.</p></div>
Why it fails: In August 1930, Howard Homan Buffett was an Omaha stockbroker/investment salesman; he was not elected to the U.S. House of Representatives until 1942.
Exact fix / replacement:
      <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3><p>Warren Edward Buffett is born on August 30, 1930, in Omaha, Nebraska, as the Great Depression deepens — the son of stockbroker and future four-term U.S. Congressman Howard Buffett.</p></div>

D) Overclaiming "500 pages a day to the end of his life" (line 288):
      <div class="card reveal"><div class="no">LESSON VI</div><h3>Invest in Yourself</h3><p>“The most important investment you can make is in yourself.” He read some 500 pages a day to the end of his life, lived in his old house, and never let money run him.</p></div>
Why it fails: Buffett himself openly joked in later shareholder meetings that his reading speed slowed in his 90s; the "500 pages a day" remark came from a 2000 talk to Columbia Business School students about building a career knowledge base.
Exact fix / replacement:
      <div class="card reveal"><div class="no">LESSON VI</div><h3>Invest in Yourself</h3><p>“The most important investment you can make is in yourself.” For decades he read up to 500 pages of reports and newspapers a day, lived in the same Omaha house, and never let money run him.</p></div>


7. MISLEADING GUESTBOOK EMPTY-STATE COPY & UNGUARDED LOCALSTORAGE CRASH
----------------------------------------------------------------------
Criticized source (lines 356-363 & line 386):
  function renderCandle(){
    if(localStorage.getItem('wb_candle')==='1'){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ localStorage.setItem('wb_candle','1'); renderCandle(); });
  renderCandle();
...
    if(!list.length){entriesEl.innerHTML='<p class="empty-note">The guestbook is still empty — be the first to write a line for him.</p>';return;}

Why it fails credibility:
1) Deceptive social framing: Because tributes are stored strictly in browser localStorage, EVERY visitor on every device sees "The guestbook is still empty — be the first to write a line for him." Telling mourners they are "the first" on an "empty" guestbook implies a shared public wall, creating confusion or distrust if they share the URL with family expecting their tribute to be visible.
2) Broken data chart for privacy-conscious visitors: While load() wraps localStorage in try/catch, renderCandle() on line 357 does NOT. Visitors using strict privacy settings or blocked site storage throw a SecurityError on line 357, aborting the entire script BEFORE the compounding bars animate—leaving Berkshire's $5.5M bar stuck at width: 0% (completely blank) and breaking the calculator!

Exact fix / replacement:
Replace lines 356-363 with safe storage helpers:
  function sGet(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function sSet(k,v){try{localStorage.setItem(k,v);return true}catch(e){return false}}
  var candleLit=(sGet('wb_candle')==='1');
  function renderCandle(){
    if(candleLit){
      zone.classList.add('lit');btn.textContent='Your candle is lit';
      msg.textContent='You have lit a candle in his memory. Thank you.';
    }
  }
  btn.addEventListener('click',function(){ candleLit=true; sSet('wb_candle','1'); renderCandle(); });
  renderCandle();

And replace line 386 and line 399:
    if(!list.length){entriesEl.innerHTML='<p class="empty-note">Your personal tribute space is empty — notes written here stay privately in this browser.</p>';return;}
...
    sSet(KEY,JSON.stringify(list.slice(0,100)));


8. RELATIVE og:image URL & MISSING CANONICAL / ENTITY VERIFICATION METADATA
----------------------------------------------------------------------
Criticized source (lines 7-11):
<meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha. Light a candle, read his letters, leave a tribute.">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/buffett-portrait.jpg">

Why it fails credibility & SEO:
During major public-figure passings, social feeds are flooded with clickbait and death-hoax spam. A relative og:image ("assets/buffett-portrait.jpg") fails Open Graph spec and breaks preview cards on X, LinkedIn, WhatsApp, and Slack; combined with no canonical URL and no Schema.org Person structured data linking authoritative entities (Wikidata, Britannica, Berkshire Hathaway), both readers and search engines lack E-E-A-T trust signals.

Exact fix / replacement (in <head>):
<link rel="canonical" href="https://muse-kien.github.io/warren-buffett-tribute/">
<meta property="og:title" content="Warren Buffett (1930–2026) — A Memorial Tribute">
<meta property="og:description" content="The life, lessons and legacy of the Oracle of Omaha: verified shareholder letters, six decades of compounding, and a personal memorial reflection.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://muse-kien.github.io/warren-buffett-tribute/">
<meta property="og:image" content="https://muse-kien.github.io/warren-buffett-tribute/assets/buffett-portrait.jpg">
<meta property="og:image:width" content="798">
<meta property="og:image:height" content="1153">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "url": "https://muse-kien.github.io/warren-buffett-tribute/",
  "datePublished": "2026-12-02",
  "dateModified": "2026-12-02",
  "mainEntity": {
    "@type": "Person",
    "name": "Warren Edward Buffett",
    "alternateName": "The Oracle of Omaha",
    "birthDate": "1930-08-30",
    "birthPlace": "Omaha, Nebraska, USA",
    "deathDate": "2026-12-01",
    "deathPlace": "Omaha, Nebraska, USA",
    "jobTitle": "Chairman and CEO (1965–2025)",
    "worksFor": {
      "@type": "Corporation",
      "name": "Berkshire Hathaway Inc.",
      "url": "https://www.berkshirehathaway.com/"
    },
    "sameAs": [
      "https://en.wikipedia.org/wiki/Warren_Buffett",
      "https://www.wikidata.org/wiki/Q47213",
      "https://www.britannica.com/biography/Warren-Buffett",
      "https://www.berkshirehathaway.com/"
    ]
  }
}
</script>


======================================================================
PART 2: SUGGESTIONS (TASTEFUL EFFECTS, SOURCING POLISH & SEO)
======================================================================

1. TASTEFUL NEW EFFECT: ARCHIVAL SOURCE CITATION PILLS UNDER EVERY QUOTE
----------------------------------------------------------------------
Instead of floating quotes in a vacuum, add a quiet archival citation line beneath every quote in #quotes that glows warm gold on hover and opens the primary source (like footnotes in a fine monograph). Readers love discovering the exact year and context of a famous line, and it instantly elevates scholarly authority:
- "Price is what you pay. Value is what you get." -> 2008 Shareholder Letter (citing Ben Graham) — link to https://www.berkshirehathaway.com/letters/2008ltr.pdf
- "Be fearful when others are greedy..." -> 1986 Shareholder Letter & Oct 16, 2008 New York Times Op-Ed
- "It takes 20 years to build a reputation..." -> May 26, 1991 U.S. House Subcommittee Testimony (Salomon Brothers crisis)
- "Someone's sitting in the shade today..." -> December 1990 Fortune / Columbia talks

CSS snippet to pair with it:
  .quote cite{display:inline-block;margin-top:10px;font-family:"Be Vietnam Pro",sans-serif;font-style:normal;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);border-bottom:1px dotted var(--line);transition:color .25s,border-color .25s}
  .quote cite a{color:inherit;text-decoration:none}
  .quote:hover cite{color:var(--gold);border-color:var(--gold)}

2. TASTEFUL NEW EFFECT: EXPANDABLE "SOURCES & METHODOLOGY" LEDGER IN FOOTER
----------------------------------------------------------------------
Replace the anonymous, unlinked footer sentence ("Sources: Reuters, CNN... Built by an admirer.") with a clean collapsible <details class="colophon"> drawer styled like the back page of a Berkshire annual report:
- Hyperlinks every specific stat on the page to its primary source ($31,500 Omaha house -> 1958 purchase / 2010 shareholder letter where he called it his "third-best investment"; $72B+ philanthropy -> Forbes Philanthropy Score & Berkshire June/Nov gift releases; 1977-2025 full archive -> https://www.berkshirehathaway.com/letters/letters.html).
- Labels PDF links in #letters with "(PDF)" so mobile readers are never surprised by file downloads.
- Adds transparent stewardship ("Curated & fact-checked December 2, 2026 · Open source on GitHub: github.com/muse-kien/warren-buffett-tribute"), turning anonymous tribute copy into accountable editorial work.

3. SEO INFRASTRUCTURE: ADD robots.txt AND sitemap.xml
----------------------------------------------------------------------
Add two tiny static files to the repo root so search engines crawl and verify canonical ownership cleanly:

robots.txt:
User-agent: *
Allow: /
Sitemap: https://muse-kien.github.io/warren-buffett-tribute/sitemap.xml

sitemap.xml:
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://muse-kien.github.io/warren-buffett-tribute/</loc>
    <lastmod>2026-12-02</lastmod>
  </url>
</urlset>


======================================================================
VERDICT
======================================================================

SCORE: 5.5/10 for credibility

(The tone, restraint, and links to four genuine berkshirehathaway.com letters earn real goodwill, but conflicting compounding math, wrong static calculator output, calling the posthumous 2023 Munger letter a "eulogy-in-advance," missing CC BY 2.0 links, an unverified "@brka.com" email, an apocryphal meme quote, and zero outbound news citations hold back trust among discerning Buffett readers.)

TOP 3 ACTIONS RANKED:
1. Fix the factual, math, and attribution errors in index.html: reconcile $6,088,896 vs. $5,502,384 (5,502,284%) in #compound, fix static #calcNote ($2,375,704 -> $2,315,131), fix the 2023 letter description ("eulogy-in-advance" -> posthumous February 2024 tribute), remove or officially verify rememberingwarren@brka.com, and replace the apocryphal "make money while you sleep" quote with a primary-sourced Buffett quote.
2. Add verifiable outbound citations and legal license links: hyperlink the CC BY 2.0 deed + Wikimedia Commons source file (noting sepia/crop modification), hyperlink the official berkshirehathaway.com news/archive pages and cited news obituaries, and add quote-level source/year citations.
3. Harden reader & crawler trust signals: wrap localStorage in try/catch and reword the misleading "guestbook is still empty — be the first" prompt to reflect private browser storage, convert og:image to an absolute URL with canonical link, and add ProfilePage/Person JSON-LD with authoritative sameAs links.
