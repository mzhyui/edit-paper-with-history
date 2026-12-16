# edit-paper-with-history

Edit academic manuscripts with a record of each change. See [SKILL.md](SKILL.md) for the workflow and prerequisites.

## Install

From the [skills collection](https://github.com/mzhyui/skills) checkout,
initialize this skill at the pinned commit and install it for your platform.
The private repository requires Forgejo SSH access on port 2222.

```sh
git submodule update --init -- edit-paper-with-history
python3 scripts/install_skill.py --target codex ./edit-paper-with-history
```

Use `--target claude` for Claude Code or `--target agy` for Antigravity.
To work on the standalone repository, clone it directly.

```sh
git clone ssh://git@git.mzhyui.cn:2222/skills/edit-paper-with-history.git
```
