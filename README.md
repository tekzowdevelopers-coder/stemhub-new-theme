# Tekzow STEMHub website

Two versions of the redesign live side by side:

- `v1/` – first redesign (bold, outlined style). Build: `python v1/_build/build.py v1`
- `v2/` – modern rounded style following the tekzowstemhub.com theme
  (Fredoka + Jost, navy #001B48, blue #1D75F3, sky #1BA4F7, yellow #FEC624). Build: `python v2/_build/build.py v2`

Each folder is a complete site: upload the folder's contents (HTML pages, `assets/`, `demo-mail.php`)
to the web root next to the existing `school-mail.php` and `student-mail.php`.
Rebuilding rewrites every HTML page, so edit `_build/build.py`, not the HTML.

## v2 images

v2 shows branded placeholder art until real images exist in `v2/assets/img/`.
Add a file with one of these names (WebP, landscape ~1600px, square for hero/mascot) and it appears automatically:

| File | Where |
|---|---|
| hero.webp | Home page hero (square) |
| robotics.webp, coding.webp, iot.webp, arvr.webp | Program tiles and program page tops |
| online.webp | "Online classes" tile |
| online-robotics.webp, online-coding.webp, online-iot.webp, online-arvr.webp | Online class cards |
| schools.webp | Schools section and For Schools page |
| about.webp | About page top |
| mascot.webp | Robot mascot in the "Book a demo" banner (square) |

## Preview

`python -m http.server 5510` from this folder, then open http://localhost:5510/v2/
