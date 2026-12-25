# resume-phuc

One-page resume / portfolio website for LE HOANG PHUC (레황푹) - Vietnamese study-abroad counselor candidate in Korea.
Korean-language static site, print-friendly (browser print produces a clean A4 resume).

## Contents

- `index.html` - the whole site in one file (inline CSS, photo embedded as data URI, no build step, no dependencies)
- `photo.jpg` - profile photo asset (the same photo is embedded in index.html so the page works standalone)
- `LE-HOANG-PHUC-resume.pdf` - redesigned PDF resume rendered from the same design
- `email-draft.md` - draft application email (not part of the website)

## Deploy on Cloudflare Workers

Live at https://resume-phuc.lphc664.workers.dev (static assets only, configured in `wrangler.jsonc`).

```bash
wrangler deploy
```

Only `index.html` and the PDF are uploaded; see `.assetsignore`. Pushing to `main` does not redeploy by itself.

## Edit

Edit `index.html` directly, push, then run `wrangler deploy`. To regenerate the PDF after changes:

```bash
pip install weasyprint
python -m weasyprint index.html LE-HOANG-PHUC-resume.pdf
```
