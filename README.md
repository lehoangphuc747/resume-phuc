# resume-phuc

One-page resume / portfolio website for LE HOANG PHUC (레황푹) - Vietnamese study-abroad counselor candidate in Korea.
Korean-language static site, print-friendly (browser print produces a clean A4 resume).

## Contents

- `index.html` - the whole site in one file (inline CSS, photo embedded as data URI, no build step, no dependencies)
- `photo.jpg` - profile photo asset (the same photo is embedded in index.html so the page works standalone)
- `LE-HOANG-PHUC-resume.pdf` - redesigned PDF resume rendered from the same design
- `email-draft.md` - draft application email (not part of the website)

## Deploy on Cloudflare Pages

1. Go to Cloudflare Dashboard - Workers & Pages - Create - Pages - Connect to Git.
2. Select this repository (`lehoangphuc747/resume-phuc`), production branch `main`.
3. Build settings:
   - Framework preset: None
   - Build command: (leave empty)
   - Build output directory: `/` (repository root)
4. Save and Deploy. The site is served at `https://resume-phuc.pages.dev` (or your chosen project name / custom domain).

No environment variables, no build tools needed. Every push to `main` redeploys automatically.

## Edit

Edit `index.html` directly and push. To regenerate the PDF after changes:

```bash
pip install weasyprint
python -m weasyprint index.html LE-HOANG-PHUC-resume.pdf
```
