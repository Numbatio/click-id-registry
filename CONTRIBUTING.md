# Contributing

Corrections are the most useful thing you can send. A parameter we have wrong
costs every consumer of this file a wrong number.

## Do not edit `registry.json`

It is generated from Numbat's classifier and overwritten on every release. A
pull request that edits it by hand will be closed with an apology.

Open an issue instead. Say:

- the parameter, UTM value or referrer host,
- the platform that stamps it,
- whether it appears on organic traffic as well as paid,
- and a link to something that shows it — platform documentation, a support
  thread, or a real URL with the value in it.

That last one matters. We add nothing on assertion alone.

## Prose pages

Everything in `docs/` is hand-written and pull requests are welcome. One file
per parameter, named for the parameter. Keep to the existing shape:

- **What it is** — one or two sentences.
- **How to read it** — what presence proves, and what it does not.
- **Confused with** — the neighbouring parameters.
- **Sources** — links.

Write plainly. Short sentences, active voice. No marketing.

## What we will not accept

- Unsourced additions.
- Reordering `click_ids`. The order is precedence and it is load-bearing.
- Links to unrelated sites in page bodies.

## Licence of contributions

Contributions to the data are published under CC BY 4.0, and contributions to
scripts under MIT. By opening a pull request you agree to that.
