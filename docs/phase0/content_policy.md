# Content Policy (Copyright & Scraping)
- We ingest only via permitted endpoints (RSS feeds and/or public APIs). No HTML scraping unless ToS explicitly allows.
- Respect robots.txt and API ToS; obey quotas and rate limits.
- Store minimal content (metadata + excerpt) unless API license allows full text.
- Always attribute the source (name + URL).
- No redistribution of full text without license.
- Cache TTL for fetched items; avoid repeated hits.
- Dedupe by URL canonicalization + hash (see data contract).
- User data (feedback/saves) is stored separately and never shared with third parties.
