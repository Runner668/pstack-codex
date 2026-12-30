# Poteto Mode for Codex

This project adapts the engineering guides from [Cursor pstack](https://github.com/cursor/plugins/tree/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack) into an on-demand Codex skill. This is an unofficial adaptation, not a Cursor plugin.

## Install

You need Python 3 and Codex. The installer copies local files. It does not need network access or change other Codex settings.

1. Download the full repository as a ZIP from GitHub and extract it, or clone the repository.
2. Open a terminal in the directory that contains `install.py` and run:

   ```sh
   python3 install.py
   ```

   On Windows, you can also run `py install.py`.

3. Start a new Codex conversation, enter `$poteto-mode`, and describe your engineering task.

By default, the installer writes to `$CODEX_HOME/skills/poteto-mode`. If `CODEX_HOME` is not set, it uses `~/.codex/skills/poteto-mode`. To choose another directory, run:

```sh
python3 install.py --skills-dir /path/to/skills
```

If a skill with the same name already exists, the installer stops. To replace it, run:

```sh
python3 install.py --replace
```

Before replacing the existing skill, the installer moves it to `poteto-mode-backups` beside the skills directory. The installer prints the backup path.

## Scope

`$poteto-mode` enables a workflow for the current conversation. Later engineering tasks use relevant pstack guides. The workflow ends when you exit the mode or start a new conversation. It is not a global Codex setting. If the conversation loses context, invoke the skill again.

While `$poteto-mode` is active, it routes tasks to bundled pstack guides as needed. You can also ask it to use a guide by name, such as `show-me-your-work`. Bundled guides are available through `$poteto-mode` and do not appear as separate Codex skills.

The guides come from pstack, but Cursor-specific commands, models, automations, and agent configuration are not installed as Codex features. Codex still controls the available tools and permissions. The installer does not run bundled scripts.

## Files and license

- `poteto-mode/SKILL.md` is the Codex skill entry point.
- `poteto-mode/references/pstack/` contains the upstream guides and supporting resources. Skill entry points use the name `GUIDE.md` to avoid being loaded as separate skills.
- `install.py` is the local installer.

The upstream content is available under the MIT License. See [LICENSE](LICENSE) and the [upstream license](poteto-mode/references/pstack/LICENSE).
