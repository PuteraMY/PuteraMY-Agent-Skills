# Official creative and motion skills

Reviewed 2026-12-02. This is a source inventory, not a substitute SKILL.md.

## GreenSock GSAP

Official source: https://github.com/greensock/gsap-skills

Eight upstream skill entrypoints copied verbatim; upstream MIT license retained at `licenses/greensock-gsap-skills/LICENSE`. Source blob SHAs:

- `LICENSE`: `fa2fe218371ee47b741db9d0fa7cf17cddc03eb8`
- `skills/gsap-core/SKILL.md`: `98639432f4112b664aa5e53cf5d8ea1a4697eff9`
- `skills/gsap-timeline/SKILL.md`: `1fed372b0e5276b2a207d80bc23f81180a0dff55`
- `skills/gsap-performance/SKILL.md`: `05792acf5b0ea7fd30042cdc5e91282e8e047898`
- `skills/gsap-plugins/SKILL.md`: `bb5f7483038adf26a889c8b2b85e3ef2cf0141dc`
- `skills/gsap-utils/SKILL.md`: `367e405e027936ce6b5fb85ec996beb135715194`
- `skills/gsap-react/SKILL.md`: `e2e51805457943cd4982fe792b858c14fa2c3c8f`
- `skills/gsap-scrolltrigger/SKILL.md`: `6d8c09f2136c108595c9e0db859c4a39460e99cf`
- `skills/gsap-frameworks/SKILL.md`: `3c2df8611b61d0c97abb8d32ed922ce8207424e5`

The publisher documents the complete installation command:

```sh
npx skills add https://github.com/greensock/gsap-skills
```

**3 December verification:** At [upstream commit `aed9cfd`](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760/skills),
each of those eight upstream directories contains exactly one tracked file,
`SKILL.md`, and all eight local folders match those files byte-for-byte.
The retained MIT license also matches. This comparison covers the eight
individual skill directories, not the complete publisher repository, which
also ships `skills/llms.txt`, plugin manifests and example apps. Nothing
was installed and neither Work nor Codex runtime discovery was tested.

## Remotion

Official source: https://github.com/remotion-dev/skills
Documentation: https://www.remotion.dev/docs/agents/skills

Install the complete original distribution in a Remotion project using `npx remotion skills add`, or use `npx skills add remotion-dev/skills` in a supported agent environment. Do not copy only the router: it references nested REFERENCE.md files. No Remotion skill has been vendored here because redistribution terms and the full file tree were not verified. Review upstream terms before use. Runtime installation is unverified.

## Exclusions

No verified first-party Three.js or Blender Agent Skills package was established in this review. Their official documentation is not an Agent Skill. No assistant-authored pseudo-skill is added.

## Remotion follow-up — 2026-12-02

The official installation documentation also supports `gh skill install remotion-dev/skills`. Redistribution remains unverified; see upstream licensing questions https://github.com/remotion-dev/skills/issues/28 and https://github.com/remotion-dev/skills/issues/31. Prefer direct upstream installation, not republishing files. The current execution container has Node.js and npm, but `git ls-remote https://github.com/remotion-dev/skills.git HEAD` failed with `Could not resolve host: github.com`. No runtime installation succeeded. The current ChatGPT plugin lookup did not return a matching Remotion plugin. No video V2 has been rendered in this follow-up.

## Remotion connectivity check — 2026-12-03

Read-only Git access to the official repository succeeded; HEAD was
`10b5cd071dbddba63e0cf14f651a0dea529eae53`. This resolves the earlier
DNS blocker for source inspection only. Redistribution and runtime
installation are still unverified.
