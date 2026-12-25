# borhanmukto.github.io

Portfolio of Borhan Uddin Rabbani: plain HTML, CSS and a little JavaScript.

All the text is in `content.json`. The easiest way to change it is the Portfolio Editor app on Borhan's Mac, which edits this file, adds photos to `assets/`, rebuilds the pages and `cv.pdf`, and publishes. By hand: edit `content.json`, then run:

    python3 build.py

That rewrites the `.html` pages, so don't edit those directly. It needs only Python 3.9 or later, no packages. Commit and push, and GitHub Pages updates the site.

- `build.py` turns `content.json` into pages. `--edit` adds the marks that the app uses to make text editable. That output is only for the app and is never published.
- `cv.pdf` is `cv.html` printed to PDF. After changing the CV, open `cv.html`, print it, and save over `cv.pdf`.
- `style.css` is the design. The colors are at the top.
- `site.js` runs the light and dark switch and the Cite buttons.
- `assets/` holds the photos and drawings.

## Visitor numbers

The section at the end of the Bio page shows `visitors.json`: monthly and country totals from Google Analytics. Every day the GitHub job in `.github/workflows/visitors.yml` runs `update_visitors.py`, which reads fresh totals and saves the file. It signs in to Google with GitHub's own identity, so there is no key to store. To run it by hand, open Actions, "Update visitor numbers", "Run workflow".

`visitors.js` draws the map and the graph. `assets/world.json` holds the country outlines, made from Natural Earth public domain data. `analytics` in `content.json` is the Google Analytics ID that counts visits.
