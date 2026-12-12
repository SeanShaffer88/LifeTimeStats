# LifeTimeStats roadmap

## Current state

LifeTimeStats tracks character activity in WoW: Forever. Version 1.30.0 includes the Journal writing changes; its offline regression suites passed, but live validation is still pending. The [guide and release validation matrix](README.md#release-validation-matrix) separate those two kinds of evidence.

## Next checks

- Test a clean install and an upgrade with a copy of an existing character save. Check that Journal entries, retained records, and settings survive a reload and logout.
- Test backup preview and restore with both a populated file and a damaged copy. Verify that the add-on explains what will be kept before it writes anything.
- Check readability at different UI scales and confirm what the German client displays. Record the exact build, locale, and remaining gaps.
