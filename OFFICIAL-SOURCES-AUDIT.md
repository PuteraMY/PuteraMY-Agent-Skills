# Official upstream catalogue audit

The active catalogue contains **16 complete publisher folders from six source
repositories**. All 42 active files were compared byte-for-byte to the
committed files in the pinned publisher trees. The lock also records exact
relative paths, executable bits and retained license/notice checksums.
The CI check rejects extra or missing folders, modified files, missing notices,
and duplicate source entries.

| Publisher | Bundled skills | License |
| --- | --- | --- |
| [Anthropic](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | Frontend Design, with its original license | Apache-2.0 |
| [Cloudflare](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8/skills/security-audit) | Security Audit | MIT |
| [Emil Kowalski](https://github.com/emilkowalski/skills/tree/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills) | Design Engineering, Apple Design, Animate | MIT |
| [GreenSock](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760/skills) | All eight GSAP skills | MIT |
| [Superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7/skills) | Systematic Debugging, Verification Before Completion | MIT |
| [Vercel Skills](https://github.com/vercel-labs/skills/tree/71e158fd4abf3aa2f1c9d51d06e83d74a1cfa862/skills/find-skills) | Find Skills | MIT |

## Official source only; not bundled here

- [Vercel Engineering agent skills](https://github.com/vercel-labs/agent-skills):
  use the official distribution. Its README says MIT; an upstream copyright
  notice/license file was not found in the checked tree. Incomplete copies of
  React Best Practices and Web Design Guidelines are no longer active.
- [Impeccable](https://github.com/pbakaus/impeccable): use the publisher
  distribution rather than the old partial copy; launcher and separately
  managed engine dependencies are not certified by this repository.
- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill):
  use the publisher's complete package; the old local copy lacked rules,
  scripts and datasets.
- [Remotion](https://github.com/remotion-dev/skills): use the official
  installation. The old PuteraMY-authored guide was not the official skill.
- [Supabase](https://github.com/supabase/agent-skills), [Playwright](https://github.com/microsoft/playwright-cli),
  and other tools: use publisher packages and their documented installation
  separately; no local wrapper is treated as official.

The [archive](docs/legacy-guides/README.md) retains previous material without
auto-discoverable entrypoints. The duplicate Anthropic entry is archived.
[Historical audit](docs/OFFICIAL-SOURCES-AUDIT-history.md) records earlier stages.

This is a claim about source provenance, not an installation or runtime
certificate. No GitHub-directory copy installs ChatGPT Work plugins, and Codex
discoverability in another project is not verified here.
