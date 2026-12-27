# John Cornish

A Jekyll blog using GitHub Pages and Minima 2.5.1.

Before merging, John should review the welcome, About and Projects copy. Add verified Prism and book descriptions and links when available. The GitHub profile is the only contact link. The site uses https://johncornish.github.io until ownership and DNS for blog.johncorni.sh are confirmed.

## Publish a post

1. Branch from main. Add a file such as `_posts/2026-01-15-descriptive-slug.md`. Replace the example fields and write below the second delimiter.

   ```markdown
   ---
   layout: post
   title: "Your title"
   date: 2026-01-15 09:00:00 +0000
   categories: [Essays, Field Notes]
   description: "Optional short summary."
   ---
   ```

2. Choose one or more of Essays, Robot Conversations and Field Notes. For dialogue, keep each turn in its own paragraph with a bold speaker label. Review transcripts for permission and sensitive details. Without a description the list uses the opening excerpt. Add `featured: true` to highlight a post on Home.
3. Open a pull request into main. Review Markdown, links, date and the files changed. GitHub's Markdown preview differs from Minima.
4. Merge to main. Allow a few minutes for Pages, then check Home (latest five), Writing (all posts) and /feed.xml.

Dates use UTC unless an offset is supplied. Keep filename and front matter dates aligned. Future posts are excluded until a build at or after their timestamp. Time passing alone does not trigger a build. Merge when ready or trigger a later build with a commit.

Jekyll skips `_drafts/` by default. Repository files and branch history can still be public. Keep private material outside Git.

## Preview locally

With Ruby 3.1–3.3 and Bundler installed, run from the repository root:

```sh
bundle install
bundle exec jekyll serve
```

Visit http://localhost:4000. Restart after configuration edits. Use `bundle exec jekyll build` for a static build in `_site/`.

## Check Pages

In Settings → Pages → Build and deployment, select **Deploy from a branch**, choose **main** and **/(root)**, then Save if changed. After merging, check the Pages build and deployment in Actions for the merged commit and verify the live homepage and archive. No custom workflow is needed.

## Weekly publishing

Put finished posts in `_staged/` on main as `2-short-slug.md`, `10-next-essay.md`, etc.
Numbers are optional. Numbered posts go first in ascending order with unique
positions, followed by unnumbered posts alphabetically. For example, any of
`0-essay.md`, `0essay.md` or `essay.md` becomes `YYYY-MM-DD-essay.md`.
Keep the title in the front matter and omit the date. Include a nonempty body.
Staged material is excluded from Pages but visible in public Git history.

Set the Actions secret `PUBLISH_TOKEN` to a fine-grained token with Contents read/write
only for this repository. Its owner must be allowed to push to main. A personal token
lets the push trigger branch-based Pages deployment. Keep branch protections intact.

Mondays at 14:00 UTC, Weekly article moves the first article to
`_posts/YYYY-MM-DD-short-slug.md`, sets its filename and front matter date in America/Denver (MST or MDT) and commits the remaining
queue size and release timestamp together. An empty queue preserves the previous
snapshot. Run the workflow manually on main to retry a missed slot. A successful
slot cannot publish twice. A manual run before Monday 14:00 UTC that day is refused.
Run tests with Python 3 and PyYAML using `python3 -B _ops/test_publish.py`.

## Private dashboard

1. Set `ga4_id` in `_config.yml` to your GA4 web stream measurement ID (G-…)
   when ready to enable production tracking. Review visitor consent requirements first.
2. Create a standalone Google Apps Script project, paste `_ops/dashboard.gs`,
   enter the numeric GA4 property ID and add Google Analytics Data API under Services.
3. Deploy as a web app, execute as yourself and restrict access to yourself.
   Authorize with an account that can read the property. Open or reload to refresh.

Pages serves the release snapshot publicly at `/publication.json`. The dashboard
reads it on load alongside seven complete days of GA4 traffic. No webhook is needed.
Only a staged release changes the snapshot. Adding drafts or manually publishing
does not change it. Before the first release the queue size is unknown.
Green means 4+ left, orange 2–3 and red 0–1. At Monday 15:00 UTC a missing
release turns red even if Actions failed to start. If changing the schedule,
update both the cron and the dashboard cadence function.
