# msclkid

**Microsoft Advertising · definitive · paid · per-click**

**What it is.** The Microsoft Click ID. Microsoft Advertising — formerly Bing
Ads — appends it when auto-tagging is enabled. It is the direct analogue of
Google's `gclid`, and it drives Microsoft's offline conversion import.

**How to read it.** Presence proves a paid Microsoft click, across Bing, Yahoo
and the Microsoft Audience Network. A fresh value per click, so distinct values
count distinct clicks.

**Confused with.** Little, in practice — `msclkid` is unambiguous and
Microsoft-only. Note that organic Bing traffic arrives with a `bing.com`
referrer and no `msclkid`, so here the absence is meaningful.

**Sources.** [Microsoft Advertising auto-tagging](https://help.ads.microsoft.com/apex/index/3/en/56684)

---

Numbat separates paid Microsoft clicks from organic Bing referrals rather than
merging them. [See how](https://numbat.io).
