import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent.parent
plugin_dir = root / "plugins/prairielearn"
output = root / "dist/prairielearn-openai-plugin.zip"
output.parent.mkdir(exist_ok=True)

# OpenAI requires this extension for submission, but the portable Agent Plugins
# 1.0 schema disallows extra fields on individual MCP servers.
mcp = json.loads((plugin_dir / "mcp.json").read_text())
server = mcp["mcpServers"]["prairielearn"]
server["extensions"] = {
    "com.openai": {
        "auth": {
            "type": "oauth",
            "authorizationUrl": "https://us.prairielearn.com/pl/oauth/authorize",
            "tokenUrl": "https://us.prairielearn.com/pl/oauth/token",
            "client": {"mode": "cimd"},
            "defaultScopes": [
                "skills:read",
                "course:sync",
                "course_data:read",
                "course_data:write",
            ],
        }
    }
}

with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
    archive.write(plugin_dir / "plugin.json", "plugin.json")
    archive.writestr("mcp.json", json.dumps(mcp, indent=2) + "\n")
    archive.write(plugin_dir / "icon.png", "icon.png")
    for path in sorted((plugin_dir / "skills").rglob("*")):
        if path.is_file() and path.name != ".DS_Store":
            archive.write(path, path.relative_to(plugin_dir))

print(f"Built {output}")
