# stemhub-new-theme

Redesigned website for **Tekzow STEMHub**: Robotics, Coding, AI, Electronics, IoT and AR/VR classes for kids aged 5+, with centres in Electronic City, RR Nagar (Bengaluru) and Hosur.

## What's in here

| Path | What it is |
|---|---|
| `*.html` | The site pages (home, about, programs, 4 program pages, schools, admissions/contact) |
| `assets/css/style.css` | All styling. Brand colours live at the top in `:root` |
| `assets/js/main.js` | Menu, tabs, animations, forms, scratch-card gift (`GIFT_PRIZES`), demo pop-up |
| `demo-mail.php` | Emails free-demo bookings to `joinus@tekzowstemhub.com` (change `$TO` at the top) |
| `.htaccess` | 301 redirects from the old program page URLs (Apache) |
| `_build/build.py` | Generates every HTML page from shared templates and data |

The forms also post to `school-mail.php` and `student-mail.php`, which already live on the production server and are not in this repo.

## Editing

Edit content (branches, programs, FAQs, testimonials) in `_build/build.py`, then rebuild from the project root:

```
python _build/build.py .
```

This rewrites all the HTML pages and bumps the CSS/JS version so visitors get the latest files. Don't hand-edit the HTML pages, or the next rebuild will overwrite them.

## Preview locally

```
python -m http.server 5510
```

Then open http://localhost:5510. PHP forms only work on the real PHP host.

## Deploy

Upload the HTML pages, `assets/`, `.htaccess` and `demo-mail.php` to the web root, next to the existing `school-mail.php` and `student-mail.php`. `_build/` doesn't need to be uploaded.
