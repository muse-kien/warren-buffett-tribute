# Agent 17/40 — lens: content-accuracy — model: gemini-4-hydrogen-xhigh

QA/QC REVIEW — LENS: CONTENT-ACCURACY
Target: https://muse-kien.github.io/warren-buffett-tribute/ (index.html)

SCOPE & VERIFICATION NOTE
Pre-March 2026 facts, mathematical calculations, and internal consistency are verified directly against historical records and the page source. Events dated after March 2026 (Howard Buffett's September 2026 chairmanship transition, Warren Buffett's December 1, 2026 death, end-of-2026 market cap / Forbes giving totals, and the rememberingwarren@brka.com email address) cannot be independently verified here without live web access and are flagged separately below for primary-source confirmation.

================================================================
CONFIRMED ISSUES (Visible in the HTML/JS Source)
================================================================

1. Compounding bar chart compares 1964-2025 Berkshire against 1964-2024 S&P 500 under a "60 Years" heading
   - Exact source:
     <h2>$100, Left Alone for 60 Years</h2>
     <p>Invest $100 in 1965 and simply… sit still. This is the loudest proof of his philosophy: time in the market beats timing the market.</p>
     ...
     <div class="bar-lbl"><span>Berkshire Hathaway (under Buffett)</span><b>$6,088,896</b></div>
     ...
     <div class="bar-lbl"><span>S&amp;P 500 (the market average)</span><b>≈ $39,154</b></div>
     ...
     <p class="note">Per Berkshire Hathaway's annual reports: per-share market value rose 5,502,284% from 1964–2024 (S&amp;P 500: 39,054%) — about 19.9% compounded annually for six decades — and kept growing through 2025, his final year.</p>
   - What is wrong:
     a) Period mismatch across the two bars: 5,502,284% (1964-2024, 60 years) turns $100 into $5,502,384, whereas $6,088,896 reflects an additional year through end-2025 (61 years, ~6,088,796% total gain). Meanwhile, ≈ $39,154 ($100 x 391.54) is the 1964-2024 S&P 500 figure, omitting the S&P 500's 2025 return. Comparing 61-year Berkshire against 60-year S&P 500 is apples-to-oranges.
     b) Imprecise start date & benchmark label: Buffett's partnership took control of Berkshire in May 1965 (not Jan 1, 1965), though Berkshire's report table runs from end-1964. Also, 39,054% is the S&P 500 "with dividends included" (total return), not merely "the market average."
     c) Bar scale distortion: The S&P 500 bar has data-w="4" (4% width) against Berkshire's 100%, whereas $39,154 / $6,088,896 = 0.64% (or $39,154 / $5,502,384 = 0.71%). Showing 4% inflates the S&P bar ~6x without any "not to scale" label.
   - Fix (align both bars cleanly to Berkshire's verified 1964-2024 60-year figures, or update BOTH to end-2025 with the 2025 annual report citation):
     Replace the two bars and note with aligned 1964-2024 numbers (or insert the verified 2025 S&P 500 total-return dollar figure alongside $6,088,896 and change "60 Years" to "61 Years (1964-2025)"):
     <div class="bar-lbl"><span>Berkshire Hathaway (1964–2024, 60 years)</span><b>$5,502,384</b></div>
     ...
     <div class="bar-lbl"><span>S&amp;P 500 (with dividends, 1964–2024)</span><b>$39,154</b></div>
     <div class="track"><div class="fill sp" data-w="0.71"></div></div>
     (If kept at min-width for visibility, add "(bar width scaled up for visibility; true ratio is 0.71%)" to the note.)

2. Compound calculator fallback number is mathematically wrong and live JS copy contradicts the calculation
   - Exact source:
     <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,375,704</div>
     and in <script>:
     cNote.textContent="At Berkshire's 19.9% for the same period: "+fmt(a*Math.pow(1.199,y))+" — the gap is not the rate. It's the decades.";
   - What is wrong:
     a) For the default $10,000 at 19.9% over 30 years, 10000 * (1.199)^30 = $2,315,131 (which the JS correctly calculates), NOT $2,375,704 in the static HTML. (Even 20.0% gives $2,373,763.)
     b) Saying "At Berkshire's 19.9% for the same period: ... — the gap is not the rate. It's the decades." is logically backward when both numbers use the exact same number of years (30 years) and differ ONLY in the rate (10% vs 19.9%).
   - Fix:
     Static HTML:
     <div class="small" id="calcNote">At Berkshire's 19.9% for the same period: $2,315,131</div>
     JS line:
     cNote.textContent="At Berkshire's 19.9% over "+y+(y===1?" year":" years")+": "+fmt(a*Math.pow(1.199,y))+" (vs. "+fmt(a*Math.pow(1+r,y))+" at "+(+rRate.value)+"%).";
     (Or compare 30 years vs 60 years at the same rate if you want to illustrate "the decades.")

3. Fake/misattributed viral internet quote in "In His Own Words"
   - Exact source:
     <div class="quote reveal"><div class="en">“If you don't find a way to make money while you sleep, you will work until you die.”</div></div>
   - What is wrong:
     There is no verified record of Warren Buffett ever saying or writing this line in any Berkshire Hathaway letter, authorized biography, or recorded interview; it is a well-known internet/social-media misattribution.
   - Fix:
     Remove this entry and replace it with a verified verbatim Buffett quote, e.g. from his 1989 shareholder letter:
     <div class="quote reveal"><div class="en">“Time is the friend of the wonderful company, the enemy of the mediocre.”</div></div>

4. 2023 Shareholder Letter falsely called a "eulogy-in-advance" for Charlie Munger
   - Exact source:
     <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener"><div class="lyr">2023</div><div class="lt">His eulogy-in-advance for Charlie Munger, and a masterclass on great businesses.</div></a>
   - What is wrong:
     Charlie Munger died on November 28, 2023 (as the page's own timeline states). The 2023 Annual Letter (2023ltr.pdf) was published on February 24, 2024 — three months AFTER Munger's death. It is a posthumous eulogy ("Charlie Munger — The Architect of Berkshire Hathaway"), not a "eulogy-in-advance."
   - Fix:
     <a class="lcard" href="https://www.berkshirehathaway.com/letters/2023ltr.pdf" target="_blank" rel="noopener"><div class="lyr">2023</div><div class="lt">His posthumous tribute to Charlie Munger, and a masterclass on great businesses.</div></a>

5. 1942 Cities Service Preferred story gets the lesson backwards (and rounds price)
   - Exact source:
     <div class="tl-item reveal"><div class="tl-year">1942</div><h3>First Stock at Eleven</h3><p>He buys three shares of Cities Service Preferred at $38 a share with his savings — and learns his first lesson in patience when the price dips before it soars.</p></div>
   - What is wrong:
     Per Buffett's own account (e.g., 2018 shareholder letter), on March 11, 1942 he bought three shares at $38.25 per share, watched them fall to ~$27, and SOLD immediately when they recovered to $40 for a tiny ~$5 profit — only to watch the stock soar past $200 without him. He did not wait patiently until it soared; selling too early at $40 taught him regret over impatience.
   - Fix:
     <div class="tl-item reveal"><div class="tl-year">1942</div><h3>First Stock at Eleven</h3><p>Buys three shares of Cities Service Preferred at $38.25 a share. After they dip to $27 and recover to $40, he sells for a tiny profit — only to watch the stock soar past $200, teaching him a lifelong lesson in patience.</p></div>

6. 2010 Giving Pledge entry omits co-founder Melinda Gates
   - Exact source:
     <div class="tl-item reveal"><div class="tl-year">2010</div><h3>The Giving Pledge</h3><p>Co-founds the Giving Pledge with Bill Gates, calling on billionaires to commit most of their wealth to society. Hundreds of the world's richest people sign on.</p></div>
   - What is wrong:
     The Giving Pledge was co-founded in 2010 by three people: Warren Buffett, Bill Gates, and Melinda Gates (Melinda French Gates). Also, the pledge specifically calls on billionaires to commit "the majority" (at least half) of their wealth to charitable causes/philanthropy.
   - Fix:
     <div class="tl-item reveal"><div class="tl-year">2010</div><h3>The Giving Pledge</h3><p>Co-founds the Giving Pledge with Bill and Melinda Gates, calling on billionaires to commit at least half of their wealth to philanthropy. Over 240 of the world's wealthiest people sign on.</p></div>

7. Anachronism in 1930 timeline entry ("Congressman Howard Buffett")
   - Exact source:
     <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3><p>Warren Edward Buffett is born on August 30, 1930, in Omaha, Nebraska, in the depths of the Great Depression — the son of Congressman Howard Buffett.</p></div>
   - What is wrong:
     Howard Buffett was an Omaha stockbroker/investment salesman in 1930; he was not elected to the U.S. House of Representatives until 1942 (taking office in 1943). Also, August 1930 was the early stage of the Great Depression (the trough/depths occurred in 1932-1933).
   - Fix:
     <div class="tl-item reveal"><div class="tl-year">1930</div><h3>The Omaha Kid</h3><p>Warren Edward Buffett is born on August 30, 1930, in Omaha, Nebraska, during the early Great Depression — the son of stockbroker and future U.S. Congressman Howard Buffett.</p></div>

8. Conflated 1988 vs. 1994 Coca-Cola cost basis
   - Exact source:
     <div class="tl-item reveal"><div class="tl-year">1988</div><h3>A Billion into Coca-Cola</h3><p>Invests roughly $1.3 billion in Coca-Cola — a brand he drinks every day — and holds it for more than three decades.</p></div>
   - What is wrong:
     Buffett invested ~$1.02 billion across 1988-1989 (~$593M in 1988); Berkshire's total cost basis only reached $1.299 billion (~$1.3B) after additional purchases in 1994.
   - Fix:
     <div class="tl-item reveal"><div class="tl-year">1988</div><h3>A Billion into Coca-Cola</h3><p>Begins buying Coca-Cola — a brand he drinks every day — building a ~$1 billion stake by 1989 (and ~$1.3 billion by 1994) that he never sells.</p></div>

9. Chronological impossibility in "The $3.17 Breakfast" ("over 50 years, washed down with Cherry Coke")
   - Exact source:
     <div class="item reveal"><div class="ic">🍔</div><h3>The $3.17 Breakfast</h3><p>Most mornings: a McDonald's breakfast bought with exact change, priced by how prosperous he felt that day — a ritual he kept for over 50 years, washed down with Cherry Coke.</p></div>
   - What is wrong:
     Cherry Coke was not introduced by Coca-Cola until 1985 (~41 years before 2026, not "over 50 years"). Also, $3.17 was specifically his highest 2010s price point (bacon, egg & cheese biscuit) among three options ($2.61, $2.95, $3.17) rather than a 50-year constant price.
   - Fix:
     <div class="item reveal"><div class="ic">🍔</div><h3>The $3.17 Breakfast</h3><p>Most mornings for decades: a McDonald's breakfast bought with exact change ($2.61, $2.95, or $3.17, depending on how the market looked that morning), paired with a Cherry Coke once it debuted in 1985.</p></div>

10. Unattributed Benjamin Graham quote in Lesson IV (and paraphrased quote in Lesson I)
    - Exact source:
      Lesson IV: <p>“It's far better to buy a wonderful company at a fair price than a fair company at a wonderful price.” In the short run the market is a voting machine; in the long run, a weighing machine.</p>
      Lesson I: <p>“What is important is not the size of the circle, but that you stay inside it.” Invest only in what you truly understand — and be honest about where your understanding ends.</p>
    - What is wrong:
      a) "In the short run the market is a voting machine; in the long run, a weighing machine" was coined by Benjamin Graham (Security Analysis, 1934), not Buffett; placing it unattributed inside Buffett's "Intellectual Legacy" miscredits it.
      b) Lesson I puts a paraphrase in quotation marks. Buffett's actual 1996 shareholder letter wording is: "The size of that circle is not very important; knowing its boundaries, however, is vital."
    - Fix:
      Lesson IV: "...As his mentor Benjamin Graham taught, in the short run the market is a voting machine, but in the long run it is a weighing machine."
      Lesson I: “The size of that circle is not very important; knowing its boundaries, however, is vital.”

11. Inaccurate/altered quotation marks in "Warren & Charlie" and "Lesson VI"
    - Exact source:
      <p>“Charlie is the architect of Berkshire,” Buffett said. “I am merely the general contractor.” ...</p>
      <h3>“He Was a Part of Me”</h3>
      <p>When Munger died in November 2023 at 99, Buffett lost the one person who could tell him, “Warren, you're doing something dumb” — and make him listen.</p>
      Lesson VI: <p>...He read some 500 pages a day to the end of his life...</p>
    - What is wrong:
      a) In the 2023 shareholder letter (Feb 2024), Buffett actually wrote: "In reality, Charlie was the 'architect' of the present Berkshire, and I acted as the 'general contractor' to carry out the construction of his vision." Changing "was" to "is" and inserting "merely" alters a verbatim quote.
      b) "He Was a Part of Me" and "Warren, you're doing something dumb" have no verified verbatim source (in his 2023 letter, Buffett described Munger as "part older brother, part loving father").
      c) "500 pages a day" comes from advice Buffett gave Columbia students around 2000 ("Read 500 pages like this every day"), not a verified daily page quota maintained "to the end of his life."
    - Fix:
      Use Buffett's verified 2023 letter phrasing ("Charlie was the 'architect' of the present Berkshire, and I acted as the 'general contractor'"), replace the unverified heading with "Part Older Brother, Part Loving Father" (his actual words), remove quote marks around paraphrases, and revise Lesson VI to "He spent most of every workday reading — famously advising students to read 500 pages a day..."

================================================================
SUGGESTIONS (Imprecisions, Governance Nuances & Verification Gaps)
================================================================

1. Verify all post-March 2026 facts and fix suspicious/unlinked contact & source claims
   - Exact source:
     <blockquote>“Berkshire Hathaway and the Buffett family are deeply saddened to announce that Warren E. Buffett passed away peacefully on Tuesday, December 1, 2026, at the age of 96.”</blockquote>
     <p class="who">...chairmanship to his son Howard in September 2026 ... Memorial messages: rememberingwarren@brka.com.</p>
     <div class="stat"><div class="num">$1.2 trillion</div><div class="lbl">the Berkshire empire's value when he stepped away</div></div>
     <div class="stat"><div class="num">$72B+</div><div class="lbl">given to charity during his lifetime (Forbes)</div></div>
   - Why this needs attention:
     a) Check rememberingwarren@brka.com: Berkshire Hathaway's official domain is berkshirehathaway.com, not brka.com. Confirm against Berkshire's official press release and link directly to that release before publishing an external email address. (Note: December 1, 2026 is indeed a Tuesday, and Aug 30, 1930 to Dec 1, 2026 is indeed age 96.)
     b) Governance precision: In Berkshire's long-announced succession plan, Howard Buffett's role was specifically "non-executive Chairman" (splitting operational CEO authority under Greg Abel from cultural stewardship under Howard). Change "the chairmanship" / "Chairman" to "non-executive Chairman" if that was his title.
     c) Clarify "$1.2 trillion": Specify "market capitalization" and the exact date (e.g., "as of [Month Year]"), rather than "the Berkshire empire's value when he stepped away."
     d) Clarify "$72B+": Specify "(valued at the time of each gift, per Forbes as of [Month Year])", since the current market value of shares donated since 2006 is well over double the gift-date value.

2. Clarify 1956 Partnership return as gross vs. net, and 1965 Berkshire characterization
   - Exact source:
     1956: <p>...Over 13 years it compounds at roughly 30% a year.</p>
     1965: <p>Seizes control of a dying textile mill — and begins turning it into the most successful investment vehicle in history.</p>
     Stats: <div class="num">60</div><div class="lbl">years leading Berkshire Hathaway (1965–2025)</div>
   - Fix:
     - 1956: "...compounded at 29.5% annually before fees (about 23.8% net to limited partners) over 1957–1969."
     - 1965: Change "investment vehicle" to "holding company and conglomerate" (Buffett repeatedly rejected calling Berkshire an investment fund/vehicle).
     - Stats: Change "60" to "60+" or label "May 1965 – Dec 2025" (1965 through 2025 inclusive spans 61 calendar years; May 1965 to Dec 2025 is 60.6 years).

3. Note Ben Graham attribution on Quote #1 and qualify the 1951 Columbia "A+" claim
   - Exact source:
     1951: <p>...where he is the only student Benjamin Graham — the father of value investing — ever awards an A+.</p>
     Quote #1: <div class="en">“Price is what you pay. Value is what you get.”</div>
   - Fix:
     - 1951: Qualify as "reportedly the only student..." or "earning a rare A+ from Benjamin Graham..." (widely told in biographies, though not definitively documented across Graham's entire teaching career).
     - Quote #1: Acceptable as a famous Buffett maxim, though in his 2008 letter Buffett himself explicitly credited Benjamin Graham for the line.

4. Reconcile minor copy inconsistencies ("Bridge on Sundays", 1958 "untouched by wealth", "Nov 2025" letter summary, CC BY 2.0 attribution)
   - Exact source:
     Day item: <h3>Bridge on Sundays</h3><p>He played bridge about 12 hours a week, often online with Bill Gates...</p>
     1958: <p>...the emblem of a billionaire untouched by wealth.</p>
     Nov 2025: <div class="lt">The farewell letter: stepping back, giving thanks, and giving it all away.</div>
     Portrait caption: <figcaption>Omaha, 2010 — photo by Aaron Friedman, Wikimedia Commons (CC BY 2.0)</figcaption>
   - Fix:
     - "Bridge on Sundays" -> "12 Hours of Bridge a Week" (he played online several nights a week, not only on Sundays).
     - "untouched by wealth" -> "unspoiled by wealth" or "unmoved by luxury" (he owned a private jet via NetJets and a Laguna Beach vacation home for 47 years).
     - Nov 2025 summary -> "...accelerating his charitable giving" (in nov1025.pdf he donated ~$1.3B and stepped up lifetime gifts to his children's foundations, while retaining voting/A shares during the transition rather than giving everything away at once).
     - CC BY 2.0 compliance -> Add links to the original Wikimedia Commons file and https://creativecommons.org/licenses/by/2.0/, and note the CSS sepia/contrast adjustment.

5. Cite concrete primary sources and dates in the footer
   - Exact source:
     Sources: Reuters, CNN, The Wall Street Journal, Forbes, Encyclopaedia Britannica, Visual Capitalist, Berkshire Hathaway Annual Reports.
   - Fix:
     Replace generic outlet names with specific dated references (especially for the 2024/2025 Berkshire Hathaway Annual Reports behind the 5,502,284% / $6,088,896 numbers, the Forbes giving article/date, and the official Berkshire Hathaway obituary/succession releases).

================================================================
SCORE: 6/10
================================================================

TOP 3 ACTIONS (Ranked):
1. Fix the Compounding section math & mismatch: Align both bars to the exact same period (either 1964-2024: $5,502,384 vs. $39,154, or both updated to end-2025 with S&P 500 total return), add "with dividends included," fix the 4%-vs-0.64% bar scale distortion, and correct the static calculator figure ($2,315,131) and contradictory copy.
2. Correct the historical and letter factual errors: Remove the fake viral quote ("make money while you sleep"), change "eulogy-in-advance" on the 2023 letter (published Feb 2024 after Munger's Nov 2023 death) to "posthumous tribute," and reverse the inaccurate Cities Service Preferred lesson (he sold early at $40 and missed the surge past $200).
3. Clean up attributions, dates, and post-2026 verification: Add Melinda Gates to the 2010 Giving Pledge, fix the 1930 Howard Buffett anachronism, 1988 vs. 1994 Coca-Cola cost basis, 1985 Cherry Coke timeline, Graham's voting/weighing machine credit, and independently verify the Sept/Dec 2026 succession/death details and rememberingwarren@brka.com against Berkshire Hathaway's official berkshirehathaway.com release.
