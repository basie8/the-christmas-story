# The Christmas story

One-page website on what Christmas is about from the Christian Bible. The whole site is in `public/` (no build step).

Every push to `main` deploys to Cloudflare Pages (project `the-christmas-story`) through `.github/workflows/deploy.yml`.
It needs one repository secret, `CLOUDFLARE_API_TOKEN_XMAS`, with Account > Cloudflare Pages: Edit.

Bible text: World English Bible (public domain). Fonts: Grenze Gotisch and Alegreya Sans (SIL Open Font License).
