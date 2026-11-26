# AUDIT.md — news-image-20261126 v3 (fresh audit, 26 Nov 2026)

Re-audited from scratch before submit. Counts: **60 verified, 0 corrected
after audit, 0 cannot verify.**

- 12 NEW stories verified by fresh web search on 26 Nov 2026 (Reuters
  26 Nov items: grain ships Odesa, Simion charge, US chip curbs, Henkel
  plea, Iowa Army blast, Mecca alliance meeting, Pope COP31, UK heat
  deaths, Nvidia downgrade watch, Riyadh tower drone, Houthis near Aden,
  Egypt fire 31 dead; Asia shares bounce, Reuters markets 26 Nov; Bayern
  2-1 Lille, The Times live blog 26 Nov).
- Carryovers spot-checked fresh: Pakistan astronaut/Tiangong (AP +
  NASAspaceflight, Shenzhou-24 docked ~3.5h after 25 Nov launch),
  BepiColombo Mercury orbit (ESA, 23 Nov update), Euclid record quasar
  z 8.13 (ESA, 24 Nov), Andy Taylor dies 65 (Reuters/AP, announced
  25 Nov), FIFA cyberattack confirmed 26 Nov (Reuters/AP), Ukraine hits
  5 jets at Savasleyka (Reuters, 25 Nov), Eisenkot first coalition deal
  (Reuters, 26 Nov), Gukesh draws game 2 (20 moves, Geneva), Liverpool
  3-0 Club Brugge (Liverpool FC / Times). Remaining carryovers stand on
  v2's verified FACTS.md (Reuters/AP/ESA/JAXA/Conference Board).
- Two v2 errors corrected before audit: Cairo toll 30 → 31; Taiwan
  1,927-point tile replaced with verified Asia-shares tile.

## Program verification (run exactly as the server does)

- `MAKEFUN_OUTPUT_DIR=out python3 main.py` → `out/entry.png`,
  32,423 bytes, 1024x1024, under 1 MiB.
- Two runs byte-identical: sha256
  `ec72db2a8f890d86a8ad53b2307a2a387b1df1b92ce56d9cb7fe1edef9d86e7e`.
- All 54 tile headlines wrap to ≤3 lines at 13 chars; all 3 hero titles
  ≤3 lines at 16 chars; all tags ≤10 chars (asserted in main.py).
- Visual gate: inspected at full size + 2x zoom crops (heroes, rows 1-2,
  footer). Masthead, 3 hero icons, 54 tiles, footer all legible; no
  truncation, no overlaps; 13-char lines fit inside tiles (text starts
  x+5); footer separator "|" renders; footer rows have 2px leading.
