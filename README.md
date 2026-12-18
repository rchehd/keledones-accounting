<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Keledones Accounting" width="120">
  </picture>
</p>

# Keledones Accounting

Plugins that connect Claude Code and Codex to Polish accounting systems. Each plugin lives in its own repository; this
repository holds only the catalogs.

No plugins are published yet.

## Install

### Claude Code

```
/plugin marketplace add rchehd/keledones-accounting
/plugin install <plugin>@keledones-accounting
```

### Codex

```
codex plugin marketplace add rchehd/keledones-accounting
```

Then install a plugin from the plugin directory (`/plugins`).

## Adding a plugin

Plugins are not added by hand. A release in a plugin repository runs its CI, which opens a pull request here that adds or
updates the plugin entry in both `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`, pinned to the
release `ref` and `sha`. A plugin from a private repository is instead copied into `plugins/<name>/` and listed with a
local `./plugins/<name>` source and a `version`. The catalog checks in this repository must pass before the pull request is merged.

When that pull request is merged, the Release workflow publishes a GitHub release for each added or updated plugin,
tagged `<plugin>-<version>` (for example `ksef-cloud-v0.2.0`), with the pull request description as its notes. Pin `ref`
to a version tag such as `v0.2.0`; with a branch `ref`, the tag falls back to the short `sha`.

## License

MIT, see [LICENSE](LICENSE).
