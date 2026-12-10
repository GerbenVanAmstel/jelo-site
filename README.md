# jelo.design

The website for Jelo: plain HTML and CSS on GitHub Pages, with the custom domain `jelo.design`. All pages are generated from one template by a small Python script, so they always share the same menu, footer and style.

## Files

- `_build/content.py`: **all the words on the site**: areas, topics, ideas, FAQs, phone and email
- `_build/build.py`: the generator that turns `content.py` into the pages
- `index.html` and the page folders (`colchester/`, `hen-parties/`, `colchester/hen-parties/` …): generated pages, don't edit them by hand
- `sitemap.xml`, `robots.txt`, `404.html`: generated too
- `styles.css`: colours, fonts and layout
- `CNAME`: tells GitHub Pages to use `jelo.design`
- `assets/favicon.svg`: the browser tab icon (the eye)
- `assets/jelo-logo.svg`: the original logo file
- `assets/images/`: the hero and service photos (AI-generated examples; swap in your own photos with the same file names to replace them)

## Publish on GitHub Pages

1. Create a new repository on GitHub (for example `jelo-site`) and upload all of these files to it, keeping the folder structure.
2. In the repository, go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**, choose the `main` branch and the `/ (root)` folder, then save.
4. Under **Custom domain**, check that it shows `jelo.design` (the `CNAME` file fills this in). Save if needed.

## Point the domain at GitHub

Log in to wherever you bought `jelo.design` and open its DNS settings. Add these records:

| Type  | Name / Host | Value                    |
|-------|-------------|--------------------------|
| A     | @           | 185.199.108.153          |
| A     | @           | 185.199.109.153          |
| A     | @           | 185.199.110.153          |
| A     | @           | 185.199.111.153          |
| CNAME | www         | YOUR-GITHUB-USERNAME.github.io |

Remove any other A records for `@` that the registrar added by default (often a "parking" page).

DNS changes can take anywhere from a few minutes to a few hours. Once GitHub sees the domain working, go back to **Settings → Pages** and tick **Enforce HTTPS** (it may take a little while before that option becomes available).

## Pages

- `/`: homepage
- `/colchester/`, `/chelmsford/`, `/ipswich/`: one page per area
- `/hen-parties/`, `/stag-parties/`, `/funwear/`, `/workwear/`, `/fun-stuff/`, `/baby-showers/`, `/toddler-pyjamas/`: one page per topic
- `/colchester/hen-parties/` etc.: one page per topic in each area (21 pages)

## Making changes

1. Edit `_build/content.py` (text, phone number, email, areas, topics).
2. Run `python3 _build/build.py` from the repository folder. It rebuilds every page, the sitemap and the 404 page.
3. Commit and push. GitHub Pages republishes in about a minute.

- **New area or topic:** add an entry to `REGIONS` or `TOPICS` in `content.py`, add its photo to `assets/images/`, then rebuild. The footer, links and sitemap update automatically.
- **Photos:** the images in `assets/images/` are AI-generated examples. Replace a file with your own photo of the same name (around 900 × 600 px, WebP or JPG renamed in the code) to swap it.
- **Colours and layout:** `styles.css`.

To preview locally, run `python3 -m http.server` in this folder and open http://localhost:8000.
