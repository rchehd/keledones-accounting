<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="Betterfly Connector" width="96">
  </picture>
</p>

# Betterfly Connector

Work with your Comarch Betterfly invoices in ChatGPT, Claude or Codex: find and download them, prepare drafts and record
payments.

Betterfly Connector is unofficial. It is not affiliated with, endorsed by or supported by Comarch.

## What it does

- Lists sales invoices issued between two dates and opens one with its buyer, items, totals and KSeF status.
- Lists incoming (purchase) invoices, including those received from KSeF, and opens one with its supplier and items.
- Copies an existing invoice into a new draft with today's dates and the changes you name.
- Creates a draft invoice from scratch, changes it or deletes it. Deleting a draft cannot be undone either.
- Records a received payment for a sales invoice, or a payment you already made for an incoming one, in full or in part.
  The invoice then shows as paid or partly paid in Betterfly. No money is sent.
- Gives you a link to the invoice printout. The link works for 15 minutes.
- Looks up customers and products, and creates the ones that are missing.
- Answers in your language. Settings and sign-in pages are in English, Polish, Ukrainian and Russian.

> **It cannot confirm invoices or send them to KSeF.** You do that yourself in the Betterfly application.
>
> A recorded payment cannot be undone from the chat, only in the Betterfly application.

## How it works

<p align="center">
  <img src="assets/how-it-works.svg" alt="Your chat talks to Betterfly Connector, a shared service that keeps your encrypted Betterfly key and passes invoices to and from your Betterfly account" width="820">
</p>

1. You add the connector to your chat and sign in. There is nothing to deploy and no account to create.
2. You enter your Betterfly API key once, in the settings panel. It is checked in Betterfly and stored encrypted.
3. You ask about invoices. The connector reads them from Betterfly, or prepares a draft there, and answers in the chat.

## What you need

- A Betterfly API key: a Client ID and a Client Secret. API access must be requested first with **Zapytaj o API**
  in Betterfly. Then find the key under **Moje konto > Zarządzaj kontem > Publiczne API**.
- No license for the first 30 days. After that, a license key that starts with `betterfly_` or an extension: see
  [Trial and license](#trial-and-license).

## Connect

### ChatGPT

1. In the ChatGPT settings, create a custom connector named **Betterfly Connector** with the address
   `https://betterfly-connector.keledones.workers.dev/mcp`. OpenAI describes
   [where to find this](https://developers.openai.com/plugins/deploy/connect-chatgpt).
2. Leave **OAuth** selected and the advanced OAuth settings unchanged, then create the connector and sign in.
3. Turn the connector on in a new chat.

When a new version adds tools, refresh the tools on the connector's page and start a new chat.

### Claude on the web and on the phone

1. Open [Customize > Connectors](https://claude.ai/customize/connectors), select **Add**, then **Custom** > **Web**.
2. Name it **Betterfly Connector** and enter `https://betterfly-connector.keledones.workers.dev/mcp`.
3. Keep the sign-in settings Claude detects, add the connector and sign in.

A connector added on the web also works in the Claude app on your phone. In a chat, turn it on with **+** >
**Connectors**.

### Claude Code in the terminal or the Claude desktop app

In a Claude Code session, including the **Code** tab of the Claude desktop app, run:

```
/plugin marketplace add rchehd/keledones-accounting
/plugin install betterfly-connector@keledones-accounting
```

Then run `/mcp`, select **betterfly** and authenticate.

### Codex CLI, IDE extension or Codex app

Run in a terminal:

```
codex plugin marketplace add rchehd/keledones-accounting
codex plugin add betterfly-connector@keledones-accounting
codex mcp login betterfly
```

## First use

1. On the sign-in page, allow access. Leave the license key empty to use the free trial.
2. Ask *Open Betterfly Connector settings*, then enter your Client ID and Client Secret in the settings panel.
   In a terminal, or wherever no panel appears, ask for a *settings link*, then open it and save the key
   within 15 minutes.
3. Ask, for example, *Show my invoices from this month*.

Never type a Betterfly key or a license key into the chat itself.

Every sign-in makes a new connection with no key in it, so you enter the Betterfly key once in each of your apps. The same
trial or license works in all of them.

## Trial and license

- Betterfly Connector is free. License keys are not sold: they only limit the number of users, because the service runs on a
  free server.
- The 30 days without a key start when you first save a Betterfly key. Each Betterfly account gets one trial.
- Settings show the end date. When it passes, invoices are blocked, but settings still open.
- To go on, select **Request a license** in settings and send the email it prepares. Your access is then extended, or you
  get a license key to enter in settings.

## Limits

- Incoming invoices can be read and marked as paid, and have no printout. An invoice downloaded from KSeF appears after
  you qualify it in Betterfly under **Koszty > Faktury z KSeF**: as *Faktura kosztowa* with its KSeF number, or as *Zakup
  towarów* without it.
- No sales corrections, proformas, advance invoices, VAT margin or OSS.
- Creating, copying, changing and deleting work for invoices in PLN only. Reading and payments work in any currency.
- New customers can only be Polish ones.
- A draft marked as partly paid can only be changed in the Betterfly application.

## Security and privacy

- **You confirm, not the chat.** The connector has no tool that confirms an invoice or sends it to KSeF.
- **Encrypted key.** Your Betterfly key is stored with AES-256-GCM encryption and is never shown again. This is a shared
  service, so whoever runs it is technically able to decrypt the key.
- **No invoice storage.** Invoices, customers, products and printouts pass through the service and are not stored in it.
  What appears in the chat is also processed by the provider of that chat, such as OpenAI or Anthropic.
- **Separate connections.** The key belongs to the one connection where you entered it. Someone else with your license key
  does not get your invoices.
- **Automatic removal.** A connection that is not used for 90 days is deleted together with its key.
- **Storage in the EU.** Keys, connections and sign-ins are stored in the European Union. The privacy policy lists what can
  leave it.

Full documents: [terms of use](TERMS.en.md) and [privacy policy](PRIVACY.en.md), or in Polish: [regulamin](TERMS.md) and
[polityka prywatności](PRIVACY.md).

## Disconnect

1. Ask *Delete my saved Betterfly key*, or select the revoke button in settings. This affects the current connection only.
2. Remove the connector or uninstall the plugin.

To cut off every connection at once, revoke the API key in Betterfly.
