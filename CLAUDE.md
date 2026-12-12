# blog

Jekyll site published to www.naleid.com. Source is in `docs/`; the repo root
holds tooling only.

## Build and test

- `just check` - build with production settings and validate internal links (what CI runs)
- `just serve` - local preview at http://127.0.0.1:4000 with live reload
- `just build` - build into `docs/_site`
- `just new "Title"` - scaffold a post in `docs/_posts`
- `just links-external` - audit external links, slow and network dependent, not in CI
- `just clean` - remove build output and caches, never bare `rm -rf`

Run `just check` before committing. `just install-hooks` wires it to pre-commit.

## Conventions

Post front matter carries `title`, plus `redirect_from` on posts that predate
the current URL scheme, plus `contents: true` on posts long enough to want a
contents list beside them. Layouts are assigned by `jekyll-default-layout`, so
do not add `layout:` to front matter.

The site has no theme gem. `docs/_layouts` and `docs/_includes` hold every
layout, and `docs/assets/main.css` is the only stylesheet.

The home page is the index of everything and the only navigation. Its Projects
and Presentations sections render from `docs/_data/projects.yml` and
`docs/_data/presentations.yml`. A project's description there is the same
sentence as that repo's GitHub description, so change both together.

Images go in `docs/images/YYYY/MM/` and are referenced site-relative
(`/images/...`), never with an absolute host.

## HTML and CSS

For HTML and CSS work, consult the guides in `GoogleChrome/modern-web-guidance`
under `skills/modern-web-guidance/guides/`, read with `gh api`. Do not run its
`npx` tool. Target Baseline Widely available features, with no polyfills.

JavaScript is allowed only as an enhancement: every page has to read and
navigate correctly with scripting turned off.

## Deploys

Pushing to `main` runs `.github/workflows/pages.yml`, which runs `just check`
and deploys only if it passes. There is no manual deploy step.
