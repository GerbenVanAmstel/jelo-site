"""Builds every page of jelo.design from _build/content.py.

Run from the repository root:   python3 _build/build.py
It rewrites index.html, 404.html, sitemap.xml, robots.txt and the page folders.
"""
import datetime
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import SITE, REGIONS, TOPICS, SERVICES, STEPS, REGION_IMAGES, LOCAL_IMAGES  # noqa: E402

SPRITE = open(os.path.join(HERE, "sprite.html"), encoding="utf-8").read()
TODAY = datetime.date.today().isoformat()


def version(rel):
    import hashlib
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


V_CSS = version("styles.css")
V_SITE = version("assets/site.js")
V_PRINT = version("assets/printshow.js")
PAGES = []  # (path, priority) for the sitemap


def e(text):
    return html.escape(text, quote=True)


def nowrap(text):
    for w in ("t-shirts", "T-shirts", "T-Shirts"):
        text = text.replace(w, f'<span class="nowrap">{w}</span>')
    return text


def join_towns(towns):
    return ", ".join(towns[:-1]) + " and " + towns[-1]


def fill(text, region):
    return text.format(region=region["name"], county=region["county"], towns=join_towns(region["towns"][:3]))


PHONE_ICON = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8z"/></svg>'
LOGO = '<svg class="logo{cls}" viewBox="0 0 300 88" role="img" aria-label="Jelo"><use href="#jelo-logo"/></svg>'
EYE = ('<svg class="{cls} eye" viewBox="236.82 41.45 35.57 20.89" aria-hidden="true">'
       '<path d="M 236.82 51.89 C 240.40 58.62 247.03 62.34 254.60 62.34 C 262.17 62.34 268.80 58.63 272.39 51.90 '
       'C 268.80 45.18 262.18 41.46 254.61 41.45 C 247.04 41.45 240.41 45.17 236.82 51.89 Z" style="fill: var(--eye-white, #fff)"/>'
       '<g clip-path="url(#eye-clip)"><circle class="eye__pupil" cx="254.59" cy="51.89" r="7.67" style="fill: var(--eye-pupil, #950000)"/></g>'
       '</svg>')
TEL = f'tel:{SITE["phone_link"]}'


def call_button(extra=""):
    return f'<a class="btn btn--primary{extra}" href="{TEL}">Call {SITE["phone_display"]}</a>'


# ---------------------------------------------------------------------------
# Page shell
# ---------------------------------------------------------------------------
def page(path, title, description, body, jsonld=None, priority="0.7", scripts=""):
    url = SITE["domain"] + path
    ld = ""
    if jsonld:
        ld = "\n".join(f'  <script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    topic_links = "\n".join(f'            <li><a href="/{t["slug"]}/">{e(t["name"])}</a></li>' for t in TOPICS)
    region_links = "\n".join(f'            <li><a href="/{r["slug"]}/">{e(r["name"])}</a></li>' for r in REGIONS)
    extra_scripts = "\n" + scripts if scripts else ""
    doc = f"""<!DOCTYPE html>
<html lang="en-GB" class="no-js">
<head>
  <script>document.documentElement.className = "js";</script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta name="theme-color" content="#950000">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:image" content="{SITE["domain"]}/assets/images/hero-team.webp">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v={V_CSS}">
{ld}
</head>
<body>

{SPRITE}
  <header class="nav">
    <div class="container nav__inner">
      <a href="/" class="nav__logo" aria-label="Jelo home">{LOGO.format(cls="")}</a>
      <nav class="nav__links" aria-label="Main">
        <a href="/#services">Services</a>
        <a href="/#occasions">Occasions</a>
        <a href="/#areas">Areas</a>
        <a href="#contact">Contact</a>
      </nav>
      <a class="btn btn--primary btn--small" href="{TEL}">
        {PHONE_ICON}
        <span class="hide-sm">{SITE["phone_display"]}</span><span class="show-sm">Call us</span>
      </a>
    </div>
  </header>

  <main id="top">
{body}
{cta_section()}
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer__cols">
        <div class="footer__brand">
          {LOGO.format(cls=" logo--footer")}
          <p>{e(SITE["tagline"])}.</p>
        </div>
        <div class="footer__col">
          <h4>What we print</h4>
          <ul>
{topic_links}
          </ul>
        </div>
        <div class="footer__col">
          <h4>Areas</h4>
          <ul>
{region_links}
          </ul>
        </div>
        <div class="footer__col">
          <h4>Contact</h4>
          <ul>
            <li><a href="{TEL}">{SITE["phone_display"]}</a></li>
            <li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>
          </ul>
        </div>
      </div>
      <p class="footer__legal">© <span id="year">2026</span> Jelo. All rights reserved.</p>
    </div>
  </footer>

  <script>document.getElementById('year').textContent = new Date().getFullYear();</script>
  <script src="/assets/site.js?v={V_SITE}" defer></script>{extra_scripts}
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404" else os.path.join(ROOT, "404.html")
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    if path != "/404":
        PAGES.append((path, priority))


# ---------------------------------------------------------------------------
# Shared sections
# ---------------------------------------------------------------------------
def cta_section():
    return f"""    <section id="contact" class="section">
      <div class="container">
        <div class="cta-box">
          {EYE.format(cls="cta-box__eye")}
          <h2>Got something to print?</h2>
          <p>Give us a call and tell us what you have in mind. Prefer to write it down? Send us an email.</p>
          <div class="cta-row cta-row--center">
            {call_button(" btn--large")}
          </div>
          <a class="cta-box__email" href="mailto:{SITE["email"]}">{SITE["email"]}</a>
        </div>
      </div>
    </section>"""


def steps_section():
    items = "\n".join(
        f"""          <li>
            <span class="step__num">{i:02d}</span>
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </li>""" for i, (t, d) in enumerate(STEPS, 1))
    return f"""    <section id="how-it-works" class="section section--red">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow eyebrow--light">How it works</p>
          <h2>From idea to finished order in three steps.</h2>
        </div>
        <ol class="steps">
{items}
        </ol>
      </div>
    </section>"""


def crumbs(items):
    parts = []
    for label, href in items:
        parts.append(f'<a href="{href}">{e(label)}</a>' if href else f'<span aria-current="page">{e(label)}</span>')
    sep = ' <span aria-hidden="true">/</span> '
    return f'<nav class="crumbs" aria-label="Breadcrumb">{sep.join(parts)}</nav>'


def crumbs_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": label, **({"item": SITE["domain"] + href} if href else {})}
            for i, (label, href) in enumerate(items, 1)
        ],
    }


def faq_ld(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
        ],
    }


def page_hero(crumb_items, eyebrow, h1, lead, image, alt):
    return f"""    <section class="hero hero--page">
      <div class="container">
        {crumbs(crumb_items)}
        <div class="hero__inner">
          <div class="hero__text">
            <p class="eyebrow">{e(eyebrow)}</p>
            <h1>{nowrap(e(h1))}</h1>
            <p class="lead">{e(lead)}</p>
            <div class="cta-row">
              {call_button()}
              <a class="link-arrow" href="mailto:{SITE["email"]}">or email us <span aria-hidden="true">→</span></a>
            </div>
          </div>
          <div class="hero__art">
            <img class="hero__img hero__img--wide" src="/assets/images/{image}" width="900" height="600" alt="{e(alt)}" fetchpriority="high">
          </div>
        </div>
      </div>
    </section>"""


def ideas_section(topic, heading):
    cards = "\n".join(
        f"""          <li class="card card--plain">
            <span class="card__num">{i:02d}</span>
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </li>""" for i, (t, d) in enumerate(topic["ideas"], 1))
    garments = "".join(f"<li>{e(g)}</li>" for g in topic["garments"])
    return f"""    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Ideas</p>
          <h2>{e(heading)}</h2>
        </div>
        <ul class="services">
{cards}
        </ul>
        <div class="garments">
          <h3>What we can print on</h3>
          <ul>{garments}</ul>
          <p>Something else in mind? <a href="{TEL}">Give us a call</a> and ask.</p>
        </div>
      </div>
    </section>"""


def faq_section(faqs):
    items = "\n".join(
        f"""          <details>
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>""" for q, a in faqs)
    return f"""    <section class="section section--warm">
      <div class="container container--narrow">
        <div class="section-head">
          <p class="eyebrow">Questions</p>
          <h2>Good to know.</h2>
        </div>
        <div class="faq">
{items}
        </div>
      </div>
    </section>"""


def links_section(eyebrow, heading, links):
    items = "\n".join(
        f'          <li><a href="{href}"><span>{e(label)}</span><span aria-hidden="true">→</span></a></li>' for label, href in links)
    return f"""    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{e(eyebrow)}</p>
          <h2>{e(heading)}</h2>
        </div>
        <ul class="link-list">
{items}
        </ul>
      </div>
    </section>"""


def topic_cards(region=None):
    cards = []
    for t in TOPICS:
        href = f'/{region["slug"]}/{t["slug"]}/' if region else f'/{t["slug"]}/'
        title = t["name"]
        img, alt = (f'local/{region["slug"]}-{t["slug"]}.webp', LOCAL_IMAGES[(region["slug"], t["slug"])]) if region else (t["image"], t["alt"])
        cards.append(f"""          <li>
            <a class="card card--link" href="{href}">
              <img class="card__img" src="/assets/images/{img}" width="900" height="600" alt="{e(alt)}" loading="lazy">
              <h3>{e(title)}</h3>
              <p>{e(t["card"])}</p>
              <span class="card__more">Find out more <span aria-hidden="true">→</span></span>
            </a>
          </li>""")
    return '        <ul class="services">\n' + "\n".join(cards) + "\n        </ul>"


def printshow_section():
    steps = [
        ("Plain workwear", "Start with the garments your team already likes, or ask us to suggest some."),
        ("Your logo goes on", "We print or embroider your design, exactly where we agreed it would go."),
        ("Ready to wear", "Your whole team looks the part, from the first shift."),
    ]
    items = "\n".join(
        f"""            <li{' class="is-on"' if i == 1 else ''}><span class="printshow__n">{i:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>"""
        for i, (t, d) in enumerate(steps, 1))
    return f"""    <section class="printshow" aria-label="From plain workwear to printed">
      <div class="printshow__sticky">
        <div class="container printshow__inner">
          <div class="printshow__text">
            <p class="eyebrow">From plain to printed</p>
            <h2>Watch your logo go on.</h2>
            <ol class="printshow__steps">
{items}
            </ol>
            <div class="printshow__bar" aria-hidden="true"><i></i></div>
          </div>
          <div class="printshow__frame">
            <img class="printshow__img" src="/assets/images/print-worker.webp" srcset="/assets/images/print-worker-640.webp 640w, /assets/images/print-worker.webp 1024w" sizes="(max-width: 960px) 80vw, 40vw" width="1024" height="1280" alt="A man in a charcoal sweatshirt in a print workshop, with the Jelo logo printed on his chest" loading="lazy">
            <svg class="printshow__logo" viewBox="0 0 300 88" aria-hidden="true"><use href="#jelo-logo"/></svg>
            <canvas class="printshow__canvas" aria-hidden="true"></canvas>
          </div>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def build_home():
    service_cards = []
    for i, (title, desc, img, alt, href) in enumerate(SERVICES, 1):
        inner = f"""              <img class="card__img" src="/assets/images/{img}" width="900" height="600" alt="{e(alt)}" loading="lazy">
              <span class="card__num">{i:02d}</span>
              <h3>{e(title)}</h3>
              <p>{e(desc)}</p>"""
        if href:
            service_cards.append(f'          <li>\n            <a class="card card--link" href="{href}">\n{inner}\n              <span class="card__more">Find out more <span aria-hidden="true">→</span></span>\n            </a>\n          </li>')
        else:
            service_cards.append(f'          <li class="card">\n{inner}\n          </li>')
    region_links = "\n".join(
        f'          <li><a href="/{r["slug"]}/"><span>{e(r["name"])}<small>{e(r["county"])}</small></span><span aria-hidden="true">→</span></a></li>' for r in REGIONS)
    body = f"""    <section class="hero">
      <div class="container hero__inner">
        <div class="hero__text">
          <p class="eyebrow">{e(SITE["tagline"])}</p>
          <h1>Your brand, on everything your team wears.</h1>
          <p class="lead">Workwear, t-shirts, hoodies and personalised apparel. From a single custom gift to a full team order, give us a call and we’ll talk you through it.</p>
          <div class="cta-row">
            {call_button()}
            <a class="link-arrow" href="#services">See our services <span aria-hidden="true">→</span></a>
          </div>
        </div>
        <div class="hero__art">
          <img class="hero__img" src="/assets/images/hero-team.webp" width="1000" height="1000" alt="Three people in a print workshop wearing custom printed t-shirts and a hoodie with bold graphic designs" fetchpriority="high">
          <div class="hero__badge" aria-hidden="true">
            {EYE.format(cls="hero__eye")}
          </div>
        </div>
      </div>
    </section>

{printshow_section()}

    <section id="services" class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">What we do</p>
          <h2>Printed and personalised, done properly.</h2>
          <p class="sub">Whatever you need on fabric, we can make it. Tell us about your logo or idea and we’ll handle the rest.</p>
        </div>
        <ul class="services">
{chr(10).join(service_cards)}
        </ul>
      </div>
    </section>

{steps_section()}

    <section id="occasions" class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Occasions</p>
          <h2>Something to celebrate?</h2>
          <p class="sub">Hen dos, stag weekends, baby showers and more. Here’s some of what we print most.</p>
        </div>
{topic_cards()}
      </div>
    </section>

    <section id="areas" class="section section--warm">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Areas we cover</p>
          <h2>Printing for Essex and Suffolk.</h2>
          <p class="sub">We print for people and businesses in and around Colchester, Chelmsford and Ipswich.</p>
        </div>
        <ul class="link-list link-list--areas">
{region_links}
        </ul>
      </div>
    </section>
"""
    org = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": SITE["name"],
        "url": SITE["domain"] + "/",
        "telephone": SITE["phone_link"],
        "email": SITE["email"],
        "description": SITE["tagline"],
        "image": SITE["domain"] + "/assets/images/hero-team.webp",
        "areaServed": [{"@type": "City", "name": r["name"]} for r in REGIONS],
    }
    page("/", "Jelo — Custom printing & personalised apparel",
         f"Jelo prints workwear, custom t-shirts, hoodies and personalised apparel in Colchester, Chelmsford and Ipswich. Call {SITE['phone_display']}.",
         body, [org], priority="1.0", scripts=f'  <script type="module" src="/assets/printshow.js?v={V_PRINT}"></script>')


def build_topic(t):
    path = f'/{t["slug"]}/'
    items = [("Home", "/"), (t["name"], None)]
    body = "\n\n".join([
        page_hero(items, t["eyebrow"], t["h1"], t["intro"], t["image"], t["alt"]),
        ideas_section(t, "What we can print for you."),
        steps_section(),
        faq_section(t["faqs"]),
        links_section("Near you", f"{t['name']} printing near you.",
                      [(f"{t['name']} in {r['name']}", f'/{r["slug"]}/{t["slug"]}/') for r in REGIONS]),
    ])
    page(path, f"{t['name']} — custom printing | Jelo",
         f"{t['intro'][:140].rsplit(' ', 1)[0]}… Call {SITE['phone_display']}.",
         body, [crumbs_ld(items[:1] + [(t["name"], path)]), faq_ld(t["faqs"])], priority="0.8")


def build_region(r):
    path = f'/{r["slug"]}/'
    items = [("Home", "/"), (r["name"], None)]
    hero = page_hero(items, f"{r['name']}, {r['county']}", f"Custom printing & personalised apparel in {r['name']}.",
                     r["intro"], f'local/region-{r["slug"]}.webp', REGION_IMAGES[r["slug"]])
    hero = hero.replace(f'hero__img--wide" src="/assets/images/local/region-{r["slug"]}.webp" width="900" height="600"',
                        f'hero__img--wide" src="/assets/images/local/region-{r["slug"]}.webp" width="1000" height="1000"')
    towns = "".join(f"<li>{e(x)}</li>" for x in r["towns"])
    body = "\n\n".join([
        hero,
        f"""    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">What we print in {e(r["name"])}</p>
          <h2>Pick what you’re planning.</h2>
        </div>
{topic_cards(r)}
      </div>
    </section>""",
        steps_section(),
        f"""    <section class="section section--warm">
      <div class="container container--narrow">
        <div class="section-head">
          <p class="eyebrow">Areas</p>
          <h2>{e(r["name"])} and nearby.</h2>
          <p class="sub">{e(r["area"])}</p>
        </div>
        <ul class="towns">{towns}</ul>
      </div>
    </section>""",
    ])
    page(path, f"Custom T-Shirt Printing & Personalised Apparel in {r['name']} | Jelo",
         f"Custom t-shirts, workwear and personalised apparel in {r['name']}, {r['county']}. Hen and stag tees, baby showers, pyjamas and more. Call {SITE['phone_display']}.",
         body, [crumbs_ld(items[:1] + [(r["name"], path)])], priority="0.8")


def build_local(t, r, idx):
    path = f'/{r["slug"]}/{t["slug"]}/'
    items = [("Home", "/"), (r["name"], f'/{r["slug"]}/'), (t["name"], None)]
    lead = fill(t["local"][idx % len(t["local"])], r)
    faqs = list(t["faqs"]) + [(
        f"Do you cover {join_towns(r['towns'][:3])}?",
        f"Yes. We print for customers across {r['name']} and nearby, including {join_towns(r['towns'])}. Give us a call to talk about collection or delivery.")]
    other_topics = [(f"{x['name']} in {r['name']}", f'/{r["slug"]}/{x["slug"]}/') for x in TOPICS if x is not t]
    other_regions = [(f"{t['name']} in {x['name']}", f'/{x["slug"]}/{t["slug"]}/') for x in REGIONS if x is not r]
    body = "\n\n".join([
        page_hero(items, f"{t['eyebrow']} · {r['name']}", fill(t["h1_local"], r), lead,
                  f'local/{r["slug"]}-{t["slug"]}.webp', LOCAL_IMAGES[(r["slug"], t["slug"])]),
        ideas_section(t, f"What we can print for you in {r['name']}."),
        steps_section(),
        f"""    <section class="section section--warm">
      <div class="container container--narrow">
        <div class="section-head">
          <p class="eyebrow">Areas</p>
          <h2>{e(t["name"])} across {e(r["name"])}.</h2>
          <p class="sub">{e(r["area"])}</p>
        </div>
      </div>
    </section>""",
        faq_section(faqs),
        links_section(f"More in {r['name']}", f"Also printing in {r['name']}.", other_topics + [(f"Everything we print in {r['name']}", f'/{r["slug"]}/')]),
        links_section("Other areas", f"{t['name']} elsewhere.", other_regions + [(f"{t['name']} — all areas", f'/{t["slug"]}/')]),
    ])
    title = f"{t['keyword'][0].upper() + t['keyword'][1:]} in {r['name']} | Jelo"
    desc = f"{lead[:150].rsplit(' ', 1)[0]}… Call {SITE['phone_display']}."
    page(path, title, desc, body,
         [crumbs_ld([("Home", "/"), (r["name"], f'/{r["slug"]}/'), (t["name"], path)]), faq_ld(faqs)], priority="0.6")


def build_404():
    body = f"""    <section class="hero hero--page">
      <div class="container">
        <div class="hero__text hero__text--center">
          {EYE.format(cls="notfound__eye")}
          <h1>Page not found.</h1>
          <p class="lead">We couldn’t find that page. Head back to the homepage, or give us a call.</p>
          <div class="cta-row cta-row--center">
            <a class="btn btn--primary" href="/">Back to the homepage</a>
          </div>
        </div>
      </div>
    </section>"""
    page("/404", "Page not found | Jelo", "This page could not be found.", body)


def build_sitemap():
    urls = "\n".join(
        f"  <url><loc>{SITE['domain']}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['domain']}/sitemap.xml\n")


if __name__ == "__main__":
    build_home()
    for t in TOPICS:
        build_topic(t)
    for r in REGIONS:
        build_region(r)
    for ri, r in enumerate(REGIONS):
        for ti, t in enumerate(TOPICS):
            build_local(t, r, ri + ti)
    build_404()
    build_sitemap()
    print(f"Built {len(PAGES)} pages + 404, sitemap.xml and robots.txt")
