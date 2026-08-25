# gbraid

**Google Ads · definitive · paid · per-click**

**What it is.** The **app-to-web** sibling of `wbraid`. Google sets it when a
click starts inside an app on iOS and lands on the web, and privacy rules
prevent a `gclid`.

**How to read it.** Presence proves paid Google traffic. Like `wbraid`, it
identifies a group of clicks rather than a person, so it cannot stitch a user
journey across sessions.

If you see `wbraid` and `gbraid` in the same dataset, you are looking at iOS
traffic in both directions, not at two different campaigns.

**Confused with.** `wbraid` — same privacy mechanism, opposite direction.
`gclid`, which takes precedence whenever Google can set it.

**Sources.** [Google Ads API: wbraid and gbraid](https://developers.google.com/google-ads/api/docs/conversions/upload-clicks)

---

Numbat reads `gbraid` alongside `wbraid` so iOS paid traffic is not lost from
the Google row. [See how](https://numbat.io).
