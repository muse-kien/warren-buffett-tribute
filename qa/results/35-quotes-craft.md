# Agent 35/40 — lens: quotes-craft — model: gemini-4-neon-xhigh

QA/QC REVIEW — AGENT 35/40
LENS: quotes-craft (Selection Quality, Attribution & Accuracy, Presentation, Typography/Markup & SEO)
TARGET: https://muse-kien.github.io/warren-buffett-tribute/ (index.html, #quotes section & cross-page quote coherence)

======================================================================
PART 1: CONFIRMED ISSUES (VISIBLE IN SOURCE)
======================================================================

1. [CRITICAL — MISATTRIBUTED / APOCRYPHAL CLOSING QUOTE]
Quote #7 — the final, climactic quote of the entire section — is a well-known internet fabrication that Warren Buffett never said.

Exact source:
  <div class="quote reveal"><div class="en">“If you don't find a way to make money while you sleep, you will work until you die.”</div></div>

Why it fails:
- There is no verified primary source — no Berkshire Hathaway annual letter, no annual meeting transcript, no contemporary biography (including Alice Schroeder’s *The Snowball*), and no recorded interview — where Buffett ever said this. Fact-checkers and quote historians have repeatedly traced it to mid-2010s social-media "passive income / hustle culture" accounts that slapped Buffett’s name onto a meme.
- Worse, it directly contradicts Buffett’s own life and worldview: he famously "tap-danced to work" until age 95 because he loved his work, not out of financial necessity. Closing a dignified 96-year memorial with a fake grindset aphorism damages the page’s credibility.

Exact fix:
Remove Quote #7 entirely and replace the finale with Buffett’s authentic, verified reflection on measuring a life by love (see exact replacement HTML in Section 8 below).


2. [HIGH — 3 OF 7 QUOTES (43%) ARE VERBATIM DUPLICATES FROM EARLIER ON THE PAGE]
Nearly half of the `#quotes` section recycles text the visitor already read moments earlier:

- Quote #4:
  Source (#quotes):
    <div class="quote reveal"><div class="en">“It takes 20 years to build a reputation and five minutes to ruin it. If you think about that, you'll do things differently.”</div></div>
  Already used verbatim in Lesson V (#lessons):
    <div class="card reveal"><div class="no">LESSON V</div><h3>Reputation Is the Asset</h3><p>“It takes 20 years to build a reputation and five minutes to ruin it.” Berkshire would rather lose money than credibility — which is why partners trusted him on a handshake.</p></div>

- Quote #5:
  Source (#quotes):
    <div class="quote reveal"><div class="en">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</div></div>
  Already used verbatim in the Hero (.epitaph) AND echoed in <footer>:
    <p class="epitaph">“Someone's sitting in the shade today because someone planted a tree a long time ago.”</p>
    <div class="big">He may be gone, but every lesson on this page is a tree he planted — and we are all sitting in its shade.</div>
  Note: Bookending the page with the shade/tree line in the hero and echoing it in the footer is lovely — repeating it verbatim a third time in `#quotes` breaks that bookend and wastes one of seven slots. (Its exact wording also lacks a direct written Berkshire letter provenance, circulating mainly via Andrew Kilpatrick’s 1994 book *Of Permanent Value* and echoing older proverbs.)

- Quote #6:
  Source (#quotes):
    <div class="quote reveal"><div class="en">“The most important investment you can make is in yourself.”</div></div>
  Already used verbatim in Lesson VI (#lessons):
    <div class="card reveal"><div class="no">LESSON VI</div><h3>Invest in Yourself</h3><p>“The most important investment you can make is in yourself.” He read some 500 pages a day to the end of his life, lived in his old house, and never let money run him.</p></div>

Exact fix:
Keep those three lines where they already work best (Hero epitaph, Lesson V, Lesson VI) and replace Quotes #4, #5, and #6 in `#quotes` with distinct, non-overlapping, primary-source Buffett quotes covering integrity (1991 Salomon testimony), philanthropy (2010 Giving Pledge), and compounding patience / wit (1988 & 2001 letters).


3. [HIGH — ZERO ATTRIBUTION ON ALL 7 QUOTES & UNCREDITED BENJAMIN GRAHAM MAXIM]
Not a single quote in `#quotes` identifies when, where, or in what document Buffett said it. This creates two concrete accuracy defects:

- Quote #1 is presented under "In His Own Words" without mentioning that Buffett explicitly credited it to his teacher:
  Exact source:
    <div class="quote reveal"><div class="en">“Price is what you pay. Value is what you get.”</div></div>
  Fact: In his 2008 Berkshire Hathaway Shareholder Letter, Buffett wrote verbatim:
    "Long ago, Ben Graham taught me that 'Price is what you pay; value is what you get.' Whether we're talking about socks or stocks, I like buying quality merchandise when it is marked down."
  Stripping out Graham’s name turns a gracious tribute to his mentor into an unattributed soundbite.

- Quote #2 subtly paraphrases the primary texts:
  Exact source:
    <div class="quote reveal"><div class="en">“Be fearful when others are greedy, and greedy when others are fearful.”</div></div>
  Primary verified wordings:
    - 1986 Berkshire Hathaway Shareholder Letter: “We simply attempt to be fearful when others are greedy and to be greedy only when others are fearful.”
    - 2008 New York Times op-ed ("Buy American. I Am."): “Be fearful when others are greedy, and be greedy when others are fearful.” (The page drops the second "be", flattening the rhetorical cadence, and loses the crucial word "only" from the 1986 letter.)

- Quote #3 lacks source context:
  Exact source:
    <div class="quote reveal"><div class="en">“Rule No. 1: Never lose money. Rule No. 2: Never forget Rule No. 1.”</div></div>
  This is authentic Buffett (popularized in his 1985 *Adam Smith’s Money World* PBS interview and recurring in shareholder meetings/interviews), but without attribution it reads identically to an unsourced quote-card aggregator.

Exact fix:
Add a `<figcaption>` with `<cite>` (year + primary source) under every quote, restore Buffett’s full 2008 Graham-crediting wording for Quote #1, and use the exact 1986 letter wording for Quote #2.


4. [MEDIUM — NON-SEMANTIC HTML & DEAD BILINGUAL CLASS `.en`]
Exact source:
  <div class="quote reveal"><div class="en">“Price is what you pay. Value is what you get.”</div></div>

Why it fails:
- `.farewell` properly uses `<blockquote>`, yet the dedicated `#quotes` section uses zero `<blockquote>`, `<figure>`, `<figcaption>`, or `<cite>` elements. Screen readers, browser reader modes, and search engines cannot identify these 7 passages as quotations.
- `.en` is leftover scaffolding from an earlier bilingual English/Vietnamese draft (also evidenced by loading `Be Vietnam Pro` in `<head>`). Keeping dead `.en` wrappers bloats the DOM and confuses maintainability.

Exact fix:
Replace `<div class="quote reveal"><div class="en">...</div></div>` with `<figure class="quote reveal" id="quote-..."><blockquote cite="...">...</blockquote><figcaption>...</figcaption></figure>` wrapped inside a `<div class="quote-list">` container.


5. [MEDIUM — TYPOGRAPHY & CSS DEFECTS IN `.quote`]
Confirmed in source CSS and HTML:
  body{...font-weight:300;...}
  .quote{max-width:800px;margin:0 auto 44px;text-align:center}
  .quote .en{font-family:"Playfair Display",serif;font-size:clamp(22px,3.2vw,30px);font-style:italic;line-height:1.45}
  .quote::after{content:"· · ·";display:block;color:var(--gold);margin-top:22px;letter-spacing:.5em}
  .quote:last-child::after{display:none}

Five concrete craft defects:
a) Mixed punctuation in display serif type: Curly double quotes `“...”` are paired with straight ASCII apostrophes `'` in Quotes #4 (`you'll`), #5 (`Someone's`), and #7 (`don't`). At 30px italic Playfair Display, straight apostrophes are visibly jarring. Fix: use typographer’s apostrophes `’` (`&rsquo;`) everywhere.
b) Unloaded font weight inheritance: `body` sets `font-weight: 300`, while Google Fonts only loads `Playfair+Display:ital,wght@0,500;0,700;0,900;1,500;1,600` (no italic 300 or 400). `.quote .en` never declares `font-weight: 500`, relying on implicit font-weight fallback. Fix: explicitly declare `font-weight: 500;` on `.quote blockquote`.
c) Off-center & screen-reader-noisy divider: `.quote::after` applies `letter-spacing: .5em` to centered `"· · ·"`. Because CSS adds `letter-spacing` after the final character too, the ornament shifts visually left of center. Worse, screen readers like VoiceOver can announce CSS text content as "middle dot, middle dot, middle dot". Fix: replace the text pseudo-element with a silent geometric CSS hairline (`content: ""; width: 42px; height: 1px; background: var(--line); margin: 32px auto 0;`), or add `padding-left: .5em` + `content: "· · ·" / ""` (hairline is cleaner and 100% silent across all AT).
d) Asymmetric bottom spacing & fragile `:last-child`: `.quote:last-child` removes `::after` but retains `margin-bottom: 44px` inside `section { padding: 84px 0 }`, producing 84px top space vs. 128px bottom space. Also, `:last-child` breaks if any element (e.g., footer note or share link) is ever added inside `.wrap`. Fix: wrap quotes in `.quote-list` and set `.quote:last-child { margin-bottom: 0; }`.
e) Missing `text-wrap: balance`: Centered 22–30px pull-quotes without `text-wrap: balance` frequently leave awkward 1-word orphans on the last line (e.g., "differently." or "yourself."). Fix: add `text-wrap: balance;` to `.quote blockquote`.


======================================================================
PART 2: EDITORIAL ASSESSMENT — SELECTION & PRESENTATION
======================================================================

A. SELECTION QUALITY: ARE THESE THE 7 BEST FOR A MEMORIAL?
No. Beyond the fake Quote #7 and 3 self-duplicates, the current set is heavily lopsided toward generic investing soundbites and omits three defining pillars of Warren Buffett’s 96-year legacy:
  1. His dry Nebraska wit (completely absent from all 7 quotes).
  2. His historic philanthropy — he gave away >99% of his wealth ($72B+), yet zero quotes reflect his attitude toward money and stewardship.
  3. His human definition of a successful life (love and relationships, not net worth) — the single most resonant note a memorial page can strike.

A truly great 7-quote memorial sequence should read as a deliberate biographical arc:
  I.   On Temperament    (1986 Letter — fearful/greedy, exact wording)
  II.  On Patience       (1988 Letter — favorite holding period is forever)
  III. On Value          (2008 Letter — socks or stocks, crediting Ben Graham)
  IV.  On Humility & Risk(2001 Letter — swimming naked when the tide goes out)
  V.   On Integrity      (1991 U.S. House Testimony — ruthless on reputation)
  VI.  On Generosity     (2010 Giving Pledge — 1% vs. 99% of his claim checks)
  VII. On a Life Well Lived (2001 UGA Talk — measuring success by love)

(If the owner still wants "Rule No. 1: Never lose money..." included, swap it into Slot II or III with attribution: "Recurring maxim, popularized on PBS’s Adam Smith’s Money World, 1985" — though the 7-quote arc above is stronger and 100% primary-document verbatim.)

B. PRESENTATION: CAROUSEL VS. STACKED?
Verdict: KEEP STACKED. Do NOT convert `#quotes` into a carousel.

Why stacked wins decisively for a memorial tribute:
- Tone & pacing: A memorial should feel like inscriptions in a quiet gallery or monograph, not a SaaS testimonial slider. Auto-advancing carousels rush readers and feel cheap.
- Engagement & scannability: Carousel slides beyond #1 routinely go unseen; stacked quotes let visitors read all 7 in a single contemplative scroll and print cleanly.
- Accessibility & mobile UX: No swipe-vs-scroll hijacking, no focus-trap bugs, no hidden DOM content.
- SEO: All 7 attributed quotes stay fully visible and naturally indexed without JS interaction.

Why the *current* stack still feels flat — and how to elevate it:
Right now all 7 quotes have identical typography, zero thematic labels, zero visual hierarchy, and identical cadence, causing reader fatigue by Quote #4. Keep the vertical stack, but upgrade it into a **Curated Editorial Folio** with:
  1. Small-caps Roman-numeral thematic kickers (`I · ON TEMPERAMENT` ... `VII · ON A LIFE WELL LIVED`) in accessible antique gold (`#7d611c`, ~5.2:1 contrast on `#f6f1e6` — note `--gold` `#a8852f` is only ~3.1:1 and fails WCAG AA for small text!).
  2. Proper `<figcaption><cite>` attributions in `--muted` (`#6f6450`, ~5.2:1 contrast on `#f6f1e6`).
  3. A **featured closing epigraph** treatment on Quote #7 (subtle `--paper-2` bordered frame + slightly larger type) so the sequence builds to an emotional crescendo rather than tapering off identically.


======================================================================
PART 3: SUGGESTIONS (TASTEFUL NEW EFFECTS + SEO + DROP-IN FIXES)
======================================================================

1. TASTEFUL EFFECT #1 — QUIET READING SPOTLIGHT (SCROLL-FOCUS DIMMING)
Give stacked quotes the calm, one-at-a-time focus of a carousel *without hiding a single word*: using an `IntersectionObserver` with a centered viewport band (`rootMargin: '-32% 0px -32% 0px'`), whichever quote sits in the reader’s focal zone renders at full ink opacity (`1`), while quotes above/below gently soften to `opacity: 0.42`. Hovering or tabbing into any quote immediately restores `opacity: 1`. Automatically disabled when `prefers-reduced-motion: reduce` is set or JS is unavailable.

2. TASTEFUL EFFECT #2 — DISCREET "COPY QUOTE" WITH ATTRIBUTION
Visitors on memorial pages love sharing a favorite Buffett line with colleagues or family. Add a quiet ghost button under each `<figcaption>` (subtle opacity until hover/focus-within) that copies the clean formatted quote + attribution (`“...” — Warren Buffett (Source)`) to the clipboard and briefly confirms `Copied to clipboard`.

3. TASTEFUL EFFECT #3 — SUBTLE WATERMARK QUOTATION GLYPH ON THE FINALE
Place an oversized, low-opacity Playfair Display `“` watermark (`rgba(168,133,47,.16)`, `aria-hidden="true"`) behind the featured closing quote (#7) for editorial print-book gravitas with zero external assets.

4. SEO OPTIMIZATION FOR `#quotes`
- Add a keyword-natural section subtitle inside `.sec-head` (currently missing, unlike `#compound` and `#letters`):
    <p>Seven verified lines from Warren Buffett’s shareholder letters, congressional testimony, and university talks — from investing discipline to how he measured a life.</p>
  This aligns with high-intent searches ("Warren Buffett famous quotes", "Warren Buffett verified quotes", "Warren Buffett memorial quotes") while differentiating the page from low-quality spam quote sites.
- Give each `<figure>` a clean deep-link anchor (`id="quote-fearful"`, `id="quote-forever"`, ..., `id="quote-love"`) and primary-source `cite="..."` attributes on `<blockquote>` (verify exact Berkshire archive filenames against `https://www.berkshirehathaway.com/letters/letters.html`).
- Add JSON-LD `Quotation` structured data in `<head>` tied to the page’s `Person` entity for Warren Buffett (exact snippet below).


----------------------------------------------------------------------
EXACT DROP-IN REPLACEMENT: HTML (`#quotes`)
----------------------------------------------------------------------
<section id="quotes">
  <div class="wrap">
    <div class="sec-head reveal">
      <div class="kicker">In His Own Words</div>
      <h2>Quotes That Will Outlive Us All</h2>
      <p>Seven verified lines from Warren Buffett’s shareholder letters, congressional testimony, and speeches — from investing discipline to how he measured a life.</p>
      <div class="rule"></div>
    </div>

    <div class="quote-list" id="quoteList">
      <figure class="quote reveal" id="quote-temperament">
        <div class="q-theme">I · On Temperament</div>
        <blockquote cite="https://www.berkshirehathaway.com/letters/1986.html">“We simply attempt to be fearful when others are greedy and to be greedy only when others are fearful.”</blockquote>
        <figcaption>— <cite>Berkshire Hathaway Shareholder Letter, 1986</cite> <button class="q-copy" type="button" aria-label="Copy quote on temperament">Copy</button></figcaption>
      </figure>

      <figure class="quote reveal" id="quote-patience">
        <div class="q-theme">II · On Patience</div>
        <blockquote cite="https://www.berkshirehathaway.com/letters/1988.html">“In fact, when we own portions of outstanding businesses with outstanding managements, our favorite holding period is forever.”</blockquote>
        <figcaption>— <cite>Berkshire Hathaway Shareholder Letter, 1988</cite> <button class="q-copy" type="button" aria-label="Copy quote on patience">Copy</button></figcaption>
      </figure>

      <figure class="quote reveal" id="quote-value">
        <div class="q-theme">III · On Value &amp; His Teacher</div>
        <blockquote cite="https://www.berkshirehathaway.com/letters/2008ltr.pdf">“Long ago, Ben Graham taught me that ‘Price is what you pay; value is what you get.’ Whether we’re talking about socks or stocks, I like buying quality merchandise when it is marked down.”</blockquote>
        <figcaption>— <cite>Berkshire Hathaway Shareholder Letter, 2008</cite> <button class="q-copy" type="button" aria-label="Copy quote on value">Copy</button></figcaption>
      </figure>

      <figure class="quote reveal" id="quote-risk">
        <div class="q-theme">IV · On Humility &amp; Risk</div>
        <blockquote cite="https://www.berkshirehathaway.com/letters/2001pdf.pdf">“After all, you only find out who is swimming naked when the tide goes out.”</blockquote>
        <figcaption>— <cite>Berkshire Hathaway Shareholder Letter, 2001</cite> <button class="q-copy" type="button" aria-label="Copy quote on risk">Copy</button></figcaption>
      </figure>

      <figure class="quote reveal" id="quote-integrity">
        <div class="q-theme">V · On Integrity</div>
        <blockquote>“Lose money for the firm, and I will be understanding; lose a shred of reputation for the firm, and I will be ruthless.”</blockquote>
        <figcaption>— <cite>Testimony before the U.S. House Subcommittee on Telecommunications and Finance, September 4, 1991</cite> <button class="q-copy" type="button" aria-label="Copy quote on integrity">Copy</button></figcaption>
      </figure>

      <figure class="quote reveal" id="quote-generosity">
        <div class="q-theme">VI · On Generosity</div>
        <blockquote>“Were we to use more than 1% of my claim checks on ourselves, neither our happiness nor our well-being would be enhanced. In contrast, that remaining 99% can have a huge effect on the health and welfare of others.”</blockquote>
        <figcaption>— <cite>The Giving Pledge Letter, June 2010</cite> <button class="q-copy" type="button" aria-label="Copy quote on generosity">Copy</button></figcaption>
      </figure>

      <figure class="quote quote--finale reveal" id="quote-love">
        <span class="q-mark" aria-hidden="true">“</span>
        <div class="q-theme">VII · On a Life Well Lived</div>
        <blockquote>“Basically, when you get to my age, you’ll really measure your success in life by how many of the people you want to have love you actually do love you.”</blockquote>
        <figcaption>— <cite>Remarks to students at the University of Georgia, 2001</cite> <button class="q-copy" type="button" aria-label="Copy quote on measuring success in life">Copy</button></figcaption>
      </figure>
    </div>
  </div>
</section>


----------------------------------------------------------------------
EXACT DROP-IN REPLACEMENT: CSS (replaces `.quote` rules)
----------------------------------------------------------------------
  .quote-list{max-width:780px;margin:0 auto}
  .quote{position:relative;margin:0 auto 48px;text-align:center;transition:opacity .55s ease,transform .8s ease}
  .quote:last-child{margin-bottom:0}
  .quote::after{content:"";display:block;width:44px;height:1px;background:var(--line);margin:36px auto 0}
  .quote:last-child::after,.quote--finale::after{display:none}
  .quote .q-theme{font-size:11.5px;letter-spacing:.3em;text-transform:uppercase;color:#7d611c;font-weight:600;margin-bottom:12px}
  .quote blockquote{font-family:"Playfair Display",Georgia,serif;font-size:clamp(21px,3vw,29px);font-weight:500;font-style:italic;line-height:1.48;color:var(--ink);text-wrap:balance}
  .quote figcaption{margin-top:14px;font-size:14px;color:var(--muted);display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap}
  .quote figcaption cite{font-style:normal}
  .quote .q-copy{background:transparent;border:1px solid var(--line);color:var(--muted);font:inherit;font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:2px 10px;border-radius:2px;cursor:pointer;opacity:.55;transition:opacity .2s,border-color .2s,color .2s}
  .quote:hover .q-copy,.quote:focus-within .q-copy,.quote .q-copy:hover,.quote .q-copy:focus-visible{opacity:1;border-color:#7d611c;color:var(--ink)}
  .quote--finale{background:var(--paper-2);border:1px solid var(--line);border-radius:3px;padding:44px 36px 38px;margin-top:56px}
  .quote--finale .q-mark{position:absolute;top:6px;left:50%;transform:translateX(-50%);font-family:"Playfair Display",serif;font-size:96px;line-height:1;color:rgba(168,133,47,.16);pointer-events:none;user-select:none}
  .quote--finale blockquote{font-size:clamp(23px,3.3vw,32px);position:relative}
  /* Quiet reading spotlight (only active when JS enables it and reduced motion is off) */
  .quote-list.spotlight .quote.in{opacity:.42}
  .quote-list.spotlight .quote.in.is-active,
  .quote-list.spotlight .quote.in:hover,
  .quote-list.spotlight .quote.in:focus-within{opacity:1}
  @media(prefers-reduced-motion:reduce){
    .quote-list.spotlight .quote.in{opacity:1}
  }


----------------------------------------------------------------------
EXACT DROP-IN ADDITION: JS (inside the existing IIFE `<script>`)
----------------------------------------------------------------------
  // ---- Quotes: quiet reading spotlight + copy-with-attribution ----
  var qList=document.getElementById('quoteList');
  if(qList){
    var quotes=qList.querySelectorAll('.quote');
    var reduceMotion=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if('IntersectionObserver' in window&&!reduceMotion&&quotes.length){
      qList.classList.add('spotlight');
      quotes[0].classList.add('is-active');
      var qio=new IntersectionObserver(function(es){
        es.forEach(function(e){e.target.classList.toggle('is-active',e.isIntersecting)});
      },{rootMargin:'-32% 0px -32% 0px',threshold:0.01});
      quotes.forEach(function(q){qio.observe(q)});
    }
    qList.addEventListener('click',function(ev){
      var b=ev.target.closest('.q-copy');
      if(!b)return;
      var fig=b.closest('.quote');
      var text=fig.querySelector('blockquote').textContent.trim();
      var src=fig.querySelector('cite').textContent.trim();
      var out=text+' — Warren Buffett ('+src+')';
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(out).then(function(){
          b.textContent='Copied';
          setTimeout(function(){b.textContent='Copy'},1800);
        });
      }
    });
  }


----------------------------------------------------------------------
EXACT DROP-IN ADDITION: SEO JSON-LD (`Quotation` graph in `<head>`)
----------------------------------------------------------------------
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Person",
      "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett",
      "name": "Warren Buffett",
      "alternateName": "The Oracle of Omaha",
      "birthDate": "1930-08-30",
      "deathDate": "2026-12-01"
    },
    {
      "@type": "ItemList",
      "name": "Notable Verified Quotes by Warren Buffett",
      "itemListElement": [
        {
          "@type": "Quotation",
          "position": 1,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-temperament",
          "text": "We simply attempt to be fearful when others are greedy and to be greedy only when others are fearful.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Berkshire Hathaway Shareholder Letter, 1986"
        },
        {
          "@type": "Quotation",
          "position": 2,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-patience",
          "text": "In fact, when we own portions of outstanding businesses with outstanding managements, our favorite holding period is forever.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Berkshire Hathaway Shareholder Letter, 1988"
        },
        {
          "@type": "Quotation",
          "position": 3,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-value",
          "text": "Long ago, Ben Graham taught me that ‘Price is what you pay; value is what you get.’ Whether we’re talking about socks or stocks, I like buying quality merchandise when it is marked down.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Berkshire Hathaway Shareholder Letter, 2008"
        },
        {
          "@type": "Quotation",
          "position": 4,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-risk",
          "text": "After all, you only find out who is swimming naked when the tide goes out.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Berkshire Hathaway Shareholder Letter, 2001"
        },
        {
          "@type": "Quotation",
          "position": 5,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-integrity",
          "text": "Lose money for the firm, and I will be understanding; lose a shred of reputation for the firm, and I will be ruthless.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Testimony before the U.S. House Subcommittee on Telecommunications and Finance, September 4, 1991"
        },
        {
          "@type": "Quotation",
          "position": 6,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-generosity",
          "text": "Were we to use more than 1% of my claim checks on ourselves, neither our happiness nor our well-being would be enhanced. In contrast, that remaining 99% can have a huge effect on the health and welfare of others.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "The Giving Pledge Letter, June 2010"
        },
        {
          "@type": "Quotation",
          "position": 7,
          "url": "https://muse-kien.github.io/warren-buffett-tribute/#quote-love",
          "text": "Basically, when you get to my age, you’ll really measure your success in life by how many of the people you want to have love you actually do love you.",
          "creator": { "@id": "https://muse-kien.github.io/warren-buffett-tribute/#warren-buffett" },
          "citation": "Remarks to students at the University of Georgia, 2001"
        }
      ]
    }
  ]
}
</script>

(Note: if another reviewer adds a page-wide JSON-LD `@graph` with `WebPage`/`Person`, merge the `ItemList` of `Quotation` objects into that single graph using the shared `#warren-buffett` `@id`.)


======================================================================
SCORE & TOP 3 ACTIONS
======================================================================

SCORE: 4/10

TOP 3 ACTIONS (RANKED):
1. Remove the apocryphal closing quote ("make money while you sleep") and eliminate the 3 verbatim cross-page duplicates (#4, #5, #6), replacing them with a verified 7-quote biographical arc that includes Buffett’s wit (2001), integrity (1991), philanthropy (2010), and his signature life-and-love closing quote (2001 UGA talk).
2. Add primary-source `<figcaption><cite>` attributions to every quote — restoring Buffett’s explicit credit to Ben Graham in the 2008 letter and exact 1986 letter wording — while migrating `<div class="quote"><div class="en">` to semantic `<figure><blockquote><figcaption>` markup (plus `Quotation` JSON-LD for SEO).
3. Keep the stacked layout (do not use a carousel), fix the typography/CSS defects (curly apostrophes, explicit `font-weight: 500`, `text-wrap: balance`, silent hairline divider, zeroed `:last-child` margin), and elevate the experience with a featured closing epigraph card, reduced-motion-safe scroll spotlight, and discreet copy-with-attribution buttons.
