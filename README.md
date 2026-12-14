# Usman Khan — Portfolio Website (Django)

A personal website with three pages:

| Page | URL | What it does |
|---|---|---|
| Profile | `/` | Your photo, headline, About me, services, skills, education, highlights and featured projects |
| Projects | `/projects/` | All your projects, with filters by category. Each project has its own page with a screenshot, description, tech stack, links and a downloadable file |
| Teaching | `/teaching/` | Your lecture slides (PowerPoint, PDF, Keynote, ODP), grouped by course, with download buttons |

Visitors can browse and download. **Only you** (after logging in) can upload, edit or delete.

---

## 1. Run it on your computer

You need Python 3.10 or newer.

```bash
cd usman_site
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py load_profile        # fills your profile from your CV
python manage.py createsuperuser     # choose your owner username and password
python manage.py runserver
```

Open http://127.0.0.1:8000 in your browser.

## 2. Add your photo and content

1. Click **Log in** (top right) and sign in with the account you just created.
2. On the Profile page click **Edit profile & photo**. Upload your photo (JPG, PNG or WEBP; a square photo looks best), your CV PDF, and your Fiverr, GitHub, LinkedIn and Google Scholar links.
3. Go to **Projects → + Upload project**. Add a title, category, description, tech stack, a screenshot, and optionally a file (zip, PDF, notebook) and live demo / source code links. Tick **Feature on home page** for your best 3 projects.
4. Go to **Teaching → + Upload slides**. Add a title, course, institution and the slide file. Untick **Show to visitors** to keep a deck private.

You can also manage everything from the Django admin at `/admin/`.

Upload limit: 50 MB per file (change `MAX_UPLOAD_SIZE_MB` in `usman_site/settings.py`).

## 3. Run the tests

```bash
python manage.py test portfolio
```

## 4. Put it online (PythonAnywhere, free tier)

1. Create an account at pythonanywhere.com and upload this folder (or push it to GitHub and `git clone` it in a Bash console).
2. In a Bash console:
   ```bash
   cd usman_site
   python3.12 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py load_profile
   python manage.py createsuperuser
   python manage.py collectstatic
   ```
3. On the **Web** tab, add a new web app → *Manual configuration* → Python 3.12. Set the virtualenv to `/home/<you>/usman_site/venv`.
4. Edit the WSGI file so it points at the project:
   ```python
   import os, sys
   path = "/home/<you>/usman_site"
   if path not in sys.path:
       sys.path.append(path)
   os.environ["DJANGO_SETTINGS_MODULE"] = "usman_site.settings"
   os.environ["DJANGO_DEBUG"] = "0"
   os.environ["DJANGO_SECRET_KEY"] = "<paste a long random string>"
   os.environ["DJANGO_ALLOWED_HOSTS"] = "<you>.pythonanywhere.com"
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
5. Under **Static files**, add two mappings:
   - URL `/static/` → `/home/<you>/usman_site/staticfiles`
   - URL `/media/` → `/home/<you>/usman_site/media`
6. Click **Reload**. Your site is live at `https://<you>.pythonanywhere.com`.

Generate a secret key with:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Project structure

```
usman_site/
├── manage.py
├── requirements.txt
├── usman_site/          settings and main URLs
└── portfolio/
    ├── models.py        Profile, Project, TeachingMaterial
    ├── views.py         pages, uploads, edit and delete
    ├── forms.py
    ├── urls.py
    ├── admin.py
    ├── tests.py
    ├── management/commands/load_profile.py   your CV content
    ├── templates/       HTML pages
    └── static/portfolio/style.css
```

Tip for Fiverr: add screenshots of this site to your Fiverr gig gallery as an example of your Django work, and list it as a project here ("Personal portfolio built with Django"). Check Fiverr's current rules before putting external links in gigs.
# usman_site
