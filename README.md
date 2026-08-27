# Site_Scrapy Project Documentation

This project is a Scrapy-based web scraper designed to extract product information from [zerolifestyle.co](https://zerolifestyle.co/).

## Project Structure

```text
my_scraper/
├── spiders/            # Contains individual spider scripts
│   └── zero_spider.py  # Primary spider for zerolifestyle.co
├── items.py            # Defines the data models for scraped items
├── middlewares.py      # Custom spider and downloader middleware
├── pipelines.py        # Handles item processing (e.g., cleaning, storage)
├── settings.py         # Project configuration (concurrency, logging, etc.)
└── scrapy.cfg          # Scrapy deployment configuration
```

## Spider Logic: `zero_spider`

The `zero_spider` navigates the target site using the following workflow:

1.  **Entry Point (`parse`):** Starts at the homepage (`https://zerolifestyle.co/`). It identifies and collects all links matching the pattern `/collections/*`.
2.  **Navigation (`parse_collection`):** For each collected collection URL, it follows the link to the collection page.
3.  **Data Extraction:** Within each collection page, it extracts the following product details:
    *   **Name:** Extracted from `.product-item-meta__title`.
    *   **Price:** Extracted from `.product-item-meta__price-list-container`.
    *   **URL:** Derived from the product's primary image link.
4.  **Output:** The extracted data is yielded as dictionaries for further processing (configured in `pipelines.py`).

## Technical Reference: Scrapy Architecture

This project follows a standard Scrapy architecture. Understanding these components is essential for maintenance:

### Component Roles & Interaction

*   **`items.py` (The Schema):** Defines the data structure (Item objects) you want to extract. Ensures consistency if you add new fields.
*   **`settings.py` (The Configuration):** Controls spider behavior (e.g., `CONCURRENT_REQUESTS`, `DOWNLOAD_DELAY`, `ITEM_PIPELINES`) without changing the code logic.
*   **`pipelines.py` (The Post-Processor):** Handles data *after* extraction (e.g., cleaning, formatting, saving to JSON/CSV).
*   **`middlewares.py` (The Interceptor):** Allows custom logic to hook into request/response processing (e.g., rotating user-agents, managing proxies).

### Data Flow Summary

To modify or debug the scraper, trace the data path:

1.  **Request:** `zero_spider` initiates a request.
2.  **Middleware:** Downloader Middlewares can modify or intercept the request.
3.  **Response:** The site returns data, passed to the spider's `parse` or `parse_collection` methods.
4.  **Spider Parsing:** Data is extracted into dictionaries.
5.  **Pipeline:** Data is passed to `pipelines.py` for final processing and storage.
