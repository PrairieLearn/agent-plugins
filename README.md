# PrairieLearn agent plugins

Bring live [PrairieLearn](https://www.prairielearn.com) course context, operations, and authoring skills directly into your AI assistant or coding agent.

This official plugin is designed for course staff using PrairieLearn on `us.prairielearn.com`. It connects your agent to your courses with browser sign-in and bundles PrairieLearn's guides for working with courses—from analyzing student results and triaging reported issues to drafting questions, managing extensions, and preparing new terms.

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

### Other clients

This repository also includes manifests for Agent Plugins 1.0 clients (such as ChatGPT and GitHub Copilot) and Google Antigravity.

## What's included

- **Live PrairieLearn MCP server (`prairielearn`):** Connects to `https://us.prairielearn.com/pl/mcp` with browser sign-in. Exposes role-authorized tools for working with your courses—such as reading course and student datasets, syncing course repositories, fetching PrairieLearn skills, and running day-to-day course actions (for example, managing student-reported issues, labels, publishing extensions, and assessment time limits).
- **Skills (`skills/`):** Guidance for common PrairieLearn workflows. Live data analysis works in any MCP client, while skills that edit course files directly require a coding agent opened in a local course Git checkout:
  - `prairielearn-questions` — Write, edit, review, and debug PrairieLearn questions.
  - `prairielearn-course-data` — Analyze course and student data, such as results, submissions, enrollments, labels, extensions, and reported issues.
  - `diagnose-assessment-issues` — Diagnose problems in an assessment from past student results and question source.
  - `copy-course-instance-to-new-term` — Copy a course instance to a new term and map dates to the new academic calendar.
  - `share-course-content` — Share or stop sharing questions, assessments, and course instances.

## Permissions and safety

- **Browser sign-in and consent:** The first time you use a PrairieLearn tool, your client opens your browser to sign in and approve the connection in PrairieLearn.
- **Role-based and revocable:** Access is restricted to course staff, scoped to the permissions you approve, and checked against your live PrairieLearn course roles on every request. You can disconnect an agent at any time from **Settings** in PrairieLearn.
- **Exam-mode safeguard:** Agent connections are disabled during exams.

## Documentation and support

- Documentation: <https://docs.prairielearn.com>
- Privacy policy: <https://www.prairielearn.com/legal/privacy>
- Terms of service: <https://www.prairielearn.com/legal/terms>
- Support: <support@prairielearn.com>

## For maintainers

### Testing and submission

Share the [reviewer walkthrough](demo/README.md) with OpenAI and Anthropic. The [maintainer guide](demo/MAINTAINERS.md) covers testing, submission, and setting up the [STAT 101 example course](demo/course/).

### Repository layout

The PrairieLearn plugin lives in `plugins/prairielearn/` so the shipped plugin folder stays free of repository build scripts, demo fixtures, and maintainer docs (required for non-verified directory submissions). Skills live once in `plugins/prairielearn/skills/` and are shared across all supported agent manifests:

- **Marketplace indexes (repo root):** `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`
- **Agent Plugins 1.0 (OpenAI / GitHub Copilot):** `plugins/prairielearn/plugin.json`, `plugins/prairielearn/mcp.json`
- **Codex:** `plugins/prairielearn/.codex-plugin/plugin.json`, `plugins/prairielearn/.mcp.json`
- **Claude Code:** `plugins/prairielearn/.claude-plugin/plugin.json`, `plugins/prairielearn/.claude-plugin/icon.png`, `plugins/prairielearn/.mcp.json`
- **Antigravity:** `plugins/prairielearn/.antigravity-plugin/plugin.json`, `plugins/prairielearn/mcp_config.json`

### Commands

```sh
make validate                                        # Validate all JSON manifests and Claude plugin/marketplace checks
make build-openai-zip                                # Build dist/prairielearn-openai-plugin.zip for OpenAI Platform upload
make sync-skills PRAIRIELEARN_DIR=../PrairieLearn    # Copy skills from an adjacent PrairieLearn checkout into plugins/prairielearn/skills/
make clean                                           # Remove dist/
```

`make build-openai-zip` packages only the Agent Plugins 1.0 subset (`plugin.json`, `mcp.json`, `icon.png`, `skills/`) from `plugins/prairielearn/` into `dist/prairielearn-openai-plugin.zip`. The build adds [OpenAI’s required OAuth settings](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission) to the packaged `mcp.json`. The portable manifest stays compatible with the Agent Plugins 1.0 schema. Use the generated ZIP for upload.

The canonical `SKILL.md` files live in `PrairieLearn/PrairieLearn` under `packages/course-agent-skills/skills/`. Run `make sync-skills` (setting `PRAIRIELEARN_DIR` if your checkout isn't at `../PrairieLearn`) whenever skills change there.
