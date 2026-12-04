# PuteraMY Agent Skills

An upstream-only catalogue for PuteraMY projects. The active list is
[`.agents/skills/`](.agents/skills) with a pinned
[provenance lock](skills.lock.json). Each active entry is an unmodified,
complete publisher skill directory. Licenses are retained separately in
[`licenses/`](licenses) or within the original skill folder.

- [Official sources and direct-install options](OFFICIAL-SOURCES-AUDIT.md)
- [Compatibility and limitations](COMPATIBILITY.md)
- [Historical guides, not active skills](docs/legacy-guides/README.md)

## Validate a checkout

```sh
python3 scripts/validate_skills.py
python3 scripts/verify_official.py
python3 -m unittest discover -s tests -v
```

To reproduce the independent upstream comparison, check out every repository at
the lock's `revision` under `OWNER/REPO`, then run
`python3 scripts/verify_official.py --upstream-root /path/to/checkouts`.

## Use in Codex or ChatGPT Work

A checkout does not install anything. In Codex, install the complete upstream
skill into a location supported by the target project and verify discovery
there. In ChatGPT Work, connect the official app separately where available.
Plugins, MCP servers and external dependencies are not bundled here. Do not
copy archived guides back into auto-discovery directories.
