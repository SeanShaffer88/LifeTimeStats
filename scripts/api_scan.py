"""Report global calls and C_ members the WoW Forever client does not have.

Usage: python scripts/api_scan.py <forever_api.json> [addon folder] [--expect-client LABEL]

forever_api.json is the captured Forever API surface (build 1.60.1.69893) published by
Thunderz96/forever-addon-kit (MIT): data/forever_api.json. It is not bundled here.
Findings require review: this scanner cannot infer guards, payloads, or runtime behavior.
"""
import argparse
import json
import pathlib
import re

parser = argparse.ArgumentParser(description="Flag possible unsupported calls in LifeTimeStats Lua source without running it.")
parser.add_argument("api", type=pathlib.Path, help="Path to a Forever API snapshot")
parser.add_argument("addon", type=pathlib.Path, nargs="?", default=pathlib.Path(__file__).resolve().parent.parent)
parser.add_argument("--expect-client", help="Require an exact match for the capture's client label")
parser.add_argument("--json", action="store_true", help="Write one machine-readable report")
args = parser.parse_args()
try:
    with args.api.open(encoding="utf-8") as snapshot:
        api = json.load(snapshot)
    if not isinstance(api, dict) or "client" not in api:
        parser.error("API snapshot must contain functions, namespaces, and client")
    functions, namespaces = api.get("functions"), api.get("namespaces")
    if not isinstance(functions, list) or not all(isinstance(name, str) for name in functions):
        parser.error("API snapshot functions must be a list of names")
    if not isinstance(namespaces, dict) or not all(isinstance(names, (dict, list)) for names in namespaces.values()):
        parser.error("API snapshot namespaces must map names to member collections")
except (OSError, ValueError) as exc:
    parser.error(str(exc))
if args.expect_client is not None and api["client"] != args.expect_client:
    parser.error(f"capture client {api['client']!r} does not match {args.expect_client!r}")
funcs = set(api["functions"]); nsp = api["namespaces"]
root = args.addon
if not root.is_dir():
    parser.error("addon folder does not exist")
files = sorted(root.glob("*.lua"))
if not files:
    parser.error("addon folder contains no Lua files")
LUA = set("assert error ipairs pairs next pcall xpcall print select tonumber tostring type unpack rawget rawset rawequal setmetatable getmetatable loadstring require collectgarbage".split())
skipwords = set("function if then else elseif end and or not local return for while do repeat until in nil true false break".split())
missing, nsmiss = {}, {}
STR_DQ = re.compile(r'"(?:\\.|[^"\\\n])*"')
STR_SQ = re.compile(r"'(?:\\.|[^'\\\n])*'")
for f in files:
    code = f.read_text(encoding="utf-8")
    code = re.sub(r"--\[\[.*?\]\]", "", code, flags=re.S)
    code = re.sub(r"--[^\n]*", "", code)
    code = STR_DQ.sub('""', code)
    code = STR_SQ.sub("''", code)
    locals_ = set(re.findall(r"local\s+function\s+(\w+)", code))
    for m in re.finditer(r"local\s+([\w\s,]+?)\s*=", code):
        locals_ |= {x.strip() for x in m.group(1).split(",")}
    for m in re.finditer(r"local\s+([\w\s,]+?)\s*\n", code):
        locals_ |= {x.strip() for x in m.group(1).split(",")}
    for m in re.finditer(r"function\s*\w*\s*\(([^)]*)\)", code):
        locals_ |= {x.strip() for x in m.group(1).split(",")}
    for m in re.finditer(r"for\s+([\w\s,]+?)\s+in", code):
        locals_ |= {x.strip() for x in m.group(1).split(",")}
    for m in re.finditer(r"(?<![\w.:])([A-Za-z_]\w*)\s*\(", code):
        n = m.group(1)
        if n in skipwords or n in LUA or n in locals_ or n in funcs or n.startswith("C_"):
            continue
        missing.setdefault(n, set()).add(f.name)
    for m in re.finditer(r"(?<![\w.])(C_\w+)\.(\w+)", code):
        a, b = m.group(1), m.group(2)
        if a not in nsp:
            nsmiss.setdefault(a + " (namespace)", set()).add(f.name)
        elif b not in nsp[a]:
            nsmiss.setdefault(a + "." + b, set()).add(f.name)
if args.json:
    print(json.dumps({
        "client": api["client"],
        "files_scanned": len(files),
        "missing_global_calls": {key: sorted(missing[key]) for key in sorted(missing)},
        "missing_namespace_members": {key: sorted(nsmiss[key]) for key in sorted(nsmiss)},
    }))
    raise SystemExit(0)
print("Global calls not in the Forever API dump:")
for n in sorted(missing):
    print(" ", n, sorted(missing[n]))
print("C_ members not in the dump:")
for n in sorted(nsmiss):
    print(" ", n, sorted(nsmiss[n]))
print("client:", api["client"])
