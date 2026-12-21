<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="KSeF Connector" width="96">
  </picture>
</p>

# KSeF Connector

Work with your KSeF invoices in ChatGPT, Claude or Codex. The connector runs as your own Worker in your own free
Cloudflare account, so your invoices and KSeF credentials stay with you.

## What it does

- Lists incoming and outgoing invoices for the dates you choose.
- Opens an invoice with its supplier, buyer, dates, totals and line items, and links to KSeF and the original XML.
- Marks invoices as paid. The marks are kept in your Worker; KSeF is not changed.
- Answers in English, Polish, Ukrainian or Russian.
- Tells you about new incoming invoices when you schedule a check in Dot (ChatGPT) or Claude.

## How it works

<p align="center">
  <img src="assets/how-it-works.svg" alt="The chat deploys your Worker through the setup wizard once; then the chat talks to your Worker, which reads KSeF" width="820">
</p>

1. The setup assistant in the chat deploys your Worker to your Cloudflare account, using a token you create there.
2. You add the Worker as a connector and sign in with a PIN you choose.
3. The Worker reads your invoices from KSeF with your KSeF token or certificate. Keledones never receives your invoices
   or your KSeF credentials.

## How to use

[![Watch the walkthrough, 5 min](assets/demo-poster.png)](https://github.com/rchehd/keledones-accounting/blob/main/assets/ksef-cloud/ksef-connector-demo.mp4)

You need a free [Cloudflare account](https://dash.cloudflare.com/sign-up) and a KSeF token or certificate for your
company.

### ChatGPT or Claude in the browser or the desktop chat app

These apps cannot install plugins from a marketplace, so you add two custom connectors. Connectors belong to your
account, so the ones you add at chatgpt.com or claude.ai also work in the desktop app.

1. Add a custom connector named **KSeF Connector setup** with the address
   `https://ksef-deployment-wizard.keledones.workers.dev/mcp`, then ask: *Set up KSeF Connector in my Cloudflare
   account*.
2. In the setup widget, open the prepared Cloudflare token page, create the token and paste it. Choose a PIN and select
   **Deploy**. Copy the connector address it shows.
3. Add a second custom connector with that address and sign in with your PIN.
4. Ask *Open KSeF Connector settings*, then enter your company NIP and your KSeF token or certificate.

Now ask about your invoices, for example *Show my latest incoming invoices*.

### Claude Code in the terminal or the Claude desktop app

In a Claude Code session, including the **Code** tab of the Claude desktop app, run:

```
/plugin marketplace add rchehd/keledones-accounting
/plugin install ksef-cloud@keledones-accounting
```

In the desktop app you can also select **+** next to the prompt box, then **Add plugins**, and pick **ksef-cloud** once
the marketplace is added.

### Codex CLI, IDE extension or Codex app

Run once in a terminal:

```
codex plugin marketplace add rchehd/keledones-accounting
codex plugin add ksef-cloud@keledones-accounting
```

You can also install **KSeF** from `/plugins` in Codex.

### After installing the plugin

Ask *Set up KSeF Connector*. The setup widget deploys your Worker, and the plugin offers the command that connects it.
Then ask *Open KSeF Connector settings* to enter your company NIP and your KSeF token or certificate.

## Security and privacy

- **Your account, your data.** The Worker and its database are created in your Cloudflare account. Keledones has no
  access to them.
- **Encrypted storage.** KSeF credentials and stored invoices are encrypted with AES-256-GCM.
- **Read-only KSeF access.** The connector only reads from KSeF. Payment marks are the only data it writes, and only to
  your own database.
- **PIN sign-in.** Your PIN is stored only as a salted hash. After 5 wrong attempts, sign-in is locked for 15 minutes.
- **A limited Cloudflare token.** The prepared token can edit only Workers, D1 databases and KV storage, and read
  account settings, in the one account you choose. It is used to deploy and is not stored, unless you keep it in your
  Worker as an encrypted secret for one-click updates.
- **Disconnect at any time.** Removing your KSeF credentials also deletes the stored invoices.

## Updates

When a new version is released, the settings widget shows what changed and an **Update** button. Your connector
address, data and PIN stay the same, and you do not need to add the connector again.

## Trial and license

- A 30-day free trial starts with your first deployment. No key is needed.
- After the trial, request a key with **Request a license** in the settings widget. Personal, noncommercial use is free;
  businesses and other organizations need a paid license.
- Once a day the Worker checks its license, sending only the key and your Cloudflare account ID. When a license ends,
  you get 7 days of grace; after that, invoice access pauses until you enter a new key. Settings stay available.
