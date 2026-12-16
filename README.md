# PrairieLearn Agent Plugins

Official PrairieLearn plugin for AI coding agents and assistants. Connects to [PrairieLearn](https://www.prairielearn.com) over MCP (`https://us.prairielearn.com/pl/mcp`) with OAuth sign-in and bundles PrairieLearn's course-authoring and analysis skills.

## Installation

### Claude Code

```text
/plugin install prairielearn --marketplace PrairieLearn/agent-plugins
```

### Codex

```sh
codex plugin marketplace add PrairieLearn/agent-plugins
codex plugin add prairielearn@prairielearn
```

## What's included

- **MCP server (`prairielearn`):** Connects to `https://us.prairielearn.com/pl/mcp` using OAuth 2.1 (PKCE + Client ID Metadata Documents). Exposes tools to list courses, read course datasets, diagnose assessment issues, migrate legacy `allowAccess` rules, sync course repositories, and perform role-authorized course actions (issues, student labels, publishing extensions, and assessment time limits).
- **Skills (`skills/`):**
  - `prairielearn-questions` — Write, edit, review, and debug PrairieLearn questions.
  - `prairielearn-course-data` — Analyze student results, submissions, enrollments, extensions, and reported issues.
  - `diagnose-assessment-issues` — Diagnose problems in an assessment from past student results and question source.
  - `copy-course-instance-to-new-term` — Copy a course instance to a new term and map dates to the new academic calendar.
  - `share-course-content` — Configure question, assessment, and course instance sharing.

## Authentication

When you first invoke a PrairieLearn tool, your client opens your browser to approve the connection in PrairieLearn. Access is scoped to the permissions you approve and restricted to your existing course roles. Connections can be revoked at any time from your PrairieLearn User Settings page.

## Repository layout

Skills live once in `skills/` and are shared across all supported agent manifests at the repository root:

- **Agent Plugins 1.0 (OpenAI / GitHub Copilot):** `plugin.json`, `mcp.json`
- **Codex:** `.agents/plugins/marketplace.json`, `.codex-plugin/plugin.json`, `.mcp.json`
- **Claude Code:** `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.mcp.json`
- **Cursor:** `.cursor-plugin/marketplace.json`, `.cursor-plugin/plugin.json`, `.mcp.json`
- **Antigravity:** `.antigravity-plugin/plugin.json`, `mcp_config.json`

## Maintainer commands

```sh
make validate                                        # Validate all JSON manifests + Claude marketplace & directory checks
make build-openai-zip                                # Build dist/prairielearn-openai-plugin.zip for OpenAI Platform upload
make sync-skills PRAIRIELEARN_DIR=../PrairieLearn    # Copy skills from an adjacent PrairieLearn checkout into skills/
make clean                                           # Remove dist/
```

`make build-openai-zip` packages only the clean Agent Plugins 1.0 subset (`plugin.json`, `mcp.json`, `icon.png`, `skills/`) into `dist/prairielearn-openai-plugin.zip`.

The canonical `SKILL.md` files live in `PrairieLearn/PrairieLearn` under `packages/course-agent-skills/skills/`. Run `make sync-skills` (setting `PRAIRIELEARN_DIR` if your checkout isn't at `../PrairieLearn`) whenever skills change there.

## Documentation and support

- Documentation: <https://docs.prairielearn.com>
- Privacy Policy: <https://www.prairielearn.com/legal/privacy>
- Terms of Service: <https://www.prairielearn.com/legal/terms>
- Support: <support@prairielearn.com>
