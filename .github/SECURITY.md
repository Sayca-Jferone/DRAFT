# Security Policy

> Applies to: `DRAFT` | repository [Sayca-Jferone/DRAFT](https://github.com/Sayca-Jferone/DRAFT)

## Current scope

This repository is mostly text: `METHOD.md`, `skills/` (archives in `AI-skills/`), and the
governance files in `.github/`. It also holds a small executable part, used only to maintain
and publish that text:

- `scripts/`: Python scripts, standard library only. They check the repository and build
  the release bundles.
- `Makefile`: runs those scripts. `make links` downloads the `lychee` link checker.
- `.github/workflows/lint.yml`: runs `make lint` on each pull request and on `main`, with
  read-only permissions.

Nothing here runs as a service, and using the method needs none of these scripts.

In scope today:

- **AI-skill manipulation.** A [`skills/`](../skills/) file is a prompt injected into
  an agent's context. A crafted issue, PR, or upstream content could attempt to make an
  AI-skill instruct an agent to bypass its own safety guardrails, exfiltrate data, or act
  outside a scope the user granted it. This is a prompt-injection / jailbreak vector
  introduced through the method's own operational form, and it is treated as a security
  issue, not a method disagreement.
- **Leaked credentials or private data** accidentally committed to the repository.
- **Build and check scripts.** Any way to make the scripts, the `Makefile` or the workflow
  run unintended code, or to alter a release bundle.
- **Supply-chain concerns** in the few outside pieces: the GitHub Actions used by the
  workflow, and `lychee` when `make links` is run.

Out of scope: disagreements about where the [`METHOD.md`](../METHOD.md) `[ETHICS]` clause
draws the line, or about the [HARD_RULES] themselves - open a normal issue for those, per
[`SUPPORT.md`](SUPPORT.md).

## When the scope changes

A change to what this repository executes triggers a re-check of this policy, following the
[`METHOD.md`](../METHOD.md) `[PROPAGATION]` rule. Until then, the scope above is
exhaustive, not illustrative.

## Reporting a vulnerability

**Do not open a public issue for a security concern.**

Report privately to: <security@saycalabs.com>

Include:

- A description of the issue and its potential impact.
- Steps to reproduce, or the specific AI-skill / file / prompt sequence involved.
- Any suggested mitigation, if you have one.

## Response targets

| Step | Target |
| --- | --- |
| Acknowledgement | Within 7 days |
| Initial assessment and next steps | Within 30 days of acknowledgement |
| Credit | Offered to reporters who wish it, once a fix or mitigation is published |

These are targets for a single-maintainer, source-available project, not contractual
SLAs.

## Disclosure

Coordinated disclosure is expected: please allow a fix or public mitigation to be
published before discussing the issue publicly. There is no bug bounty program.

---

## [LICENSE]

> SPDX-FileCopyrightText: 2026 Sayca Jason FERONE <legal@saycalabs.com>

> SPDX-License-Identifier: Apache-2.0

> SPDX-FileName: .github/SECURITY.md

> SPDX-FileType: DOCUMENTATION

> SPDX-FileComment: Responsible disclosure process for the DRAFT project.

> SPDX-FileNotice: Scope covers the text, the scripts that maintain it, and the workflow.
