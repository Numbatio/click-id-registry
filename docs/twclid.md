# twclid

**X (Twitter) Ads · definitive · paid · per-click**

**What it is.** The click identifier X Ads appends, used with the X Conversions
API.

**How to read it.** Presence proves a paid X click.

**Confused with.** A `t.co` referrer, which covers **all** X outbound links,
organic and paid alike — every link posted to X is wrapped in `t.co`. Only
`twclid` separates the two.

Be careful matching that host. `t.co` appears as a substring inside
`chatgpt.com`, so a naive contains-check attributes AI assistant traffic to X.
Match label-anchored: the host must equal `t.co` or end with `.t.co`.

**Sources.** [X Ads conversion tracking](https://business.x.com/en/help/campaign-measurement-and-analytics/conversion-tracking-for-websites)

---

Numbat matches referrer hosts label-anchored, so ChatGPT traffic never lands in
the X row. [See how](https://numbat.io).
