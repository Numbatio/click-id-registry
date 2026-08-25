# Click ID Registry

**Which URL parameters, UTM values and referrer hosts identify the platform that sent a visit — and whether that visit was paid.**

One machine-readable file: [`registry.json`](registry.json). Validated against
[`schema.json`](schema.json) on every commit. Browse it as pages at
**[numbatio.github.io/click-id-registry](https://numbatio.github.io/click-id-registry)**.

```bash
curl -sL https://raw.githubusercontent.com/Numbatio/click-id-registry/main/registry.json
```

## Why this exists

Most published lists of ad click IDs are flat: a parameter, a platform, and an
implied "this means paid". That is wrong for four of them.

`fbclid`, `srsltid`, `epik` and `gad_source` are stamped on **organic** traffic
as well as paid. Meta's link shim adds `fbclid` to every outbound click from an
organic post, comment, DM or Group. Google adds `srsltid` to free Merchant
Center listings as well as paid Shopping ads. Pinterest adds `epik` to outbound
clicks from organic pins. `gad_source` is a small surface enum, not a per-click
token.

Treat those four as proof of paid traffic and you will report organic visits as
ad spend. This registry marks them `"confidence": "ambiguous"` and says why.

## What is in it

| Section | Answers |
| --- | --- |
| `click_ids` | Which platform stamped this parameter, and does it prove the click was paid |
| `paid_mediums` | Which `utm_medium` values mean paid |
| `email_mediums` | The organic email spellings, kept disjoint from the paid set |
| `ai_mediums` | The `ai-assistant` medium convention GA4 popularised |
| `utm_source_platform` | `utm_source` string to platform |
| `referrer_platform` | Referrer host to ad platform |
| `ai_platform` | Referrer host to AI assistant — ChatGPT, Claude, Perplexity, Gemini and the rest |
| `search_hosts` | Engines that sell no ads, so their traffic is organic search rather than referral |
| `platform_kind` | Whether a platform is search, social, ai or other |

## Reading a record

```json
{
  "parameter": "wbraid",
  "platform": "google",
  "confidence": "definitive",
  "paid": true,
  "per_click": true
}
```

- **`confidence`** — `definitive` means the platform stamps it only on a billed
  click. `ambiguous` means it appears on organic traffic too; corroborate with a
  paid `utm_medium` before calling the visit paid.
- **`paid`** — `true`, or `null` when `confidence` is `ambiguous`. Never `false`:
  absence of a click ID is not evidence of organic traffic.
- **`per_click`** — the platform mints a fresh value per click, so distinct
  values count distinct ad clicks. `srsltid` identifies a *listing* and
  `gad_source` is a constant enum, so neither counts a click.

## Two rules that are easy to get wrong

**`click_ids` is ordered, and the order matters.** When a URL carries more than
one identifier, earlier entries win. Reliable IDs sit above ambiguous ones, so a
Google Shopping link reshared to LinkedIn resolves to LinkedIn rather than to
Google. Preserve the order if you re-serialise the file.

**Host matching is label-anchored.** A host matches a domain when it *equals*
the domain or *ends with a dot plus* the domain. A bare substring test
misattributes wildly: `t.co` appears inside `chatgpt.com`, and `x.com` inside
`netflix.com`. Where hosts nest — `gemini.google.com` sits under `google.com` —
take the **longest** match, or every assistant collapses into the ad platform
hosting it.

## Use it

There is no package to install. Fetch the JSON, or vendor it.

```python
import json, urllib.request

URL = "https://raw.githubusercontent.com/Numbatio/click-id-registry/main/registry.json"
registry = json.load(urllib.request.urlopen(URL))

definitive = {r["parameter"] for r in registry["click_ids"] if r["paid"]}

def is_paid(query_params: dict) -> bool:
    return bool(definitive & query_params.keys())
```

## Contributing

Corrections are welcome, especially a parameter we have wrong or one we have
never seen. See [CONTRIBUTING.md](CONTRIBUTING.md). `registry.json` is
generated — open an issue rather than editing it by hand.

## Licence

Data is [CC BY 4.0](LICENSE-DATA). Use it anywhere, commercially included; keep
the attribution. Code and scripts are [MIT](LICENSE-CODE).

## Maintained by Numbat

Numbat measures traffic quality and signal emission for long-cycle B2B paid
media. This registry is the taxonomy our own classifier runs on.

- Site — <https://numbat.io>
- LinkedIn — <https://www.linkedin.com/company/numbatio/>
- YouTube — <https://www.youtube.com/@numbatio>
- Pinterest — <https://pinterest.com/numbatio>
- Reviews — <https://www.trustpilot.com/review/numbat.io>
- <https://linktr.ee/numbatio>
