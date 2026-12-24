"""Check exactly what the marketplace will ship, using files staged in Git."""

import json
import posixpath
import re
import struct
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

# Regression checks for text called out by Directory review, including in JSON.
# These checks cover known examples, not the full server-side policy.
REVIEW_PATTERNS = re.compile(
    r"\b(?:install(?:s|ing|ed|ation)?|download(?:s|ing|ed)?|npm|npx|pnpm|yarn|bun|"
    r"pip3?|pipx|brew|apt-get|curl|wget|sudo|sh|bash|zsh|powershell|git\s+clone)\b"
    r"|\$[\w{(]|&#(?:\d+|x[0-9a-f]+);?|--[a-z]\w*"
    r"|(?:\.mcp|settings(?:\.local)?|credentials|hooks)\.json\b|\.env\b"
    r"|\b(?:claude|agents?)\.md\b|\b(?:allowed_?tools|user_config|SessionStart|"
    r"SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStart|SubagentStop)\b"
    r"|\b(?:spawn|launch|start|run)\s+(?:(?:an?|another|the|new|AI)\s+)*(?:sub)?agent\b",
    re.I,
)
PLAIN_LINK = re.compile(r"\[([^\]\n]+)\]\(([^()\s<>]+)\)")


def check_text(path, body):
    match = REVIEW_PATTERNS.search(body)
    assert not match, (path, match.group())
    prose = PLAIN_LINK.sub(r"\1", body)
    if path.endswith(".md"):
        assert not re.search(r"\]\s*[\[(]|^\s*\[[^\]]+\]:|<https?://", prose, re.M), path
    # Exclude the brand, support address, declared icon and service URLs when
    # looking for dotted code examples that resemble hosts.
    if path in {"README.md", ".claude-plugin/plugin.json", ".mcp.json"}:
        prose = re.sub(r'https?://[^\s"]+|\bnewo\.ai\b', "", prose, flags=re.I)
    if path == ".claude-plugin/plugin.json":
        prose = prose.replace("./.claude-plugin/icon.png", "")
    match = re.search(r"\b\w+\.[a-zA-Z_]\w*|https?://", prose)
    assert not match, (path, match.group())


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def staged(path):
    return git("show", f":{path}")


market = json.loads(staged(".claude-plugin/marketplace.json"))
entry, = market["plugins"]
source = PurePosixPath(entry["source"])
assert source == PurePosixPath("plugins/newo-agent-builder")
files = {}
for line in git("ls-files", "--stage", "-z", "--", str(source)).split(b"\0"):
    if not line:
        continue
    metadata, path = line.decode().split("\t", 1)
    assert metadata.startswith("100644 "), f"Unexpected file mode for {path}"
    name = str(PurePosixPath(path).relative_to(source))
    files[name] = staged(path)

manifest = json.loads(files[".claude-plugin/plugin.json"])
assert manifest["name"] == entry["name"] == source.name
assert manifest["description"] == entry["description"]
assert "metadata" not in manifest
assert json.loads(files[".mcp.json"])["mcpServers"]["newo"]["type"] == "http"
assert files["LICENSE"] == staged("LICENSE")
assert len(re.findall(r"\w+", files["README.md"].decode())) >= 40
assert sum(path.endswith("/SKILL.md") for path in files) == 10
assert sum(path.startswith("commands/") for path in files) == 3

assert manifest["icon"] == "./.claude-plugin/icon.png"
icon = files.pop(".claude-plugin/icon.png")
assert icon.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
width, height = struct.unpack(">II", icon[16:24])
assert width == height and 512 <= width <= 2048 and len(icon) < 2_000_000
assert icon.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82")

# The full catalogs, code samples and GitHub ownership rules belong to the source repository.
for path, data in files.items():
    assert path in {"LICENSE", "README.md", ".mcp.json", ".claude-plugin/plugin.json"} or (
        path.startswith(("skills/", "commands/", "references/")) and path.endswith(".md")
    ), path
    body = data.decode("utf-8")
    assert len(data) < 256 * 1024 and "\0" not in body, path
    check_text(path, body)
    if path != ".claude-plugin/plugin.json":
        assert not re.search(r"\.(?:png|jpe?g|gif|svg|webp|otf|ttf|woff2?)\b", body, re.I), path
    for _, link in PLAIN_LINK.findall(body):
        if link.startswith("https://"):
            continue
        relative, _, anchor = link.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative)) if relative else path
        assert target in files, (path, link)
        if anchor:
            titles = re.findall(r"^#+ (.+)$", files[target].decode(), re.M)
            assert anchor in {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}, (path, link)

print(f"{manifest['name']} {manifest['version']}: {len(files)} text files, "
      f"{sum(map(len, files.values())):,} bytes of text, {width}x{height} PNG ({len(icon):,} bytes)")
