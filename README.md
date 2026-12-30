# Velune
Open index.html in a browser.

Files: index.html, story.html, css/{tokens,base,components,pages}.css, js/{i18n,main}.js,
js/locales.js (generated), locales/{en,ar}.json, build.py (page template and shared header/footer).

After editing copy or markup, run `python3 build.py`.

Real routes: change `links`, the card/pager hrefs and `https://example.com` in build.py.
Newsletter: connect your provider in js/main.js (currently saves nothing).

Not built yet: categories, about, contact, terms, privacy, cookies, 404; es/fr/de locales.
