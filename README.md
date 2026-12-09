# waypointmu-packages

The main WaypointMU package repository: every WaypointMU package lives here, signed under the `gmcp` root.

- `repo.json`, `repo.sig.json`, `index.json`, `revocations.json`, `root/1.json`: the signed repository (gmcpkg standard).
- `items/<kind>/<namespace>/<name>/`: one folder per package, with its release list.
- `packages/`: the packages by readable name and version. Clients fetch the same files from `blob/` (named by checksum) and check them against the signed index.
- `keyring/`: the public keys, certificates and revocation lists of the `gmcp` root and the test root, with fingerprints.

## Packages

Libraries: `tf-lib`, `cairn-tf`, `cairn-lua`, `cairn-js`, `mudlet-lua`, `wpmu-ui`. Docs: `help`. Worlds: `object-editor` (the MUSH object editor).
All are in the `waypointmu/*` namespace.

## Licences

No licence for the repository as a whole: each package carries its own, named in its manifest and in `index.json`.

## Checking

`gmcpkg source add main <this folder or URL> -trust -root keyring/gmcp/root/root-1.json` verifies the signature chain and the checksums.
