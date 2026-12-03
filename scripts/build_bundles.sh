#!/usr/bin/env bash
# Builds js/bundle.js and css/styles.css from their sources. The ONE list of source files and their order:
# used by .github/workflows/build-assets.yml and by the change-file robot before it runs the checks.
# Order matters: translations before language.js, main.js last; base.css first, responsive.css last.
set -euo pipefail
cd "$(dirname "$0")/.."
cat \
js/i18n.js \
js/language.js \
js/form.js \
js/ui.js \
js/main.js \
> js/bundle.js
cat \
css/base.css \
css/nav.css \
css/hero.css \
css/sections.css \
css/footer.css \
css/responsive.css \
> css/styles.css
