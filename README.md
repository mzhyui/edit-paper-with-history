# Edit Paper with History

Edit a confirmed passage of an academic manuscript and record the exact text
before and after each change. See [SKILL.md](SKILL.md) for the workflow.

## Optional writing guidance

Name a style in the request and confirm it with the passage. Choose
[empirical ML style](references/ml-writing-style.md) for methods, findings
and comparisons, [security venue style](references/security-venue-style.md)
for security exposition, or [ABC structure](references/abc-paper-structure.md)
for section organization. You can combine them.

> Use $edit-paper-with-history with empirical ML style for the Results paragraph
> in Section 4. Keep the comparison and uncertainty intact.

The [corpus index](references/paper-segments-index.md) links 156 section
extracts from 23 papers and credits their authors. Use examples for writing
conventions. Ground manuscript claims in the confirmed sources.

## Install from GitHub

For Codex, clone the public repository into your skills directory.

```sh
git clone https://github.com/mzhyui/edit-paper-with-history.git "${CODEX_HOME:-$HOME/.codex}/skills/edit-paper-with-history"
```

Restart Codex, open your manuscript workspace and try this request.

> Use $edit-paper-with-history to shorten the introduction in main.tex. Confirm the passage with me first and keep an exact change history.

## Install the version pinned by the collection

Run these commands from the [skills collection](https://github.com/mzhyui/skills)
root. The sync step applies the SSH URL from `.gitmodules`. Use a collection
revision that points to GitHub for this skill. Older revisions require
private Forgejo access.

```sh
git submodule sync -- edit-paper-with-history
git submodule update --init -- edit-paper-with-history
python3 scripts/install_skill.py --target codex ./edit-paper-with-history
```

Use `--target claude` for Claude Code or `--target agy` for Antigravity.
Restart your assistant after installation.
