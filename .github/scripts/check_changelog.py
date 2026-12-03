"""Check CHANGELOG.md is ready to release a version.

Usage: check_changelog.py [version]  (defaults to the version in pyproject.toml)
Exits non-zero with a message per problem. Run it locally before tagging.
"""

import re
import sys
import tomllib
from pathlib import Path

version = sys.argv[1] if len(sys.argv) > 1 else tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
changelog = Path("CHANGELOG.md").read_text(encoding="utf-8").replace("\r", "")
v = re.escape(version)

checks = {
	f"missing a '## [{version}]' section": rf"^## \[{v}\]",
	f"missing a '[{version}]: ...' link definition": rf"^\[{v}\]: \S+$",
	f"'[Unreleased]' link must compare from v{version} to HEAD": rf"^\[Unreleased\]: \S*/compare/v{v}\.\.\.HEAD$",
}

errors = [problem for problem, pattern in checks.items() if not re.search(pattern, changelog, re.MULTILINE)]
for problem in errors:
	print(f"CHANGELOG.md {problem}", file=sys.stderr)
if errors:
	sys.exit(1)
print(f"CHANGELOG.md is ready for {version}")
