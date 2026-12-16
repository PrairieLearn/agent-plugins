# PrairieLearn Agent Plugins

Official plugins connecting AI coding agents and assistants to [PrairieLearn](https://www.prairielearn.com) over MCP (`https://us.prairielearn.com/pl/mcp`) with bundled course-authoring and analysis skills.

## Structure

- `plugins/claude/` — Claude Code plugin (`.claude-plugin/plugin.json`, `.mcp.json`, `skills/`), indexed by `.claude-plugin/marketplace.json`.
- `plugins/openai/` — OpenAI Agent Plugins package (`plugin.json`, `mcp.json`, `assets/icon.png`, `skills/`) for ChatGPT and Codex (also compatible with Agent Plugins 1.0 clients such as GitHub Copilot), indexed by `.agents/plugins/marketplace.json`.

## Installing

### Claude Code

```text
/plugin install prairielearn --marketplace PrairieLearn/agent-plugins
```

### Codex

```sh
codex plugin marketplace add PrairieLearn/agent-plugins
codex plugin add prairielearn@prairielearn
```

## Maintainer commands

### Validate the Claude marketplace and plugin

```sh
claude plugin validate --strict .
claude plugin validate --profile directory --strict plugins/claude
```

### Build the OpenAI directory upload ZIP

```sh
./scripts/build-openai-zip.sh
```

This writes `dist/prairielearn-openai-plugin.zip` for upload in the OpenAI Platform Plugins portal.

### Updating skills from `PrairieLearn/PrairieLearn`

The canonical `SKILL.md` files live in `PrairieLearn/PrairieLearn` under `packages/course-agent-skills/skills/`. When skills change there, copy them into both `plugins/claude/skills/` and `plugins/openai/skills/`.
