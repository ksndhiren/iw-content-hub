#!/usr/bin/env bash
# The build command for Cloudflare Pages, and the same staging step the GitHub
# Actions deploy runs - one script, so the two paths cannot drift.
#
# Set as the Pages project's build command (Settings -> Build configuration).
# The output directory comes from wrangler.toml's pages_build_output_dir.
#
# .cfignore was tried first and the build system ignores it, so exclusion is out:
# the deployment has to be an explicit subset instead. wrangler.toml itself is
# NOT copied - Cloudflare reads it from the repo root for the KV binding, and
# serving it only published the namespace id.
set -euo pipefail
rm -rf .pages-dist
mkdir -p .pages-dist
cp index.html app.js style.css logo.svg calendar.html calendar.css calendar.js .pages-dist/
cp -R data functions .pages-dist/
node scripts/calendar-queue.cjs social-media/content/ayrshare_posted.json .pages-dist/data/calendar-queue.json
[ -d images ] && cp -R images .pages-dist/ || true
# Build stamp. Both builders set a commit SHA in the environment, so
# /deploy-check.txt names the commit actually live - the quickest way to tell
# whether a deploy landed without opening either dashboard.
SHA="${CF_PAGES_COMMIT_SHA:-${GITHUB_SHA:-$(git rev-parse HEAD 2>/dev/null || echo unknown)}}"
printf '%s\n%s\n' "$SHA" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > .pages-dist/deploy-check.txt

echo "staged $(find .pages-dist -type f | wc -l) files into .pages-dist (commit $SHA)"
