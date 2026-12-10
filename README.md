# jelo.design

A simple one-page website for Jelo: plain HTML and CSS, no build step. It's set up for GitHub Pages with the custom domain `jelo.design`.

## Files

- `index.html`: the page itself (all text lives here)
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

## Making changes

- **Text:** edit `index.html`. Each section is marked (hero, services, how it works, contact, footer).
- **Phone number:** it appears several times. Search for `07395` (shown text) and `+447395441006` (the tap-to-call links).
- **Colours:** the brand red and other colours are at the top of `styles.css`.

To preview locally, open `index.html` in a browser.
