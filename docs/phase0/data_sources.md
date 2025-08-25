# Data Sources for News Brief — Phase 0

## RSS Feeds
- [TechCrunch](https://techcrunch.com/feed/)
- [The Verge](https://www.theverge.com/rss/index.xml)
- [BBC News](http://feeds.bbci.co.uk/news/rss.xml)
- [Reuters Top News](http://feeds.reuters.com/reuters/topNews)
- [Hacker News](https://news.ycombinator.com/rss)
- [Business Insider](https://www.businessinsider.com/rss)
- [NYTimes Technology](https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml)
- [Google News](https://news.google.com/rss)

## Public API
- **API**: [NewsAPI](https://newsapi.org)
- **Authentication**: API key (free tier)
- **Quota**: 100 requests/day (free tier)
- **Rate Limit**: 1 request/second
- **Permitted Storage**: Only metadata, excerpt, title, URL, and source attribution (no full article storage)
- **Attribution Requirement**: Yes — include source and author
- **Terms of Service**: [https://newsapi.org/terms](https://newsapi.org/terms)

---
**Note**: Do not store full articles in the database unless explicitly licensed.  
Only save: title, short description, source, URL, and published date.  
