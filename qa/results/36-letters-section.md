# Agent 36/40 — lens: letters-section — model: claude-opus-5-5-high

**QA/QC review, agent 36 of 40. Lens: the letters section**

This review covers only the `<section class="letters" id="letters">` block and the links in it. I checked the URLs against Berkshire's known URL patterns and my knowledge of the letters. I did not request them live, so the owner should run the curl check in issue 1 before shipping.

---

**Do the four links point to the right official pages?**

1. https://www.berkshirehathaway.com/letters/1977.html: **Correct.** This is the earliest letter in the archive at /letters/letters.html. Letters from 1977 to 1997 are HTML pages; newer ones are PDFs.
2. https://www.berkshirehathaway.com/letters/2023ltr.pdf: **Correct.** It follows the YYYYltr.pdf pattern used since 2004. This letter was published February 24, 2024.
3. https://www.berkshirehathaway.com/letters/2024ltr.pdf: **Correct.** Published February 22, 2025. It was his last annual letter.
4. https://www.berkshirehathaway.com/news/nov1025.pdf: **Very likely correct.** It matches the site's naming for Thanksgiving messages (news/novDDYY.pdf), and the "going quiet" letter was dated November 10, 2025. This one breaks most easily, because news/ files are not listed in the letters archive. Check it.

Before deploying, run this and expect `HTTP 200` with `content-type: application/pdf` or `text/html`:

```
curl -sI <each URL> | head -3
```

All four use https on the official domain. They have no `rel="nofollow"`, which is right: links to the primary source support the page's credibility for search engines.

---

**CONFIRMED issues (visible in the source)**

**1. Factual error in the 2023 description**

Current text:
> `His eulogy-in-advance for Charlie Munger, and a masterclass on great businesses.`

Munger died November 28, 2023. Buffett wrote the 2023 letter three months later. It opens with a tribute titled "Charlie Munger – The Architect of Berkshire Hathaway." It was not written "in advance." On a memorial page this mistake also reads as careless.

Replace with:
> `Opens with his tribute to Charlie Munger, “the architect of Berkshire Hathaway” — then a masterclass on what makes a great business.`

This also matches the timeline item and the Warren & Charlie section, which already use "the architect of Berkshire."

**2. The Nov 2025 description overstates what the letter says**

Current text:
> `The farewell letter: stepping back, giving thanks, and giving it all away.`

The letter announced that he was "going quiet" (no more annual letters or meeting talks; Thanksgiving notes would continue). It looked back on Omaha, luck and Charlie, and sped up gifts to his children's four family foundations. "Giving it all away" was the 2006 pledge, not this letter.

Replace with:
> `His Thanksgiving letter: “going quiet,” reflections on luck, Omaha and Charlie, and faster gifts to his children's foundations.`

**3. "Final full annual letter" is an odd hedge**

Current text:
> `His final full annual letter as CEO — sixty years of compounding, summed up.`

There was no partial annual letter, so "full" adds doubt for no reason. Replace with:
> `His last annual letter — the 60-year record (5,502,284% vs. 39,054% for the S&P 500) and a frank accounting of his mistakes.`

**4. Layout bug: the fourth card sits alone on desktop**

The CSS is:
```
.letters .lgrid{...grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;max-width:900px}
```
Four columns need 4×230 + 3×18 = 974px, which is more than 900px. So desktop shows three cards and then "Nov 2025" alone on a second row. The farewell letter, the most important card, ends up looking like an afterthought.

There are two fixes:
- (a) Keep 4 cards and use `minmax(200px,1fr)`. 854px fits in 900px, so all four sit in one row.
- (b) **Recommended:** go to 6 cards with `minmax(260px,1fr)`. That gives a 3×2 grid on desktop, 2×3 on tablets and one column on phones. The code is below.

**5. No keyboard focus style**

Only `a.lcard:hover` changes the border. Keyboard users get the browser's default outline, which is hard to see on #171410. Add:
```
.letters a.lcard:focus-visible{border-color:var(--gold);outline:2px solid var(--gold-soft);outline-offset:3px}
```

**6. New tab and PDF are not announced**

Every card has `target="_blank"`, and three open PDFs, but nothing tells the user. This is a WCAG 3.2.5 / G201 concern and a common mobile annoyance. Add a visible format label (see `.lkind` below) and a screen-reader hint:
```
<span class="sr-only">(opens in a new tab)</span>
```
with:
```
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
```
Also add `type="application/pdf"` to the three PDF links. It is a valid HTML hint.

**7. The 1977 description could be misread**

Current text:
> `The first letter in the online archive — the principles are already all there.`

It is accurate, but casual readers may think 1977 was his first letter. The partnership letters start in 1957, and he took control of Berkshire in 1965. "The principles" is also vague when the letter has a famous, specific passage. Replace with:
> `The earliest letter on Berkshire's site. His four tests for a stock — a business he understands, good long-term prospects, honest and able managers, a very attractive price — are already there.`

**8. No link to the full archive**

The intro says "Start with these," but there is nowhere to go next. Add one line after the grid:
```
<p class="lall"><a href="https://www.berkshirehathaway.com/letters/letters.html" target="_blank" rel="noopener">Browse every letter, 1977–2024 →</a></p>
```

---

**SUGGESTIONS**

**S1. Better letter choices (6 cards, filling a 3×2 grid)**

Add two letters that are widely cited and especially fitting for a memorial:
- **1989** (letters/1989.html): "Mistakes of the First Twenty-five Years (A Condensed Version)." It is the best illustration of the intro's "ruthless about mistakes."
- **2014** (letters/2014ltr.pdf): the 50th-anniversary letter, with Buffett's "Berkshire — Past, Present and Future" and Munger's "Vice Chairman's Thoughts." It is the closest thing to an autobiography of Berkshire.

The set would then run 1977 → 1989 → 2014 → 2023 → 2024 → Nov 2025: beginning, reckoning, retrospective, farewell to Charlie, last annual letter, goodbye.

**S2. Check for a Thanksgiving 2026 letter**

It is now December 2. If Berkshire published a Thanksgiving 2026 message under news/ (Thanksgiving was November 26), that is his real last letter. It should get the "farewell" framing, and Nov 2025 would become "going quiet." Check berkshirehathaway.com/news before relabelling anything.

**S3. Card labels**

The year alone ("2023") is weak link text for screen readers and search engines. Add a small label to each card, such as "Annual letter · PDF", "Thanksgiving letter · PDF" or "Annual letter · HTML".

**S4. A tasteful effect for this section**

Use a quiet "letter on the desk" hover:
- the card lifts 3px with a soft shadow;
- a thin gold rule draws across its bottom edge, like a signature line.

All motion is turned off under `prefers-reduced-motion`. It suits the paper-and-ink style without becoming flashy. Optionally, each card could also show a short line from its letter in Playfair italic. Only do that with quotes checked word for word against the PDF, for example "going quiet" from Nov 2025.

**S5. Link the compounding note to its source**

The note says "Per Berkshire Hathaway's annual reports: … 5,502,284%." That figure comes from the 2024 letter, so link those words to letters/2024ltr.pdf. This helps both readers and search ranking.

**S6. Structured data (SEO)**

When the page-level JSON-LD is added, list the letters as `"subjectOf": [{ "@type":"CreativeWork", "name":"2024 Letter to Berkshire Shareholders", "url":"https://www.berkshirehathaway.com/letters/2024ltr.pdf", "author":{"@type":"Person","name":"Warren Buffett"}, "datePublished":"2025-02-22" }, …]` on the `Person` node.

---

**Drop-in replacement for the grid**

```html
<div class="lgrid">
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/1977.html" target="_blank" rel="noopener">
    <div class="lyr">1977</div><div class="lkind">Annual letter · HTML</div>
    <div class="lt">The earliest letter on Berkshire's site. His four tests for a stock — a business he understands, good long-term prospects, honest and able managers, a very attractive price — are already there.</div>
    <span class="sr-only">(opens in a new tab)</span></a>
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/1989.html" target="_blank" rel="noopener">
    <div class="lyr">1989</div><div class="lkind">Annual letter · HTML</div>
    <div class="lt">“Mistakes of the First Twenty-five Years” — the most honest self-audit in business writing.</div>
    <span class="sr-only">(opens in a new tab)</span></a>
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2014ltr.pdf" type="application/pdf" target="_blank" rel="noopener">
    <div class="lyr">2014</div><div class="lkind">50th-anniversary letter · PDF</div>
    <div class="lt">Berkshire's past, present and future — with Charlie Munger's own retrospective alongside.</div>
    <span class="sr-only">(PDF, opens in a new tab)</span></a>
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" type="application/pdf" target="_blank" rel="noopener">
    <div class="lyr">2023</div><div class="lkind">Annual letter · PDF</div>
    <div class="lt">Opens with his tribute to Charlie Munger, “the architect of Berkshire Hathaway” — then a masterclass on what makes a great business.</div>
    <span class="sr-only">(PDF, opens in a new tab)</span></a>
  <a class="lcard" href="https://www.berkshirehathaway.com/letters/2024ltr.pdf" type="application/pdf" target="_blank" rel="noopener">
    <div class="lyr">2024</div><div class="lkind">His last annual letter · PDF</div>
    <div class="lt">The 60-year record (5,502,284% vs. 39,054% for the S&amp;P 500) and a frank accounting of his mistakes.</div>
    <span class="sr-only">(PDF, opens in a new tab)</span></a>
  <a class="lcard" href="https://www.berkshirehathaway.com/news/nov1025.pdf" type="application/pdf" target="_blank" rel="noopener">
    <div class="lyr">Nov 2025</div><div class="lkind">Thanksgiving letter · PDF</div>
    <div class="lt">“Going quiet”: reflections on luck, Omaha and Charlie, and faster gifts to his children's foundations.</div>
    <span class="sr-only">(PDF, opens in a new tab)</span></a>
</div>
<p class="lall"><a href="https://www.berkshirehathaway.com/letters/letters.html" target="_blank" rel="noopener">Browse every letter, 1977–2024 →</a></p>
```

**CSS (replace the existing `.letters .lgrid` / `a.lcard` rules)**

```css
.letters .lgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;max-width:900px;margin:0 auto}
.letters a.lcard{position:relative;display:block;border:1px solid #3a3425;background:#171410;padding:24px 22px 30px;border-radius:3px;text-decoration:none;color:#ece4d0;transition:border-color .25s,transform .3s ease,box-shadow .3s ease}
.letters a.lcard::after{content:"";position:absolute;left:22px;right:22px;bottom:16px;height:1px;background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform .45s ease}
.letters a.lcard:hover,.letters a.lcard:focus-visible{border-color:var(--gold);transform:translateY(-3px);box-shadow:0 12px 28px rgba(0,0,0,.4)}
.letters a.lcard:hover::after,.letters a.lcard:focus-visible::after{transform:scaleX(1)}
.letters a.lcard:focus-visible{outline:2px solid var(--gold-soft);outline-offset:3px}
.letters .lkind{font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:#8d8268;margin-top:2px}
.letters .lall{text-align:center;margin-top:28px;font-size:15px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(prefers-reduced-motion:reduce){.letters a.lcard,.letters a.lcard::after{transition:border-color .25s}.letters a.lcard:hover,.letters a.lcard:focus-visible{transform:none}}
```

---

**SCORE: 6.5/10 for the letters section.** The link targets are the right official sources and the section looks good. It loses points for the "eulogy-in-advance" error, the overstated Nov 2025 description, the lone fourth card on desktop, and the missing focus style and new-tab/PDF cues.

**TOP 3 actions, ranked**
1. Fix the 2023 text ("eulogy-in-advance" → "Opens with his tribute to Charlie Munger…") and the Nov 2025 text ("giving it all away" → "going quiet…"). Then curl-check news/nov1025.pdf and look for a Thanksgiving 2026 letter.
2. Fix the grid: 6 cards (add 1989 and 2014) with `minmax(260px,1fr)` for a clean 3×2. At minimum, change to `minmax(200px,1fr)` so the four cards share one row. Add the "Browse every letter" link.
3. Accessibility and the effect: add `:focus-visible`, the format labels and the sr-only new-tab/PDF hints. Then add the lift-and-gold-line hover, which respects reduced-motion settings.
