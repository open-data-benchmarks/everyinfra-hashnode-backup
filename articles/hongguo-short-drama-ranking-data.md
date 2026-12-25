---
title: "Pull All 7 Hongguo Short Drama Charts via REST API"
slug: hongguo-short-drama-ranking-data
canonical_url: https://everyinfra.com/en/blog/hongguo-short-drama-ranking-data
hashnode_url: https://everyinfra.hashnode.dev/hongguo-short-drama-ranking-data
synced_at: 2026-12-22T00:14:06+08:00
---

Automating daily market tracking across all seven Hongguo Short Drama leaderboards (`Hot`, `Prestige`, `Upcoming`, `New`, `Trending Search`, `Must-Watch`, `Most Saved`) requires clean normalized rank JSON rather than brittle APK hooks. EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. Quickstart curl/Python setup is documented on [EveryInfra Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).

Hongguo short drama has seven rankings (Hot, Prestige, Upcoming, New, Trending Search, Must-Watch and Most Saved), and `hongguo/toplist` pulls each top 100 at $0.008 per page of 20, or $8.40 for 30 days. EveryInfra is the API we use in this article, and we are the company that builds it. Every title, heat score, rating and save count here comes from our live calls to the [Hongguo rankings API](https://everyinfra.com/en/hongguo-api/toplist?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) on December 6, 2026. The [Hongguo API page](https://everyinfra.com/en/hongguo-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) lists all four Hongguo actions.

1. We called `hongguo/toplist` at 00:01, 00:35 and 01:08 Singapore time (SGT): 39 chart pages for $0.312.
1. We counted genres and rank correlations in the live-action top 100: 43 romance titles, heat-to-rating correlation 0.029.
1. We matched the New board top 100 against the Hot board top 40 and found 12 shared titles. All 11 live-action titles on the New board also sit in the live-action Hot top 100.
1. We called the same Hot page with and without `exact=true` and compared 20 titles. Heat scores moved by 0.01% on average, and save counts by 0.78% at most.
1. We used `hongguo/series_detail` to get the cast and filing number of one title. A query for a title that is not out yet returned an empty result, which was refunded at $0.

> **Key points**
>
> - Each board has its own sort rule. Hot uses combined heat, and Prestige uses the rating of rated live-action titles. Upcoming uses anticipation, and New covers titles added in the last 3 days. Must-Watch uses peak heat since 2025, and Most Saved uses total saves.
> - At 00:01 SGT on December 6, the mixed Hot top 40 held 26 animated, 9 AI and 5 live-action titles. With `category=real`, the live-action top 100 ran from 62.14 million down to 44.44 million heat.
> - In the live-action top 100, the rank correlation between heat score and rating was 0.029, and between heat score and saves -0.027. Both are close to zero.
> - The Upcoming board is not sorted by reservations. Number 5 had 10.74 million reservations, and number 1 had 5.822 million. In 69 minutes the top 20 gained 108,000 reservations, and the order did not change.
> - The number on the boards is a heat score (`hot_score`) that combines viewing and interaction; it is not a count. Comments, cast profiles and the release calendar will come later.

![Generated illustration: a tall display wall with seven bays, each holding a row of small vertical-screen cards. Below each row hangs a different tag: a flame, a star, an alarm clock, a sprout, a magnifying glass, a bookmark and a heart. A small cart in front takes one stack of cards from each bay.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/img-board-shelf.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Each board sorts by its own rule, and one API call takes 20 titles from one board.* [Generated illustration based on the sort rules of the 7 boards on December 6, 2026](https://everyinfra.com/en/hongguo-api/toplist?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## What is Hongguo, and why do people outside China track its rankings?

Hongguo (Hongguo Short Drama) is a free app for vertical short dramas in China. At the December 1, 2026 meeting of China's broadcasting regulator, a Douyin executive spoke for Hongguo. The source is the [release of the National Radio and Television Administration (NRTA)](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html). In early December 2026, [Jiemian](https://www.jiemian.com/article/15411328.html) cited QuestMobile data: Hongguo had 168 million daily active users in July 2026, up 107% in a year. [Beijing News](https://www.bjnews.com.cn/detail/1796192691129290.html) reported on December 2, 2026 that China had 664 million short-drama users at the end of 2025. Its source was the 57th CNNIC internet report, and the figure is 59% of internet users.

For a team outside China that adapts, licenses or markets short dramas, the charts answer three questions. Which genres are on top in China this week? Which series get a new season, and when does it come out? Which formats (live-action, animated or AI-generated) take the most attention? Hongguo's chart pages are in Chinese only, and the numbers change every day. An API that returns the charts as JSON lets you store one snapshot a day and compare.

There is a gap in what the English web says about these charts. A search for "Hongguo short drama" suggests "website english", "english subtitles" and "app download". These are viewer questions, and on Reddit some viewers copy the Hot list by hand. In the top search results we read on December 5, 2026, no page explained what each board measures. No page explained how to pull the charts every day or what a daily pull costs. The rest of this article uses data from one night: December 6, 2026, 00:00 to 01:10 SGT.

## Which seven Hongguo rankings are there, and how does each one sort?

The `board` parameter takes seven values, one per board: `hot`, `prestige`, `subscribe`, `new`, `hot_search`, `must_watch` and `followed`. In this article we call them Hot, Prestige, Upcoming, New, Trending Search, Must-Watch and Most Saved. Each row carries the normal title fields plus two extra fields. `metric_label` is the original text label of the value that the board sorts by. `board_updated_label` is the note that Hongguo prints above the board. On December 6 between 00:01 and 00:05 SGT we pulled page 1 of each board, and the table translates each note.

| `board` | Our name | Sort rule printed by Hongguo (our translation) | Number 1 | Number 1 `metric_label` (translated) | Format mix, page 1 |
| --- | --- | --- | --- | --- | --- |
| `hot` | Hot | Updated December 6; combined heat from viewing and interaction | Wanyao Tulu Zhuan, season 15 (animated) | 73.71M heat | Animated 14, live 3, AI 3 |
| `prestige` | Prestige | Rating of rated live-action titles | Jiali Jiawai | 9.9 points | Live 20 |
| `subscribe` | Upcoming | Combined anticipation from reservations and other signals | Chixie Ru Song, season 12 (AI) | 21.235M anticipation | Animated 10, AI 8, live 2 |
| `new` | New | Updated December 6; heat rank of titles added in the last 3 days | Weiren Jianglin, season 7 (animated) | 71.64M heat | Animated 14, live 3, AI 3 |
| `hot_search` | Trending Search | Updated December 6; viewing, interaction and personal interest | Dongbei Xifu Nuan Renxin (AI) | 258K searches | AI 9, live 6, animated 5 |
| `must_watch` | Must-Watch | Updated December 6; peak heat on the new scale, titles from 2025 on | Shiba Sui Tai Nainai Jiadao, part 3 | 200M peak heat | Live 12, animated 8 |
| `followed` | Most Saved | Total number of users who saved the title | Hao Yige Guaiguainü | 18.974M saves | Live 15, animated 5 |

Only two boards, Hot and New, sort by `hot_score` itself. The other five sort by a different number: rating, anticipation, searches, peak heat or total saves. The Must-Watch board shows this clearly. Its number 1, part 3 of "The 18-Year-Old Great-Grandma Arrives" (Shiba Sui Tai Nainai Jiadao), has a `metric_label` of "200M peak heat", but its `hot_score` in the same row is 42.96 million. The label is the highest value the title ever reached, and `hot_score` is its value now. If you use Must-Watch to find older titles that still perform, sort again by `hot_score`.

| Must-Watch rank | Title (pinyin) | `metric_label` (peak heat) | `hot_score` now | Rating |
| --- | --- | --- | --- | --- |
| 1 | Shiba Sui Tai Nainai Jiadao, part 3 | 200M | 42.96M | 9.5 |
| 2 | Shiba Sui Tai Nainai Jiadao, part 4 | 170M | 43.13M | 9.6 |
| 3 | Wanyao Tulu Zhuan S13 | 140M | 46.18M | 9.6 |
| 4 | Jiali Jiawai | 140M | 42.40M | 9.9 |
| 5 | Hao Yige Guaiguainü | 130M | 42.64M | 9.7 |

The Prestige and Most Saved boards also sort by something other than heat, and their top 5 overlap. The same live-action series, Shiba Sui Tai Nainai Jiadao, appears on all three boards.

| Prestige rank | Title (pinyin) | Rating | `hot_score` |
| --- | --- | --- | --- |
| 1 | Jiali Jiawai | 9.9 | 42.40M |
| 2 | Shengxia Fendela | 9.8 | 43.56M |
| 3 | Shiba Sui Tai Nainai Jiadao | 9.7 | 43.61M |
| 4 | Maoxing Langya | 9.7 | 43.34M |
| 5 | Jiali Jiawai 2 | 9.7 | 42.53M |

| Most Saved rank | Title (pinyin) | Saves (`metric_label`) | `hot_score` | Rating |
| --- | --- | --- | --- | --- |
| 1 | Hao Yige Guaiguainü | 18.974M | 42.64M | 9.7 |
| 2 | Shengxia Fendela | 13.239M | 43.56M | 9.8 |
| 3 | Shiba Sui Tai Nainai Jiadao | 13.026M | 43.61M | 9.7 |
| 4 | Shiba Sui Tai Nainai Jiadao, part 2 | 12.5M | 44.44M | 9.5 |
| 5 | Niannian Youci | 12.267M | 41.06M | 9.5 |

The `category` parameter splits titles into live-action (`real`), animated (`comic`) and AI-generated (`ai`). Hot, Trending Search and New accept all three. Must-Watch and Most Saved accept only `real` or `ai`, and Prestige and Upcoming take no category. At 00:00:49 SGT we sent `category=real` to the Prestige board on purpose. The API returned HTTP 422. We were not charged. For this case the error code is now `invalid_value` with `param` set to `category`, and the message says that the Prestige board takes no category and that you can leave it out. The Upcoming board works the same way. Without `category`, boards mix all three formats: page 1 of Must-Watch had 8 animated titles, and Most Saved had 5.

![Grouped horizontal bar chart: format mix of the 20 titles on page 1 of each board. Hot: animated 14, live-action 3, AI 3. Prestige: live-action 20. Upcoming: animated 10, AI 8, live-action 2. New: animated 14, live-action 3, AI 3. Trending Search: AI 9, live-action 6, animated 5. Must-Watch: live-action 12, animated 8. Most Saved: live-action 15, animated 5. Colors: live-action teal, animated orange, AI gray. Data: seven live calls, December 6, 2026, 00:01 to 00:05 SGT.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-01-board-basis-share.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## What was on the Hongguo Hot board top 10?

At 00:01 SGT on December 6, nine of the top 10 titles on the mixed Hot board were animated. The only live-action title, "First Sight of the Rose" (Chu Jian Meigui), was number 7. Number 1, season 15 of "The Ten Thousand Demons Codex" (Wanyao Tulu Zhuan), had 73.71 million heat, a 9.6 rating and 1.695 million saves. Number 2 was season 7 of "The Impostors Arrive" (Weiren Jianglin), with 71.64 million and a "new" tag. It was also number 1 on the New board at the same time. The top 10 ran from 73.71 to 60.84 million, and the largest step was 5.86 million, between numbers 3 and 4.

| Rank | Title (pinyin, our gloss) | Format | `hot_score` | Rating | Saves |
| --- | --- | --- | --- | --- | --- |
| 1 | Wanyao Tulu Zhuan S15 (The Ten Thousand Demons Codex) | Animated | 73,710,000 | 9.6 | 1,695,000 |
| 2 | Weiren Jianglin S7 (The Impostors Arrive) | Animated | 71,784,000 | 9.1 | 522,000 |
| 3 | Linghu Xianyuan (Spirit Gourd Immortal Fate) | Animated | 71,600,000 | 8.0 | 2,079,000 |
| 4 | Tiedi Wufu S1 (The Grounded Warrior) | Animated | 65,740,000 | 7.9 | 1,897,000 |
| 5 | Genben Meiyou Zhezhong Fuben (No Such Dungeon) | Animated | 64,220,000 | 8.8 | 2,807,000 |
| 6 | Feitu Hei Zuofang S2 (Wasteland Workshop) | Animated | 64,040,000 | 9.1 | 1,385,000 |
| 7 | Chu Jian Meigui (First Sight of the Rose) | Live-action | 62,140,000 | 9.4 | 1,098,000 |
| 8 | Guiyu Xinxu (New Order of the Ghost Realm) | Animated | 61,340,000 | 8.8 | 1,807,000 |
| 9 | Genben Meiyou Zhezhong Fuben S3 (No Such Dungeon) | Animated | 60,890,000 | 9.1 | 743,000 |
| 10 | Jubao Xianpen S17 (The Treasure Bowl) | Animated | 60,840,000 | 9.2 | 687,000 |

We pulled two pages of the mixed Hot board, 40 titles in total. They were 26 animated, 9 AI and 5 live-action titles; the top 20 were 14 animated, 3 live-action and 3 AI. Ten of the 40 had a "new" status tag. We read the format from the first item of `tags`, because Hongguo puts the format label first when you pull without a category. The median heat of the top 40 was 55.975 million. Number 40 had 53.57 million, below number 2 on the live-action board (58.2 million).

![Horizontal bar chart: heat scores of the mixed Hot top 40 at 00:01 SGT, December 6, 2026. They run from 73.71 million to 53.57 million. There are 26 orange animated bars, 9 gray AI bars and 5 teal live-action bars. Number 7, First Sight of the Rose, is the only teal bar in the top 10.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-02-hot-top40-form-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

For an English-language reader this is the first trap. A Reddit post or a news story about "the Hongguo hot list" can mean the mixed board or the live-action list. Long animated series lead the mixed board: six of its top 10 have a season number, and number 3 has 1,000 episodes. When you pull data, the difference is one parameter. `{"board": "hot"}` is the mixed board, and `{"board": "hot", "category": "real"}` is the live-action board. The `category` field in each returned row tells you which one you pulled.

## How do live-action, animated and AI dramas differ in heat score?

The three formats sit at different heat levels. Between 00:01 and 00:02 SGT we pulled page 1 of the Hot board once per category. The median heat of the top 20 was 58.315 million for animated, 53.43 million for AI and 49.13 million for live-action titles. The lowest animated title (54.34 million) was still 5.21 million above the live-action median. Save counts and episode counts differ even more.

| Format | Heat min | Heat median | Heat max | Median saves | Median rating (rated titles) | Median episodes |
| --- | --- | --- | --- | --- | --- | --- |
| Live-action `real` | 47.04M | 49.13M | 62.14M | 343,000 | 9.0 (16) | 70.5 |
| Animated `comic` | 54.34M | 58.315M | 73.71M | 1,017,000 | 9.0 (20) | 177 |
| AI `ai` | 50.31M | 53.43M | 58.71M | 525,000 | 8.65 (18) | 138 |

Episode counts differ the most. The live-action top 20 had a median of 70.5 episodes and a maximum of 113. Animated titles had a median of 177 and a maximum of 1,000, and AI titles a median of 138 and a maximum of 996. The Hot board note says the heat score combines viewing and interaction. More episodes and a longer run can collect more viewing, so animated and AI titles start with an advantage on a mixed board. On December 6, the number 1 live-action title was only number 7 on the mixed board.

| AI Hot rank | Title (pinyin) | `hot_score` | Rating | Saves | Episodes |
| --- | --- | --- | --- | --- | --- |
| 1 | Tuanchong Mengbao | 58.71M | 8.0 | 544,000 | 163 |
| 2 | Baoyu Song Jiuming Xinzang | 57.82M | 8.3 | 592,000 | 86 |
| 3 | Nova: Xinxing | 56.47M | 9.4 | 4,865,000 | 71 |
| 4 | Datang Hanxu S6 | 55.42M | 9.3 | 523,000 | 140 |
| 5 | Chixie Ru Song S1 | 55.31M | 9.5 | 6,538,000 | 100 |

The AI top 5 at 00:02 SGT shows a wide range of save counts inside one format. Season 1 of "Armed into the Song Dynasty" had 6.538 million saves at number 5. That is more than ten times the 544,000 saves of number 1.

![Range bar chart: heat range and median of the Hot top 20 per format. Data from December 6, 2026, 00:01 to 00:02 SGT. Live-action 47.04 to 62.14 million, median 49.13 million. Animated 54.34 to 73.71 million, median 58.315 million. AI 50.31 to 58.71 million, median 53.43 million. A white dot on each bar marks the median.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-03-category-heat-range-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The list rows of all three formats have an empty `cast` field. For live-action titles you get the cast from `hongguo/series_detail`, and animated and AI titles usually have no cast list. The last item of `tags` is a pair of names joined by a dot. For animated and AI titles, the pair names the two lead characters. For live-action titles, the pair names the two lead performers, and they match the first two `cast` entries in the detail response.

With `category=ai` you get the titles that Hongguo itself labels as AI dramas. The labeling rules for AI content are in the [Measures for Labeling AI-Generated Synthetic Content](https://www.cac.gov.cn/2025-03/14/c_1743654685899683.htm), in force since September 1, 2025. Article 34 of the NRTA [draft micro-drama measures](https://www.nrta.gov.cn/art/2026/6/24/art_113_73514.html) of June 24, 2026 adds a notice in each AI episode. The national standard GB 45438-2025 and a republished copy are in the references.

## How tight is the live-action Hot board top 100?

It is tight. On December 6, 00:01 to 00:02 SGT, we pulled all 5 pages of the Hot board with `category=real`. Number 1 had 62.14 million, number 20 had 47.04 million, number 50 had 45.6 million and number 100 had 44.44 million. The gap from number 1 to number 100 was only 17.7 million. Sixty-five titles sat between 45 and 50 million, and 27 sat below 45 million. Seven sat between 50 and 60 million, and only number 1 was above 60 million.

![Column chart: heat scores of the live-action Hot top 100 at 00:01 SGT on December 6, 2026. The vertical axis starts at 40 million. Number 1 stands out at 62.14 million, and numbers 2 to 8 sit between 50 and 58.2 million. From number 9 the scores are below 50 million, and number 20 has 47.04 million. The last 80 titles fall slowly to 44.44 million at number 100. Reference lines mark 60, 50 and 45 million.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-04-hot-real-top100-heat-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The median was 45.595 million, and the middle half of the list fit inside 1.82 million (44.93 to 46.75 million). Number 30 had 46.52 million and number 60 had 45.36 million. That is 30 places apart, but only 1.16 million heat, about 2.5%. To compare two live-action titles, compare `hot_score` values, not ranks. At the bottom of the list, a small heat difference becomes a large rank difference.

![Horizontal bar chart: 15 genre tags in the live-action Hot top 100, without format labels and lead pairs. Romance 43, urban 12, family 12, coming-of-age 7, period 7, drama 4, fantasy 3. Clan, mystery, fantasy twist and action have 2 each. Male lead, beast taming, era drama and comedy have 1 each. Data: 5 live pages, 00:01 to 00:02 SGT, December 6, 2026.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-05-hot-real-genre-tags-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The 100 titles share some traits. All 100 were free to watch (`is_paid` was false for every row). The median episode count was 80, from 56 to 113, and 99 titles had 60 episodes or more. Forty-four of the 100 carried a "new" status tag.

By genre, after we removed format labels and the lead pair, the 100 titles used 15 genre tags. Romance led with 43 titles, and urban and family had 12 each. Coming-of-age and period had 7 each, drama 4 and fantasy 3. Clan, mystery, fantasy twist and action had 2 each, and four tags had 1 each. The lead pairs held 160 different names. One lead performer was in 5 titles at once, another in 4, and two more in 3 each.

The list rows carry only one or two genre tags, and the detail response carries more. For "First Sight of the Rose", the list row had "romance" plus the lead pair. `hongguo/series_detail` returned five tags: romance, urban romance, slow-burn love, good-girl lead and modern setting. Use list rows to count broad genres. For character types and plot tags, call the detail action once per title at $0.001597.

## Do high heat scores go with high ratings and many saves?

Not on this board on this night. At 00:01 SGT, the Spearman rank correlation between heat and rating in the live-action top 100 was 0.029. The sample was 76 rated titles; between heat and saves it was -0.027, with 100 titles. Both values are close to zero, so the heat order tells you nothing about the rating or save order here. This holds for one board at one moment. The sample is small and we did not test other days, so do not read it as a rule.

![Scatter plot of the 76 rated titles in the live-action Hot top 100. Heat score is on the horizontal axis (44 to 63 million), and rating on the vertical axis (7.0 to 9.7). The points form a flat cloud with no slope. The single point at the top right is number 1, First Sight of the Rose, at 62.14 million and 9.4. Note: Spearman 0.029, n = 76, December 6, 2026, 00:01 SGT.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-06-heat-vs-rating-scatter.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The three titles with the most saves were not in the top 20. "Good Rain Knows Its Season" (Hao Yu Zhi Shijie) had 6.474 million saves at number 65. Part 2 of "The Young Lady from the Northeast" had 5.156 million at number 96. Part 5 of "The 18-Year-Old Great-Grandma Arrives" had 4.305 million at number 22. Saves add up over time, but the heat score reflects recent viewing and interaction. Some viewers may save a series and wait until it ends, but we have no data to test that.

For a research or licensing team, keep the three numbers apart. Heat score tells you what people watch now. Rating tells you what viewers thought. Saves tell you how many people plan to watch or want to keep the title. All three come in the same row: `hot_score`, `rating` with `rating_count`, and `bookmark_count`, plus `like_count` and `share_count`. One page gives you all six numbers for 20 titles.

## How much do the New board and the Hot board overlap?

At 00:02 SGT we pulled the New board top 100 (all 5 pages) and compared it with the Hot top 40 from 00:01. Twelve titles were on both lists, and all 12 were in the New top 20. The New board covers only titles added in the last 3 days. Even so, more than half of its top 20 already sat in the site-wide Hot top 40.

| Comparison | Shared titles | Sample |
| --- | --- | --- |
| New top 100 vs Hot top 40 (no category) | 12 | 100 vs 40; all 12 in the New top 20 |
| Hot top 40 titles with a "new" tag | 10 | 40 titles |
| Live-action titles on the New board vs live-action Hot top 100 | 11 of 11 | 11 live-action titles in the New top 100 |
| New live-action top 20 vs live-action Hot top 100 | 19 | 20 titles |
| New live-action top 20 vs live-action Hot top 20 | 6 | 20 vs 20 |
| New animated top 20 vs animated Hot top 20 | 5 | 20 vs 20 |
| New AI top 20 vs AI Hot top 20 | 2 | 20 vs 20 |
| Live-action Hot top 100 titles with a "new" tag | 44 | 100 titles |

For live-action, a new title is almost always a hot title. The New top 100 had only 11 live-action titles, and all 11 were in the live-action Hot top 100. Of the live-action New top 20, 19 were in the live-action Hot top 100 and 6 in its top 20. For AI titles, only 2 of the AI New top 20 reached the AI Hot top 20, and for animated titles 5. One possible reason is that few live-action titles come out, while many AI titles split the audience. Testing that needs New board data from many days.

The New top 100 by format was 58 animated, 31 AI and 11 live-action titles. Number 1 had 71.64 million and number 100 had 45.95 million. The median heat was 47.85 million for live-action, 47.2 million for animated and 46.96 million for AI titles. So the formats start close together and separate later on the Hot board. The top genre tags on the New board were xuanhuan fantasy 25, fantasy 18, period 16, romance 13, urban 7 and family 6. Animated titles fill most of the New board, so its genre mix differs from the live-action Hot board.

[Times Finance](https://www.tfcaijing.com/article/page/5563325a364a536c44314148436b56354d3369666d413d3d) reported on December 4, 2026 that Hongguo added about 500 AI and animated dramas on December 2. On the same day it added only 18 live-action dramas, by the outlet's own count. Our data points the same way: the New top 100 on December 6 had 11 live-action titles. But the New board stops at 100 titles, so you cannot use it to estimate daily releases.

## How do you read the Upcoming board for titles that are not out yet?

The Upcoming board lists titles that are not released yet. At 00:04 SGT all 20 titles on page 1 had `reservation_only` set to true. Each row also carries `subscribe_count` (reservations), `subscribe_count_label` and `expected_release_label`. Hongguo's note says the board sorts by combined anticipation. `metric_label` holds the anticipation value.

| Rank | Title (pinyin, our gloss) | Reservations | Expected release | Anticipation | Format |
| --- | --- | --- | --- | --- | --- |
| 1 | Chixie Ru Song S12 (Armed into the Song Dynasty) | 5,822,000 | December 18 | 21.235M | AI |
| 2 | Wanyao Tulu Zhuan S16 | 5,096,000 | December 19 | 20.487M | Animated |
| 3 | Ta Qi Wo Shenhou Wuren (Nobody Behind Me) | 619,000 | December 31 | 15.458M | AI |
| 4 | Datang Hanxu S7 (The Tang Dynasty Son-in-Law) | 2,741,000 | December 20 | 12.874M | AI |
| 5 | Nü Xiangshi 2 (The Female Fortune Reader 2) | 10,740,000 | December (no day) | 10.359M | Live-action |
| 6 | Jubao Xianpen S18 | 2,388,000 | December 12 | 9.801M | Animated |
| 7 | Shei Rang Zhege Wenmang Xiuxian S8 | 5,154,000 | December 18 | 9.781M | Animated |
| 8 | Zanjia Jianzong Tuanchong Xiaoshimei S7 | 2,672,000 | December 30 | 9.69M | Animated |
| 9 | Juexing Weishen 10 (Awakened False God) | 3,165,000 | December 15 | 9.482M | Animated |
| 10 | Shiba Sui Tai Nainai Jiadao, part 6 | 7,330,000 | February | 9.466M | Live-action |

Rank and reservations do not match. Number 5, "The Female Fortune Reader 2", had 10.74 million reservations, the most in the top 20. Number 1 had 5.822 million, and number 3 had only 619,000 but ranked above number 4 with 2.741 million. Top 20 reservations ranged from 203,000 to 10.74 million, with a median of 2.9555 million and a total of 72.01 million. To find the titles with the most reservations, sort by `subscribe_count` yourself.

![Horizontal bar chart: reservations for the Upcoming top 20 at 00:04 SGT on December 6, 2026, in rank order. Number 5, The Female Fortune Reader 2, has the longest bar at 10.74 million. Number 10 has 7.33 million, number 1 has 5.822 million, and number 15 has the shortest bar at 203,000. Bars are colored by format: 10 orange animated, 8 gray AI and 2 teal live-action. The expected release date is at the right of each bar.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/fig-07-subscribe-count-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

The Upcoming top 20 had 10 animated, 8 AI and 2 live-action titles. Fourteen titles gave a specific December date, and 11 of them were due on or before December 20. The earliest was December 11. Three titles gave December 15, two gave December 16 and two gave December 18. Two said February, and one each said January, "December", "coming soon" and "within 3 days". Sequels dominated: 9 of the top 10 had a season or part number.

A title on the Upcoming board has no episodes yet, so a detail query returns nothing. At 00:39 SGT we sent the ID of Upcoming number 1 to `hongguo/series_detail`. The response had `results: {}` and `billing.reason` `empty_result_refunded`; `charged_usd` was 0 and `refund.status` was succeeded. The Upcoming row already gives the title, cover, tags, reservations, expected release and anticipation. Number 1 had only 757 saves, because saves start after release.

## Does Hongguo short drama data change during the day?

In the 69 minutes we watched, the heat boards did not change. We pulled the live-action Hot board at 00:01, 00:35 and 01:08 SGT on December 6. At 00:01 and 01:08 the top 100 had the same titles, ranks and heat scores, position by position. The top 20 at 00:01 and 00:35 were also identical. The animated and AI Hot top 20 and New page 1 were identical between 00:01 and 01:08 as well. Every board said "updated December 6".

Only the running totals moved. Total saves of the live-action top 100 went from 59,757,757 at 00:01 to 59,798,862 at 01:08, up 41,105. "First Sight of the Rose" went from 1.098 million to 1.102 million saves. On the Upcoming board, top 20 reservations went from 72.01 million to 72.118 million, and the order stayed the same. Season 16 of "The Ten Thousand Demons Codex" gained the most, 12,000.

| Check | 00:01 to 01:08 SGT | Change |
| --- | --- | --- |
| Live-action Hot top 100: titles and ranks | All 100 identical | 0 rank moves |
| Live-action Hot top 100: heat scores | Identical per title | 0 |
| Animated and AI Hot top 20, New page 1 | Identical position by position | 0 |
| Live-action Hot top 100: total saves | 59,757,757 to 59,798,862 | +41,105 |
| Upcoming top 20: total reservations | 72.01M to 72.118M | +108,000, same order |

This result shows only that the heat score and the rank were a fixed snapshot for these 69 minutes. The version marked "updated December 6" just after midnight was still in use at 01:08. It does not show what time Hongguo refreshes the chart, or how many times a day. We have one date and three moments, and no comparison across days.

## What is the Hongguo heat score, and how do you read it?

The number on the Hongguo short drama rankings is a heat score in the field `hot_score`, with its label in `hot_score_label`. The Hot board note says the score combines viewing and interaction, so it is a combined score, not a count. Hongguo does not publish the formula on a public page. According to a Tencent News report of May 1, 2025, a Hongguo notice of April 29, 2025 changed the method. The score went from a 14-day total to a 7-day daily average, and the cap was removed. We did not find the original notice on a Hongguo page.

The Must-Watch note says it ranks titles from 2025 on by peak heat "on the new scale". That timing matches the reported change of April 2025. Hongguo does not say that the two are the same change, so we only record that the dates match. If the report is correct, scores from before and after the change are not comparable. Old rules of thumb, such as "above 4,000 heat is a hit", do not apply now: on December 6, number 100 on the live-action board had 44.44 million.

`hot_score` and its label are usually rounded. The label "62.14 million" is rounded to ten thousand, and `hot_score` is 62,140,000. `hot_score_estimated` is true, which tells you the value comes from a rounded label. For exact values, add `exact=true`.

## How much does exact=true change the numbers?

Very little, but save and like counts get exact last digits. At 00:35:07 and 00:35:19 SGT we pulled page 1 of the live-action Hot board without and with `exact=true`. Without it, save and like counts were rounded for all 20 titles (`*_estimated` true). Share counts were rounded for 40% and rating counts for 5%. With it, these became exact values, and all 20 rows gained an `is_finished` field. Both calls cost $0.008 per page.

| Field | Rounded without exact | Mean relative difference | Max relative difference |
| --- | --- | --- | --- |
| Heat score `hot_score` | Rounded to 10,000 | 0.01% | 0.019% |
| Saves `bookmark_count` | 100% of titles | 0.18% | 0.78% |
| Likes `like_count` | 100% of titles | 0.14% | 1.01% |
| Shares `share_count` | 40% of titles | n/a | n/a |
| Rating count `rating_count` (16 titles) | 5% of titles | 0.22% | 3.47% |
| Finished `is_finished` | Field missing | n/a | Present for all 20 |

For "First Sight of the Rose", the values without `exact` were 62,140,000 heat, 1,100,000 saves, 1,915,000 likes and 30,000 shares. With `exact` they were 62,147,365, 1,100,919, 1,915,123 and 30,019. For a daily rank report you do not need `exact`, but add it for daily changes: rounding hides changes below a few thousand. The search action also takes `exact`. For "rebirth" (the Chinese genre word) at 00:39 SGT, it added `review_count`: 282, 336 and 377 for the first three titles. The query matched 219 titles (`search_total_count`).

```text
{
  "id": "7710503618658454553",
  "url": "https://hongguoduanju.com/detail?series_id=7710503618658454553",
  "title": "初见玫瑰",
  "episode_count": 78,
  "tags": ["爱情", "黄云云 · 王凯沐"],
  "status_tags": ["新剧"],
  "hot_score": 62140000,
  "hot_score_label": "6214万热度",
  "hot_score_estimated": true,
  "rating": 9.4,
  "rating_count": 6802,
  "bookmark_count": 1098000,
  "bookmark_count_estimated": true,
  "like_count": 1911000,
  "share_count": 29000,
  "is_paid": false,
  "metric_label": "6214万热度",
  "board": "hot",
  "category": "real",
  "rank": 1,
  "collected_at": "2026-12-05T16:01:23+00:00"
}
```

This is part of row 1 on page 1 of the live-action Hot board at 00:01:23 SGT on December 6 (`collected_at` is in UTC). We removed the cover URL, the synopsis and some label fields. The title and labels stay in Chinese because the API returns the original text; translate them in your own pipeline. The full page also has `next_page_token`, `pagination.has_more` and `billing.charged_usd` (0.008 for this page).

| Field | What it holds |
| --- | --- |
| `id`, `url` | Title ID and web link; both work as input for `hongguo/series_detail` |
| `title`, `description`, `cover_url` | Original title, synopsis and cover image |
| `episode_count` | Total episodes |
| `tags`, `status_tags` | Format or genre tags, lead pair, and status such as "new" |
| `hot_score`, `hot_score_label` | Heat score and its original label |
| `rating`, `rating_count` | Rating out of 10 and number of raters |
| `bookmark_count`, `like_count`, `share_count` | Saves, likes and shares |
| `is_paid` | Paid title or free title |
| `metric_label`, `board_updated_label`, `rank` | Original text label of the value the board sorts by (heat, rating, anticipation, searches or saves, in Chinese), the board note, and the rank |
| `subscribe_count`, `expected_release_label`, `reservation_only` | Upcoming board only |

![Screenshot: a real hongguo/toplist JSON response in a terminal. Teal boxes mark three places: hot_score 62140000 and its label in row 1, the board_updated_label text, and billing.charged_usd 0.008 at the end of the page. The cover URL and the request ID are masked.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/img-toplist-response.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*The real response for page 1 of the live-action Hot board, December 6, 2026, 00:01 SGT.* [EveryInfra API response](https://everyinfra.com/en/hongguo-api/toplist?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## How do you pull the Hongguo rankings every day with hongguo/toplist?

One request returns one page of one board. Send `POST /api/v1/social` to api.everyinfra.com with `{"platform": "hongguo", "action": "toplist", "params": {"board": "hot"}}`, and you get 20 titles. If the response has `next_page_token`, put it in `params.page_token` of the next request. Each board stops at 5 pages and 100 titles, and page 5 has no `next_page_token`. This is our first request for the live-action Hot board on December 6:

```bash
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "hongguo", "action": "toplist", "params": {"board": "hot", "category": "real"}}'
```

This Python script pulls every board to full depth once a day. It loops over boards and categories and follows `next_page_token` until it is missing. It waits 8 seconds between pages and writes each row to a JSON Lines file named by date. Keep `board_updated_label` and `rank` as they are, because you need them to compare days.

```text
import json, os, time, datetime, requests

API = "https://api.everyinfra.com/api/v1/social"
HEADERS = {"Authorization": f"Bearer {os.environ['EVERYINFRA_API_KEY']}"}
JOBS = [("hot", None), ("hot", "real"), ("hot", "comic"), ("hot", "ai"),
        ("new", None), ("prestige", None), ("subscribe", None),
        ("hot_search", None), ("must_watch", None), ("followed", None)]

day = datetime.date.today().isoformat()
spent = 0.0
with open(f"hongguo-toplist-{day}.jsonl", "w", encoding="utf-8") as out:
    for board, category in JOBS:
        params, pages = {"board": board}, 0
        if category:
            params["category"] = category
        while pages < 5:
            r = requests.post(API, headers=HEADERS, timeout=60,
                              json={"platform": "hongguo", "action": "toplist", "params": params}).json()
            for row in r.get("results", []):
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            spent += r.get("billing", {}).get("charged_usd", 0)
            pages += 1
            token = r.get("next_page_token")
            if not token:
                break
            params["page_token"] = token
            time.sleep(8)
print(f"{day} done, charged ${spent:.3f}")
```

The script runs 10 jobs: seven boards, plus the Hot board once per category. At full depth that is 50 pages and $0.40 a day. To pull each of the seven boards once, remove the three Hot categories from `JOBS`. That gives 35 pages and $0.28. The [Hongguo rankings API](https://everyinfra.com/en/hongguo-api/toplist?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) page and the free catalog list the fields and allowed values. The catalog is `GET /api/v1/social/catalog?platform=hongguo` on api.everyinfra.com. Without a key, the API returns HTTP 401 with the code `missing_key`, and `next_steps` says "Nothing was charged."

Three more actions fill in what the boards leave out. [`hongguo/series_detail`](https://everyinfra.com/en/hongguo-api/series_detail?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) returns one title, and its `url` parameter takes a title ID, a web link or an app share link. At 00:37 and 00:38 SGT we sent the ID and web link of "First Sight of the Rose"; both calls cost $0.001597 and matched. [`hongguo/search`](https://everyinfra.com/en/hongguo-api/search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) searches by keyword, 10 titles per page for $0.016. [`hongguo/search_suggest`](https://everyinfra.com/en/hongguo-api/search_suggest?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) gave 10 suggestions for "rebirth" for $0.001597, and title items carry the ID and heat score. For curl and Python code for all four actions, see our [Hongguo API in Python guide](https://everyinfra.com/en/blog/hongguo-api-python?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

The detail response adds fields that list rows do not have. `cast` lists 13 people for "First Sight of the Rose", each with name, role, performer ID and avatar. Other fields are `review_count` (1,114), `is_finished` (true), `status_label` and `license_no` (the filing number). `rank_labels` says "number 1 on the live-action Hot board" in Chinese. `released_at` is 2026-11-25T16:04:04 UTC, or 00:04 SGT on November 26, so the title reached number 1 in 10 days.

| Detail-only field | Value for "First Sight of the Rose" |
| --- | --- |
| `cast` | 13 people: name, role, performer ID, avatar |
| `review_count` | 1,114 |
| `is_finished` | true |
| `updated_episode_count` | 78 |
| `license_no` | Filing number (2026 pattern) |
| `rank_labels` | Number 1 on the live-action Hot board |
| `released_at` | 2026-11-25T16:04:04 UTC (00:04 SGT, November 26) |

## How do China's filing and AI-label rules show up in Hongguo short drama data?

The filing number field ties to China's release rules. Under NRTA [notice No. 35 of 2024](https://www.nrta.gov.cn/art/2025/2/5/art_113_70148.html), a micro-drama without a license or filing number must not be released. An [NRTA media digest of July 8, 2024](https://www.nrta.gov.cn/art/2024/7/8/art_3731_68157.html) says the notice took effect on June 1. [A digest of February 28, 2025](https://www.nrta.gov.cn/art/2025/2/28/art_3731_70276.html) describes three review tiers. [NRTA Order No. 16](https://www.nrta.gov.cn/art/2026/7/31/art_1588_73827.html), published on July 31, 2026, took effect on September 1, 2026. For "First Sight of the Rose", `license_no` used a 2026 pattern that differs from the 2024 example; we looked at one title only.

For data work, the filing number helps in two ways. First, it removes duplicates: if two seasons or boards show similar names, the number tells you if they are one work. Second, it flags titles without one. The field is only in the detail response, so you call `hongguo/series_detail` once per title.

| Rule | Date | What it says | Where it shows in the data |
| --- | --- | --- | --- |
| Notice No. 35 (2024) | In force June 1, 2024 | No release without a license or filing number | `license_no` in the detail response |
| NRTA Order No. 16 | In force September 1, 2026 | Tiered management of micro-dramas | `license_no` pattern |
| AI content labeling measures | In force September 1, 2025 | AI content must carry a label | `category=ai` titles |
| Draft micro-drama measures, Article 34 | Published June 24, 2026 | AI micro-dramas carry a notice in each episode | `category=ai` titles |
| Copyright pact, Article 5 | Posted November 27, 2026 | Consent and label for another person's face or voice | `cast` (often empty for AI titles) |

The [industry copyright self-discipline pact](https://www.nrta.gov.cn/col/col114/art/2026/art_926fff0003144e06a7d5c4e151558887.html) was posted on November 27, 2026. Its Article 5 says AI work that uses another person's face or voice needs consent and a label. Older rules on deep synthesis, generative AI and the "AI remix" campaign are in the references. A rights holder who watches AI titles should store the title, the cast list (usually empty) and the filing number.

## What do China's December 2026 rules mean for the Hongguo charts?

On December 1, 2026 the NRTA held a meeting on its micro-drama campaign, and its [release](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html) speaks directly about charts. It says 195,000 harmful or vulgar items and 280,000 copycat items were taken down this year. The eight measures include a large cut in five tropes: domineering CEO, rebirth, comeback, sweet romance and time travel. They also limit copycat titles on charts, end "cash for watching" offers by year end and require full human review. The [NRTA home page](https://www.nrta.gov.cn/) listed several micro-drama notices from December 1 and 2. The meeting followed the [campaign of November 6, 2026](https://www.nrta.gov.cn/art/2026/11/6/art_114_74410.html), which targets copycat content in home-screen slots and chart recommendations until the end of December.

![Screenshot of the NRTA release about the December 1, 2026 micro-drama campaign meeting. Teal boxes mark two of the eight measures. One limits copycat titles on charts, and one cuts the share of the five named tropes.](https://everyinfra.com/articles/hongguo-short-drama-ranking-data/img-nrta-1201-notice.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*The NRTA release of December 1, 2026 names the number of copycat titles on charts.* [National Radio and Television Administration](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html)

English-language and Chinese media covered the campaign on December 2 and 3. [The Guardian](https://www.theguardian.com/world/2026/dec/03/china-clampdown-vulgar-ai-slop-microdramas) reported on December 3 that China is cracking down on vulgar and repetitive AI micro-dramas. [Caixin](https://companies.caixin.com/m/2026-12-02/102510741.html) reported on December 2 on full human review. The other reports are in the references.

For anyone who tracks the charts, the genre mix will now change by rule. Our December 6 numbers are a starting point: 43 romance titles in the live-action top 100, and 219 matches for "rebirth". In early December, [Jiemian](https://www.jiemian.com/article/15411328.html) reported its own observation that many CEO, rebirth and comeback titles were gone from users' saved lists. A daily pull of the charts and of search results shows how these tropes move. That needs data from many days.

| Date | Event | What it means for chart data |
| --- | --- | --- |
| November 6, 2026 | NRTA campaign, November 1 to end of December, against copycat content in home-screen and chart slots | The charts are a direct target; their make-up may change in these two months |
| November 27, 2026 | Copyright self-discipline pact: AI use of another person's face or voice needs consent and a label | Rights holders who track AI titles should store title, filing number and format |
| December 1, 2026 | NRTA meeting: cut the share of five tropes, limit copycat titles on charts | Count rebirth and sweet-romance titles on each board every day |
| December 1, 2026 | Fourth batch of supported micro-drama projects published; objections until December 7 | After release, follow these titles on the charts |
| December 4, 2026 | Times Finance: about 500 AI and animated titles and 18 live-action titles added on December 2 (outlet's count) | The New board format mix is a side check, not a release count |
| December 4, 2026 | Douyin short-drama copyright center opens an AI drama contest, entries December 1 to February 28 | Watch AI titles on the New and Upcoming boards in this period |

The other side of policy is support. At the NRTA [micro-drama forum on November 5, 2026](https://www.nrta.gov.cn/art/2026/11/5/art_112_74408.html), Deputy Director He Biao said the regulator will keep supporting live-action dramas. Notice [No. 275 of November 9](https://www.nrta.gov.cn/art/2026/11/9/art_113_74431.html) listed 13 projects in the third support batch. Notice [No. 287 of December 1](https://www.nrta.gov.cn/col/col113/art/2026/art_b1659f4e8f2347e880fc249da916d931.html) listed 10 in the fourth batch. Notice [No. 288](https://www.nrta.gov.cn/col/col113/art/2026/art_9523b374d2cd41719e8ffe4db2cad7b2.html) named 42 outstanding programs for the third quarter, including one micro-drama. With these lists, `hongguo/search` finds each title by name and returns its heat score and rating.

On scale, a [speech posted by the NRTA on April 23, 2026](https://www.nrta.gov.cn/art/2026/4/23/art_3731_73131.html) said micro-drama users were close to 700 million. It put related companies at more than 100,000. The NRTA's [international contest notice of September 30, 2026](https://www.nrta.gov.cn/art/2026/9/30/art_113_74164.html) says entries shown in China need a license or filing number. Older notices, a Peking University report and provincial plans are in the references.

Three items concern Hongguo directly. An [NRTA media digest of March 26, 2026](https://www.nrta.gov.cn/art/2026/3/26/art_3731_72968.html) says AI animated dramas entered review at the end of 2025. It also says that in February 2026 Hongguo capped daily uploads at 30 titles per account. The Douyin short-drama copyright center runs an AI drama contest from December 1, 2026 to February 28, 2027. [Lmtw reported](https://lmtw.com/mzw/content/detail/id/260726) a prize pool of 5.2 million yuan, and [Woshipm listed](https://www.woshipm.com/ai/6505030.html) the seven genres the contest named. To find contest titles, pull the New and Upcoming boards with `category=ai`.

## How can you use the charts for licensing, marketing and release planning?

Each use maps to a set of boards. Genre scouting and paid promotion use the New and Trending Search boards. Rights holders and production teams who watch similar titles use the Hot board by category plus the detail action. Release planning uses the Upcoming board.

### Genre scouting and paid promotion: New and Trending Search

On December 6, 12 of the New top 20 were already in the site-wide Hot top 40. Also, 19 of the live-action New top 20 were in the live-action Hot top 100. So you can pick live-action titles within three days of release. Only 2 of the AI New top 20 reached the AI Hot top 20, so watch AI titles for a few days before you spend. Number 1 on Trending Search was an AI title, "A Northeastern Wife Warms Hearts", with 258,000 searches but only 46.55 million heat. A title with high searches and low heat is a candidate that may grow next.

| Trending Search rank | Title (pinyin) | Format | Searches (`metric_label`) | `hot_score` | Rating |
| --- | --- | --- | --- | --- | --- |
| 1 | Dongbei Xifu Nuan Renxin | AI | 258,000 | 46.55M | none yet |
| 2 | Zaihun Guanxi | Live-action | 171,000 | 56.67M | none yet |
| 3 | Manji Chuling Shen Zhigeng | Animated | 167,000 | 46.10M | none yet |
| 4 | Shekong Wuge Bei Zhiyu Le | AI | 151,000 | 49.41M | 8.7 |
| 5 | Xu Ni Xiangyang | Live-action | 145,000 | 58.20M | 9.0 |

For genre scouting, count tags. On December 6 the live-action top 100 had 43 romance titles. The New top 100 had 25 xuanhuan titles, and the Upcoming top 20 had 5 xianxia titles. After the December 1 rules, a daily count of rebirth and sweet-romance tags on each board is the table a scouting team needs. `hongguo/search_suggest` adds what users type: the first two suggestions for "rebirth" were two rebirth story phrases.

### Rights holders and production teams: watch heat, rating and saves of similar titles

A rights holder or production team watches titles in the same format and release window. Pull the Hot board by `category` every day, keep the `id` of each title, and compare `hot_score`, `rating`, `bookmark_count` and rank. On December 6 the live-action top 3 were "First Sight of the Rose" (62.14 million), "Xu Ni Xiangyang" (58.2 million) and "Remarriage" (56.67 million). The AI top 3 were "Tuanchong Mengbao" (58.71 million), "Baoyu Song Jiuming Xinzang" (57.82 million) and "Nova: Xinxing" (56.47 million). "Nova: Xinxing" had 4.865 million saves, against 544,000 and 592,000 for the other two. Titles in one format and heat range can differ by more than 8 times in saves.

Heat and saves had a rank correlation of only -0.027, so record all three numbers. For daily changes, add `exact=true`, because rounded saves stop at the thousands. "First Sight of the Rose" went from 1.098 to 1.102 million saves in 69 minutes, but a change of a few thousand would not show. You can also read the leads of a similar title from `cast` and store its `license_no`.

### Release planning: see upcoming titles two weeks ahead

The Upcoming board lists titles before release. On December 6, 11 of its top 20 were due on or before December 20. By reservations, the top three were "The Female Fortune Reader 2" (10.74 million), part 6 of "The 18-Year-Old Great-Grandma Arrives" (7.33 million) and season 12 of "Armed into the Song Dynasty" (5.822 million). By rank, number 1 was "Armed into the Song Dynasty". Rank is Hongguo's combined anticipation, and reservations count users who pressed "reserve". A distributor can group by `expected_release_label`: 3 titles on December 15, 2 on December 16 and 2 on December 18.

## How much does it cost to pull Hongguo short drama rankings every day?

`hongguo/toplist` costs $0.008 per page of 20 titles. Each of our 39 chart pages on December 6 cost $0.008, for $0.312 in total. The table uses that price, with one pull per day for 30 days. The heat boards did not change in our 69-minute window, so one pull per day is an assumption. We did not test what time the boards refresh.

| Plan | Pages per day | Per day | 30 days |
| --- | --- | --- | --- |
| All 7 boards, 5 pages each (top 100) | 7 × 5 = 35 | $0.28 | $8.40 |
| Hot and New, each format, 5 pages each | 2 × 3 × 5 = 30 | $0.24 | $7.20 |
| Hot and New, each format, page 1 only (top 20) | 2 × 3 × 1 = 6 | $0.048 | $1.44 |
| Live-action Hot top 100 only | 5 | $0.04 | $1.20 |
| Upcoming page 1 only | 1 | $0.008 | $0.24 |

Take an overseas licensing team that tracks live-action and AI titles. It pulls page 1 of Hot and New for those two formats (4 pages, $0.032). It then calls the detail action for 20 new titles (20 × $0.001597, about $0.032). That is about $0.064 a day, or about $1.92 for 30 days.

A rights holder who watches 10 titles can pull one Hot category to 100 (5 pages, $0.04) and call details for 10 ($0.016). That is $0.056 a day, or $1.68 for 30 days. Search is extra: 20 genre keywords at one page each cost $0.32 a day, or $9.60 for 30 days. Empty results are free: an unreleased title or a search with no match returns nothing, and `charged_usd` is 0.

These figures use standard catalog list pricing (single top-ups from `$100` to `$5,000` grant `+$10` to `+$1,500` in non-expiring bonus balance); the [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication) is the reference. Our own live calls cost $0.3581, including 39 chart pages for $0.312 and 2 search pages for $0.032. Two detail calls cost $0.0032, one suggestion call $0.0016 and two YouTube research calls $0.0013. We also sent four deliberate test requests. The 401 and the two 422s were free, and the one with a `limit` parameter returned a page for $0.008. One 422 from a wrong parameter name and 3 empty results were also free.

## What can't you get from Hongguo short drama data?

Plan around four gaps. First, `hot_score` is a combined score, not a count, so do not use it as one. Second, there is no star chart and no "million" chart: `board` accepts only the seven values above. Third, list rows have no cast: `cast` comes only from `hongguo/series_detail`, and it is usually empty for animated and AI titles. Fourth, each board stops at 100 titles: for titles below number 100, use `hongguo/search` with a keyword.

The second set of actions is not live yet. Whole-series reviews, episode comments, episode lists, cast profiles, browse by category, the release calendar and related titles will come later. For now, `review_count` gives the number of reviews, and the performer IDs in `cast` let you keep a cast list. We did not test what time the heat boards refresh, and we have no data across days. Every "did it change" result here covers only 00:01 to 01:08 SGT on December 6, 2026.

## FAQ

### Is there an English version of the Hongguo rankings?

Hongguo's chart pages are in Chinese, and we found no official English chart page. The API returns the original Chinese titles and labels as JSON. You can translate them in your own tool and keep one snapshot per day. Source: Google suggestions "hongguo short drama website english" and "hongguo rankings", read on December 5, 2026; a Reddit thread in r/CShortHaven where readers copy the Hot list by hand.

### Who is number 1 on the Hongguo short drama chart?

It depends on the board and the format. At 00:01 SGT on December 6, 2026, number 1 on the mixed Hot board was "The Ten Thousand Demons Codex", season 15 (73.71 million). Number 1 live-action was "First Sight of the Rose" (62.14 million), and number 1 AI was "Tuanchong Mengbao" (58.71 million). Number 1 on Prestige was "Jiali Jiawai" (9.9), and number 1 on Most Saved was "Hao Yige Guaiguainü" (18.974 million saves). Source: Google suggestion "hongguo ranking in the world", read on December 5, 2026.

### What does the Hongguo heat score tell you?

It tells you how much a title is watched and discussed right now. The API gives a heat score (`hot_score`) that combines viewing and interaction; it is not a count. For quality and total audience, add rating, saves, likes, shares and review count. Source: the Hot board note in `board_updated_label`, pulled on December 6, 2026.

### How is the Hongguo heat score calculated?

Hongguo has not published a formula. The Hot board note says it combines viewing and interaction. According to a Tencent News report of May 1, 2025, a chart notice of April 29, 2025 changed the method. The score became a 7-day daily average, and the cap was removed. Source: Tencent News and ifeng reports on that notice, read on December 5, 2026.

### Will the December 2026 rules change the Hongguo charts?

Very likely, but only daily data will show how much. The NRTA measures of December 1, 2026 limit copycat titles on charts and cut the share of five tropes, including rebirth. On December 6, romance had 43 of the live-action top 100, and a "rebirth" search still matched 219 titles. Source: a Zhihu question on Hongguo after the December rules, from December 1, 2026; Times Finance on December 4 and Jiemian in early December.

## Get started

1. Follow the [quickstart](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart) to sign up. Create a key and add funds.
1. Put the key in `EVERYINFRA_API_KEY`. Open the free catalog (`GET /api/v1/social/catalog?platform=hongguo`).
1. Run the curl command for page 1 of the live-action Hot board. Check 20 rows and `billing.charged_usd` (0.008).
1. Schedule the Python script. First pull page 1 of the Hot board every few hours to find the refresh time.
1. Call `hongguo/series_detail` for new titles to get cast and filing number. Use `hongguo/search` for titles below number 100.

The parameters and examples are on the [Hongguo rankings API](https://everyinfra.com/en/hongguo-api/toplist?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) page, and all four actions are on the [Hongguo API](https://everyinfra.com/en/hongguo-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) page. The catalog is also in the [API market](https://everyinfra.com/en/market?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). If a request returns 422, see [how to fix a 422 for a wrong parameter](https://everyinfra.com/en/blog/missing-param-422-error?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). For other Chinese short-video platforms, see the [Douyin API in Python](https://everyinfra.com/en/blog/douyin-api-python?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and [Kuaishou API in Python](https://everyinfra.com/en/blog/kuaishou-api-python?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) guides. The [Douyin API](https://everyinfra.com/en/douyin-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and [Kuaishou API](https://everyinfra.com/en/kuaishou-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) pages have the platform actions.

Verification note: we checked the policy facts against the original NRTA and Cyberspace Administration of China pages. We also checked the national standards portal, the Beijing and Hubei government sites and the news reports below. Every Hongguo number comes from the raw responses of our 54 live calls on December 6, 2026, 00:00 to 01:10 SGT. We drafted this article with AI help, and we checked it against those responses.

## References

1. NRTA holds meeting on the micro-drama campaign (in Chinese), National Radio and Television Administration, 2026-12-01, https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html
1. New campaign against vulgar and copycat micro-dramas (in Chinese), NRTA, 2026-11-06, https://www.nrta.gov.cn/art/2026/11/6/art_114_74410.html
1. NRTA home page, notices section (in Chinese), NRTA, read 2026-12-05, https://www.nrta.gov.cn/
1. Bulletin on improper distribution of online audiovisual content (in Chinese), NRTA, 2026-11-28, https://www.nrta.gov.cn/col/col114/art/2026/art_ffde1ff68d7d48038fd4838b3b7baba5.html
1. Online audiovisual copyright self-discipline pact (in Chinese), NRTA, 2026-11-27, https://www.nrta.gov.cn/col/col114/art/2026/art_926fff0003144e06a7d5c4e151558887.html
1. Micro-drama forum, remarks by He Biao (in Chinese), NRTA, 2026-11-05, https://www.nrta.gov.cn/art/2026/11/5/art_112_74408.html
1. Notice No. 275 (2026): third batch of supported micro-drama projects (in Chinese), NRTA, 2026-11-09, https://www.nrta.gov.cn/art/2026/11/9/art_113_74431.html
1. Notice No. 287 (2026): fourth batch of supported works (in Chinese), NRTA, 2026-12-01, https://www.nrta.gov.cn/col/col113/art/2026/art_b1659f4e8f2347e880fc249da916d931.html
1. Notice No. 288 (2026): outstanding online programs, Q3 2026 (in Chinese), NRTA, 2026-12-01, https://www.nrta.gov.cn/col/col113/art/2026/art_9523b374d2cd41719e8ffe4db2cad7b2.html
1. NRTA Order No. 16: Measures for the Development and Management of Micro-dramas (in Chinese), NRTA, 2026-07-31, https://www.nrta.gov.cn/art/2026/7/31/art_1588_73827.html
1. Draft Measures for the Development and Management of Micro-dramas (in Chinese), NRTA, 2026-06-24, https://www.nrta.gov.cn/art/2026/6/24/art_113_73514.html
1. Notice No. 35 (2024) on tiered micro-drama review (in Chinese), NRTA, issued 2024-02-05, posted 2025-02-05, https://www.nrta.gov.cn/art/2025/2/5/art_113_70148.html
1. Media digest: three review tiers for micro-dramas (in Chinese), NRTA, 2025-02-28, https://www.nrta.gov.cn/art/2025/2/28/art_3731_70276.html
1. Media digest: Notice No. 35 in force from June 1 (in Chinese), NRTA, 2024-07-08, https://www.nrta.gov.cn/art/2024/7/8/art_3731_68157.html
1. Implementation plan for the quality micro-drama program (in Chinese), NRTA, 2026-05-26, https://www.nrta.gov.cn/art/2026/5/26/art_113_73378.html
1. Notice No. 1 (2025): Micro-drama Plus plan (in Chinese), NRTA, 2025-01-04, https://www.nrta.gov.cn/art/2025/1/4/art_113_69936.html
1. Notice No. 345 (2022) on online micro-drama management (in Chinese), NRTA, 2022-12-27, https://www.nrta.gov.cn/art/2022/12/27/art_113_63062.html
1. Media digest: AI animated dramas under review, Hongguo upload cap (in Chinese), NRTA, 2026-03-26, https://www.nrta.gov.cn/art/2026/3/26/art_3731_72968.html
1. Campaign against AI remix videos (in Chinese), NRTA, 2025-12-31, https://www.nrta.gov.cn/art/2025/12/31/art_114_72205.html
1. 13th China Online Audiovisual Conference: nearly 700 million micro-drama users (in Chinese), NRTA, 2026-04-23, https://www.nrta.gov.cn/art/2026/4/23/art_3731_73131.html
1. 13th China Online Audiovisual Conference opens (in Chinese), NRTA, 2026-04-15, https://www.nrta.gov.cn/art/2026/4/15/art_112_73087.html
1. Notice No. 245 (2026): international micro-drama contest (in Chinese), NRTA, 2026-09-30, https://www.nrta.gov.cn/art/2026/9/30/art_113_74164.html
1. 2026 quarterly and annual program awards (in Chinese), NRTA, 2026-06-23, https://www.nrta.gov.cn/art/2026/6/23/art_113_73502.html
1. Measures for Labeling AI-Generated Synthetic Content (in Chinese), Cyberspace Administration of China, 2025-03-14, https://www.cac.gov.cn/2025-03/14/c_1743654685899683.htm
1. Provisions on Deep Synthesis in Internet Information Services (in Chinese), Cyberspace Administration of China, 2022-12-11, https://www.cac.gov.cn/2022-12/11/c_1672221949354811.htm
1. Regulations on the Online Protection of Minors, State Council Order No. 766 (in Chinese), Cyberspace Administration of China, 2023-10-24, https://www.cac.gov.cn/2023-10/24/c_1699806932316206.htm
1. Interim Measures for Generative AI Services (in Chinese), Cyberspace Administration of China, 2023-07-13, https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
1. GB 45438-2025, labeling method for AI-generated synthetic content (in Chinese), national standards portal, 2025-09-01, https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F32EA2A561F1886CD8D606513512D547
1. Beijing policy on online audiovisual development (in Chinese), Beijing Municipal Government, 2026-09-21, https://www.beijing.gov.cn/zhengce/zhengcefagui/202609/t20260921_4874115.html
1. Hubei three-year micro-drama action plan 2026 to 2028 (in Chinese), Hubei Radio and Television Bureau, 2026-06-24, https://gdj.hubei.gov.cn/zfxxgk/zc/gfxwj/202606/t20260624_5964248.shtml
1. 2025 China micro-drama industry and employment report (in Chinese), National School of Development, Peking University, 2026-02-03, https://www.nsd.pku.edu.cn/docs/2026-02/48accc85b74f4939b8f4c4b612e610ec.pdf
1. Measures for Labeling AI-Generated Synthetic Content, republished (in Chinese), National Press and Publication Administration, 2026-06-09, https://press.nppa.gov.cn/zcfg/202606/t20260609_993253.html
1. Explanation of the minors protection regulations, republished (in Chinese), Ministry of Education, 2023-10-24, https://www.moe.gov.cn/jyb_xwfb/s6052/moe_838/202310/t20231025_1087329.html
1. NRTA launches micro-drama campaign (in Chinese), The Paper, 2026-12-02, https://www.thepaper.cn/newsDetail_forward_34606988
1. NRTA pushes full human review of micro-dramas (in Chinese), Caixin, 2026-12-02, https://companies.caixin.com/m/2026-12-02/102510741.html
1. Hongguo adds about 500 AI and animated dramas in a day (in Chinese), Times Finance, 2026-12-04, https://www.tfcaijing.com/article/page/5563325a364a536c44314148436b56354d3369666d413d3d
1. New short-drama rules cut the share of rebirth titles (in Chinese), 21st Century Business Herald, 2026-12-03, https://www.21jingji.com/article/20261203/herald/6ce89c0e6331afe1aaceda6878784dbe.html
1. China clamps down on vulgar and homogeneous AI microdramas, The Guardian, 2026-12-03, https://www.theguardian.com/world/2026/dec/03/china-clampdown-vulgar-ai-slop-microdramas
1. China cracks down on microdrama tropes as industry booms, BBC, 2026-12-03, https://www.bbc.com/news/articles/cr5y1v37jnz0o
1. China tells platforms to rein in vulgar and repetitive microdramas, South China Morning Post, 2026-12-02, https://www.scmp.com/economy/china-economy/article/3376556/china-tells-platforms-rein-vulgar-and-repetitive-microdramas-algorithmic-addiction
1. China tightens micro-drama oversight, Global Times, 2026-12-03, https://www.globaltimes.cn/page/202612/1375491.shtml
1. China steps up micro-drama oversight (in Chinese), Lianhe Zaobao, 2026-12-02, https://www.zaobao.com.sg/news/china/story20261202-10091207
1. NRTA campaign and Hongguo time-management features (in Chinese), Beijing News, 2026-12-02, https://www.bjnews.com.cn/detail/1796192691129290.html
1. Douyin short-drama copyright center AI drama contest (in Chinese), Lmtw, 2026-12-04, https://lmtw.com/mzw/content/detail/id/260726
1. Business Headlines No. 154: CEO and rebirth titles gone from saved lists, by Jiemian's observation (in Chinese), Jiemian, 2026-12-04 (date of page images), https://www.jiemian.com/article/15411328.html
1. China to step up regulation on micro-dramas, China Daily Asia, 2026-12-02, https://www.chinadailyasia.com/article/643600
1. Investment watch: NRTA micro-drama campaign (in Chinese), Cailian Press, 2026-12-02, https://www.cls.cn/detail/2550236
1. Hongguo AI drama contest names seven genres (in Chinese), Woshipm, 2026-12-03, https://www.woshipm.com/ai/6505030.html

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Hongguo Short Drama Rankings: How to Pull the 7 Charts Every Day](https://everyinfra.com/en/blog/hongguo-short-drama-ranking-data). This article was written with AI assistance; numbers come from direct API runs and cited vendor references.*

Next step: Explore live payloads and USD rates on [API Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart) or jump straight to the [EveryInfra Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).