#!/usr/bin/env python3
"""Local checks for the registry (no CI): manifest.json and keys.json against their schemas,
unique package ids, exactly one current key with a 32-byte ed25519 public key.

Uses the jsonschema package when it is installed (full schema validation); the rules that
matter most are also checked here with the standard library, so the check runs anywhere."""
import base64
import json
import re
import sys

ok = True


def fail(msg):
    global ok
    ok = False
    print("FAIL:", msg)


manifest = json.load(open("manifest.json"))
keys = json.load(open("keys.json"))

try:
    import jsonschema
    for doc, schema in ((manifest, "schema/manifest.schema.json"), (keys, "schema/keys.schema.json")):
        v = jsonschema.Draft202012Validator(json.load(open(schema)), format_checker=jsonschema.FormatChecker())
        for e in v.iter_errors(doc):
            fail("%s: %s at %s" % (schema, e.message, "/".join(map(str, e.path))))
except ImportError:
    print("note: jsonschema not installed; running the standard-library checks only")

ids = [p.get("id") for p in manifest.get("packages", [])]
for i in sorted({i for i in ids if ids.count(i) > 1}):
    fail("duplicate package id %r" % i)

reg = keys.get("registry", [])
current = [k for k in reg if k.get("role") == "current"]
if len(current) != 1:
    fail("keys.json needs exactly one current key, has %d" % len(current))
seen = set()
for k in reg:
    kid = k.get("id", "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", kid):
        fail("bad key id %r" % kid)
    if kid in seen:
        fail("duplicate key id %r" % kid)
    seen.add(kid)
    try:
        if len(base64.b64decode(k.get("ed25519", ""), validate=True)) != 32:
            fail("key %r: ed25519 public key is not 32 bytes" % kid)
    except Exception:
        fail("key %r: ed25519 is not base64" % kid)
    if k.get("role") not in ("current", "next"):
        fail("key %r: role must be current or next" % kid)

print("ok: %d packages, %d keys" % (len(ids), len(reg)) if ok else "registry check failed")
sys.exit(0 if ok else 1)
