# Portfolio - Django + Wagtail + Vite + TailwindCSS + Alpine.js

A complete interactive portfolio CMS built with Django/Wagtail, featuring Vite for modern frontend tooling, TailwindCSS for styling, and Alpine.js for interactive components.

## Project Structure

```
portfolio/
├── portfolio/              # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                   # Core pages app
│   ├── models.py          # HomePage, StandardPage, ContactPage
│   ├── blocks.py          # Shared StreamField blocks
│   └── apps.py
├── work/                   # Case studies app
│   ├── models.py          # WorkIndexPage, CaseStudyPage
│   └── apps.py
├── blog/                   # Blog app
│   ├── models.py          # BlogIndexPage, BlogPage
│   └── apps.py
├── templates/              # Django templates
│   ├── base.html
│   ├── core/
│   │   ├── home_page.html
│   │   ├── standard_page.html
│   │   └── contact_page.html
│   ├── work/
│   │   ├── work_index_page.html
│   │   └── case_study_page.html
│   ├── blog/
│   │   ├── blog_index_page.html
│   │   └── blog_page.html
│   └── blocks/            # StreamField block templates
│       ├── hero_block.html
│       ├── rich_text_section_block.html
│       ├── metrics_block.html
│       ├── gallery_block.html
│       ├── reveal_cards_block.html
│       └── slides_block.html
├── frontend/               # Vite frontend
│   ├── main.js            # Entry point
│   ├── styles.css         # Tailwind CSS
│   └── alpine/
│       └── components/
│           ├── slides.js
│           └── revealCards.js
├── static/                 # Static files (created after build)
├── media/                  # User uploads
├── manage.py
├── requirements.txt
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## Features

### Page Types
- **HomePage**: Main landing page with hero and featured content
- **StandardPage**: Generic content pages (About, etc.)
- **ContactPage**: Contact information page
- **WorkIndexPage**: Portfolio/case studies listing
- **CaseStudyPage**: Individual case study with fullscreen reader layout
- **BlogIndexPage**: Blog posts listing
- **BlogPage**: Individual blog articles

### StreamField Blocks
All pages use flexible StreamField blocks:
- **HeroBlock**: Title, subtitle, and tags
- **RichTextSectionBlock**: Heading + rich text content
- **MetricsBlock**: Display key metrics/statistics
- **GalleryBlock**: Image gallery with captions
- **RevealCardsBlock**: Expandable cards (accordion or multi-select)
- **SlidesBlock**: Slide deck with keyboard navigation and reveal details

### Interactive Features
- Slide navigation with keyboard support (← →)
- Expandable reveal cards with smooth transitions
- Per-slide detail reveal
- Mobile-safe with iOS safe-area insets
- Fullscreen reader layout for case studies

## Setup Instructions

### 1. Install Python Dependencies

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Install Node.js Dependencies

```bash
npm install
```

### 3. Run Database Migrations

```bash
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 5. Create Initial Pages

After creating the superuser, you'll need to create your page structure in the Wagtail admin:

1. Delete the default "Welcome to Wagtail" page
2. Create a HomePage as the root page
3. Under HomePage, create:
   - WorkIndexPage (at /work/)
   - BlogIndexPage (at /blog/)
   - ContactPage (at /contact/)
   - StandardPage for About, etc.
4. Under WorkIndexPage, create CaseStudyPage entries
5. Under BlogIndexPage, create BlogPage entries

## Development Workflow

### Running the Development Servers

You need to run **both** Django and Vite dev servers simultaneously.

**Terminal 1 - Django:**
```bash
python manage.py runserver
```
Django will run at http://localhost:8000

**Terminal 2 - Vite:**
```bash
npm run dev
```
Vite will run at http://localhost:5173

The django-vite integration automatically loads assets from the Vite dev server when DEBUG=True.

### Making Frontend Changes

1. Edit files in `frontend/` directory
2. Vite will hot-reload changes automatically
3. Refresh your browser to see updates

### Making Backend Changes

1. Edit Python files (models, blocks, templates)
2. If you change models, run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
3. Django dev server will auto-reload

## Production Build

### 1. Build Frontend Assets

```bash
npm run build
```

This creates optimized, production-ready files in `static/dist/`

### 2. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 3. Update Settings

In production, set:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = 'your-secret-key'  # Use environment variable
```

### 4. Run with Production Server

```bash
# Using gunicorn
pip install gunicorn
gunicorn portfolio.wsgi:application --bind 0.0.0.0:8000
```

## Wagtail Admin

Access the Wagtail admin at: http://localhost:8000/admin/

Login with your superuser credentials.

### Creating Content

1. **Pages**: Navigate to Pages → Add child page
2. **StreamField Blocks**: When editing a page, click "+" to add blocks
3. **Images**: Upload images in Settings → Images
4. **Publishing**: Click "Publish" to make pages live

### Case Study Fullscreen Layout

Case studies use a special fullscreen reader layout:
- Sticky header at top
- Sticky action bar at bottom (Prev/Next/Close)
- Middle content scrolls independently
- Mobile-safe with safe-area insets for iOS notch

## Customization

### Styling

Edit `frontend/styles.css` and use Tailwind classes in templates.

To add custom colors, edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: '#your-color',
    },
  },
}
```

### Alpine Components

Components are in `frontend/alpine/components/`:
- `slides.js`: Slide navigation logic
- `revealCards.js`: Expandable cards logic

### Adding New Blocks

1. Define block class in `core/blocks.py`
2. Create template in `templates/blocks/`
3. Add to StreamField in model

## Troubleshooting

### Assets not loading
- Make sure both Django and Vite dev servers are running
- Check that DJANGO_VITE_DEV_MODE = True in settings when DEBUG = True
- Verify Vite is running on port 5173

### Migrations issues
```bash
python manage.py makemigrations
python manage.py migrate
```

### Static files not found in production
```bash
npm run build
python manage.py collectstatic
```

## Technology Stack

- **Backend**: Django 5.x, Wagtail 6.x
- **Frontend Build**: Vite 5.x
- **CSS**: TailwindCSS 3.x
- **JavaScript**: Alpine.js 3.x
- **Template Engine**: Django Templates
- **Database**: SQLite (dev), PostgreSQL recommended for production

## License

This project is open source and available for portfolio use.
