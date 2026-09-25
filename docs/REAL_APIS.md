# Real provider integrations

## Google Places API (New)
`GooglePlacesProvider` implements Text Search and Place Details with explicit field masks. Restrict the API key to
Places API and to the server workload. Never expose the key to the model.

## Gmail + Calendar
Providers accept OAuth user credentials. In production use Authorization Code + PKCE, store refresh tokens encrypted
under KMS/HSM-backed envelope encryption, request minimum scopes, rotate/revoke credentials, and never serialize tokens
into LangGraph state. Gmail `send` and Calendar `create_event` must remain behind ToolGateway approval policy.

## Amazon Creators API
Uses OAuth2 client credentials, token caching, marketplace headers and partner tag. `www.amazon.in` is supported using
the EU credential endpoint. Catalog discovery is a read operation. This repository does not invent a checkout API:
transactional shopping must hand off through Amazon-supported links/user checkout or another merchant's documented
transaction API.

## Web search
Google Custom Search JSON API is included only as a legacy adapter because Google closed it to new customers and
requires existing customers to migrate by 2027-01-01. Keep `web.search` provider-neutral and select a supported search
provider for a new deployment.

## Operational controls
All HTTP calls have deadlines, bounded exponential retry for 429/5xx, no redirect following, secret separation,
structured provider boundaries, and policy/approval enforcement at the ToolGateway.
