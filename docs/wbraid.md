# wbraid

**Google Ads · definitive · paid · per-click**

**What it is.** A privacy-preserving click identifier Google sets in place of
`gclid` on **web-to-app** journeys, where Apple's App Tracking Transparency
rules prevent user-level tracking. It arrived with iOS 14.5 in 2021.

**How to read it.** Presence proves paid Google traffic, exactly as `gclid`
does. What it does **not** give you is a user-level join: `wbraid` identifies a
group of clicks, not one person. Treat it as proof of channel, never as an
identity key.

**Confused with.** `gbraid`, its app-to-web counterpart — the direction of
travel is the only difference. `gclid`, which Google sets instead whenever it
still can.

**Sources.** [Google Ads API: wbraid and gbraid](https://developers.google.com/google-ads/api/docs/conversions/upload-clicks)

---

Numbat treats `wbraid` as proof of paid Google traffic without pretending it
identifies a person. [See how](https://numbat.io).
