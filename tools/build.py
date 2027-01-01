#!/usr/bin/env python3
"""Keeps the website's shared parts in sync. The pages are plain HTML and
are served as they are (no build step on the server); this script rewrites,
in place:

  <!-- guild:head -->…<!-- /guild:head -->      meta, Open Graph, styles
  <!-- guild:nav -->…<!-- /guild:nav -->        header (current page marked)
  <!-- guild:footer -->…<!-- /guild:footer -->  footer
  <i data-icon="name"></i> (or an already inlined <svg data-icon>)  Lucide icon
  <pre class="code-block">                    gets tabindex="0" (scrollable)

  python3 apps/website/tools/build.py          # rewrite pages
  python3 apps/website/tools/build.py --check  # CI: fail if a page is stale
"""
import html
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = "https://factoriato.com/guild/"
ICONS = json.load(open(os.path.join(ROOT, "tools", "icons.json")))

# path → (title, description, product accent, nav key)
PAGES = {
    "index.html": ("Guild: open-source game backend, analytics and A/B testing for Unity and Godot",
                   "Players and cloud saves, Remote Config, leaderboards, co-op lobbies with a relay, analytics and experiments. One SDK for Unity and Godot, running on your own servers.",
                   "guild", ""),
    "squire/index.html": ("Squire: the game backend · Guild",
                          "Anonymous players, cloud saves, Remote Config with versions and rollback, leaderboards and co-op lobbies with a UDP relay, for Unity and Godot.",
                          "squire", "squire"),
    "lantern/index.html": ("Lantern: game analytics and crash reports · Guild",
                           "Retention, funnels, events, crash grouping and release health for your game, with an offline event queue in the SDK and clear retention rules.",
                           "lantern", "lantern"),
    "crossroads/index.html": ("Crossroads: A/B testing and rollouts · Guild",
                              "Experiments and gradual rollouts on Remote Config values, with deterministic assignment on the device, guardrails and honest statistics.",
                              "crossroads", "crossroads"),
    "pricing/index.html": ("Pricing · Guild", "Self-hosting Guild is free and open source. Managed hosting is coming soon.", "guild", "pricing"),
    "docs/index.html": ("Quickstart · Guild docs", "Run Guild, add the Unity or Godot SDK, sign in a player, save data, read Remote Config, send events and get an experiment variant.", "guild", "docs"),
    "self-hosting/index.html": ("Self-hosting · Guild", "Run the whole Guild suite on one server with Docker Compose: requirements, install, first-run setup, TLS, backups and upgrades.", "guild", "self-hosting"),
}

NAV = [("squire", "squire/", "Squire"), ("lantern", "lantern/", "Lantern"), ("crossroads", "crossroads/", "Crossroads"),
       ("pricing", "pricing/", "Pricing"), ("docs", "docs/", "Docs"), ("self-hosting", "self-hosting/", "Self-hosting")]


def icon(name):
    if name not in ICONS:
        raise SystemExit(f"unknown icon {name!r} (add it to tools/icons.json)")
    return (f'<svg class="icon" data-icon="{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def head(rel, up):
    title, desc, _, _ = PAGES[rel]
    url = SITE + (rel[: -len("index.html")])
    t, d = html.escape(title), html.escape(desc)
    return f"""<!-- guild:head -->
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Guild by Factoriato">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#243FA8">
  <link rel="icon" type="image/svg+xml" href="{up}assets/logos/favicon.svg">
  <link rel="apple-touch-icon" href="{up}assets/logos/apple-touch-icon.png">
  <link rel="stylesheet" href="{up}assets/base.css">
  <link rel="stylesheet" href="{up}assets/site.css">
  <script src="{up}assets/site.js" defer></script>
  <!-- /guild:head -->"""


def nav(rel, up):
    key = PAGES[rel][3]
    links = "".join(f'<a href="{up}{href}"{" aria-current=\"page\"" if k == key else ""}>{label}</a>' for k, href, label in NAV)
    return f"""<!-- guild:nav -->
<a class="skip" href="#main">Skip to content</a>
<header class="site-nav">
  <a class="logo" href="{up or './'}"><img src="{up}assets/logos/guild-lockup.svg" alt="Guild" width="112" height="30"></a>
  <nav class="links" aria-label="Main">{links}</nav>
  <div class="nav-spacer"></div>
  <a class="by" href="https://factoriato.com/">by Factoriato</a>
  <a class="btn btn-primary" href="{up}self-hosting/">Get Guild</a>
  <details class="site-menu"><summary aria-label="Menu">{icon("menu")}</summary><nav aria-label="Main (mobile)">{links}<a href="https://factoriato.com/">Factoriato</a></nav></details>
</header>
<!-- /guild:nav -->"""


def footer(up):
    return f"""<!-- guild:footer -->
<footer class="site-footer">
  <div class="foot-grid">
    <div>
      <a class="logo" href="{up or './'}"><img src="{up}assets/logos/guild-lockup.svg" alt="Guild" width="104" height="28"></a>
      <p class="mt-8" style="max-width:300px">Open-source game backend, analytics and A/B testing for Unity and Godot. Made by <a href="https://factoriato.com/">Factoriato</a>.</p>
    </div>
    <div><h2>Products</h2><a href="{up}squire/">Squire</a><a href="{up}lantern/">Lantern</a><a href="{up}crossroads/">Crossroads</a><a href="{up}pricing/">Pricing</a></div>
    <div><h2>Developers</h2><a href="{up}docs/">Quickstart</a><a href="{up}self-hosting/">Self-hosting</a><a href="https://github.com/factoriato/guild-server">Server source</a><a href="https://github.com/factoriato/guild-unity">Unity SDK</a><a href="https://github.com/factoriato/guild-godot">Godot SDK</a></div>
    <div><h2>Factoriato</h2><a href="https://factoriato.com/">factoriato.com</a><a href="https://factoriato.com/feedback/?app=other">Contact</a><a href="https://factoriato.com/privacy/">Privacy</a><a href="https://factoriato.com/terms/">Terms</a></div>
  </div>
  <div class="foot-bottom"><span>© 2027 Factoriato</span><span>Servers and console AGPL-3.0 · SDKs MIT · The Guild name and logos are trademarks</span></div>
</footer>
<!-- /guild:footer -->"""


def render(rel, src):
    up = "../" * rel.count("/")
    out = re.sub(r"<!-- guild:head -->.*?<!-- /guild:head -->", lambda _: head(rel, up), src, flags=re.S)
    out = re.sub(r"<!-- guild:nav -->.*?<!-- /guild:nav -->", lambda _: nav(rel, up), out, flags=re.S)
    out = re.sub(r"<!-- guild:footer -->.*?<!-- /guild:footer -->", lambda _: footer(up), out, flags=re.S)
    out = re.sub(r'<i data-icon="([a-z0-9-]+)"></i>|<svg class="icon" data-icon="([a-z0-9-]+)".*?</svg>', lambda m: icon(m.group(1) or m.group(2)), out, flags=re.S)
    # Code blocks can scroll sideways, so keyboard users must be able to focus them.
    out = re.sub(r'<pre class="code-block"(?! tabindex)', '<pre class="code-block" tabindex="0"', out)
    accent = PAGES[rel][2]
    out = re.sub(r'<body[^>]*>', f'<body class="product-{accent}">', out, count=1)
    return out


def main():
    check = "--check" in sys.argv
    stale = []
    for rel in PAGES:
        path = os.path.join(ROOT, rel)
        src = open(path).read()
        for marker in ("guild:head", "guild:nav", "guild:footer"):
            if f"<!-- {marker} -->" not in src:
                raise SystemExit(f"{rel}: missing <!-- {marker} --> block")
        out = render(rel, src)
        if out != src:
            stale.append(rel)
            if not check:
                open(path, "w").write(out)
    if check and stale:
        print("Website pages are out of date (run python3 apps/website/tools/build.py):\n  " + "\n  ".join(stale))
        return 1
    print("website: " + ("ok" if check else f"{len(stale)} page(s) updated"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
