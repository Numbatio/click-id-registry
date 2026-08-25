# ttclid

**TikTok Ads · definitive · paid · per-click**

**What it is.** The TikTok Click ID, appended to landing page URLs from TikTok
ads and used by TikTok's Events API to match server-side conversions.

**How to read it.** Presence proves a paid TikTok click.

**Confused with.** Nothing significant. Be careful with the inverse inference
though: much TikTok organic traffic arrives with **no referrer at all**, because
it comes through the in-app browser. So the absence of `ttclid` tells you very
little, and a large "direct" bucket on a TikTok-active account is often TikTok.

**Sources.** [TikTok Events API](https://business-api.tiktok.com/portal/docs?id=1771101027431425)

---

Numbat reads `ttclid` for the paid side and treats referrer-less traffic as the
open question it is. [See how](https://numbat.io).
