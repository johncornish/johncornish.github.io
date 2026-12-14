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
