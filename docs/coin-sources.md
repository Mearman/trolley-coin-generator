# Coin sizes and where they come from

Sizes are millimetres, diameter by thickness, and the model's preset table (`trolley-coin-generator.scad`) holds the numbers it prints. "Official" is the issuing bank, mint or legislation; "secondary" is a catalogue, encyclopaedia or dealer, to be replaced when an official figure is found. `wb:N` stands for `http://web.archive.org/web/N/` followed by the address. All were read on 2026-11-30.

A real coin measured with calipers beats any figure here: open an issue with the measurement.

## Outlines that are not circles

- `gbp_1`: a 12-sided polygon 23.03 across the flats, cut back to a 23.43 circle. The rounding of its edges and corners is not published; `corner_rounding` softens it.
- `gbp_20p` and `cad_1`: curves of constant width with 7 and 11 sides. The 20p's constant width of 21.4 is inferred from the proclamation's "equilateral curve heptagon" of that diameter; the Canadian curve's constant width has a secondary source only. No corner radius is published.
- `myr_50sen`: a circle with 9 notches. Their depth (0.3) and radius (1.8) are estimates from the central bank's photograph, [wb:20220424165141](http://web.archive.org/web/20220424165141/https://www.bnm.gov.my/web/bnm-coins/distinctively-malaysia).

Milled, reeded and scalloped edge textures are not modelled.

## Sources

| Preset | Size | Sources |
|---|---|---|
| `us_25c` | 24.26 x 1.75 | Official: [US Mint](https://www.usmint.gov/learn/coins-and-medals/circulating-coins/coin-specifications) wb:20261102000001 |
| `cad_1` | 26.5 x 1.95 | Official: [Royal Canadian Mint](https://www.mint.ca/en/discover/canadian-circulation/1-dollar) wb:20260611165843. Outline, secondary: [Wikipedia](https://en.wikipedia.org/wiki/Loonie) wb:20261111050225 |
| `cad_25c` | 23.88 x 1.58 | Official: [Royal Canadian Mint](https://www.mint.ca/en/discover/canadian-circulation/25-cents) wb:20260905203352. Round, secondary: [Numista](https://en.numista.com/334) wb:20251123180658 |
| `eur_1` | 23.25 x 2.33 | Official: [European Central Bank](https://www.ecb.europa.eu/euro/coins/common/html/index.en.html) wb:20261120231943 |
| `eur_2` | 25.75 x 2.20 | Official: [European Central Bank](https://www.ecb.europa.eu/euro/coins/common/html/index.en.html) wb:20261120231943 |
| `eur_50c` | 24.25 x 2.38 | Official: [European Central Bank](https://www.ecb.europa.eu/euro/coins/common/html/index.en.html) wb:20261120231943 |
| `gbp_1` | 23.43 max, 23.03 flats x 2.8 | Official: [Royal Mint case study](https://www.royalmintmuseum.org.uk/globalassets/the-royal-mint/pdf/trm-case-study-new-1-coin.pdf), [proclamation](https://www.thegazette.co.uk/notice/2478171) wb:20251206050855 |
| `gbp_20p` | 21.4 x 1.7 | Official: [proclamation](https://thegazette.co.uk/Belfast/issue/4057/page/183/data.pdf), [Royal Mint](https://www.royalmint.com/collect/collector-resources/designs-and-specifications/twenty-pence-coin-designs/) wb:20260908160331 |
| `gbp_2` | 28.4 x 2.50 | Official: [Royal Mint](https://www.royalmint.com/collect/collector-resources/designs-and-specifications/two-pound-coin-designs/) wb:20261120115024. Round, secondary: [Numista](https://en.numista.com/70398) wb:20260129143809 |
| `chf_1` | 23.20 x 1.55 | Official: [Swissmint](https://www.swissmint.ch/dam/en/sd-web/6gP7kfXScLTz/1-technisch-daten-chmuenzen-dfie.pdf) wb:20260521115035. Round, secondary: [Numista](https://en.numista.com/185) wb:20260810150028 |
| `chf_2` | 27.40 x 2.15 | Official: [Swissmint](https://www.swissmint.ch/dam/en/sd-web/6gP7kfXScLTz/1-technisch-daten-chmuenzen-dfie.pdf) wb:20260521115035. Round, secondary: [Numista](https://en.numista.com/188) wb:20260504202554 |
| `pln_1` | 23.0 x 1.7 | Diameter official: [NBP](https://nbp.pl/en/coins-and-banknotes/coins/coins-images/) wb:20260813232603. Thickness secondary and disputed: [StoneX](https://stonexbullion.com/pl/blog/wymiary-i-waga-polskich-monet-obiegowych-kompletny-przewodnik-od-1-grosza-do-5-zl/) wb:20260612165006 says 1.7, [Numista](https://en.numista.com/520) wb:20260709172817 says 1.6 |
| `pln_2` | 21.5 x 2.0 | Diameter official: [NBP](https://nbp.pl/en/coins-and-banknotes/coins/coins-images/) wb:20260813232603. Thickness secondary and disputed: [StoneX](https://stonexbullion.com/pl/blog/wymiary-i-waga-polskich-monet-obiegowych-kompletny-przewodnik-od-1-grosza-do-5-zl/) wb:20260612165006 says 2.0, [Numista](https://en.numista.com/518) wb:20260303083131 says 1.97 |
| `pln_5` | 24.0 x 2.0 | Diameter official: [NBP](https://nbp.pl/en/coins-and-banknotes/coins/coins-images/) wb:20260813232603. Thickness secondary and disputed: [StoneX](https://stonexbullion.com/pl/blog/wymiary-i-waga-polskich-monet-obiegowych-kompletny-przewodnik-od-1-grosza-do-5-zl/) wb:20260612165006 says 2.0, [Numista](https://en.numista.com/519) wb:20251117144712 says 1.91 |
| `sek_5` | 23.75 x 1.97 | Official: [Riksbank](https://www.riksbank.se/en-gb/payments--cash/notes--coins/coins/valid-coins/5-krona-coin/) wb:20261119223419. Round, secondary: [Numista](https://en.numista.com/88651) wb:20260213055747 |
| `sek_10` | 20.5 x 2.90 | Official: [Riksbank](https://www.riksbank.se/en-gb/payments--cash/notes--coins/coins/valid-coins/10-krona-coin/) wb:20261119223417. Round, secondary (1991-2000 issue): [Numista](https://en.numista.com/2750) wb:20251107232204 |
| `dkk_10` | 23.35 x 2.3 | Diameter official: [Danmarks Nationalbank](https://www.nationalbanken.dk/en/what-we-do/notes-and-coins/danish-coins-today/the-coin-sequence) wb:20260822093706. Thickness secondary: [Numista](https://en.numista.com/catalogue/pieces1462.html) wb:20250903145414 |
| `dkk_20` | 27.0 x 2.35 | Diameter official: [Danmarks Nationalbank](https://www.nationalbanken.dk/en/what-we-do/notes-and-coins/danish-coins-today/the-coin-sequence) wb:20260822093706. Thickness secondary: [Numista](https://en.numista.com/catalogue/pieces1469.html) wb:20250904200424. Round, secondary: [Numista](https://en.numista.com/catalogue/pieces434775.html) wb:20250906010343 |
| `nok_10` | 24.0 x 2.0 | Official: [Norges Bank](https://www.norges-bank.no/en/topics/notes-and-coins/legal-tender-notes-coins/10-krone-coin/) wb:20260814090306. Round, secondary: [Numista](https://en.numista.com/catalogue/pieces1449.html) wb:20250121081632 |
| `nok_20` | 27.5 x 2.2 | Official: [Norges Bank](https://www.norges-bank.no/en/topics/notes-and-coins/legal-tender-notes-coins/20-krone-coin/) wb:20260814090646. Round, secondary: [Numista](https://en.numista.com/1450) wb:20251209021642 |
| `czk_10` | 24.5 x 2.55 | Official: [Czech National Bank](https://www.cnb.cz/en/banknotes-and-coins/coins/10-czk/index.html) wb:20250513063246 |
| `huf_100` | 23.8 x 2.6 | Official: [Magyar Nemzeti Bank](https://www.mnb.hu/letoltes/uj-alapanyagu-100-ft-os-gyik-en.pdf) wb:20260216204213. Round, secondary: [Numista](https://en.numista.com/231114) wb:20260208014655 |
| `aud_1` | 25.00 x 2.80 | Diameter official: [Royal Australian Mint](https://www.ramint.gov.au/collect/national-coin-collection/circulating-coins/one-dollar) wb:20261109102113. Thickness secondary: [Wikipedia](https://en.wikipedia.org/wiki/Australian_one-dollar_coin) wb:20261001035331 (legal maximum 3.46) |
| `aud_2` | 20.50 x 2.80 | Diameter official: [Royal Australian Mint](https://www.ramint.gov.au/collect/national-coin-collection/circulating-coins/two-dollars) wb:20260922024458. Thickness secondary: [Wikipedia](https://en.wikipedia.org/wiki/Australian_two-dollar_coin) wb:20261001220530 (legal maximum 3.70) |
| `nzd_1` | 23.0 x 2.74 | Official: [Reserve Bank of New Zealand](https://www.rbnz.govt.nz/money-and-cash/banknotes-and-coins/coins-in-circulation/coin-specifications-and-images-by-denomination) wb:20261127140332. Round, secondary: [Numista](https://en.numista.com/3917) wb:20261127060752 |
| `nzd_2` | 26.5 x 2.7 | Official: [Reserve Bank of New Zealand](https://www.rbnz.govt.nz/money-and-cash/banknotes-and-coins/coins-in-circulation/coin-specifications-and-images-by-denomination) wb:20261127140332. Round, secondary: [Numista](https://en.numista.com/3928) wb:20260101230853 |
| `cny_1` | 22.25 x 1.84 | Diameter official: [People's Bank of China](https://www.pbc.gov.cn/huobijinyinju/147948/147954/148021/3871396/3871449/index.html) wb:20251107104044. Thickness secondary: [Stash of Coins](https://stashofcoins.com/coin/21917-people-s-republic-of-china-1-yuan-2019) |
| `cny_1_1999` | 25.00 x 1.85 | Official: [standard JR/T 0162-2018](https://www.hsbc.com.cn/content/dam/hsbc/cn/docs/mandatory-info/%E4%B8%8D%E5%AE%9C%E6%B5%81%E9%80%9A%E4%BA%BA%E6%B0%91%E5%B8%81%E7%A1%AC%E5%B8%81%E6%A0%87%E5%87%86.pdf) wb:20230512045201 |
| `hkd_5` | 27 x 3.3 | Thickness official: [HKMA](https://www.hkma.gov.hk/chi/news-and-media/r-and-m-column/2017/07/column-20170721/) wb:20260512032832. Diameter secondary: [Wikipedia](https://en.wikipedia.org/wiki/Hong_Kong_five-dollar_coin) wb:20261108050509 |
| `twd_10` | 26 x 1.88 | Official: [Central Bank of the Republic of China](https://www.cbc.gov.tw/public/data/issue/MONEY/A2/100th10.htm) wb:20200117004551 |
| `krw_100` | 24.0 x 1.5 | Diameter official: [Bank of Korea](https://bok.or.kr/eng/main/contents.do?menuNo=400113) wb:20261103144239. Thickness secondary: [Stash of Coins](https://www.stashofcoins.com/coin/1519-south-korea-100-won-1983) |
| `krw_500` | 26.5 x 2.00 | Diameter official: [Bank of Korea](https://bok.or.kr/eng/main/contents.do?menuNo=400113) wb:20261103144239. Thickness secondary: [Wikipedia](https://en.wikipedia.org/wiki/500_won_coin) wb:20260130165328 |
| `jpy_100` | 22.6 x 1.7 | Diameter official: [Japan Mint](https://www.mint.go.jp/eng/operations-eng/production-eng/production-aproach-eng/eng_operations_coin_index.html) wb:20260225190552. Thickness secondary: [Japanese Wikipedia](https://ja.wikipedia.org/wiki/%E7%99%BE%E5%86%86%E7%A1%AC%E8%B2%A8) wb:20260929142210 |
| `sgd_1` | 24.65 x 2.50 | Official: [Singapore Statutes S 347/2013](https://sso.agc.gov.sg/SL/CA1967-S347-2013?ValidDate=20130611&ProvIds=Sc-) wb:20240812022246 |
| `myr_50sen` | 22.65 x 1.92 | Diameter official: [Bank Negara Malaysia](https://www.bnm.gov.my/web/bnm-coins/distinctively-malaysia) wb:20220424165141. Thickness secondary: [Numista](https://en.numista.com/23737) wb:20260215165746 |
| `zar_5` | 26 x 3.00 | Diameter official: [South African Reserve Bank](https://www.resbank.co.za/content/dam/sarb/what-we-do/banknotes-and-coin/2023/SARB%20Currency%20Booklet.pdf) wb:20260316050634. Thickness secondary: [Muntstuk](https://muntstuk.com/fourth-decimal2023-to-date/2322-r5-south-africa-2023-bimetallic) |
| `aed_1` | 24.0 x 2.05 | Secondary only: [allNumis](https://allnumis.com/coins-catalog/united-arab-emirates/federation-2011-present/1-dirham-2012-27001). Round, secondary: [Numista](https://en.numista.com/40522) wb:20260110043952, which gives a thickness of 1.9 |
