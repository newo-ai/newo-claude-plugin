"""Check exactly what the marketplace will ship, using files staged in Git."""

import json
import posixpath
import re
import struct
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]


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
    if path != ".claude-plugin/plugin.json":
        assert not re.search(r"\.(?:png|jpe?g|gif|svg|webp|otf|ttf|woff2?)\b", body, re.I), path
    for link in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", body):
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
