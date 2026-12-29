#!/usr/bin/env python3
"""Install the bundled poteto-mode skill into a Codex skills directory."""

import argparse
import os
from pathlib import Path
import shutil
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    parser.add_argument("--skills-dir", type=Path, default=codex_home / "skills",
                        help="Codex skills directory (default: $CODEX_HOME/skills or ~/.codex/skills)")
    parser.add_argument("--replace", action="store_true",
                        help="Back up an existing installation before replacing it")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent / "poteto-mode"
    skills_dir = args.skills_dir.expanduser().resolve()
    target = skills_dir / "poteto-mode"
    required = ("SKILL.md", "agents/openai.yaml", "references/pstack/LICENSE",
                "references/pstack/skills/poteto-mode/GUIDE.md")
    if not all((source / name).is_file() for name in required):
        parser.error("The bundled skill is incomplete. Extract the full repository first.")
    if source.resolve() == target:
        parser.error("The source and installation paths are the same.")
    if source.resolve() in skills_dir.parents or source.resolve() == skills_dir:
        parser.error("The skills directory must not be inside the bundled skill.")
    if target.is_symlink():
        parser.error("The destination is a symlink. Move it manually before installing.")
    if target.exists() and not args.replace:
        parser.error("The skill already exists. Use --replace to back it up and replace it.")

    skills_dir.mkdir(parents=True, exist_ok=True)
    backup = None
    with tempfile.TemporaryDirectory(prefix=".poteto-install-", dir=skills_dir) as staging:
        staged = Path(staging) / "poteto-mode"
        shutil.copytree(source, staged)
        if target.exists():
            backups = skills_dir.parent / "poteto-mode-backups"
            backups.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(prefix="backup-", dir=backups)) / "poteto-mode"
            target.rename(backup)
        try:
            staged.rename(target)
        except OSError:
            if backup is not None:
                backup.rename(target)
            raise
    print(f"Installed: {target}")
    if backup is not None:
        print(f"Backup: {backup}")
    print("Start a new Codex conversation and invoke $poteto-mode explicitly.")


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        sys.exit(1)
