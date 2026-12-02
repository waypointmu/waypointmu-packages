# Local checks (no CI): `make check` validates manifest.json and keys.json;
# `make verify` also checks manifest.json.sig against the current key in keys.json.
WPMUPKG ?= go run github.com/itsnotyoutoday/waypointmu/cmd/wpmupkg@v0.0.11

.PHONY: check verify
check:
	python3 scripts/check.py

verify: check
	$(WPMUPKG) verify -pub "$$(python3 scripts/current_key.py)" manifest.json
