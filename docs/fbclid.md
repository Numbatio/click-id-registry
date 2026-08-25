# fbclid

**Meta · ambiguous · paid unknown · per-click**

**What it is.** The Facebook Click Identifier. Meta's link shim appends it to
outbound clicks from Facebook, Instagram and Messenger.

**How to read it — carefully.** `fbclid` is **not** proof of paid traffic. This
is the most common mistake in the whole category.

Meta stamps it on every outbound click from an **organic** post, comment,
direct message or Group, exactly as it does on an ad. Report `fbclid` as paid
and you will book organic social traffic as ad spend: Meta's apparent volume
goes up, its apparent cost per visit goes down, and the campaign looks better
than it is.

To call an `fbclid` visit paid you need corroboration — a paid `utm_medium`
(`cpc`, `paidsocial`, and the rest), or a match against Meta's own click data.

It **is** minted per click, so distinct values still count distinct clicks. It
just does not tell you who paid for them.

**Confused with.** Almost every flat click-ID list published online, most of
which mark it paid without qualification.

**Sources.** [Meta on the fbclid parameter](https://www.facebook.com/business/help/1206153439227635)

---

Numbat treats `fbclid` as ambiguous by default and asks for corroboration before
counting a visit as paid. [See how](https://numbat.io).
