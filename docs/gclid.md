# gclid

**Google Ads · definitive · paid · per-click**

**What it is.** The Google Click Identifier. Google Ads appends it to the
landing page URL when auto-tagging is on, which it is by default. A fresh value
is minted for every billed click.

**How to read it.** Presence proves the visit came from a paid Google click.
You do not need a `utm_medium` to corroborate it, and you should trust it over
one: the customer writes the UTM, Google writes the `gclid`.

Because the value is per-click, counting distinct values counts distinct ad
clicks — which is how repeated clicks from one visitor become visible.

**Confused with.** `wbraid` and `gbraid`, which Google substitutes when iOS
privacy rules stop it setting a `gclid`. `dclid`, which is Display & Video 360
rather than Search. `gad_source`, which is not a click identifier at all.

**Sources.** [Google Ads auto-tagging](https://support.google.com/google-ads/answer/3095550)

---

Numbat reads `gclid` to separate paid Google clicks from everything else, and
to tell the genuine clicks from the invalid ones. [See how](https://numbat.io).
