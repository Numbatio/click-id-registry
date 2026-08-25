#!/usr/bin/env python3
"""Generate the static site from registry.json and docs/*.md.

    python scripts/build_site.py [--out site]

Every page is derived from the data. Prose in docs/ is optional: a parameter
with no page still renders from its record, so adding an entry upstream can
never produce a broken link.
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://numbatio.github.io/click-id-registry"

LINKS = [
    ("Numbat Analytics", "https://numbat.io"),
    ("LinkedIn", "https://www.linkedin.com/company/numbatio/"),
    ("YouTube", "https://www.youtube.com/@numbatio"),
    ("Pinterest", "https://pinterest.com/numbatio"),
    ("Reviews", "https://www.trustpilot.com/review/numbat.io"),
    ("Linktree", "https://linktr.ee/numbatio"),
]

# A plausible landing URL per platform, so the specimen strip shows the
# parameter where a reader actually meets it rather than in isolation.
SPECIMEN = {
    "google": "utm_source=google&utm_medium=cpc",
    "microsoft": "utm_source=bing&utm_medium=cpc",
    "linkedin": "utm_source=linkedin&utm_medium=paidsocial",
    "meta": "utm_source=facebook&utm_medium=paidsocial",
    "reddit": "utm_source=reddit&utm_medium=cpc",
    "tiktok": "utm_source=tiktok&utm_medium=paidsocial",
    "x": "utm_source=x&utm_medium=paidsocial",
    "snapchat": "utm_source=snapchat&utm_medium=paidsocial",
    "pinterest": "utm_source=pinterest&utm_medium=paidsocial",
    "yandex": "utm_source=yandex&utm_medium=cpc",
    "taboola": "utm_source=taboola&utm_medium=display",
    "outbrain": "utm_source=outbrain&utm_medium=display",
}
SAMPLE_VALUE = {
    "gad_source": "1",
    "srsltid": "AfmBOoq7X2vN1kPd",
}

PRODUCT = {
    "google": "Google Ads",
    "microsoft": "Microsoft Advertising",
    "linkedin": "LinkedIn Ads",
    "meta": "Meta",
    "reddit": "Reddit Ads",
    "tiktok": "TikTok Ads",
    "x": "X Ads",
    "snapchat": "Snapchat Ads",
    "pinterest": "Pinterest",
    "yandex": "Yandex Direct",
    "taboola": "Taboola",
    "outbrain": "Outbrain",
}


def e(text: str) -> str:
    """Escape for HTML. Everything in the registry is data, never markup."""
    return html.escape(str(text), quote=True)


def render_markdown(text: str) -> str:
    """A deliberately small Markdown subset: what docs/ actually uses.

    A dependency would buy paragraph edge cases we do not write. The parser
    handles headings, paragraphs, unordered lists, thematic breaks, and the
    inline run of code, bold, and links.
    """
    blocks: list[str] = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index].rstrip()
        if not line:
            index += 1
        elif line.startswith("# "):
            blocks.append(f"<h1>{inline(line[2:])}</h1>")
            index += 1
        elif line.startswith("## "):
            blocks.append(f"<h2>{inline(line[3:])}</h2>")
            index += 1
        elif line.startswith("---"):
            blocks.append('<hr class="rule">')
            index += 1
        elif line.startswith("- "):
            items = []
            while index < len(lines) and lines[index].startswith("- "):
                item = lines[index][2:]
                index += 1
                while index < len(lines) and lines[index].startswith("  "):
                    item += " " + lines[index].strip()
                    index += 1
                items.append(f"<li>{inline(item)}</li>")
            blocks.append("<ul>" + "".join(items) + "</ul>")
        else:
            paragraph = [line]
            index += 1
            while index < len(lines) and lines[index].strip() and not lines[
                index
            ].startswith(("- ", "#", "---")):
                paragraph.append(lines[index].strip())
                index += 1
            blocks.append(f"<p>{inline(' '.join(paragraph))}</p>")
    return "\n".join(blocks)


def inline(text: str) -> str:
    out = e(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2" rel="noopener">\1</a>',
        out,
    )
    # Relative links between doc pages become site paths.
    out = re.sub(r"\[([^\]]+)\]\(([a-zA-Z0-9_]+)\.md\)", r'<a href="../\2/">\1</a>', out)
    return out


def mark(confidence: str) -> str:
    """Shape first, colour second, so the state survives greyscale."""
    fill = "full" if confidence == "definitive" else "half"
    return f'<span class="mark mark-{fill}" aria-hidden="true"></span>'


def specimen(record: dict) -> str:
    parameter = record["parameter"]
    prefix = SPECIMEN.get(record["platform"], "utm_source=" + record["platform"])
    value = SAMPLE_VALUE.get(parameter, "EAIaIQobChMIx7Tq4vSl")
    return (
        '<div class="specimen" role="img" aria-label="'
        f'The {e(parameter)} parameter shown inside a landing page URL">'
        '<span class="dim">https://example.com/pricing?</span>'
        f'<span class="dim">{e(prefix)}&amp;</span>'
        f'<span class="hit">{e(parameter)}</span>'
        f'<span class="dim">={e(value)}</span>'
        "</div>"
    )


def head(title: str, description: str, canonical: str, depth: int) -> str:
    root = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="wordmark" href="{root}index.html">Click&nbsp;ID&nbsp;Registry</a>
  <span class="by">an open dataset from <a href="https://numbat.io">Numbat</a></span>
</header>
<main id="main">
"""


def foot() -> str:
    links = "".join(
        f'<li><a href="{e(url)}" rel="noopener">{e(label)}</a></li>' for label, url in LINKS
    )
    return f"""</main>
<footer class="bottom">
  <div class="foot-grid">
    <div>
      <p class="foot-lede">Maintained by Numbat, which measures traffic quality
      and signal emission for long-cycle B2B paid media. This registry is the
      taxonomy our own classifier runs on.</p>
      <p class="foot-licence">Data licensed <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC&nbsp;BY&nbsp;4.0</a>. Keep the attribution.</p>
    </div>
    <ul class="foot-links">{links}</ul>
  </div>
</footer>
</body>
</html>
"""


def build_index(registry: dict, out: pathlib.Path) -> None:
    records = registry["click_ids"]
    ambiguous = [r for r in records if r["confidence"] == "ambiguous"]

    rows = []
    for record in records:
        parameter = record["parameter"]
        state = record["confidence"]
        rows.append(
            f'<a class="plate-cell {state}" href="{e(parameter.lower())}/">'
            f"{mark(state)}"
            f'<code class="plate-param">{e(parameter)}</code>'
            f'<span class="plate-platform">{e(record["platform"])}</span>'
            "</a>"
        )

    body = [
        '<section class="hero">',
        '<p class="eyebrow">Open dataset · version '
        f'{e(registry["version"])}</p>',
        "<h1>Eighteen parameters tell you a visit came from an ad platform.<br>"
        "<em>Four of them are not what people think.</em></h1>",
        "<p class=\"lede\">Every flat list of ad click IDs marks "
        "<code>fbclid</code> as paid traffic. Meta stamps it on organic posts, "
        "comments, direct messages and Groups too. So do Google on free "
        "Merchant Center listings, and Pinterest on organic pins. This registry "
        "says which parameters prove a paid click, which only look like they "
        "do, and why.</p>",
        '<div class="hero-actions">',
        '<a class="btn" href="registry.json">registry.json</a>',
        '<a class="btn btn-quiet" href="schema.json">schema.json</a>',
        "</div>",
        "</section>",
        '<section class="plate-wrap">',
        '<div class="section-head"><h2>The parameters</h2>'
        '<p class="key">'
        f'{mark("definitive")}<span>definitive — only on a billed click</span>'
        f'{mark("ambiguous")}<span>ambiguous — organic traffic carries it too</span>'
        "</p></div>",
        '<p class="note">Ordered by precedence. When a URL carries more than '
        "one identifier, the earlier one wins, so a Shopping link reshared to "
        "LinkedIn resolves to LinkedIn.</p>",
        '<div class="plate">' + "".join(rows) + "</div>",
        "</section>",
        '<section class="warn">',
        f"<h2>The {len(ambiguous)} to be careful with</h2>",
        '<div class="warn-grid">',
    ]
    for record in ambiguous:
        parameter = record["parameter"]
        body.append(
            f'<a class="warn-card" href="{e(parameter.lower())}/">'
            f'<code>{e(parameter)}</code>'
            f'<span class="warn-platform">{e(PRODUCT.get(record["platform"], record["platform"]))}</span>'
            f'<span class="warn-why">{e(WHY[parameter])}</span></a>'
        )
    body += ["</div>", "</section>"]

    body.append(table_section("Paid mediums", "utm_medium values that mean paid. Compared with non-alphanumerics stripped, so paid-social matches paidsocial.", registry["paid_mediums"]))
    body.append(table_section("Email mediums", "The organic email spellings, kept deliberately disjoint from the paid set.", registry["email_mediums"]))
    body.append(map_section("Referrer host to platform", "Matched label-anchored: the host equals the domain or ends with a dot plus the domain. A substring test puts t.co inside chatgpt.com.", registry["referrer_platform"]))
    body.append(map_section("Referrer host to AI assistant", "Host only, because no assistant mints a click ID or tags its outbound links. Where hosts nest, take the longest match or every assistant collapses into the ad platform hosting it.", registry["ai_platform"]))
    body.append(map_section("utm_source to platform", "The source strings we resolve.", registry["utm_source_platform"]))
    body.append(table_section("Organic search hosts", "Engines that sell no ads. Without them an organic visit from one reads as a referral, which puts search demand in the row used for partnerships and PR.", registry["search_hosts"]))

    description = (
        "Which URL parameters, UTM values and referrer hosts identify the "
        "platform that sent a visit, and whether it was paid. 18 ad click IDs, "
        "4 of them ambiguous. Open data, CC BY 4.0."
    )
    page = head("Click ID Registry — ad platform URL parameters", description, BASE + "/", 0)
    page += "\n".join(body) + foot()
    (out / "index.html").write_text(page)


WHY = {
    "fbclid": "Stamped on outbound clicks from organic posts, comments, DMs and Groups.",
    "srsltid": "Merchant Center serves free listings as well as paid Shopping ads.",
    "epik": "Stamped on outbound clicks from organic pins, which keep running for years.",
    "gad_source": "A surface enum, not a per-click token. A few values recur on every visit.",
}


def table_section(title: str, note: str, values: list[str]) -> str:
    chips = "".join(f"<code>{e(v)}</code>" for v in values)
    return (
        f'<section class="tax"><div class="section-head"><h2>{e(title)}</h2></div>'
        f'<p class="note">{e(note)}</p><div class="chips">{chips}</div></section>'
    )


def map_section(title: str, note: str, mapping: dict) -> str:
    rows = "".join(
        f"<tr><td><code>{e(key)}</code></td><td>{e(value)}</td></tr>"
        for key, value in mapping.items()
    )
    return (
        f'<section class="tax"><div class="section-head"><h2>{e(title)}</h2></div>'
        f'<p class="note">{e(note)}</p>'
        f'<div class="tablewrap"><table><tbody>{rows}</tbody></table></div></section>'
    )


def build_record(record: dict, prose: str | None, out: pathlib.Path) -> None:
    parameter = record["parameter"]
    slug = parameter.lower()
    state = record["confidence"]
    platform = record["platform"]
    product = PRODUCT.get(platform, platform)

    paid = "proves paid" if record["paid"] else "does not prove paid"
    facts = [
        ("Platform", e(product)),
        ("Confidence", f'{mark(state)}<span class="fact-state {state}">{e(state)}</span>'),
        ("Paid", e(paid)),
        ("Per click", "yes — distinct values count distinct clicks" if record["per_click"] else "no — do not count distinct values as clicks"),
    ]
    fact_html = "".join(
        f'<div class="fact"><dt>{label}</dt><dd>{value}</dd></div>' for label, value in facts
    )

    description = (
        f"{parameter} is {product}'s URL parameter. It {paid}. "
        "What it is, how to read it, and what it is confused with."
    )

    body = [
        '<article class="record">',
        f'<p class="eyebrow"><a href="../index.html">Registry</a> / <span>{e(parameter)}</span></p>',
        f'<h1 class="param">{e(parameter)}</h1>',
        specimen(record),
        f'<dl class="facts">{fact_html}</dl>',
    ]
    if prose:
        rendered = render_markdown(prose)
        # The prose file repeats the parameter as its own h1; the page already
        # has one, and two would be a structural lie about the document.
        rendered = re.sub(r"^<h1>.*?</h1>\s*", "", rendered, count=1)
        rendered = re.sub(r"^<p><strong>.*?</strong></p>\s*", "", rendered, count=1)
        body.append(f'<div class="prose">{rendered}</div>')
    else:
        body.append(
            '<div class="prose"><p>No prose page yet. The record above is '
            "generated from the dataset. Corrections and additions are "
            f'<a href="{BASE}">welcome</a>.</p></div>'
        )
    body.append(
        '<p class="record-json">In the data: '
        f'<a href="../registry.json">registry.json</a> → '
        f'<code>click_ids[{e(parameter)}]</code></p>'
    )
    body.append("</article>")

    page = head(
        f"{parameter} — {product} URL parameter · Click ID Registry",
        description,
        f"{BASE}/{slug}/",
        1,
    )
    page += "\n".join(body) + foot()
    directory = out / slug
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "index.html").write_text(page)


def build_sitemap(registry: dict, out: pathlib.Path) -> None:
    urls = [f"{BASE}/"] + [
        f"{BASE}/{r['parameter'].lower()}/" for r in registry["click_ids"]
    ]
    seen: list[str] = []
    for url in urls:
        if url not in seen:
            seen.append(url)
    entries = "".join(f"<url><loc>{e(u)}</loc></url>" for u in seen)
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{entries}</urlset>\n"
    )
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="site")
    args = parser.parse_args()

    out = pathlib.Path(args.out)
    if not out.is_absolute():
        out = ROOT / out
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    registry = json.loads((ROOT / "registry.json").read_text())

    build_index(registry, out)
    for record in registry["click_ids"]:
        page = ROOT / "docs" / f"{record['parameter'].lower()}.md"
        build_record(record, page.read_text() if page.exists() else None, out)
    build_sitemap(registry, out)
    shutil.copy(ROOT / "style.css", out / "style.css")
    shutil.copy(ROOT / "registry.json", out / "registry.json")
    shutil.copy(ROOT / "schema.json", out / "schema.json")
    # IndexNow ownership key(s): any *.txt at the repo root whose name is a hex
    # token. Search engines fetch it to verify a submission came from the owner.
    for key in ROOT.glob("*.txt"):
        if re.fullmatch(r"[0-9a-f]{8,}", key.stem):
            shutil.copy(key, out / key.name)
    # Search-engine ownership files served verbatim at the site root: Google
    # Search Console (googleXXor.html) and Bing (BingSiteAuth.xml).
    for token in list(ROOT.glob("google*.html")) + list(ROOT.glob("BingSiteAuth.xml")):
        shutil.copy(token, out / token.name)

    pages = len(list(out.rglob("index.html")))
    print(f"built {pages} pages into {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
