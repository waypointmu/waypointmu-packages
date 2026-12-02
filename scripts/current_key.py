#!/usr/bin/env python3
"""Print the current registry public key from keys.json (used by `make verify`)."""
import json

print([k for k in json.load(open("keys.json"))["registry"] if k["role"] == "current"][0]["ed25519"])
