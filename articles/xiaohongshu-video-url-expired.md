---
title: "Xiaohongshu Video URLs Expired: sign, t & HEAD Fixes"
slug: xiaohongshu-video-url-expired
canonical_url: https://everyinfra.com/en/blog/xiaohongshu-video-url-expired
hashnode_url: https://everyinfra.hashnode.dev/xiaohongshu-video-url-expired
synced_at: 2026-12-22T00:14:15+08:00
---

Three distinct root causes trigger expired-looking RedNote (`xiaohongshu`) MP4 failures: a rotated CDN host path, a CDN rejecting `HEAD` while streaming `GET`, or an expired `sign`/`t` query pair. EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD with $0/mo subscription. Every diagnostic probe below ran at `$0.005556` per valid resolution on [EveryInfra Xiaohongshu Video API](https://everyinfra.com/en/xiaohongshu-api/video?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) (zero charge on `$0` `422` parameter errors).

When a Xiaohongshu (RedNote) video URL "expires", the causes that you can fix are a changed URL, a false HEAD 404, or an old URL. EveryInfra is the API in this article, and we build and run it as the most stable Xiaohongshu (RedNote) API. On December 14, 2026, we got three mp4 URLs from `xiaohongshu/video`. Each unchanged URL returned 206 from 13 minutes 37 seconds to 18 minutes 53 seconds after we got it. Changing any signed parameter returned 403 every time. All response bodies below come from 9 API calls and 36 CDN requests between 00:36 and 00:55 Singapore time (SGT).

The [Xiaohongshu API page](https://everyinfra.com/xiaohongshu-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) lists every capability, and the [video detail endpoint page](https://everyinfra.com/xiaohongshu-api/video?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) shows the parameters. Note detail errors and the `xsec_token` question are in our article on [Xiaohongshu note detail errors](https://everyinfra.com/blog/xiaohongshu-note-detail-xsec-token?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). Short comment lists are in the article on [Xiaohongshu comment read errors](https://everyinfra.com/blog/xiaohongshu-comments-read-failed?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). This article covers one problem: a video URL that you already have, but that does not open.

1. At 00:36:42 SGT we searched one keyword (a Chinese phrase for "coffee shop visit video") with `xiaohongshu/search`. One page returned 20 notes, and 18 of them had `is_video` set to `true`. Charge: $0.005556.
1. From 00:36:55 to 00:42:11 SGT we sent the full links of three video notes to `xiaohongshu/video`. All three calls returned HTTP 200 with mp4 URLs for videos of 120, 183 and 13 seconds. Each call cost $0.005556.
1. From 00:42:55 to 00:55:48 SGT we sent three rounds of GET requests with `Range: bytes=0-1023` to each URL. All 9 returned 206 with `video/mp4`. One of the 9 HEAD requests that we sent at the same time returned 404.
1. From 00:54:05 to 00:54:12 SGT we sent each URL in six forms. The 6 unchanged requests (with and without a Referer) returned 206. The 12 requests with a changed `sign` or a removed parameter returned 403.
1. At 00:42:41 and 00:42:48 SGT we sent an extra parameter and an empty `params` on purpose. We got `unknown_param` and `missing_param`, two kinds of 422, and neither call was charged.

> **Key takeaways**
>
> - On December 14, 2026, three video URLs returned 206 on all 9 unchanged GET requests, up to 18 minutes 53 seconds later. Xiaohongshu publishes no valid duration.
> - Both `sign` and `t` at the end of the URL must stay unchanged. All 12 requests with an altered or missing parameter returned 403.
> - A HEAD check can mislead: HEAD returned 404 while GET returned 206 in the same second. Check with a `Range` GET instead.
> - Read as hexadecimal Unix seconds, `t` falls 84 hours after the request (within 3 seconds). This is a numeric pattern, not a confirmed expiry time.
> - One video URL costs $0.005556, and a 422 costs $0. URLs for 200 videos a day for 30 days are 6,000 calls, or $33.33.

![Isometric illustration: a ticket machine on the left pushes a long ticket out of its side, with two round holes at the end. The ticket runs through a ticket gate in the middle, and a teal lamp glows on top of the far post. Behind the gate stands a video store with a teal light strip above its door. Two short tickets that the gate stopped lie on the floor in front of it, and one of them has only one hole. No text in the image.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-01-iso-signed-address.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## Why does a Xiaohongshu video URL stop working?

From our 3 URLs and 36 CDN requests on December 14, 2026, fixable failures fall into three groups. These are a changed URL, a false health check, or an old URL. We reproduced the first two groups in our data. The third group did not occur in our 18-minute-53-second window, so we rely on the catalog text and user reports. In all three groups the API already returned HTTP 200 and a complete URL, and the issue happened afterward. Start each check with one question: is your URL identical to the string the API returned?

| Cause | How you recognize it | Fix | Evidence from December 14, 2026 |
| --- | --- | --- | --- |
| The URL changed | The CDN returns 403 with a 207-byte `text/html` body or an empty body | Store the full string as is and compare it before use | All 12 changed requests returned 403 |
| False HEAD result | HEAD returns 404 while a GET at the same time returns 206 | Check with a GET that has a `Range` header | URL 1 at 00:42:55 SGT |
| The URL is too old | The unchanged URL worked before and returns 403 later | Get the URL just before the download, or call `xiaohongshu/video` again after a 403 | Did not occur within 18 minutes 53 seconds |

Two more cases are outside the table, and you must rule them out too. First, the note itself may no longer be visible because the author deleted it, made it private, or the platform hid it. Read the note once with `xiaohongshu/note`. The catalog says this returns an empty result with `empty_reason` set to `note_unavailable`, charged as one call.

Second, the API request itself may be wrong, such as a typo in `url` or an extra parameter. The API returns 422 before fetching any URL, and the body says "Nothing was charged." Fix the request using the `param` and `allowed` fields in that response.

If your logs only say "video download failed", add three fields first. Record the CDN status code, the response body length, and the request time. Without these three items you cannot tell the three causes apart, because they look the same from the outside.

## What does a Xiaohongshu video URL look like, and what are sign and t?

The `video_url` that `xiaohongshu/video` returns is a complete https URL. It has a host name, a path and two query parameters. All three URLs that we got on December 14, 2026 had the same shape. The host was `sns-video-v27.xhscdn.com` or `sns-video-v14.xhscdn.com`. The path was `/stream/1/110/259/<file name>_259.mp4`. After the question mark came `sign=<32 hex characters>&t=<8 hex characters>`.

[RFC 3986, section 3.4](https://www.rfc-editor.org/rfc/rfc3986.html#section-3.4) defines the part after the question mark and before any hash sign as the query. The path and the query together identify the resource that the server gets. For the CDN, a `sign` with one different character is a different request.

| Video | Received (SGT) | Length | File size (`Content-Range` total) | Host | `t` | `t` as time (SGT) | Later than the request by |
| --- | --- | --- | --- | --- | --- | --- | --- |
| URL 1 | 00:36:55 | 120 s | 18,270,251 bytes | sns-video-v27 | `6b2366ea` | Dec 17, 12:36:58 | 84 h 0 min 3 s |
| URL 2 | 00:41:28 | 183 s | 34,949,988 bytes | sns-video-v14 | `6b2367fa` | Dec 17, 12:41:30 | 84 h 0 min 2 s |
| URL 3 | 00:42:11 | 13 s | 1,224,832 bytes | sns-video-v14 | `6b236826` | Dec 17, 12:42:14 | 84 h 0 min 3 s |

The conversion of `t` is simple. Read the 8 hexadecimal characters as an integer with Python's [`int(x, 16)`](https://docs.python.org/3/library/functions.html#int) or JavaScript's [`parseInt(x, 16)`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt). Then give the number to [`datetime.fromtimestamp`](https://docs.python.org/3/library/datetime.html#datetime.datetime.fromtimestamp) or to a JavaScript [`Date`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) as Unix seconds. All three values fall on December 17, 2026, around noon SGT. Each value is 84 hours after its own request, with a difference of 3 seconds or less.

Three points that line up this closely show a fixed relation between `t` and the moment the URL was made. But this is only a pattern in the numbers. Xiaohongshu does not publish what `t` means, and we did not wait until December 17 to see if the URLs return 403 after that time.

```text
# December 14, 2026: decode t from URL 1 (sign shortened)
from datetime import datetime, timezone, timedelta
from urllib.parse import urlsplit, parse_qs

url = "https://sns-video-v27.xhscdn.com/stream/1/110/259/01ea…_259.mp4?sign=2ccc…8def&t=6b2366ea"
t_hex = parse_qs(urlsplit(url).query)["t"][0]
sgt = timezone(timedelta(hours=8))
print(int(t_hex, 16))                                   # 1797482218
print(datetime.fromtimestamp(int(t_hex, 16), sgt))      # 2026-12-17 12:36:58+08:00
```

The same set of live calls has a counterexample, which shows that `t` is not always a future time. At 00:42:22 SGT we read note 3 with `xiaohongshu/note`. Its cover image URL (hosted on `sns-i11.rednotecdn.com`, not `xhscdn.com`) also had `sign` and `t`. Its `t` was `6b1ecaf9`, or 00:42:33 SGT, only 11 seconds after the request.

The parameter name is the same, but the offset is 84 hours different. Thus the rule for `t` differs across resource types. Treat `video_url` as an opaque string. Keep it whole, record when you got it, and check it with one GET before use.

The three notes were posted almost 8 months apart. Note 2 was posted on April 3, 2026, note 1 on August 31, 2026, and note 3 on November 27, 2026 (UTC, from `posted_at`). Yet `t` in all three URLs fell 84 hours after our request, unrelated to note age.

This matters for troubleshooting. A video URL for an old note is fresh if you fetched it a minute ago. A URL for yesterday's note is old if you fetched it three days ago. Only your fetch time shows URL age, so store `fetched_at` with the URL instead of relying on the post date.

![Bar chart of how much later than its request time the t value of each video URL is, when read as a hexadecimal Unix time. URL 1: 84 h 0 min 3 s. URL 2: 84 h 0 min 2 s. URL 3: 84 h 0 min 3 s. The three bars are almost the same length. A very short teal bar shows the cover image URL from a note call in the same set: its t is only 11 seconds after the request. Source: EveryInfra live calls, December 14, 2026, 00:36 to 00:42 SGT.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-05-t-offset-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## Does an unchanged URL still work after 10 or 15 minutes?

Yes, at least for the 18 minutes 53 seconds that we watched. From 00:42:55 SGT we sent three rounds of requests to each of the three URLs. Each request had `Range: bytes=0-1023` and asked only for the first 1,024 bytes. All 9 returned 206 with `Content-Type: video/mp4`, and the total length in `Content-Range` did not change.

[RFC 9110, section 15.3.7](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.7) says that 206 means the server is successfully fulfilling a range request and sends only part of the representation. The [MDN page on 206](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206) also lists it as the success response to a range request. So a 206 tells you that the URL works and the file is there. You do not have to download a large video to know this.

| Request (SGT) | Video | Time since we got the URL | GET with Range | `Content-Range` |
| --- | --- | --- | --- | --- |
| 00:42:55 | URL 1 | 6 min 0 s | 206 `video/mp4` | bytes 0-1023/18270251 |
| 00:42:56 | URL 2 | 1 min 28 s | 206 `video/mp4` | bytes 0-1023/34949988 |
| 00:42:56 | URL 3 | 45 s | 206 `video/mp4` | bytes 0-1023/1224832 |
| 00:53:56 | URL 1 | 17 min 1 s | 206 `video/mp4` | bytes 0-1023/18270251 |
| 00:53:57 | URL 2 | 12 min 29 s | 206 `video/mp4` | bytes 0-1023/34949988 |
| 00:53:57 | URL 3 | 11 min 46 s | 206 `video/mp4` | bytes 0-1023/1224832 |
| 00:55:48 | URL 1 | 18 min 53 s | 206 `video/mp4` | bytes 0-1023/18270251 |
| 00:55:48 | URL 2 | 14 min 20 s | 206 `video/mp4` | bytes 0-1023/34949988 |
| 00:55:48 | URL 3 | 13 min 37 s | 206 `video/mp4` | bytes 0-1023/1224832 |

The number after the slash in `Content-Range` is the complete length of the file. [RFC 9110, section 14.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.4) calls it the complete-length, and the [MDN page on Content-Range](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range) has the same example. This number is useful for downloads. Store it when you get the 206. When the download is complete, compare it with the size of the local file. If the two numbers are different, the download stopped early, and you know this before anyone tries to play the file.

In our three rounds the number did not change. URL 1 was 18,270,251 bytes (about 17.4 MiB). URL 2 was 34,949,988 bytes (about 33.3 MiB). URL 3 was 1,224,832 bytes (about 1.17 MiB).

A check costs almost nothing. The 9 GET requests received 9,216 bytes in total. A full download of the three files is 54,445,071 bytes, about 5,900 times more. In a batch job, a check before download adds almost no traffic. It also catches 403 URLs before you spend time downloading. The check goes straight to the CDN host, not our API, so it incurs no API charge.

First, we watched for 18 minutes 53 seconds at most, and we did not test hours or days later. Second, all requests came from one network exit in Singapore. A different region or network can give different results. Third, the sample is three URLs from one search with one keyword.

So the table proves that unchanged URLs worked from 13 minutes 37 seconds to 18 minutes 53 seconds after we got them. That rules out immediate failure. To measure duration on your network, run the same test from your host. Repeat it after several hours and record the results.

![Timeline chart. The x-axis runs from 00:36 to 00:56 SGT on December 14, 2026. Three horizontal lines stand for the three video URLs. A dot at the left end of each line marks when we got the URL (00:36:55, 00:41:28, 00:42:11). Three teal squares on each line mark GET requests, and all 9 squares say 206. On line 1 at 00:42:55, a gray cross marks HEAD 404.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-03-probe-timeline.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## What does the CDN return if sign is changed or t is removed?

It returns 403 every time. From 00:54:05 to 00:54:12 SGT we sent each URL in six forms. These were unchanged, unchanged with Referer and browser User-Agent, an extra 0 in `sign`, both removed, only `sign`, and only `t`. The first two forms returned 206 on all 6 requests. The last four forms returned 403 on all 12 requests.

[RFC 9110, section 15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4) says that 403 means the server understood the request but refuses to fulfill it. The [MDN page on 403](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) adds that a client must expect the same error if it repeats the request without a change. This agrees with what we saw: a changed URL stays at 403 when you send it again.

| Form (one request per URL) | URL 1 (v27) | URL 2 (v14) | URL 3 (v14) |
| --- | --- | --- | --- |
| Unchanged, curl's own User-Agent | 206 `video/mp4` | 206 `video/mp4` | 206 `video/mp4` |
| Unchanged, with Referer and browser User-Agent | 206 `video/mp4` | 206 `video/mp4` | 206 `video/mp4` |
| One extra 0 before `sign` | 403, 207-byte `text/html` | 403, 0 bytes | 403, 0 bytes |
| `sign` and `t` removed | 403, 207-byte `text/html` | 403, 0 bytes | 403, 0 bytes |
| Only `sign` kept | 403, 207-byte `text/html` | 403, 0 bytes | 403, 0 bytes |
| Only `t` kept | 403, 207-byte `text/html` | 403, 0 bytes | 403, 0 bytes |

The two hosts send different 403 bodies. `sns-video-v27` sends a 207-byte HTML page, and `sns-video-v14` sends an empty body. If a downloader only checks that data arrived, it saves the 207-byte HTML page or an empty file.

Verify three conditions for every download: HTTP 200 or 206, `Content-Type` of `video/mp4`, and file size equal to `Content-Range`. If any check fails, mark the download as failed. Do not pass the file to editing or transcoding.

![Heat grid. Rows are the six request forms: unchanged, with Referer and browser User-Agent, one extra 0 in sign, sign and t removed, only sign, only t. Columns are the three video URLs. The 6 cells in the first two rows are teal and say 206. The 12 cells in the last four rows are gray and say 403. Gray cells in column 1 also say 207-byte HTML, and gray cells in columns 2 and 3 say 0 bytes. Source: EveryInfra checks, December 14, 2026, 00:54:05 to 00:54:12 SGT.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-04-variant-status-heat.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

In real systems, the URL usually changes in one of these steps. Your code adds its own parameters to the URL after it reads the JSON. Your code percent-encodes the complete URL one more time. An HTML template writes `&` as an entity. A spreadsheet or a log cuts the string at a length limit. Another service rebuilds the URL with a parser that knows only some of the parameters.

[RFC 3986, section 2.1](https://www.rfc-editor.org/rfc/rfc3986.html#section-2.1) defines percent-encoding for characters that need it. If you encode a valid URL again, `&` and `=` turn into other characters. We tested only two changes: a removed parameter and a changed `sign`.

The check is the same for all changes. Compare your target string with the original API string, character by character. If they differ, fix your storage first instead of paying for a new URL.

```text
# Before a download: is this URL the same as the original from the API, and what is missing?
from urllib.parse import urlsplit, parse_qsl

def diff_video_url(original: str, candidate: str) -> list[str]:
    if original == candidate:
        return []
    a, b = urlsplit(original), urlsplit(candidate)
    problems = []
    if (a.netloc, a.path) != (b.netloc, b.path):
        problems.append("host or path changed")
    qa, qb = dict(parse_qsl(a.query)), dict(parse_qsl(b.query))
    for key in ("sign", "t"):
        if key not in qb:
            problems.append(f"{key} missing")
        elif qa.get(key) != qb[key]:
            problems.append(f"{key} value changed")
    return problems or ["query string written differently (encoding, order or extra characters)"]
```

This function uses `urlsplit` and `parse_qsl` from the Python standard library [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html). In JavaScript, [`URLSearchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams) splits the query in the same way. The function answers one question: did someone change this URL? An empty list means that the two strings are identical. If you then get a 403, look at the "URL too old" cause. If the function returns "t missing" or "sign value changed", find the step that changed the string.

## A HEAD check returned 404. Has the URL expired?

Not always. We saw one false result at 00:42:55 SGT when we sent HEAD and GET to URL 1 together. HEAD returned 404 with no `Content-Type`. The GET in the same second returned 206 (`video/mp4`) with `Content-Range` showing 18,270,251 bytes.

Eleven minutes later, at 00:53:56 SGT, HEAD returned 200 with full length 18,270,251 bytes, and GET stayed 206. The other two URLs were on `sns-video-v14`, where all three HEAD rounds returned 206 like GET.

| Request (SGT) | Video (host) | HEAD | GET with Range |
| --- | --- | --- | --- |
| 00:42:55 | URL 1 (v27) | 404, no `Content-Type` | 206, bytes 0-1023/18270251 |
| 00:53:56 | URL 1 (v27) | 200, length 18,270,251 | 206, bytes 0-1023/18270251 |
| 00:55:48 | URL 1 (v27) | 200, length 18,270,251 | 206, bytes 0-1023/18270251 |
| 00:42:56 to 00:55:48 | URL 2 (v14), 3 rounds | 206, bytes 0-1023 | 206, bytes 0-1023 |
| 00:42:56 to 00:55:48 | URL 3 (v14), 3 rounds | 206, bytes 0-1023 | 206, bytes 0-1023 |

[RFC 9110, section 9.3.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.2) (and the [MDN page on HEAD](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD)) states that HEAD should send the same headers as GET. However, [RFC 9110, section 14.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.2) lets servers ignore `Range` on HEAD. Thus the later 200 with full length on `v27` fits the standard, while the 206 on `v14` is host-specific behavior. The first 404 has no clear cause. Do not use HEAD for health checks.

![Heat grid. Rows are three request times (00:42:55, 00:53:56 and 00:55:48 SGT). Columns are in two groups of three video URLs: HEAD results on the left, GET results on the right. All 9 cells on the right are teal and say 206. On the left, the three cells for URL 1 are gray 404, light 200 and light 200. The other 6 cells on the left are teal 206.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-07-head-get-heat.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

[RFC 9110, section 15.5.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5) notes that 404 does not say whether a missing resource is gone temporarily or permanently. The [MDN page on 404](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404) says the same. The MDN page on 403 adds that a server can send 404 instead of 403 to hide a resource. So a HEAD 404 proves neither expiry nor deletion.

For a health check, use the same type of request as the download: a GET with a small range. Then check three things: 206 (or 200), `video/mp4`, and `Content-Range`. The [`-r` option of curl](https://curl.se/docs/manpage.html) sends a `Range` header. This is the command that we used:

```bash
# Check at 00:53:56 SGT on December 14, 2026: first 1,024 bytes only; print status, type and size
curl -sS -r 0-1023 -o /dev/null \
  -w '%{http_code} %{content_type} %{size_download}\n' \
  'https://sns-video-v27.xhscdn.com/stream/1/110/259/01ea…_259.mp4?sign=2ccc…8def&t=6b2366ea'
# Output: 206 video/mp4 1024
```

A GET without `Range` returns 200 and the full file ([RFC 9110, section 15.3.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1)). Adding a [Range header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range) like `bytes=0-1023` keeps the check tiny.

For resumed downloads, requesting `bytes=<file size>-` on an already complete file goes out of bounds. By [RFC 9110, section 15.5.17](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.17), the server returns 416. Treat 416 as "download complete" and verify against `Content-Range`, instead of paying for a new URL.

`size_download` is the byte count curl received: it equals the requested range on 206, and 207 or 0 on 403. For how servers advertise range support, see the [MDN range requests guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests) and [RFC 9110, section 14.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.3). All 9 GETs in our test returned 206 and `Content-Range`, which is enough for resumed downloads.

## Do you need a Referer and a browser User-Agent to download the video?

In our test, no. At 00:54:05 and 00:54:06 SGT we requested the same three URLs with curl's own User-Agent and no Referer. All three returned 206. With `Referer: https://www.xiaohongshu.com/` and a desktop browser User-Agent, all three also returned 206. The two sets of results were the same. So at that time, from that network exit, the CDN did not refuse a request because the Referer or the User-Agent was missing.

[RFC 9110, section 10.1.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.3) defines Referer as the field in which the user agent tells the server where it got the target URI. [Section 10.1.5](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.5) defines User-Agent as information about the client that sends the request. The client sets both fields. A server can use them for decisions, or it can ignore them.

| Request headers (00:54:05 to 00:54:06 SGT) | URL 1 | URL 2 | URL 3 |
| --- | --- | --- | --- |
| curl's own User-Agent, no Referer | 206 `video/mp4`, 1,024 bytes | 206 `video/mp4`, 1,024 bytes | 206 `video/mp4`, 1,024 bytes |
| `Referer: https://www.xiaohongshu.com/` and a desktop browser User-Agent | 206 `video/mp4`, 1,024 bytes | 206 `video/mp4`, 1,024 bytes | 206 `video/mp4`, 1,024 bytes |

Other reports differ. On March 24, 2026, a developer wrote on [V2EX](https://www.v2ex.com/t/1200689) that Xiaohongshu's CDN checks Referer and User-Agent. He saw 403 on direct browser requests and fixed it by downloading through his back end.

Our results do not conflict with his report. A browser automatically sends your site's Referer ([MDN Referer docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer)), which differs from sending no Referer at all. We tested server-side requests at one time from one exit, and platform rules can change.

Use this split to debug. If an unchanged URL gives 206 to curl on your server but 403 in a web page, suspect browser headers. Let your back end download and serve the file instead. If both sides return 403, check for URL changes first, then consider a new URL. The [MDN User-Agent page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent) lists client strings if needed, though our server-side test did not require one.

## The t value converts to three and a half days later. Can you use it as the expiry time?

Not directly. At most it is a hint, for three reasons. First, public material we checked on December 14, 2026 has no Xiaohongshu statement on video URL validity or `t`. Second, we observed the URLs working for only 18 minutes 53 seconds.

Confirming whether 403 starts after 84 hours requires testing after 12:36 SGT on December 17, 2026. Third, the cover image URL in the same batch also has `t`, with an 11-second offset. Thus `t` follows different rules on different resources, and the platform can change it.

| Observation | Data from December 14, 2026 | What it does not prove |
| --- | --- | --- |
| Offset of `t` in video URLs | 84 h 0 min 2 s to 84 h 0 min 3 s on 3 URLs | That the URL returns 403 after that time |
| Offset of `t` in the cover image URL | 11 s after the request | That `t` means the same on each resource |
| Longest time that we saw an unchanged URL work | 18 min 53 s | Any time longer than that |

The catalog is more direct. The text for the `video_url` field (translated from the Chinese catalog) says: video play URL (mp4), signed, it expires, download it soon if you want to keep it. See the [catalog entry for `xiaohongshu/video`](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=video). The catalog does not give a duration, and we do not give one here either.

A practical design depends on when you download. If you want to keep a video, download it in the same job that gets the URL. If you will process a note later, store only the note link or the 24-character note ID. When you process it, call `xiaohongshu/video` again for a new URL. This design makes no guess about the valid time. The only extra cost is $0.005556 for each new URL.

![Screenshot of the catalog entry for xiaohongshu/video. A teal box marks the url parameter text: a full Xiaohongshu note link with the path /explore/<note ID> or /discovery/item/<note ID>, preferably a recent full URL from search results, with query parameters such as xsec_token kept. A second box marks the video_url field text: signed, expires, download it soon to keep it.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/img-shot-video-catalog.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*The xiaohongshu/video catalog entry, read on December 14, 2026 at 00:20 SGT.* [EveryInfra catalog screenshot](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=video)

If you must use `t`, use it as a reminder: after this time, check the URL again. Do not use it as a promise that the URL works until this time. Store the time from `t` in your table together with your own `fetched_at`. Before a download, look at the current time. If the URL is very new, download it. If it is older than the safe time that you measured yourself, check it first with a GET with `Range`. Download it on 206, and get a new URL on 403. Use a safe time that you measured on your own network. Our measurement is only 18 minutes 53 seconds, and that is not enough to set it for you.

## Which endpoint returns the video URL, and why is it not in xiaohongshu/note?

Only `xiaohongshu/video` returns the video play URL. At 00:40:52 and 00:41:38 SGT we read notes 1 and 2 with `xiaohongshu/note`. Both returned HTTP 200 with 21 fields, `is_video: true`, and `duration_sec` of 120 and 183, matching `video`. Neither response had `video_url`. Note 3 at 00:42:22 SGT returned `is_video: true` without `duration_sec`, while `video` at 00:42:11 returned `duration_sec: 13` and the URL.

The catalog for `is_video` (translated from Chinese) explains this change. Since October 14, 2026, note details omit the video play URL. Call `xiaohongshu/video` separately with the same note `url`, charged per call. See the [catalog entry for `xiaohongshu/note`](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=note).

| Item | `xiaohongshu/note` (00:40:52 SGT) | `xiaohongshu/video` (00:36:55 SGT) |
| --- | --- | --- |
| Input | The `/explore/` link of note 1 | The same link |
| HTTP, charge | 200, $0.005556 | 200, $0.005556 |
| `is_video`, `duration_sec` | `true`, 120 | No `is_video`; `duration_sec` 120 |
| `video_url` | Key not present | mp4 URL with `sign` and `t` |
| Title, text, counts, topics | Yes | No |
| Number of fields | 21 | 6 |

The two endpoints have different jobs. `note` gives content, author, and counts, while `video` gives only play data. When you cannot get a video URL, check which endpoint you called first. Calling `note` never returns a play URL, so call `video` instead.

If you only need to check whether a note is a video, `is_video` from `note` is enough. You do not need to pay for `video` yet.

The search step can also filter for you. In the 00:36:42 SGT search, all 20 rows had `is_video`, and 18 were `true`. Call `video` only for those 18. Their `posted_at` dates spanned March 14 to November 30, 2026 (eight and a half months), mixing old and new notes. See the [note search endpoint page](https://everyinfra.com/xiaohongshu-api/search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) for search parameters and responses.

## What is different if you have a note ID, a full link or a share short link?

`xiaohongshu/video` accepts only a full note link, whereas `xiaohongshu/note` accepts more forms. The `video` catalog entry for `url` (translated) asks for a full `/explore/<note ID>` or `/discovery/item/<note ID>` link. It advises using a recent search link and keeping query parameters like `xsec_token`.

By contrast, `note` accepts `/explore/` links, `/discovery/item/` links, share short links, or bare 24-character note IDs. If you have only an ID or short link, call `note` first and pass its `url` to `video`. Each step costs $0.005556.

| What you have | Send directly to `xiaohongshu/video` | Send first to `xiaohongshu/note` | Live test, December 14, 2026 |
| --- | --- | --- | --- |
| A full link from search results | Yes | Yes | `video` returned 200 three times |
| A 24-character note ID | The catalog says full links only | Yes | `note` with the ID returned 200 at 00:41:38 SGT, with an `/explore/` link |
| A share short link (xhslink) | The catalog says full links only | The catalog says yes | Not tested: we had no working real short link |
| A link with `xsec_token` | Yes, keep the parameters as they are | Yes | The link from `note` for note 3 had the token |

All three `video` calls used `/explore/<ID>` links from search without `xsec_token`, and all three returned a URL. Note 2 also demonstrated ID-to-link conversion. At 00:41:38 SGT we sent only the 24-character ID `69cf93940000000022026a1d` to `note`. It returned `https://www.xiaohongshu.com/explore/69cf93940000000022026a1d`, the exact link we passed to `video` at 00:41:28 SGT. Our [note detail article](https://everyinfra.com/blog/xiaohongshu-note-detail-xsec-token?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) compares four link forms and `xsec_token`, so we omit that here.

The catalog adds a general rule for `url`: pass links from `search` or `user_posts` unchanged to `note`, `comments`, or `video`. Keep all query parameters intact. Links from [`xiaohongshu/user_posts`](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=user_posts) lack a token and still work with `video` per the catalog. [`xiaohongshu/comments`](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=comments) accepts the same link.

A hidden note needs separate handling. Per the `note` catalog, an invisible note returns an empty result with `empty_reason` set to `note_unavailable`, charged as one call. Other empty results are not charged (`charged_empty_reasons`). We had no deleted video sample to test `video` directly. In batch jobs, call `note` first to confirm the note exists and is a video, and skip `note_unavailable` IDs afterward.

## What do you get for a wrong parameter, and is it charged?

You get HTTP 422, and it is not charged. At 00:42:41 SGT we sent `xiaohongshu/video` an extra parameter, `bogus_param`. At 00:42:48 SGT we sent an empty `params`. The API stopped both requests before fetching any URL.

The responses list the error code, wrong parameter, allowed parameters, and fix, ending `next_steps` with "Nothing was charged". [RFC 9110, section 15.5.21](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21) defines 422 as valid syntax with unprocessable instructions. Here the JSON syntax is valid, while the parameters are wrong.

```text
// 00:42:41 SGT, December 14, 2026: extra bogus_param (HTTP 422, not charged)
{"error":{"code":"unknown_param",
  "message":"`bogus_param` is not a parameter of xiaohongshu/video Required: url. Optional: (none). See GET /api/v1/social/catalog?platform=xiaohongshu",
  "request_id":"req_467f21d95b1f4d36","param":"bogus_param",
  "catalog_url":"/api/v1/social/catalog?platform=xiaohongshu","allowed":["url"],
  "fault":"request","retryable":false,
  "next_steps":["Remove `bogus_param`; the parameters are listed at catalog_url. Nothing was charged."]}}

// 00:42:48 SGT, December 14, 2026: empty params (HTTP 422, not charged)
{"error":{"code":"missing_param","message":"missing required param: url",
  "request_id":"req_b7b84f1a58f54f66","param":"url",
  "catalog_url":"/api/v1/social/catalog?platform=xiaohongshu",
  "fault":"request","retryable":false,
  "next_steps":["Add the required `url`. Nothing was charged."]}}
```

| Error code | How we caused it | What to read in the body | Fix | Charge |
| --- | --- | --- | --- | --- |
| `unknown_param` | Extra `bogus_param` | `param`, `allowed: ["url"]` | Remove the extra parameter: `video` accepts only `url` | $0 |
| `missing_param` | Empty `params` | `param: "url"` | Put the full note link in `params.url` | $0 |

Both responses have `retryable: false` and `fault: "request"`. This means that the same request will not work if you send it again. You must change the request. In a batch program, send a 422 to a "fix the request" queue for a person or a precheck function. Do not send it to an automatic retry queue. Keep the `request_id` in your logs. If you need us to check a call, send us that ID.

A parameter named `note_id` or a `url` at the top level of the body gives the same two error codes. Our article on the [missing_param 422 error](https://everyinfra.com/blog/missing-param-422-error?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) has more examples. If a request has no key, the API returns 401. The header format is `Authorization: Bearer` as in [RFC 6750, section 2.1](https://www.rfc-editor.org/rfc/rfc6750.html#section-2.1).

![Screenshot of an API response: HTTP 422 unknown_param JSON. Teal boxes mark bogus_param in param, the single url in allowed, and Nothing was charged at the end of next_steps.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/img-shot-422-unknown-param.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Real response at 00:42:41 SGT on December 14, 2026, when we sent xiaohongshu/video one extra parameter. Not charged.* [EveryInfra API response screenshot](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu)

## What does a correct call return?

Send your key, put only `url` in `params`, and use a full note link as the value. You then get a result like the one below. This is the real response of the first `xiaohongshu/video` call at 00:36:55 SGT. We shortened `sign` and the file name, and we kept only the billing fields that matter to you.

```bash
# 00:36:55 SGT, December 14, 2026: xiaohongshu/video with a full link from search results
curl -s https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"xiaohongshu","action":"video","params":{"url":"https://www.xiaohongshu.com/explore/6a9534a6000000002503ee5f"}}'

# Real response (HTTP 200, charged $0.005556)
{"id":"req_a5ff17e9f0b54098","platform":"xiaohongshu","action":"video",
 "results":{"id":"6a9534a6000000002503ee5f",
  "url":"https://www.xiaohongshu.com/explore/6a9534a6000000002503ee5f",
  "video_url":"https://sns-video-v27.xhscdn.com/stream/1/110/259/01ea…_259.mp4?sign=2ccc…8def&t=6b2366ea",
  "duration_sec":120,"platform":"xiaohongshu","duration_seconds":120},
 "billing":{"charged":true,"charged_usd":0.005556}}
```

The result has six keys: `id` (the 24-character note ID), `url` (the note link), and `video_url` (the play URL). `duration_sec` and `duration_seconds` both give the length, and `platform` is always `xiaohongshu`.

`billing.charged_usd` is the amount charged for this call. All three calls cost $0.005556, matching the [compact catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1) read at 00:13 SGT on December 14, 2026. The response ends with `async_hint`, showing you can pass `"mode":"async"` to get a `job_id` and poll. Getting a video URL is a fast synchronous call, so you rarely need async mode.

![Screenshot of an API response: the xiaohongshu/video JSON. Teal boxes mark the sign and t parameters at the end of video_url, the 120 in duration_sec, and charged_usd 0.005556 in billing. The middle of sign is masked.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/img-shot-video-response.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Real response of xiaohongshu/video at 00:36:55 SGT on December 14, 2026. Charged $0.005556.* [EveryInfra API response screenshot](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=video)

After you get this response, download the video at once. For our three URLs, the gap from the call to the first check was 6 minutes, 1 minute 28 seconds, and 45 seconds. If your job waits in a queue, move the "get URL" step directly before "download". Do not fetch all URLs in the morning and download them at night.

## How do you download the video so that you do not waste the URL?

Stream the download in the same job that gets the URL, write chunks to disk, and check size and type. In Python Requests, [`stream=True`](https://requests.readthedocs.io/en/latest/user/advanced/#body-content-workflow) avoids loading the whole file into memory. Pair it with [`iter_content`](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content) to write parts to disk. Set separate connection and read [timeouts](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts) so one stuck socket never blocks a batch. If a download stops early, resume with `Range: bytes=<downloaded>-` per [RFC 9110, section 14.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.2).

```text
import os, requests

def download_video(video_url: str, path: str, expected_total: int | None = None) -> str:
    """Use video_url exactly as the API returned it. Returns ok / need_refetch / broken."""
    have = os.path.getsize(path) if os.path.exists(path) else 0
    headers = {"Range": f"bytes={have}-"} if have else {}
    with requests.get(video_url, headers=headers, stream=True, timeout=(5, 30)) as r:
        if r.status_code == 403:
            return "need_refetch"   # first confirm the URL did not change, then call xiaohongshu/video again
        if r.status_code not in (200, 206) or not r.headers.get("Content-Type", "").startswith("video/"):
            return "broken"
        total = expected_total or int(r.headers.get("Content-Range", "/0").rsplit("/", 1)[-1] or 0)
        with open(path, "ab" if have else "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)
    return "ok" if total and os.path.getsize(path) == total else "broken"
```

For `expected_total`, pass the total length from `Content-Range`, or omit it so the function reads the response header. After downloading, check the duration with [ffprobe](https://ffmpeg.org/ffprobe.html) against `duration_sec` from the API. URL 1 should be about 120 seconds, URL 2 about 183 seconds, and URL 3 about 13 seconds. A large gap indicates an incomplete file.

| Result | What happened | Next step | Pay for a new URL? |
| --- | --- | --- | --- |
| `ok` | 200 or 206, `video/mp4`, size equals the `Content-Range` total | Store the file and compare the length with ffprobe | No |
| `need_refetch` | The CDN returned 403 | Compare with `diff_video_url`; if unchanged, call `xiaohongshu/video` | Yes, once: $0.005556 |
| `broken` | Wrong status or type, or the size does not match | Retry the download with `Range` | Not at first |

The function returns three outcomes, one for each troubleshooting path. `ok` goes to storage, while `need_refetch` means the CDN returned 403. First compare the URL with `diff_video_url`. If it did not change, call `xiaohongshu/video` once for a new URL and download again.

`broken` means the status, type, or size was wrong, so retry the download before paying for a new URL. Log the outcome with status code, received bytes, and request time to identify failures quickly.

## Can you give the video URL directly to a web player?

You can try, but separate "player failed" from "URL expired". We requested our three URLs only from a server program and did not test a browser player. The V2EX developer's 403 occurred during direct browser requests.

Another failure is unrelated to the URL. The FFmpegTool guide notes a "black preview" when a browser lacks the video codec. Download the file and read its codec with [ffprobe](https://ffmpeg.org/ffprobe.html) against your target browsers. If status is 206, type is `video/mp4`, and size matches, the player is at fault.

| Symptom | Likely cause | Check | Fix |
| --- | --- | --- | --- |
| curl on the server gets 206, the web page gets 403 | Headers that the browser adds | Same URL with curl and in the browser | Download on the back end, serve your own URL |
| 206, `video/mp4`, size matches, but the preview is black | Codec that the browser does not support | Codec name from ffprobe | Transcode after the download |
| 403 on both sides, URL unchanged | URL too old | `diff_video_url` returns an empty list | Call `xiaohongshu/video` again |
| 403 on both sides, URL changed | Storage or encoding step | `diff_video_url` names the problem | Use the original string |

For web playback, have your back end download the file, store it, and serve your own URL. This gives three benefits. You control how long the player URL lasts, independent of `sign` and `t`.

The browser's Referer header no longer affects playback. Many viewers can watch the same video while you call `xiaohongshu/video` once and pay $0.005556 once. The trade-off is your own storage and bandwidth, sized in the cost estimate below based on our sample.

## How do you measure how long the URL lasts on your network?

Use the same check method, but watch longer. Fetch video URLs for 3 to 5 different notes and record each fetch time. Check each URL with `Range: bytes=0-1023` GET requests at 1, 6, 24, and 48 hours. Also test just before and after the time decoded from `t`.

Record status code, `Content-Type`, and received bytes. Checks go directly to the CDN host, not our API, so they cost $0. You pay only for the initial URLs at $0.005556 each (December 14, 2026 catalog price). We stopped at 18 minutes 53 seconds, so treat our data as proof for 13 to 18 minutes, not hours or days.

| Check point | When | What to record | API cost |
| --- | --- | --- | --- |
| 0 | Right after the `xiaohongshu/video` call | `fetched_at`, `video_url`, `t` | $0.005556 per URL |
| 1 | After 1 hour | Status, `Content-Type`, bytes received | $0 |
| 2 | After 6 hours | Same | $0 |
| 3 | After 24 hours | Same | $0 |
| 4 | After 48 hours | Same | $0 |
| 5 | Just before and just after the time from `t` | Same | $0 |

Two points matter for this test. First, run it on the machine where your download program runs. Region and network can change results, and our test machine ran from Singapore.

Second, change only one condition at a time, such as extending wait time while keeping headers fixed. If one round returns 403, you know time caused it. Write "all checks returned 206 for N hours" in your runbook as your safe gap instead of copying another source's guess.

## Which columns should a batch job store for each video URL?

Build the table around three questions: who got the URL, when, and did the download work? Each column must show which step it comes from. The list below is a minimum set, based on the responses in this test. Store the `video_url` column as one complete string: do not split it, encode it or cut it.

| Column | From | Notes |
| --- | --- | --- |
| `note_id` | `id` from `xiaohongshu/video` | 24 characters; primary key and key for duplicates |
| `note_url` | `url` from `xiaohongshu/video` | Use it to get a new URL |
| `video_url` | `video_url` from `xiaohongshu/video` | Complete string with `sign` and `t` |
| `fetched_at` | Request time | The only way to know the age of the URL |
| `t_time` | `t` in `video_url`, converted | Reference only; not an expiry time |
| `total_bytes` | Number after the slash in `Content-Range` from the check | Compare with the file size after the download |
| `duration_sec` | `xiaohongshu/video` | Compare with the length from ffprobe |
| `download_status` | Set by your code | ok, need_refetch or broken |
| `refetch_count` | Counted by your code | After one refetch, stop and check the note status |
| `request_id`, `charged_usd` | Each response | For support and for cost totals |

Removing duplicates by `note_id` saves the most money. The same video note often appears in search results for several keywords. Deduplicating by the 24-character ID before fetching saves $0.005556 per duplicate (December 14, 2026 catalog price).

`refetch_count` prevents paid loops. If a note still returns 403 after one refetch, call `xiaohongshu/note` to see if it still exists. Do not refetch the same note repeatedly. Summing `charged_usd` gives your exact batch cost without a month-end audit.

## What do you do after a 403, and when do you get a new URL?

First find out where the 403 comes from, and then decide whether to pay. If the CDN returns 403 and the URL is identical to the original string from the API, that URL no longer works. Call `xiaohongshu/video` once for a new URL ($0.005556) and download it at once. If the URL changed, fix your storage, and you do not need a new URL. Errors from the API itself have their own rules. For a 422, fix the request and do not retry. For a 429 (rate limit), wait and send it again, as [RFC 6585, section 4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) describes. If the response has `Retry-After`, wait that long.

| What you see | Comes from | First action | New URL needed? | Cost |
| --- | --- | --- | --- | --- |
| 403, URL same as the original | CDN | Call `xiaohongshu/video` once | Yes, and download it at once | $0.005556 |
| 403, URL changed | CDN | Request the original string again | No | $0 |
| HEAD 404 | CDN | Check again with a GET with `Range` | Depends on the GET result | $0 |
| 206, but the size does not match | CDN | Continue from the break with `Range` | No | $0 |
| 422 | API | Fix the request as `next_steps` says | Not applicable | $0 |
| 429 | API | Wait and send it again | Not applicable | The successful call is charged as usual |

![Flow chart. Download right after you get video_url. If the download returns 206 or 200, the type is video/mp4 and the size equals the Content-Range total, store the file. On 403, compare the URL with the original string from the API. If they differ, download again with the original string. If they match, call xiaohongshu/video once and download the new URL at once. If the new URL also returns 403, stop and log it. On HEAD 404, check again with a GET with Range. If the size does not match, continue with Range.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-02-refetch-flow.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Set a limit for new URLs. If the new URL also returns 403, stop and log the case instead of paying repeatedly. The note status may have changed, so call `xiaohongshu/note` once and check for `note_unavailable`.

A third-party guide ([FFmpegTool, updated November 6, 2026](https://ffmpegtool.com/blog/xiaohongshu-no-watermark-video-download)) warns that repeated rapid submissions can trigger platform rate limits. Its failure list covers deleted posts, private posts, and expired link parameters. The same principle applies to API retries: wait between attempts and cap retry counts.

## How much does it cost to get URLs for 200 videos a day for a month?

About $33.33. In the catalog read at 00:13 SGT on December 14, 2026, `xiaohongshu/video` shows $0.005556 per call ($5.556 per 1,000), matching our three live `charged_usd` values. Billing accrues at the exact unit rate of $0.00555556 ($5.555556 per 1,000), displayed rounded to $0.005556. Thus 200 videos a day for 30 days (6,000 calls) total $33.33 rather than $33.34.

Checking each note with `xiaohongshu/note` first doubles volume to 12,000 calls, or $66.67. Finding videos via search yielded 18 videos per 20 results. At that rate, 200 videos need `200 / 18 ≈ 11.1`, rounded up to 12 search pages daily (360 calls over 30 days, or $2.00). A 422 for a bad parameter is not charged.

| Case (30 days) | Calls | Monthly cost | Notes |
| --- | --- | --- | --- |
| URLs for 50 videos a day | 1,500 | $8.33 | `xiaohongshu/video` only |
| URLs for 200 videos a day | 6,000 | $33.33 | `xiaohongshu/video` only |
| 200 a day, `note` first, then `video` | 12,000 | $66.67 | Confirms that the note is there and is a video |
| 200 a day, 10% need one new URL | 600 more | $3.33 more | Assumed rate; use your own 403 rate |
| Search to find these 200 | 360 more | $2.00 more | 12 pages/day × 30 days (200 / 18 rounded up, at 18/20 videos) |
| URLs for 500 videos a day | 15,000 | $83.33 | `xiaohongshu/video` only |

![Bar chart of the 30-day cost of getting Xiaohongshu video URLs. 50 a day: $8.33. 200 a day: $33.33, highlighted in teal. 200 a day with note first: $66.67. 500 a day: $83.33. A small light segment on top of the 200 bar shows $3.33 more for a 10% refetch rate. Price from the catalog, $5.556 per 1,000 calls, read on December 14, 2026.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/fig-06-monthly-cost-bar.en.light.svg?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

Download and storage are your own costs, so we give only the volume. Our three videos totaled 316 seconds and 54,445,071 bytes, or about 172 KB/s (1.38 Mbps). At their 18.1 MB average, 200 downloads daily take about 3.6 GB/day, or 109 GB in 30 days.

The sample is small: the 13-second clip is 1.17 MiB, and the 183-second vlog is 33.3 MiB. Recalculate with your first week's data. Save money by checking `is_video` via `note` when you skip playback, and downloading immediately when you keep videos.

Some things sit outside what the API does. First, the API returns a play URL and does not download or host files, so storage and bandwidth stay on your side. Second, we do not promise a valid duration. The catalog states "expires", Xiaohongshu publishes no duration, and we measured only 18 minutes 53 seconds.

Third, we did not test whether a saved URL keeps working after a note becomes deleted or private. Fourth, the URL points to Xiaohongshu's video server, which controls resolution and codec. If you need one uniform format, transcode the file after downloading.

The [Xiaohongshu API pricing article](https://everyinfra.com/blog/xiaohongshu-api-pricing?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) lists the prices of the other Xiaohongshu capabilities, and the [pricing page](https://everyinfra.com/app?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication) lists all prices. For the full flow of search, notes and comments and the cost of each step, see [Xiaohongshu data collection: full flow and cost test](https://everyinfra.com/blog/xiaohongshu-data-collection-search-notes-comments?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

## Does Xiaohongshu publish how long video URLs stay valid?

Not in the public material that we checked on December 14, 2026. The Xiaohongshu open platform is for authorized login and shop data. We found no official statement about how video play URLs are signed or when they expire. The table below lists third-party material, each with its source and date:

| Material | Date | What it says | Relation to our data |
| --- | --- | --- | --- |
| [README of an open-source Xiaohongshu downloader](https://github.com/JoeanAmier/XHS-Downloader) | Last push December 12, 2026 | The Cookie is optional; without a Cookie, videos download only at low resolution | Video quality depends on the identity of the request; we did not compare quality |
| [Another open-source collection project](https://github.com/NanmiCoder/MediaCrawler) | Last push December 8, 2026; repository archived (`deprecated` branch) | Notice states a platform compliance request led to permanent discontinuation and deletion of all source code and scripts | Tools that maintain web signatures and login sessions can halt when platform rules or notices hit |
| [FFmpegTool download guide](https://ffmpegtool.com/blog/xiaohongshu-no-watermark-video-download) | Updated November 6, 2026 | Failure causes: deleted post, private post, link parameters no longer valid, many submissions in a short time | Agrees with our "changed parameters" and "note not visible" groups |
| [V2EX developer post](https://www.v2ex.com/t/1200689) | March 24, 2026 | The CDN checks Referer and User-Agent; direct browser requests get 403 | We did not reproduce it with server-side requests |
| [Personal blog on decoding video URLs](https://iecho.cc/posts/decode-xiaohongshu-video-url) | March 3, 2024 | Builds URLs from the page's `og:video` and `originVideoKey` | The URLs in that post had no `sign` or `t`; we did not test that method |

In the March 3, 2024 post, the example URL is `https://sns-video-hw.xhscdn.com/stream/110/259/<file name>_259.mp4`, with no `/1/` and no query parameters. Every URL we received on December 14, 2026 uses `/stream/1/110/259/` and ends with `sign` and `t`.

The URL shape changed over two years. A URL built with the old method now likely matches the "sign and t removed" case, returning 403. We did not test that old method. We list both formats side by side so teams with legacy scripts can check their code.

The open-source downloader README states that omitting a Cookie yields only low-resolution video, while high quality requires a Cookie. It also notes that browser Cookie reading depends on a long-unmaintained third-party module. Meanwhile, the other open-source collection repository was archived after its December 8, 2026 push with all code removed after a platform compliance notice. Self-hosted scrapers require maintaining accounts, Cookies, signatures, and site changes, whereas a pay-per-call API handles those server-side. See our full comparison in [Xiaohongshu data API options](https://everyinfra.com/blog/xiaohongshu-api-official-vs-third-party?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3).

![Diagram. A long paper ticket comes out of a ticket machine on the left. Its end has two round holes. On the right, a ticket gate stands in front of a small video store door. The complete ticket goes through. Next to it, a ticket with its end cut off and one hole missing is stopped by the gate and lies on the floor. No text in the image.](https://everyinfra.com/articles/xiaohongshu-video-url-expired/img-gen-signed-url.webp?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

*Both signed parameters at the end of the video URL are required. A change or a cut makes the CDN refuse the request. Diagram, not data.* [EveryInfra diagram](https://everyinfra.com/xiaohongshu-api/video?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3)

## Questions

### The Xiaohongshu video URL stopped working after a while. What do I do?

First look at the CDN status code and body length. On a 403 with a 207-byte HTML or empty body, compare the URL character by character with the original string. If it changed, use the original string. If it did not change, call `xiaohongshu/video` once for a new URL and download it at once. This question comes from the search suggestion "xiaohongshu video url expired" and its Chinese form. In our December 14, 2026 data, unchanged URLs worked for up to 18 minutes 53 seconds.

### Do Xiaohongshu video URLs expire? After how long?

Yes. The catalog text for `video_url` says the URL is signed and expires, so download soon to keep the video. Xiaohongshu does not publish a duration. We saw unchanged URLs return 206 from 13 minutes 37 seconds to 18 minutes 53 seconds after fetching. The `t` parameter decodes to 84 hours after the request, which is only an unconfirmed numeric pattern. FFmpegTool (November 6, 2026) also lists expired link parameters as a cause of failed downloads.

### Why does the video URL return 403?

All the 403 responses that we reproduced came from a changed URL: one extra character in `sign`, only `sign` or only `t`, or neither. All 12 such requests returned 403. A developer on V2EX (March 24, 2026) reported that direct browser requests get refused because of the Referer and the User-Agent. We did not reproduce that with server-side requests. If the URL is unchanged and the headers are fine but you still get 403, get a new URL.

### What is different between a note ID, a full link and a share short link?

`xiaohongshu/video` accepts only full `/explore/` or `/discovery/item/` links. `xiaohongshu/note` also accepts share short links and 24-character note IDs. With only an ID or short link, call `note` first and then `video`. At 00:41:38 SGT on December 14, 2026, `note` with an ID returned the exact `/explore/` link that worked with `video`.

### Do I need xsec_token?

When you call `xiaohongshu/video`, keep `xsec_token` as it is if the link has it. The catalog asks you to keep query parameters such as `xsec_token`. If the link has no token, that also works: all three of our calls used `/explore/` links without a token. The token matters more when a person opens the note in a browser. Our note detail article compares the four link forms.

### What does the API return if the note was deleted or made private?

`xiaohongshu/note` returns an empty result with `empty_reason` set to `note_unavailable`. The catalog says that this empty result is charged as one call, and that other empty results are not charged. We had no sample to test `xiaohongshu/video` in this case, so check with `note` first in batch jobs.

### Can I store the URL and download the video a few days later?

We do not recommend it. The catalog says that the URL expires, and we confirmed only 18 minutes 53 seconds. If you process notes days later, store only the note link or the 24-character ID, and call `xiaohongshu/video` for a new URL at download time. That costs $0.005556 more, and you do not have to guess the valid time. If you already stored old URLs, check each one with a GET with `Range` before the download. Download on 206, and get a new URL on 403.

### How much does one video URL cost, and do I pay again for a new one?

$0.005556 per call, or $5.556 per 1,000 calls. All three live calls on December 14, 2026 had this `charged_usd`. A new URL is a new call, and it is charged. A 422 for a bad parameter is not charged. 200 videos a day for 30 days cost about $33.33.

## Getting started

1. Create an API key in the console and put it in the environment variable `EVERYINFRA_API_KEY`. Do not put it in your code repository. The [quickstart](https://everyinfra.com/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart) shows how to send the first request.
1. Open the [Xiaohongshu API page](https://everyinfra.com/xiaohongshu-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) and confirm that `xiaohongshu/video`, `xiaohongshu/note` and `xiaohongshu/search` are in the list. The price on the day of the call is the one in the catalog.
1. Use the [note search endpoint](https://everyinfra.com/xiaohongshu-api/search?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) to find video notes (look at `is_video`). With only an ID or short link, call the [note detail endpoint](https://everyinfra.com/xiaohongshu-api/note?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) for a full link.
1. Send the full link to the [video detail endpoint](https://everyinfra.com/xiaohongshu-api/video?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). Store `video_url` unchanged and download in the same job. Verify status code, `Content-Type`, and `Content-Range` total.
1. After a 403, compare the URL first, then decide about a new URL. The same key also works for video data on other platforms, for example the [Douyin API](https://everyinfra.com/douyin-api?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3). Change `platform` and `action`.

Verification note: we checked this article against the EveryInfra catalog (read December 14, 2026 at 00:13 and 00:20 SGT), RFC 9110, and RFC 3986. We also checked MDN, Python docs, two open-source GitHub repositories, and three third-party sources on December 14, 2026. The live API calls ran from 00:36 to 00:42 SGT, and CDN checks ran from 00:42 to 00:55 SGT. We did not test long-term URL expiry. AI helped draft this article, and we checked every status code and charge against the raw responses.

## References

1. [EveryInfra Social Data Catalog](https://api.everyinfra.com/api/v1/social/catalog), EveryInfra, read December 14, 2026, 00:20 SGT
1. [EveryInfra Compact Catalog](https://api.everyinfra.com/api/v1/social/catalog?compact=1), EveryInfra, read December 14, 2026, 00:13 SGT
1. [EveryInfra Catalog: xiaohongshu](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu), EveryInfra, read December 14, 2026
1. [EveryInfra Catalog: xiaohongshu/video](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=video), EveryInfra, read December 14, 2026
1. [EveryInfra Catalog: xiaohongshu/note](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=note), EveryInfra, read December 14, 2026
1. [EveryInfra Catalog: xiaohongshu/search](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=search), EveryInfra, read December 14, 2026
1. [EveryInfra Catalog: xiaohongshu/user_posts](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=user_posts), EveryInfra, read December 14, 2026
1. [EveryInfra Catalog: xiaohongshu/comments](https://api.everyinfra.com/api/v1/social/catalog?platform=xiaohongshu&action=comments), EveryInfra, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.5.4 403 Forbidden](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.3.7 206 Partial Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.7), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 9.3.2 HEAD](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.2), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 14.2 Range](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.2), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 14.4 Content-Range](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.4), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.5.5 404 Not Found](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.5.21 422 Unprocessable Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.5.17 416 Range Not Satisfiable](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.17), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 10.1.3 Referer](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.3), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 10.1.5 User-Agent](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.5), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 14.3 Accept-Ranges](https://www.rfc-editor.org/rfc/rfc9110.html#section-14.3), IETF, June 2022, read December 14, 2026
1. [RFC 9110 HTTP Semantics, 15.3.1 200 OK](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1), IETF, June 2022, read December 14, 2026
1. [RFC 3986 URI Generic Syntax, 3.4 Query](https://www.rfc-editor.org/rfc/rfc3986.html#section-3.4), IETF, January 2005, read December 14, 2026
1. [RFC 3986 URI Generic Syntax, 2.1 Percent-Encoding](https://www.rfc-editor.org/rfc/rfc3986.html#section-2.1), IETF, January 2005, read December 14, 2026
1. [RFC 6585 Additional HTTP Status Codes, 4 429 Too Many Requests](https://www.rfc-editor.org/rfc/rfc6585.html#section-4), IETF, April 2012, read December 14, 2026
1. [RFC 6750 Bearer Token Usage, 2.1 Authorization Request Header Field](https://www.rfc-editor.org/rfc/rfc6750.html#section-2.1), IETF, October 2012, read December 14, 2026
1. [403 Forbidden](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403), MDN, read December 14, 2026
1. [206 Partial Content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/206), MDN, read December 14, 2026
1. [404 Not Found](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404), MDN, read December 14, 2026
1. [Range header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range), MDN, read December 14, 2026
1. [Content-Range header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range), MDN, read December 14, 2026
1. [HEAD request method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD), MDN, read December 14, 2026
1. [HTTP range requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests), MDN, read December 14, 2026
1. [Referer header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referer), MDN, read December 14, 2026
1. [User-Agent header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent), MDN, read December 14, 2026
1. [URLSearchParams](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams), MDN, read December 14, 2026
1. [parseInt()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt), MDN, read December 14, 2026
1. [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date), MDN, read December 14, 2026
1. [urllib.parse: Parse URLs into components](https://docs.python.org/3/library/urllib.parse.html), Python documentation, read December 14, 2026
1. [datetime.fromtimestamp](https://docs.python.org/3/library/datetime.html#datetime.datetime.fromtimestamp), Python documentation, read December 14, 2026
1. [Built-in Functions: int()](https://docs.python.org/3/library/functions.html#int), Python documentation, read December 14, 2026
1. [Requests Advanced Usage: Body Content Workflow](https://requests.readthedocs.io/en/latest/user/advanced/#body-content-workflow), Requests documentation, read December 14, 2026
1. [Requests Advanced Usage: Timeouts](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts), Requests documentation, read December 14, 2026
1. [Requests Quickstart: Raw Response Content](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content), Requests documentation, read December 14, 2026
1. [curl man page](https://curl.se/docs/manpage.html), curl project, read December 14, 2026
1. [ffprobe Documentation](https://ffmpeg.org/ffprobe.html), FFmpeg project, read December 14, 2026
1. [README of an open-source Xiaohongshu downloader](https://github.com/JoeanAmier/XHS-Downloader), GitHub, last push December 12, 2026, read December 14, 2026
1. [Open-source collection project repository (archived)](https://github.com/NanmiCoder/MediaCrawler), GitHub, last push December 8, 2026, read December 14, 2026
1. [Xiaohongshu video download and failure checks](https://ffmpegtool.com/blog/xiaohongshu-no-watermark-video-download), FFmpegTool, updated November 6, 2026, read December 14, 2026
1. [Post sharing a video download tool](https://www.v2ex.com/t/1200689), V2EX, March 24, 2026, read December 14, 2026
1. [Decoding Xiaohongshu video URLs without watermark](https://iecho.cc/posts/decode-xiaohongshu-video-url), personal blog, March 3, 2024, read December 14, 2026
1. [Xiaohongshu note detail errors on the most stable Xiaohongshu (RedNote) API](https://everyinfra.com/blog/xiaohongshu-note-detail-xsec-token?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, December 12, 2026
1. [Xiaohongshu comment read errors: 13 live calls](https://everyinfra.com/blog/xiaohongshu-comments-read-failed?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, December 8, 2026
1. [missing_param 422: the parameter is there but the API says it is missing](https://everyinfra.com/blog/missing-param-422-error?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, December 3, 2026
1. [Xiaohongshu data API options (2026): official, open source or pay per call](https://everyinfra.com/blog/xiaohongshu-api-official-vs-third-party?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, November 24, 2026
1. [Xiaohongshu data API cost per 1,000 requests](https://everyinfra.com/blog/xiaohongshu-api-pricing?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, November 17, 2026
1. [Xiaohongshu data collection: search, notes and comments, full flow and cost test](https://everyinfra.com/blog/xiaohongshu-data-collection-search-notes-comments?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3), EveryInfra blog, November 14, 2026

### Free Zero-Login JSON & Cost Utilities (MIT Open-Source)

Inspect social/transcript responses and calculate unit API economics in-browser with zero signup:
- **[Social JSON Instant Viewer & Converter](https://everyinfra.github.io/everyinfra-browser-extension/social-json-instant-viewer.html)** — format raw transcript and social payloads directly into clean CSV or Markdown.
- **[Social JSONPath & Field Explorer](https://everyinfra.github.io/everyinfra-browser-extension/social-json-path-explorer.html)** — inspect nested JSON keys across YouTube, TikTok, Instagram, Threads, and Shopee outputs.
- **[Web Data API Cost & TCO Calculator](https://everyinfra.github.io/everyinfra-browser-extension/api-tco-calculator.html)** — estimate exact per-1K USD run costs before scaling ([MIT Tools Hub](https://everyinfra.github.io/everyinfra-browser-extension/) · [GitHub Source](https://github.com/everyinfra/everyinfra-browser-extension)).

---

*Originally published on the EveryInfra blog: [Xiaohongshu video URL expired: sign, t and HEAD checks tested on the most stable Xiaohongshu (RedNote) API](https://everyinfra.com/en/blog/xiaohongshu-video-url-expired). This article was written with AI assistance; numbers come from direct API runs and cited vendor references.*

Next step: Explore live payloads and USD rates on [Xiaohongshu Video API](https://everyinfra.com/en/xiaohongshu-api/video?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3) or jump straight to the [EveryInfra Quickstart Docs](https://everyinfra.com/en/docs?ref=c1-hashnode-b3&utm_source=hashnode&utm_medium=syndication&utm_campaign=c1-b3#quickstart).

### Deep-Dive Xiaohongshu (RedNote) Engineering Guides (Live Endpoints & Cost Telemetry)

- [Search API: Filters, Sort & Cursor Pagination](https://everyinfra.com/en/blog/xiaohongshu-search-api-filters-sort-pagination?ref=c1-hashnode-b3) — `keyword`, `sort`, `date_range`, `content_type`, and `xsec_token` retention
- [Comments Batch Export (`comments_batch`) Guide](https://everyinfra.com/en/blog/xiaohongshu-comments-batch-export-api-guide?ref=c1-hashnode-b3) — 1–20 URLs/call, `billed_by: "urls"`, `partial`/`missed`, and nested `sub_comments`
- [Pugongying Creator Square API (`pgy_content_square`)](https://everyinfra.com/en/blog/xiaohongshu-pugongying-influencer-creator-api?ref=c1-hashnode-b3) — screening creator `view_count`, `is_ad`, and follower tiers at `$16.00/1K`
- [Brand Sentiment & Hashtag Monitoring API](https://everyinfra.com/en/blog/xiaohongshu-brand-sentiment-hashtag-monitoring-api?ref=c1-hashnode-b3) — crisis alerting & deduplicated comment ingest
- [Competitor Tracking (`user_posts`) API](https://everyinfra.com/en/blog/xiaohongshu-competitor-tracking-user-posts-api?ref=c1-hashnode-b3) — cursor pagination & content delta diffs
- [E-Commerce Product Search & Buyer Reviews API](https://everyinfra.com/en/blog/xiaohongshu-ecommerce-product-search-reviews-api?ref=c1-hashnode-b3) — `product_search`, `product_detail`, and `reviews` (`rating`, `service_rating`, `logistics_rating`)
- [10-Provider Cost Benchmark (100K/1M calls/mo)](https://everyinfra.com/en/blog/xiaohongshu-api-providers-comparison?ref=c1-hashnode-b3) & [Qovia Xiaohongshu API Alternative](https://everyinfra.com/en/blog/qovia-xiaohongshu-api-alternative?ref=c1-hashnode-b3)
