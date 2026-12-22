# kitchen-updates

Update channel for **Kusina by MAK3D** (kitchen cabinet designer for SketchUp, formerly Kitchen Maker).

The plugin reads `version.json` once a week. When `version` is newer than the installed one,
it shows an **Update** button. On click it downloads the `.rbz` from `releases/`, checks its
SHA-256 and size against `version.json`, and installs it with SketchUp's own installer.

## Publishing a release

1. Build and sign the `.rbz` (encrypted `.rbe` via the SketchUp Signing Portal).
2. `python3 make_release.py Kusina_vX.Y.Z.rbz . "What's new 1" "What's new 2"`
3. Commit `releases/Kusina_vX.Y.Z.rbz` and `version.json`, then push to `main`.

Never edit `sha256` or `size` by hand: the plugin refuses a file that does not match.
