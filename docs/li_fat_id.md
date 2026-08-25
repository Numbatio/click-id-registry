# li_fat_id

**LinkedIn Ads · definitive · paid · per-click**

**What it is.** LinkedIn's click identifier, appended when auto-tagging is on
for a Campaign Manager account. It feeds LinkedIn's Conversions API and offline
conversion matching.

**How to read it.** Presence proves a paid LinkedIn click.

This one matters disproportionately in B2B. LinkedIn organic and LinkedIn paid
look identical by referrer host — both arrive from `linkedin.com` — so without
`li_fat_id` the two channels are very hard to separate, and the paid budget
gets credited with traffic an employee's post earned for free.

**Confused with.** A `linkedin.com` referrer alone, which proves nothing about
whether the click was bought.

**Sources.** [LinkedIn auto-tagging](https://www.linkedin.com/help/lms/answer/a1637087)

---

Numbat uses `li_fat_id` to keep paid LinkedIn apart from organic LinkedIn, which
matters most on long B2B buying cycles. [See how](https://numbat.io).
