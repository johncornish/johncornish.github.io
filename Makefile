.PHONY: dev

dev:
	bundle config set --local path vendor/bundle
	bundle install
	bundle exec jekyll serve --livereload --drafts --future --host 127.0.0.1
