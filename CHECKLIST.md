# Checklist — news-image-20261204 (brief-derived)

Judge: z-ai/glm-5.3-flash, pairwise image comparison, no news feed.
Criteria in order: (1) names the day + specific events of that day,
(2) selection and breadth across regions and fields,
(3) reads from the image alone, nothing false,
(4) faithful, no hype or speculation as fact,
(5) craft: one clear composition, legible, no garbled text.

- [x] Date named on the image: "4 DECEMBER 2026" in the header and in a
      red DATE CHECK stamp.
- [x] 45 verified stories of 4 December 2026 (events that happened or were
      first reported on 4 Dec in some timezone): 3 headlines, 10 cards,
      32 briefs. Region split: ASIA 15, AMERICAS 12, EUROPE 7, M. EAST 7,
      OCEANIA 3, AFRICA 1.
- [x] Every story carries a real-outlet badge (SCMP, Reuters, WMO, Dawn,
      JPost, Times Now, GMA, Japan Times, IBC, VBN, Vietnam.vn, Edexlive,
      AI News, Nation, CAF).
- [x] Excluded after date verification (see stories.json): Epstein bill,
      Trump $1.5tn defence budget, Xi–Kim meeting, Huang hearing, Kyiv
      mall strike, India women's-reservation passage, Gukesh game 7 —
      all 3 Dec events; plus unverifiable same-day items (TSMC
      groundbreaking, RBI decision, US payrolls) and earlier deaths.
- [x] entry.png is 1024×1024, ≤1 MiB, deterministic (same sha256 on
      re-runs), no network.
- [x] main.ts written from scratch; never deletes /output itself; clears
      only entries inside it, chmodding read-only entries writable
      bottom-up first; no process.env paths.
- [x] README carries the 3 LIVE badges with the slug in every URL.
- [x] index.html contains the referral code trfjt22d exactly 3 times.
- [x] MIT LICENSE, CHECKLIST.md, REVISION.md present.
- [x] Visual inspection: header, headlines, numbers bar, cards, briefs,
      map, stats, timeline all legible; defects found in revision rounds
      fixed (see REVISION.md).
