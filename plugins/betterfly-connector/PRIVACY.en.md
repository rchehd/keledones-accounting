# Betterfly Connector privacy policy

[Wersja polska](PRIVACY.md)

This is a translation. If the versions differ, the Polish one applies.

Effective from: 22 December 2026

## 1. Who is responsible for the data

Betterfly Connector is run by Roman Chekhaniuk (the "Operator"), a private individual, free of charge and outside any business
activity. Contact for personal data matters: rochek_03@protonmail.com.

The Operator is not affiliated with Comarch.

The Operator acts in two roles:

- **controller** of the data needed to run the service: connections, licenses and correspondence (section 2),
- **processor** of data from invoices, customers and products, whose controller is the user (section 3).

## 2. Data the Operator controls

| Data | Purpose | Legal basis (GDPR) | How long |
|---|---|---|---|
| Connection ID, creation and last-use dates | Running the service | Art. 6(1)(b), or (f) when the user acts for a company | Up to 90 days without use |
| Betterfly Client ID and Client Secret (encrypted), last 4 characters of the Client ID, date saved | Access to the Betterfly account on the user's instruction | As above | Until deleted by the user, or with the connection |
| OAuth sign-in data of the chat application | Keeping the user signed in | As above | 90 days from the last access refresh |
| Hash of the license key or a trial mark, account ID, license type, end date and last check | Limiting the number of users and one trial per Betterfly account | Art. 6(1)(b) and (f) | As long as the service runs, or until a deletion request is granted |
| Email address and content of a license request | Handling the request and contact | Art. 6(1)(b) and (f) | Up to 12 months from the last message |
| Error logs: operation name, error code and Betterfly response code | Maintenance and security of the service | Art. 6(1)(f) | Up to 7 days |

For a printout in an unknown format, the log also holds its size, field names and first characters, with letters and digits
masked.

During a trial, the account ID is a hash of a payment form number from Betterfly. It prevents a new API key from starting
another trial.

Providing the data is voluntary, but the service does not work without a Betterfly API key.

## 3. Data from Betterfly

Invoices, customer data, products, payments and printouts **pass through the service but are not stored in it**. The Operator
processes them only to carry out the user's instruction. Section 8 of the [terms of use](TERMS.en.md) sets out the data
processing agreement.

## 4. Who receives the data

- **Cloudflare, Inc.** (USA): hosting, database and logs.
- **Comarch**: the service connects to the user's Betterfly account under the user's own agreement with Comarch.
- **The chat provider** chosen by the user, such as OpenAI or Anthropic: receives the service's answers, including data from the
  invoices the user asked about. It processes them under its own agreement with the user.
- **The Operator's email provider**: license requests.

The Operator does not sell the data and does not use it for advertising or to train AI models.

## 5. Transfers outside the EEA

Betterfly keys, connections and sign-in data are durably stored in the European Union. The following may leave the EEA:

- to the license database in the United States: the license key hash, account ID, license type and dates and, if the Operator
  saves them, an encrypted email address and note,
- to Cloudflare data centers worldwide: network traffic, temporary copies of sign-in data and error logs.

Cloudflare, Inc. is a US company. Transfers rely on its EU-U.S. Data Privacy Framework certification and, if that lapses, on the
standard contractual clauses in
[Cloudflare's data processing addendum](https://www.cloudflare.com/cloudflare-customer-dpa/).

## 6. Security

- The Client ID and Client Secret are encrypted with AES-256-GCM, and connections to the service use HTTPS.
- A saved key is never shown again. The service is shared, so the Operator is technically able to decrypt it. This happens only
  automatically, to carry out the user's instruction.
- A key belongs to one connection. Another person with the same license does not get access to the invoices through it.

## 7. Deleting data

- The Betterfly key can be deleted in settings or by asking in the chat. This takes effect immediately in the current
  connection.
- An encrypted copy remains in the database history for 7 days.
- To cut off all connections at once, revoke the API key in Betterfly.
- To have the remaining data deleted, write to the address in section 1.

## 8. Your rights

You have the right to access, correct, delete, restrict and port your data, and to object to processing based on legitimate
interests. You can also lodge a complaint with the President of the Personal Data Protection Office in Poland (Prezes Urzędu
Ochrony Danych Osobowych).

The Operator does not make decisions about users based solely on automated processing, including profiling, that produce legal
effects.

If your data appears on an invoice of a user of this service, contact the issuer or recipient of that invoice: they are its
controller.

## 9. Cookies

The sign-in page uses only a necessary, temporary cookie that secures the sign-in and expires after 10 minutes. The service
does not use cookies for advertising or analytics.

## 10. Changes

A new version of this policy is published here with its effective date.
