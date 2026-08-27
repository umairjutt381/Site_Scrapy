import scrapy

class ZeroSpider(scrapy.Spider):
    name = "zero_spider"
    allowed_domains = ["zerolifestyle.co"]
    start_urls = ["https://zerolifestyle.co/"]

    def parse(self, response):
        # 1. Find all collection links
        collection_links = response.css('a[href^="/collections/"]::attr(href)').getall()
        
        # 2. Follow collection links
        for link in collection_links:
            yield response.follow(link, callback=self.parse_collection)

    def parse_collection(self, response):
        # Extract product cards from the collection page
        products = response.css('.product-item')
        
        for product in products:
            name = product.css('.product-item-meta__title::text').get()
            # Get all text from the price container
            price_parts = product.css('.product-item-meta__price-list-container *::text').getall()
            price = ''.join([p.strip() for p in price_parts if p.strip()])
            url = response.urljoin(product.css('a.product-item__primary-image::attr(href)').get())
            
            if name:
                yield {
                    'name': name.strip(),
                    'price': price if price else None,
                    'url': url,
                }
