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

The [shared test plan](demo/README.md) walks through preparing a practice quiz, checking topic coverage, and resolving a duplicate issue. Use the [STAT 101 course](demo/course/) to try question authoring locally or recreate the Spring 2027 offering.

### Repository layout

Skills live once in `skills/` and are shared across all supported agent manifests at the repository root:

- **Agent Plugins 1.0 (OpenAI / GitHub Copilot):** `plugin.json`, `mcp.json`
- **Codex:** `.agents/plugins/marketplace.json`, `.codex-plugin/plugin.json`, `.mcp.json`
- **Claude Code:** `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`, `.mcp.json`
- **Antigravity:** `.antigravity-plugin/plugin.json`, `mcp_config.json`

### Commands

```sh
make validate                                        # Validate all JSON manifests and Claude plugin/marketplace checks
make build-openai-zip                                # Build dist/prairielearn-openai-plugin.zip for OpenAI Platform upload
make sync-skills PRAIRIELEARN_DIR=../PrairieLearn    # Copy skills from an adjacent PrairieLearn checkout into skills/
make clean                                           # Remove dist/
```

`make build-openai-zip` packages only the Agent Plugins 1.0 subset (`plugin.json`, `mcp.json`, `icon.png`, `skills/`) into `dist/prairielearn-openai-plugin.zip`. The build adds [OpenAI’s required OAuth settings](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission) to the packaged `mcp.json`. The portable manifest stays compatible with the Agent Plugins 1.0 schema. Use the generated ZIP for upload.

The canonical `SKILL.md` files live in `PrairieLearn/PrairieLearn` under `packages/course-agent-skills/skills/`. Run `make sync-skills` (setting `PRAIRIELEARN_DIR` if your checkout isn't at `../PrairieLearn`) whenever skills change there.
