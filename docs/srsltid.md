# srsltid

**Google (Shopping / Merchant Center) · ambiguous · paid unknown · not per-click**

**What it is.** The Search Results Listing ID. Google appends it to clicks on
Merchant Center product listings.

**How to read it — carefully.** Merchant Center serves **free** listings as well
as paid Shopping ads, and `srsltid` is stamped on both. Presence tells you the
click came from a product listing. It does not tell you whether anyone paid
for it.

It is also **not** a per-click token. It identifies the *listing*, not the
click, so counting distinct values does not count clicks — feed it into a click
counter and you get noise proportional to your catalogue size, not your spend.

**Confused with.** `gclid`, which *is* definitive. A paid Shopping click
normally carries both, so when `gclid` is present, read that and ignore
`srsltid`.

**Sources.** [Google Merchant Center free listings](https://support.google.com/merchants/answer/9199328)

---

Numbat counts clicks only from identifiers that are actually minted per click.
[See how](https://numbat.io).
