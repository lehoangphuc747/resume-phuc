# resume-phuc

One-page resume / portfolio website for LE HOANG PHUC (레황푹) - Vietnamese study-abroad counselor candidate in Korea.
Bilingual static site: Vietnamese at `/` (default) and Korean at `/ko/`, print-friendly (browser print produces a clean A4 resume).

## Contents

- `src/page.html` - the page template; every text is written as `[[Korean||Vietnamese]]`
- `src/base.css`, `src/extra.css` - styles (extra.css holds the language toggle, back-to-top button, photo gallery and PDF rules)
- `build.py` - writes `index.html` (Vietnamese) and `ko/index.html` (Korean) from the template: `python3 build.py`
- `index.html`, `ko/index.html` - built pages, do not edit by hand
- `photo.jpg`, `images/` - profile photo and activity photos
- `ho-so/` - self-introduction texts for applications (neutral version); not uploaded to the site
- `LE-HOANG-PHUC-resume.pdf` (Korean), `LE-HOANG-PHUC-resume-vi.pdf` (Vietnamese) - PDF resumes rendered from the built pages
- `email-draft.md` - draft application email (not part of the website)

## Deploy on Cloudflare Workers

Live at https://resume-phuc.lphc664.workers.dev (static assets only, configured in `wrangler.jsonc`).

```bash
wrangler deploy
```

Only the built pages, photos and the PDF are uploaded; see `.assetsignore`. Pushing to `main` does not redeploy by itself.

## Edit

Edit `src/page.html` (both languages side by side), run `python3 build.py`, push, then run `wrangler deploy`. To regenerate the PDFs after changes:

```bash
pip install weasyprint
sed 's/\xc2\xa0/ /g' ko/index.html | python -m weasyprint -u ko/index.html - LE-HOANG-PHUC-resume.pdf
sed 's/\xc2\xa0/ /g' index.html | python -m weasyprint -u index.html - LE-HOANG-PHUC-resume-vi.pdf
```
