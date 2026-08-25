# gad_source

**Google · ambiguous · paid unknown · not per-click**

**What it is.** Not a click identifier at all. `gad_source` is a small enum —
values like `1`, `2`, `5` — that indicates which Google **surface** a click came
from. Google began appending it broadly in 2023.

**How to read it — carefully.** It is neither proof of paid traffic nor a
per-click token. The same handful of values recurs across every visit, so:

- do not count distinct values as clicks — there are only a few of them, and
  the count is bounded by Google's enum rather than by your traffic,
- do not treat presence as paid — the surfaces it labels are not all ad
  surfaces,
- do not use it as a join key for anything.

Its legitimate use is as a **hint** about surface, read alongside a real
identifier.

**Confused with.** `gclid`, which is present on genuinely paid Google clicks and
is what you should be reading. `gad_source` present with `gclid` absent is a
reason for suspicion, not a reason to call the visit paid.

**Sources.** [Google Ads Help community on gad_source](https://support.google.com/google-ads/thread/246874922)

---

Numbat reads `gad_source` as a surface hint and never as a click.
[See how](https://numbat.io).
