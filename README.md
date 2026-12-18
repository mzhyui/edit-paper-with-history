# Edit Paper with History

Edit a confirmed passage of an academic manuscript and record the exact text
before and after each change. See [SKILL.md](SKILL.md) for the workflow.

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
