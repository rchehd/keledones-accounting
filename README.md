<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Keledones Accounting" width="120">
  </picture>
</p>

# Keledones Accounting

Plugins that connect Claude Code and Codex to Polish accounting systems. Each plugin is developed in its own
repository. Plugins from public repositories are listed here at their release tag; plugins from private repositories are
copied into `plugins/<name>/`.

## Plugins

| Plugin | What it does |
| --- | --- |
| [`betterfly-connector`](plugins/betterfly-connector/README.md) | Works with your Comarch Betterfly invoices: finds sales and incoming invoices, prepares and copies drafts in PLN, downloads printouts and records payments. It cannot confirm invoices or send them to KSeF. Free and unofficial, with nothing to deploy. The first 30 days need no license key; after that, request one from the connector settings. |
| `ksef-cloud` | Reads your KSeF invoices through your own Cloudflare Worker: lists and opens invoices, marks them as paid and reports new incoming invoices. Setup runs in the chat and needs a free Cloudflare account. Includes a 30-day trial; after that it needs a license key, which you can request from the plugin settings. |

The ChatGPT and Claude web apps cannot install plugins, so add the connectors by hand as described below.

### betterfly-connector in ChatGPT or Claude on the web

1. Add a custom connector with the address `https://betterfly-connector.keledones.workers.dev/mcp` and sign in. Leave the
   license key empty to start with the free 30 days.
2. Ask the chat to open Betterfly Connector settings and enter your Betterfly API key there, not in the chat.

### ksef-cloud in ChatGPT or Claude on the web

1. Add a custom connector with the address `https://ksef-deployment-wizard.keledones.workers.dev/mcp` and ask the chat
   to connect KSeF. The setup widget helps you create a Cloudflare access token, deploys your Worker and shows its
   connector address.
2. Add a second custom connector with that address and sign in with the PIN you chose during setup.
3. Ask the chat to open KSeF Connector settings and add your KSeF token or certificate.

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
