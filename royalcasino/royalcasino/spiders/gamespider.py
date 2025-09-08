import scrapy
from scrapy_playwright.page import PageMethod


class GamespiderSpider(scrapy.Spider):
    name = "gamespider"
    allowed_domains = ["royalcasino.dk"]
    start_urls = [ 
        "https://www.royalcasino.dk/",
        "https://www.royalcasino.dk/live/live-roulette"
    ]

    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url,
                meta={
                    "playwright": True,
                    "playwright_include_page": True,
                    "playwright_page_methods": [
                        PageMethod("wait_for_selector", "div.games-content div.game-items"),
                        PageMethod("evaluate", "window.scrollBy(0, document.body.scrollHeight)"),
                        PageMethod("wait_for_timeout", 6000)
                    ]
                },
                callback=self.parse
            )

    def parse(self, response):
        # fetch all game groups
        groups = response.css("div.games-content div.game-items")

        for group in groups:
            # get title of the group
            title_text = group.css("h3.title-header::text").get()
            title = title_text.strip() if title_text else "Section without header"

            cards = group.css("div.card")
            for position, card in enumerate(cards, start=1):
                # loop through each card in the group and extract details
                name = card.css("img::attr(alt)").get()
                thumbnail = card.css("img::attr(src)").get()
                links = card.css("a::attr(href)").getall()

                if name and thumbnail:
                    yield {
                        "section_title": title,
                        "position": position,
                        "name": name.strip(),
                        "thumbnail": thumbnail,
                        "links": links,
                        "source_url": response.url
                    }
