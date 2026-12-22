PRAIRIELEARN_DIR ?= ../PrairieLearn

.PHONY: help build-openai-zip validate validate-json validate-claude sync-skills clean

help:
	@echo "Available targets:"
	@echo "  make validate          Validate JSON manifests and Claude plugin/marketplace"
	@echo "  make validate-json     Check JSON syntax for all manifests"
	@echo "  make validate-claude   Run claude plugin validate (strict + directory profile)"
	@echo "  make build-openai-zip  Build dist/prairielearn-openai-plugin.zip"
	@echo "  make sync-skills       Copy skills from PRAIRIELEARN_DIR (default: ../PrairieLearn)"
	@echo "  make clean             Remove dist/"

validate: validate-json validate-claude

validate-json:
	@find . -name '*.json' -not -path './.git/*' -not -path './dist/*' -print0 | xargs -0 -n1 python3 -m json.tool > /dev/null
	@echo "All JSON manifests are valid."

validate-claude:
	claude plugin validate --strict .
	claude plugin validate --profile directory --strict plugins/prairielearn/.claude-plugin/plugin.json

build-openai-zip:
	python3 scripts/build-openai-zip.py

sync-skills:
	./scripts/sync-skills.sh "$(PRAIRIELEARN_DIR)"

clean:
	rm -rf dist
