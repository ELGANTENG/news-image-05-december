[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ELGANTENG/news-image-05-december/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ELGANTENG/news-image-05-december/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Day — Saturday 5 December 2026

A newspaper-style front page summing up the world news of **Saturday 5 December 2026** in one 1024×1024 image, for the [make.fun bounty news-image-20261205](https://make.fun/bounty/news-image-20261205) ($100, 50 paid places).

`generate_image.py` draws the image programmatically with PIL (no network, fully deterministic — two runs produce byte-identical output). `main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

![The World in One Day — 5 December 2026](entry.png)

## Top story

**Tunnel fire kills 26 in China** — a semi-trailer caught fire in the Jikeng Tunnel on the Shenyang-Haikou expressway in Fujian late on Friday, trapping vehicles behind it. Twenty-two people died at the scene and four more in hospital, most from smoke; the driver was detained.

## The day's stories (29, all verified for 5 December 2026)

**Europe** — Russian overnight strikes kill at least 4 across Ukraine and halt traffic over the Kaniv dam; MI6 chief Blaise Metreweli tells the Doha Forum 600,000+ Russian troops have been killed and 1.6m+ casualties suffered since 2022; Russia says it will never accept Ukraine in NATO; police in France, Britain and the Netherlands arrest 11 in an Iraqi-Kurdish smuggling network; Putin declines Trump's G20 invitation.

**Middle East** — a US F-16 goes down near the Strait of Hormuz and the pilot is rescued by an unmanned drone boat; a projectile hits the Indian tanker MT Desh Viraat near Fujairah, all 33 crew safe; Iran claims three tankers hit mines in the Strait (unverified); Saudi defences intercept a Houthi missile and drone aimed at Riyadh for a third straight night; Houthi missiles damage Saudi Arabia's Farasan port.

**Asia & Pacific** — separatists attack the Reko Diq copper-gold mine in Pakistan: 5 killed, about 30 hostages including Australians, some 950 people rescued; China's Tianwen-2 scoops material from asteroid Kamo'oalewa, the smallest body ever sampled; an explosion at Russia's Sarov nuclear research centre kills five; twice-yearly lenacapavir reaches Zambia at about $40 a person a year.

**The Americas** — US employers cut 6,000 jobs in November against a forecast rise of 90,000, unemployment 4.0%; ex-Trump adviser John Bolton is sentenced to six months in prison and a $2.25m fine; Trump names Mike Waltz White House press secretary from 1 January; Trump posthumously pardons Billie Holiday and renames the San Bernardino National Forest after John Wayne; a plane drops leaflets over Havana calling for elections; the US Army is set to execute Nidal Hasan for the 2009 Fort Hood shooting; a judge lets Trump close the Kennedy Center for two years.

**Africa** — at least 23 migrants, including four children, die when their boat sinks off Tunisia; 14 are rescued.

**Markets & Tech** — Friday's sell-off: Dow 50,761 (-0.77%), S&P 7,297 (-1.47%), Nasdaq -2.37%; Bitcoin falls below $50,000 for the first time since August 2024, touching about $40,833, while gold jumps to about $3,793; Nvidia delays its quarterly filing and falls 7.8%; Cognition raises over $3bn at a $78bn valuation; Alibaba releases the open Qwen4-35B model; Trump weighs subsidising AI data centres abroad.

## Sources

Reuters, AP, BBC, Xinhua/CCTV, CNSA, US Bureau of Labor Statistics, UKMTO, CENTCOM — all events of Saturday 5 December 2026.

## Reproduce

```sh
python3 generate_image.py   # writes entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
