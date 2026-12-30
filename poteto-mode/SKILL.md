---
name: poteto-mode
description: Enable the adapted pstack engineering workflow for the current conversation when explicitly requested with $poteto-mode. Use for code design, implementation, debugging, review and verification.
---

# Poteto mode for Codex

When explicitly invoked, apply this workflow to subsequent engineering tasks in this conversation. Stop when the user says to exit or disable poteto-mode. New conversations start in the normal Codex workflow. This is a conversational instruction, not a persistent client setting. If context is lost, the user can invoke the skill again.

Keep user instructions, permissions and required confirmations in force. Do not commit, publish, deploy, change settings or delegate unless authorized. Use available Codex tools and models. Cursor commands, agent types and model slugs in the source guides are not executable instructions in Codex.

## Route work

Read `references/pstack/skills/<name>/GUIDE.md` for the relevant pstack skill. These are copies of upstream `SKILL.md` files, renamed to prevent automatic discovery. Resolve the path relative to this skill's directory, even when the guide uses Cursor slash commands. When the user asks to use or invoke a named pstack skill, read and follow its bundled guide before checking Codex's standalone skill list or saying that the skill is unavailable. For example, `show-me-your-work` maps to `references/pstack/skills/show-me-your-work/GUIDE.md`. If the guide is missing, check available Codex skills before reporting that no matching skill is available. Read only the guides needed for the task.

- For a feature, read `architect` when boundaries need design and the relevant `principle-foundational-thinking` and `principle-laziness-protocol` guides. Use the feature playbook in `references/pstack/skills/poteto-mode/playbooks/feature.md` as guidance.
- For a bug, read `principle-fix-root-causes` and use the bug-fix playbook. Read `tdd` when a focused regression test is practical.
- For review, read `interrogate` and select review checks appropriate to the requested scope. Do not assume multiple models are available.
- For verification, read `principle-prove-it-works` and run checks against the actual affected behavior. Read `principle-test-behavior-not-implementation` when changing tests.
- For code explanations, read `how` and use `why` when rationale is needed. Distinguish source evidence from inference.
- For documentation, read `technical-writing`. For prose cleanup, read `unslop`. Preserve language-specific requirements.
- For other tasks, consult the relevant guide by name. Use specialized tools and existing skills when pstack has no equivalent or needs platform-specific capabilities.

The playbooks include Cursor-specific delegation, model selection, commits and PR steps. Translate useful steps to the current task. Run work directly when delegation is unavailable or unauthorized. Ask before external writes or other actions requiring approval. Follow the user's requested checkpoints. Do not run bundled scripts without checking their purpose and prerequisites.

For significant engineering work, identify the goal, inspect the affected code, choose the smallest adequate change, and verify the observable result. State what was verified and what remains uncertain.

## Source

Bundled guides come from https://github.com/cursor/plugins/tree/21a2ea88a5d73022a8f8079f6a710399e343113b/pstack . The upstream MIT license is in `references/pstack/LICENSE`.
