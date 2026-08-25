# epik

**Pinterest · ambiguous · paid unknown · per-click**

**What it is.** Pinterest's click identifier, appended to outbound clicks.

**How to read it — carefully.** Pinterest stamps `epik` on outbound clicks from
**organic** pins as well as promoted ones. Presence proves the visit came from
Pinterest; it proves nothing about whether it was bought. Corroborate with a
paid `utm_medium` first.

Pinterest is a worse case than most, because organic pins keep driving traffic
for months or years after they are posted. On an account with any tail, the
majority of `epik` traffic is organic — so treating the parameter as paid is
badly wrong rather than slightly wrong.

**Confused with.** A `pinterest.com` referrer, which carries the same signal
with less precision.

**Sources.** [Pinterest conversion tracking](https://help.pinterest.com/en/business/article/track-conversions-with-pinterest-tag)

---

Numbat treats `epik` as ambiguous, which on a long-tail Pinterest account is the
difference between a plausible number and a true one. [See how](https://numbat.io).
