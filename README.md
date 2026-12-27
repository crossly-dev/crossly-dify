<p align="center">
  <a href="https://crossly.net"><img src="https://crossly.net/logo.png" alt="Crossly" height="64"></a>
</p>
<h1 align="center">Crossly plugin for Dify</h1>
<p align="center">Dify tool plugin for Crossly: tools that let Dify agents and workflows crosspost listings and read inventory, orders, offers and sales.</p>
<p align="center">
  <a href="https://crossly.net"><img src="https://raw.githubusercontent.com/crossly-dev/.github/main/badges/official-integration.svg" alt="Official Crossly integration" height="28"></a><br>
  <a href="https://github.com/crossly-dev/crossly-dify/actions/workflows/package.yml"><img src="https://github.com/crossly-dev/crossly-dify/actions/workflows/package.yml/badge.svg" alt="package"></a>
  <a href="https://github.com/crossly-dev/crossly-dify/blob/main/LICENSE"><img src="https://img.shields.io/github/license/crossly-dev/crossly-dify" alt="License"></a>
</p>
<p align="center">
  <a href="https://crossly.net/docs">Docs</a> ·
  <a href="https://crossly.net/docs/api-quickstart">Guide</a> ·
  <a href="https://crossly.net/register">Free account</a> ·
  <a href="https://github.com/crossly-dev">All Crossly repos</a>
</p>

## Quick start

Download `crossly-<version>.difypkg` from the [latest release](https://github.com/crossly-dev/crossly-dify/releases/latest). Then in Dify: **Plugins → Install plugin → Local package file**.

## Overview

A [Dify](https://dify.ai) tool plugin for [Crossly](https://crossly.net), the crosslisting platform for resellers.
It gives Dify agents and workflows twelve tools: find inventory, list and crosspost listings to eBay, Poshmark,
Mercari, Depop, Etsy and more, list orders, sales summaries, offers (list and respond), marketplace health, failed
delists and stock adjustments. It calls the Crossly API at `https://crossly.net/api` with a personal access token.

The plugin source is in [`plugin/`](https://github.com/crossly-dev/crossly-dify/tree/main/plugin); its [README](https://github.com/crossly-dev/crossly-dify/blob/main/plugin/README.md) is the Marketplace page, with setup and
usage. [PRIVACY.md](https://github.com/crossly-dev/crossly-dify/blob/main/plugin/PRIVACY.md) covers data handling.

## Build

CI builds the package with Dify's CLI (`dify plugin package ./plugin`) and runs the Dify Marketplace package
validator on it. Each `v*` tag attaches `crossly-<version>.difypkg` to a GitHub release. To install it without the
Marketplace: Dify → Plugins → Install plugin → Local package file.

## Links

- Crossly docs: https://crossly.net/docs · API reference: https://crossly.net/openapi/seller.json
- All Crossly developer tools: https://github.com/crossly-dev
- Support: support@crossly.net

## License

[MIT](https://github.com/crossly-dev/crossly-dify/blob/main/LICENSE)

---

<p align="center">
  <a href="https://crossly.net"><img src="https://raw.githubusercontent.com/crossly-dev/.github/main/badges/crossly.svg" alt="Crossly"></a>
</p>
<p align="center">
  <b>Crossly</b>: list once, sell everywhere.<br>
  <a href="https://crossly.net">Website</a> · <a href="https://crossly.net/docs">API docs</a> · <a href="https://github.com/crossly-dev/crossly-sdk">SDK</a> · <a href="https://github.com/crossly-dev/crossly-cli">CLI</a> · <a href="https://github.com/crossly-dev/crossly-mcp">MCP</a> · <a href="https://github.com/crossly-dev">All repos</a>
</p>
