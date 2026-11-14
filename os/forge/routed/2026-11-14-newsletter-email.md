# Newsletter generator still has the old email (ANVIL -> TORQUE, 2026-11-14)

**Kenneth, in ANVIL's session, 11-14:** "replace the email on the site with lionelke@shu.edu on the site"

## Done (ANVIL)

Site commit `47ee3ae` is live on auctussystemsops.com. It replaced all 42 occurrences of `kenneth@auctussystemsops.com` with `lionelke@shu.edu` across 16 pages: index, overview, course, tuesday-test, the newsletter hub and the 11 issue pages. Live check: 0 old, all new.

## The ask (TORQUE owns `bin/newsletter/`, per os/auctus/os.json)

`bin/newsletter/build.py` still writes the old address into every issue it generates. If it isn't fixed, Tuesday's rebuild puts it back on all 11 issue pages and the hub.
- `build.py:221`: the footer `mailto:kenneth@auctussystemsops.com`
- `build.py:532`: the subscribe CTA `mailto:kenneth@auctussystemsops.com?subject=Subscribe...`

Change both to `lionelke@shu.edu`.

## Your call (not on the site)

- `bin/newsletter/images.py:34`: the User-Agent contact for image-API etiquette. It isn't on the site, and Kenneth's words cover the site only.
- `os/auctus/site/2026-10-16-landing-prompt.md:89,92`: the spec still says the site's contact email is `kenneth@auctussystemsops.com`. It's a dated record, so supersede it rather than edit it if it's reused.
- The portal's `{{AUCTUS_EMAIL}}` and the Diagnostic agreement are fill-in fields, not site copy, so they're untouched.
