# Agent Instructions — PuteraMY upstream-only policy

## Mission

Support every current and future PuteraMY project, including ATLAS AI, using **genuine original upstream** skills, plugins and MCP integrations. **Do not write or substitute assistant-authored SKILL.md files for vendor packages.** The audit and verified upstream URLs are recorded in [OFFICIAL-SOURCES-AUDIT.md](OFFICIAL-SOURCES-AUDIT.md).

## Before using any integration

1. Identify the **actual vendor distribution type**: skill, plugin, MCP server or ordinary software tool.
2. Verify original source repository, license, complete files/scripts/data, supported installation instructions and required credentials.
3. Use only the original vendor content for vendored skills. Do not mistake a copied entrypoint for a fully installed skill.
4. Check whether the current execution environment actually discovers the skill or has the plugin/tool connected; report unverified status rather than assuming.
5. Use relevant skills selectively, not all by default. Follow project-local instructions and run appropriate tests.

ATLAS AI is the immediate contest priority, **not** the scope or endpoint of this shared toolkit. All verified integrations must remain reusable across future projects and technology stacks.

## Current repository status

Only verified original publisher folders may be placed under `.agents/skills/`.
Each active skill must match its pinned upstream tree and retain license
notices in `skills.lock.json`. Run `python3 scripts/verify_official.py` and,
for new pins, repeat the independent comparison using `--upstream-root`.
Historical guides under `docs/legacy-guides/` are not skills.

## ChatGPT Work and Codex

Work plugin installation and Codex skill discovery are **separate**. GitHub files do not install Work plugins. A skill checked into this repository is not automatically available to Codex working in a different repository. Follow the vendor's actual supported installation method for each environment and test it there.

## Quality and safety

Inspect existing project code, preserve functionality, minimize changes, verify security/accessibility/performance where relevant, run available tests and report evidence plus limitations. Never expose secrets, make destructive changes or deploy to production without explicit approval. Never run intrusive security tests against unauthorized targets.

## Migration completion rule

State what was tested: source provenance, repository checks, Codex discovery and Work installation are separate. Document blockers rather than inventing replacements.
