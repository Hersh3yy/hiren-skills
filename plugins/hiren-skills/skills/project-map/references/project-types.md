# Adapt the assessment to the project type

The renewal method is the same everywhere, but *what you look for* changes with the kind of
project. Pick the checklist(s) that fit and weight the Issues/roadmap accordingly. A designer's
portfolio lives or dies on polish; a CMS backend lives or dies on security. Don't audit a
portfolio like an API.

## Frontend (Nuxt / Vue / React / static site)

- **Atomic design / component structure** — atoms → molecules → organisms, kept honestly; no
  1000-line "organisms"; no dead components; consistent auto-import vs explicit import.
- **Clean CSS** — design tokens over scattered literals; no `!important` hammers fighting the
  utility layer; no render-blocking font `@import` (preload/`@nuxtjs/google-fonts`); responsive.
- **Accessibility** — alt text on every image; icon-only buttons have `aria-label`; menus and
  dropdowns are keyboard- and touch-operable (not hover-only); focus states visible; heading
  order; colour contrast; modals trap focus and close on Escape.
- **SEO** — per-page `useSeoMeta`/`useHead` with description + OG + Twitter + canonical; a
  sitemap; JSON-LD where it helps; real titles, not just the site name.
- **Image performance** — image-heavy sites use the framework's image component (`<NuxtImg>`)
  with width/height, `sizes`, WebP/AVIF, and `loading="lazy"`; never raw `<img>` for hero/gallery.
- **Data + performance** — dedupe fetches (`useAsyncData`/`$fetch`, not N independent `fetch`es
  per render); loading/error/empty states; SSR vs SPA chosen deliberately; bundle not bloated
  with unused deps.
- **State** — a real store where state is shared; no template-ref method buses; composables
  hoisted so they aren't re-instantiated.

## Backend / API (Laravel / Node / Rails)

- **Security first** — no plaintext secrets or tokens in code; API keys hashed at rest; CORS not
  `'*'`+credentials; authorization on every read/write (policies, not scattered ifs); no
  mass-assignment of ownership fields; rate limits.
- **API design** — versioned; consistent error envelope; bounded pagination; the response shape
  documented; read vs write separated cleanly.
- **Data model** — migrations match the models; validation covers nested shapes; enums over
  bare status strings; relations indexed; no N+1 in the hot path.
- **Correctness** — the core flow traced and tested; the paginated/edge paths actually exercised.
- **Ops** — reproducible build/image; env in a secret store; backups; health check; safe deploy.

## CLI / library / script

- **Interface** — a small, obvious surface; good `--help`; sensible exit codes; predictable I/O.
- **Robustness** — clear errors with the fix, not a stack trace; handles missing input.
- **Docs + tests** — a README that runs; tests on the public interface.

## Data / astronomy / domain-math projects (e.g. a moon app, a colour analyser)

- **Ground the data** — where does it come from (computed vs fetched)? Verify with a real call.
  Naive approximations (synodic-modulo phase, CIE76 where CIEDE2000 is meant) are the usual
  "bad data" culprits.
- **Units & frames** — timezones, colour spaces, coordinate systems, epochs — the off-by-one and
  the wrong-frame bug hide here.
- **Display vs source** — often the numbers are right and the *rendering* is wrong (a phase image,
  a date format). Separate the two before blaming the source.
