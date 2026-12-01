# Privacy policy: Crossly plugin for Dify

This plugin is published by Crossly (https://crossly.net). It connects a Dify app or workflow to the seller's own
Crossly account through the Crossly API.

## Data collected

- The plugin asks for one credential: a Crossly personal access token, stored by Dify as a secret credential.
- The plugin itself collects no personal data and keeps no copy of the token or of any data it reads.

## Data sent and to whom

- Every call goes over HTTPS to `https://crossly.net/api` only, authenticated with the token. No other third party
  receives data from the plugin.
- What is sent is what the tool call needs: search terms, listing, order, offer or inventory ids, marketplaces,
  prices, stock changes.
- Responses can include store data such as listings, orders, sale amounts and buyer shipping details for orders.
  They are returned to the Dify app that called the tool; Dify's own data handling then applies.

## Storage and logging

- The plugin stores nothing and does not log tokens or response bodies.
- Crossly keeps an activity log of API calls made with the token, as described in Crossly's privacy policy.

## Your control

- Grant the token only the scopes the app needs, and revoke it any time in Crossly under Settings, API and webhooks.

Crossly privacy policy: https://crossly.net/legal/privacy. Questions: support@crossly.net.
