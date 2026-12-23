#!/usr/bin/env python3
"""A small connector (MCP server, stdio) so an AI assistant can search GitHub Atlas as a tool.

It reads the catalogue from ATLAS_URL (the public site's address) or, if that is not set,
from the local site/dist folder. Python standard library only. Read-only.

Add to an assistant's MCP settings, for example:
  {"mcpServers": {"github-atlas": {"command": "python3", "args": ["/path/to/mcp/atlas_mcp.py"],
                                   "env": {"ATLAS_URL": "https://YOUR-SITE"}}}}
"""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get("ATLAS_URL", "").rstrip("/")

def fetch(path):
    if BASE:
        with urllib.request.urlopen(BASE + "/" + path, timeout=30) as r:
            return r.read().decode("utf-8")
    return open(os.path.join(ROOT, "site", "dist", path), encoding="utf-8").read()

slug = lambda r: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", r.lower()))

def search(args):
    data = json.loads(fetch("api/projects.json"))
    words = str(args.get("query", "")).lower().split()
    cat = str(args.get("category", "")).lower(); sec = str(args.get("security", "")).lower()
    out = []
    for p in data["projects"]:
        hay = (p["repo"] + " " + p["what"] + " " + p["category"]).lower()
        if all(w in hay for w in words) and cat in p["category"].lower() and sec in p["security"].lower():
            out.append(p)
    out.sort(key=lambda p: -p["stars"])
    limit = max(1, min(int(args.get("limit", 10)), 50))
    return json.dumps({"note": data["note"], "facts_checked": data["facts_checked"], "found": len(out), "projects": out[:limit]}, ensure_ascii=False)

def get(args):
    name = slug(str(args.get("repo", "")))
    if not name: raise ValueError("give repo as owner/name")
    return fetch("api/p/%s.md" % name)

def changes(args):
    return fetch("feed.json")

TOOLS = [
 {"name": "search_projects", "description": "Search the GitHub Atlas catalogue. Returns projects with category, stars, what people say and the light security-check state.",
  "inputSchema": {"type": "object", "properties": {"query": {"type": "string", "description": "words that must all appear"}, "category": {"type": "string"},
                  "security": {"type": "string", "description": "for example: passed, on hold, not checked"}, "limit": {"type": "integer"}}}, "run": search},
 {"name": "get_project", "description": "Get the full brief of one project: description, what people say with sources, security result, collected videos and articles.",
  "inputSchema": {"type": "object", "properties": {"repo": {"type": "string", "description": "owner/name"}}, "required": ["repo"]}, "run": get},
 {"name": "list_changes", "description": "List what changed recently in the catalogue.", "inputSchema": {"type": "object", "properties": {}}, "run": changes},
]

def handle(msg):
    m = msg.get("method"); i = msg.get("id")
    if m == "initialize":
        return {"jsonrpc": "2.0", "id": i, "result": {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2024-11-05"),
                "capabilities": {"tools": {}}, "serverInfo": {"name": "github-atlas", "version": "0.1.0"}}}
    if m == "tools/list":
        return {"jsonrpc": "2.0", "id": i, "result": {"tools": [{k: t[k] for k in ("name", "description", "inputSchema")} for t in TOOLS]}}
    if m == "tools/call":
        p = msg.get("params", {}); tool = next((t for t in TOOLS if t["name"] == p.get("name")), None)
        if not tool:
            return {"jsonrpc": "2.0", "id": i, "error": {"code": -32602, "message": "unknown tool"}}
        try:
            text = tool["run"](p.get("arguments") or {}); err = False
        except Exception as e:
            text = "Could not do that: %s" % e; err = True
        return {"jsonrpc": "2.0", "id": i, "result": {"content": [{"type": "text", "text": text}], "isError": err}}
    if m == "ping":
        return {"jsonrpc": "2.0", "id": i, "result": {}}
    if i is not None:
        return {"jsonrpc": "2.0", "id": i, "error": {"code": -32601, "message": "method not found"}}
    return None  # notifications need no answer

for line in sys.stdin:
    line = line.strip()
    if not line: continue
    try:
        reply = handle(json.loads(line))
    except Exception as e:
        reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}
    if reply is not None:
        sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n"); sys.stdout.flush()
