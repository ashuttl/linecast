# linecast

## Commit messages and release notes

Andrew writes these himself, or edits them before they ship. When committing on his behalf:

- Subject line: `Area: what changed`, stated plainly. "Radar: prune cached frames older than a day" — not wordplay, not a line that winks at itself. E.B. White is the model: direct and spare. The poetry is in what goes unsaid.
- Leave commits unpushed unless asked, so messages can still be reworded with `git commit --amend`.
- When a change is user-visible, add a bullet to the Unreleased section of CHANGELOG.md in the same plain style. Andrew edits the notes at release time; the bullet is a draft, so keep it factual. One or two sentences on what the user gets — not how it was done, not the timings, not the file names. The mechanism goes in the commit body. "Maps: Fixed a bug that could have caused rendering the globe to fail until the user interacted with it." Plain and short beats vivid: "Maps: Better style consistency between street maps in flat mode and globe mode" — not a line about what the globe "used to" do, not a metaphor, not a flourish.

## Data from providers

A feed can answer in the right shape and be wrong. Japan's old warning file went on answering for seven months after the JMA stopped writing it, and the test fixture captured from it in September was stamped May.

- When capturing a live answer for a fixture, compare the times in it with the clock, and what it says with the agency's own page.
- A new provider gets a test in `tests/test_live_providers.py` that asks whether its answer is current, not only whether it parses, and a line in `CHECKED` there. `tests/test_live_coverage.py` fails without one.
- A list that says how many entries it has is compared with the number received.
- The suite also runs with the clock a year ahead (`tests/a_year_ahead.py`), so a table that ends is found before it does. A test that compares a fixture with today pins today.
- An old copy that stands in for a failed fetch has an age limit, or the view says how old it is.

## Releases

Andrew runs `./release.sh [major|minor|patch]` himself — it opens his editor. It takes the Unreleased notes, gives them a final pass, bumps the version, moves them under a dated heading, commits, tags (the notes become the annotated tag message), pushes, and creates the GitHub Release. CI publishes to PyPI on the tag, then attaches the single-file `linecast.pyz` (scripts/build_pyz.sh) to the GitHub Release. That is the whole release: linecast is in homebrew/core, which BrewTestBot autobumps from PyPI, so there is no tap to push. `brew bump-formula-pr --version=X.Y.Z linecast` only if the bot is slow.

## Markdown

Say the thing; don't announce it. "These pages go further, one subject each" promises what the pages should simply do. No sentence about the page itself, no lead-in that tells the reader what the next sentence will tell them, no recap of what was just said. E.B. White is the model for the docs as for the commit messages.

Don't hard-wrap prose in the markdown docs. One paragraph is one line; let the editor and GitHub soft-wrap it. Hard breaks make Andrew's manual edits reflow badly and make diffs noisier than the change.
