# waypointmu-packages

The WaypointMU package registry: one signed list of where packages live. Owners host and update their own packages; this repository only says where each one is and which keys may sign it.

- `manifest.json`: every package, its owner, its signing keys and the URL of the owner's own manifest.
- `manifest.json.sig`: our signature over the exact bytes, written by CI on merge.
- `keys.json`: the registry's current and next public keys.
- `schema/`: JSON Schema for `manifest.json` (owner manifests to follow).

A new release never needs a pull request here: the owner updates their own manifest. Pull requests are for a new package, a host move, a key rotation or revocation, and pulling a package or a version.

The client checks the registry signature, then the owner manifest's signature against the key pinned here, then each file's sha256, shows the permissions, and installs into the sandbox. Packages arrive as a `.wpk` release (tar+zstd) or as plain files at a pinned commit.

The design is `docs/design/11-package-repository.md` in [waypointmu](https://github.com/waypointmu/waypointmu).

## Downloads

Every package is in [`packages/`](packages/) under its name and version. Clients fetch the same files from `blob/`
(named by checksum) and check them against the signed index.

## Licences

This repository has no licence of its own. Each package carries its own licence, named in its manifest and in
`index.json`.

## Status

The entries are libraries from waypointmu-libs (`kind: "library"`): `tf-lib` (the TinyFugue library), `cmcp-0.2` (the CMCP 0.2 client extension), `wpmu-ui` (the UI API), `mudlet-lua` (Mudlet's Lua library) and `cairn-tf` (WaypointMU's TF library, the boot layer of both clients). Planned next: `object-editor` (the MUSH object editor as a QuickJS extension). The registry keys are in `keys.json` (`current` signs; `next` is pinned in clients for the next rotation). `manifest.json.sig` is signed with the current key. After a merge to main, the `sign` workflow re-signs in the protected `registry-signing` environment, once its `REGISTRY_SIGNING_KEY` secret is set.

## Checking locally

`make check` validates `manifest.json` and `keys.json` against their schemas (`schema/`), with unique package ids and exactly one current key. `make verify` also checks `manifest.json.sig` against the current key. Run both before pushing; nothing here relies on CI.
