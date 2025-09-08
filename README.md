# RoyalCasino.dk Game Scraper

This job is designed to scrape games from specific sections of [royalcasino.dk](https://www.royalcasino.dk) and export the collected data into a structured JSON file.

### Target URLs

Below you can see the urls used to scrape.

- `https://www.royalcasino.dk/`
- `https://www.royalcasino.dk/spilleautomater/live-roulette`

### Library Preference and Decision

The target pages are rendered dynamically using JavaScript, which makes traditional HTML parsers like `Scrapy` or `BeautifulSoup` insufficient. To handle this, the scraper uses:

- **Scrapy** for crawl orchestration
- **Playwright** for rendering and interacting with dynamic content

Scrapy delegates page rendering to `Playwright`, which loads and parses the content before extraction.

### Output Format

Scraped data is written to a file named `games.json`. Here's a sample output:

```json
{
  "section_title": "Vi anbefaler",
  "position": 1,
  "name": "Big Bob",
  "thumbnail": "https://api.royalcasino.dk/media/games/royalcasino_thumbnail_big_bob_296x209.gif",
  "links": ["/spilleautomater/spil-for-penge/big-bob", "/spilleautomater/spil-for-sjov/big-bob"],
  "source_url": "https://www.royalcasino.dk/"
}
```

In each run, the output file will be overwritten.

### Field Descriptions

- `section_title`: The category or header under which the game is listed
- `position`: The game’s order within its section
- `name`: The name of the game
- `thumbnail`: The thumbnail associated with the game
- `links`: One or more URLs pointing to different versions of the game (e.g., demo vs. paid version)
- `source_url`: The page from which the game was scraped

### How to Run

1) Install dependencies from the root folder:

```pip install -r requirements.txt && bash postinstall.sh```

2) Navigate to the Scrapy project directory:

```cd royalcasino```

3) Run the scraper:

```scrapy crawl gamespider -O games.json```