# Crossly plugin for Dify

[![package](https://github.com/crossly-dev/crossly-dify/actions/workflows/package.yml/badge.svg)](https://github.com/crossly-dev/crossly-dify/actions/workflows/package.yml) [![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A [Dify](https://dify.ai) tool plugin for [Crossly](https://crossly.net), the crosslisting platform for resellers.
It gives Dify agents and workflows twelve tools: find inventory, list and crosspost listings to eBay, Poshmark,
Mercari, Depop, Etsy and more, list orders, sales summaries, offers (list and respond), marketplace health, failed
delists and stock adjustments. It calls the Crossly API at `https://crossly.net/api` with a personal access token.

The plugin source is in [`plugin/`](plugin); its [README](plugin/README.md) is the Marketplace page, with setup and
usage. [PRIVACY.md](plugin/PRIVACY.md) covers data handling.

## Build

CI builds the package with Dify's CLI (`dify plugin package ./plugin`) and runs the Dify Marketplace package
validator on it. Each `v*` tag attaches `crossly-<version>.difypkg` to a GitHub release. To install it without the
Marketplace: Dify → Plugins → Install plugin → Local package file.

## Links

- Crossly docs: https://crossly.net/docs · API reference: https://crossly.net/openapi/seller.json
- All Crossly developer tools: https://github.com/crossly-dev
- Support: support@crossly.net

## License

[MIT](LICENSE)
