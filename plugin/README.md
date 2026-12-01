# Crossly

Crossly (https://crossly.net) is a crosslisting platform for resellers: one inventory, listed on eBay, Poshmark,
Mercari, Depop, Etsy, Grailed, Vinted, Whatnot, Shopify and more. This plugin lets a Dify agent or workflow work
with a Crossly store.

Source repository: https://github.com/crossly-dev/crossly-dify

## Tools

| Tool | What it does |
| --- | --- |
| Get Store | Signed-in seller, store and token scopes (a connection check). |
| Find Inventory | Search inventory items by title, brand or SKU. |
| List Listings | Listings by marketplace, status or SKU. |
| Get Listing | One listing with its status on every marketplace. |
| Crosspost Listings | Crosspost listings to more marketplaces (asynchronous; skips marketplaces already live). |
| List Orders | Orders across marketplaces, for example the ones waiting to ship. |
| Sales Summary | Sales, revenue, fees and net profit for the last N days, overall and per marketplace. |
| List Offers | Buyer offers on the seller's Crossly storefront listings. |
| Respond to Offer | Accept, decline or counter a pending offer. |
| Marketplace Health | Connected marketplace accounts and whether one needs a new sign-in. |
| Failed Delists | Recent sales where the item is still live on another marketplace. |
| Adjust Stock | Change an item's available stock with a reason; pushed to linked marketplaces. |

## Setup

1. Create a Crossly account at https://crossly.net/register and connect your marketplaces in Crossly.
2. Create a personal access token at https://crossly.net/settings/api/tokens/new. Grant only what the app needs:
   read scopes (`inventory:read`, `listings:read`, `orders:read`, `analytics:read`, `accounts:read`, `inbox:read`) for
   reporting; add `listings:write`, `inventory:write` or `inbox:write` only if the app should crosspost, adjust stock or
   answer offers.
3. In Dify, install the Crossly plugin, open **Tools → Crossly → Authorize** and paste the token.

## Usage

Add the Crossly tools to an Agent app or a Workflow tool node. Example prompts for an agent:

- "Give me my sales for the last 7 days by marketplace."
- "Which orders are waiting to ship?"
- "Are any sold items still live on another marketplace?"
- "Crosspost listing 3f2c... to Poshmark and Mercari."

Crosspost Listings, Respond to Offer and Adjust Stock change the live store. In agent apps, instruct the agent to
confirm with the user before calling them.

## Requirements

- A Crossly account and a personal access token.
- Outbound HTTPS to `crossly.net` from the Dify plugin runtime. The plugin calls no other host.

## Privacy

See [PRIVACY.md](PRIVACY.md) and https://crossly.net/legal/privacy.

## Support

support@crossly.net · Docs: https://crossly.net/docs · Issues: https://github.com/crossly-dev/crossly-dify/issues
