# STRATEGY

The current implementation is a minimal working example, but the task itself allows for a much broader and scalable solution. This document outlines how I would approach the task systematically, addressing all questions and highlighting potential improvements.

## Handling Different Page Types

A short passage from the original task;

> The above case refers to the homepage "/" sub domain  
>
> How about other sections of the site, such as  
> https://www.royalcasino.dk/spilleautomater/nye-spil  
>
> Or  
> https://www.royalcasino.dk/live/live-roulette
>
> How would you systematically go by to collect all the data?  
>
> Think in terms of scalable solutions, cost and time efficiency. Crawl should be conducted daily for the main visible elements,
> and weekly for ALL games available on the site.

As described in the `README.md`, the current job scrapes games from the homepage and the `live-roulette` section using `Playwright`. However, the `/nye-spil` page behaves differently: it loads additional games via API calls triggered by scrolling. If scraped with `Playwright` alone, only the initially visible games will be captured.

To address this, there are two potential strategies:

### 1. Simulate scrolling with Playwright

This mimics user behavior to trigger lazy loading. While technically feasible, might be inefficient and prone to failure.

### 2. Direct API requests

Instead of scraping rendered content, the scraper can identify and call the underlying API directly. This is faster, more reliable, and ensures full data coverage.

**Conclusion:** Not all pages should be treated the same. Each should be analyzed individually, and scraping logic should adapt accordingly.

---

## Weekly vs Daily Execution Strategy

The job can be parameterized to accept a `run_type` argument—either `daily` or `weekly`. This allows the same codebase to be deployed as two separate jobs:

- **Daily job**: Crawls only the visible sections using `Playwright`.
- **Weekly job**: Performs a full crawl, including API-based fetching for lazy-loaded content.

Both jobs can be triggered with different crons.

This separation improves resource efficiency and ensures timely updates for both high-visibility and deep content.

---

## Potential Improvements

The following enhancements are optional but would significantly improve robustness and maintainability:

### 1. Adaptive Scraping Strategy

Currently, `Playwright` is used to scrape the site because it can handle JavaScript-rendered content. However, not all pages require such a heavyweight tool. Some pages may be static HTML, which can be scraped more efficiently using lightweight libraries like `Scrapy` or `BeautifulSoup`.

While `Playwright` is capable of scraping both static and dynamic pages, relying on it for all cases introduces unnecessary overhead. A more optimized approach would involve detecting the page type first:

If the page is static → use a lightweight scraper like `Scrapy`

If the page is dynamic → fall back to `Playwright`

This adaptive strategy improves performance, reduces resource consumption, and makes the system more scalable across different site structures.

### 2. Automatic Detection of New Potential Categories
Currently, the job only checks a predefined set of static URLs. However, this approach may fall short if new categories are added or existing ones are modified. To address this, the functionality of the weekly job can be extended.

For example, the scraper can start from the homepage, extract all internal links, and then visit each page to check for game card sections. If such sections are found, those pages can be flagged and stored as valid game sources.

This way, newly added categories or hidden game sections can be automatically discovered and scraped—without requiring manual updates to the codebase.

Optionally, the system can also trigger a notification (e.g., “New category detected and scraped”) to inform developers or operators about newly discovered content.

### 3. Logging & Exception Handling

The current implementation lacks structured logging and error reporting. For production-grade reliability:

- All scraping actions should be logged with timestamps and context.
- Exceptions should be caught and reported via preferred channels (Slack, Teams, email).

This is especially critical for these kind of scraping jobs, which are sensitive to frontend changes and anti-bot mechanisms.

### 4. Anti-Bot Evasion

To improve resilience against bot protection, the system can be extended with:

- **Stealth Mode (Playwright)**  
  Masks automation signals and mimics human-like behavior to bypass basic bot defenses.

- **Dynamic Proxy Rotation**  
  Routes requests through rotating IPs to avoid rate limits and geo-blocking.

These features are modular and can be enabled as needed depending on the target site’s defenses.

---
