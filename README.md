# borhanmukto.github.io

Portfolio of Borhan Uddin Rabbani: plain HTML, CSS and a little JavaScript.

To change the text, edit the lists at the top of `build.py` (papers, news, tools, jobs, degrees, skills), then run:

    python build.py

That rewrites the `.html` pages. It needs only Python, no packages. Commit and push, and GitHub Pages updates the site.

- `cv.pdf` is `cv.html` printed to PDF. After changing the CV, open `cv.html`, print it, and save over `cv.pdf`.
- `style.css` is the design. The colors are at the top.
- `site.js` runs the light and dark switch and the Cite buttons.
- `assets/` holds the photos and drawings.

## Visitor numbers

The section at the end of the Bio page reads `visitors.json` (monthly and country totals from Google Analytics). `visitors.js` draws the map and the graph; `assets/world.json` holds the country outlines, made from Natural Earth public domain data. In `build.py`, `ANALYTICS` is the Google Analytics ID and `LIVE_STATS` is the web address of fresh numbers in the same format. While `LIVE_STATS` is empty, the page shows `visitors.json` only.
