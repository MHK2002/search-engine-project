# Web crawler
import scrapy
from scrapy.crawler import CrawlerProcess
from indexing import Indexing
import os.path
import logging

class MultiSiteSpider(scrapy.Spider):
    name = 'multi_site'

    def __init__(self, *args, **kwargs):
        super(MultiSiteSpider, self).__init__(*args, **kwargs)
        self.visited_urls = set()  # Initialize a set to store visited URLs

    # List of start URLs for different websites
    start_urls = [
        'https://en.wikipedia.org/',
        'https://www.apple.com/',
        'https://www.bbc.com/news',
        'https://www.amazon.in/',
        'https://www.cnn.com/',
        'https://www.nationalgeographic.com/',
        'https://www.netflix.com/',
        'https://www.reddit.com/',
        'https://www.nytimes.com/',
        'https://www.nasa.gov/',
        'https://www.github.com',
        'https://www.youtube.com',
        'https://www.medium.com',
        'https://www.stackoverflow.com',
        'https://www.quora.com',
        'https://www.linkedin.com',
        'https://www.twitter.com',
        'https://www.facebook.com',
        'https://www.instagram.com',
        'https://www.tumblr.com',
        'https://www.pinterest.com',
        'https://www.wordpress.com',
        'https://www.blogger.com',
        'https://www.google.com'

    ]

    def parse(self, response):
        # Check if database file already exists
        database_file = 'search_index.db'
        if not os.path.isfile(database_file):
            logging.error(f"Database file '{database_file}' does not exist.")
            return

        # Check if the URL has already been visited
        if response.url in self.visited_urls:
            logging.debug("URL already visited: %s", response.url)
            return

        # Add the URL to the set of visited URLs
        self.visited_urls.add(response.url)

        # Debugging: Print response content
        logging.debug("Response body: %s", response.body)
        # Extract title using CSS selector
        title = response.css('title::text').get()
        logging.debug("Title: %s", title)
        # Extract content using CSS selector
        content = response.css('p::text').getall()
        logging.debug("Content: %s", content)
        # Extract URL directly from response object
        url = response.url
        logging.debug("URL: %s", url)

        # Save the extracted data to database using Indexing class
        Indexing.save_to_database(title, content, url)

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create a CrawlerProcess object
process = CrawlerProcess(settings={
    'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
    'LOG_LEVEL': 'DEBUG',  # Set log level to DEBUG
    'DUPEFILTER_CLASS': 'scrapy.dupefilters.BaseDupeFilter',  # Disable duplicate filtering
})

# Start the spider
process.crawl(MultiSiteSpider)
process.start()
