You are a senior Django/Wagtail engineer. Generate a complete, runnable starter for an interactive portfolio using Wagtail + Vite + TailwindCSS + Alpine.js (NOT headless, NOT React). Keep backend and frontend in the same repo.

STACK & CONSTRAINTS
- Python 3.12+
- Django + Wagtail (latest stable)
- Vite for bundling (dev server + production build)
- TailwindCSS via PostCSS
- Alpine.js for interactivity (imported via npm, bundled by Vite)
- Use Django templates and Wagtail StreamField (server-rendered)
- No page builders, no Bootstrap

GOALS
1) Case studies open in a full-screen “reader” view at /work/<slug>/ (normal Wagtail routing).
2) Layout must have:
   - sticky top navbar always visible
   - sticky bottom action bar always visible
   - ONLY the middle content scrolls
   - mobile-safe with safe-area insets (iOS): padding for notch/home indicator
3) Case study content must be structured and reusable via StreamField blocks:
   - HeroBlock (title, subtitle, tags)
   - RichTextBlock (intro/body)
   - MetricsBlock (list of label/value)
   - GalleryBlock (images with captions)
   - RevealCardsBlock (grid of cards; tap to expand/collapse)
   - SlidesBlock (arrow navigation between steps; each step can reveal extra details on tap)
4) Interactions implemented with Alpine.js:
   - slides: left/right arrows, keyboard support (←/→), touch-friendly buttons
   - per-slide “tap to reveal” details (toggle)
   - progress indicator (e.g. 2 / 6)
   - reveal cards: expand/collapse with smooth transitions
5) Styling entirely in Tailwind, minimal clean design.

CMS REQUIREMENTS (IMPORTANT)
I want this portfolio to be a real CMS website, not just case studies.
So in addition to Work pages, I must be able to create custom site pages in the Wagtail admin, including:

- HomePage (hero + featured projects + intro blocks)
- StandardPage (generic content page for About, Contact, etc.)
- BlogIndexPage (lists blog posts)
- BlogPage / ArticlePage (rich article content with StreamField blocks)
- ContactPage (simple form or structured contact info block)

These pages must:
- appear in the Wagtail page explorer
- have their own templates
- share the same base.html styling + Vite assets
- support StreamField content blocks for flexible layouts

DELIVERABLES (WRITE ACTUAL CODE)

A) Project scaffolding
- Provide commands to create the project (pip/uv is fine), install dependencies, and run dev.
- Wagtail project/app names: project="portfolio"
- Apps:
  - work (case studies)
  - core (homepage + standard pages)
  - blog (articles/posts)

Create page models:
- core/models.py:
  - HomePage
  - StandardPage
  - ContactPage
- work/models.py:
  - WorkIndexPage
  - CaseStudyPage
- blog/models.py:
  - BlogIndexPage
  - BlogPage (Article)

Each should have:
- StreamField body
- content_panels
- search_fields
- proper parent_page_types / subpage_types

B) Templates (Django/Wagtail)
- templates/base.html:
  - Include Vite dev assets in development and built assets in production
  - Include Tailwind CSS and Alpine bundle produced by Vite
- templates/core/home_page.html
- templates/core/standard_page.html
- templates/core/contact_page.html
- templates/work/work_index_page.html
- templates/work/case_study_page.html (FULLSCREEN READER layout)
- templates/blog/blog_index_page.html
- templates/blog/blog_page.html

Case Study FULLSCREEN layout requirements:
- Use a 100vh/min-h-screen flex column container
- header: sticky top-0 z-50
- main: flex-1 overflow-y-auto (only this scrolls)
- footer: sticky bottom-0 z-50
- Ensure footer doesn’t overlap content: add bottom padding equal to footer height inside main
- Add safe-area padding using env(safe-area-inset-*) utilities (or custom CSS)
- Bottom bar actions: Prev / Next (sibling pages), Close (link back to index)

C) StreamField blocks & rendering
- Implement the block classes in work/blocks.py and shared blocks in core/blocks.py
- Block templates under templates/blocks/
- Reuse blocks across homepage, standard pages, blog pages, and case studies
- Use include_block correctly

Blocks should include:
- HeroBlock
- RichTextSectionBlock
- MetricsBlock
- GalleryBlock
- RevealCardsBlock
- SlidesBlock

D) Vite integration
- Create a frontend/ directory with:
  - frontend/main.js (imports Alpine, registers components, starts Alpine)
  - frontend/styles.css (Tailwind directives)
  - frontend/alpine/components:
    - slides.js
    - revealCards.js
- Provide:
  - package.json scripts: dev, build
  - vite.config.js to output built assets to static/dist/
  - tailwind.config.js with content paths covering:
    - templates/**/*.html
    - core/templates/**
    - work/templates/**
    - blog/templates/**
  - postcss.config.js
- Provide a Django helper for Vite:
  - template tag or context processor to load:
    - in dev: Vite dev server URLs
    - in prod: manifest.json asset paths
  - Keep it minimal and correct

E) Alpine components behavior
Slides component API:
- Provide methods: next(), prev(), go(i), toggleDetails(i)
- Keyboard listener on the component root
RevealCards:
- Expand/collapse per card with transitions
- Allow only one open at a time (accordion) OR allow multiple; choose one and document it

OUTPUT FORMAT (IMPORTANT)
1) Show a suggested directory tree.
2) Output code blocks with clear filenames as headings, for every file needed.
3) Provide step-by-step run instructions for:
   - starting Django/Wagtail
   - starting Vite dev server
   - production build process
4) Do not omit critical glue code. Avoid pseudo-code. Keep the project runnable.

QUALITY BAR
- Keep code clean and idiomatic.
- Don’t overcomplicate; this is a portfolio + blog CMS.
- Prefer clarity and correctness over too many features.
