# LLM Context: SpareRoom Scraper

This document provides technical context and architectural details for agents or LLMs interacting with this codebase.

## Project Overview

A Python-based web scraper for `spareroom.co.uk`. It is designed to run in a headless environment, replicating specific user searches and extracting structured data to CSV.

## Key Components

### 1. Entry Point: `main.py`

- **Purpose**: CLI entry point.
- **Args**:
  - `config_file`: Path to `.ini` config (required but essentially ignored if `search_id` is provided).
  - `--search_id`: Direct ID to replicate a search (bypasses payload generation).
  - `-p` / `--pages`: Number of pages to scrape (default: 1).
- **Control Flow**: Instantiates `Search` class and calls `search()`.

### 2. Core Logic: `spareroomScraper/search.py`

- **Class `Search`**:
  - `__init__`: Sets up `requests` session.
  - `search()`: Main loop.
        1. `_pull_pages()`: Yields HTML response for each page (pagination logic).
        2. `_get_all_adverts_urls()`: Extracts listing URLs from search result pages.
        3. `_get_listing_details()`: **(Critical)** Visits each listing URL to scrape granular details (Rent, Deposit, Amenities).
        4. Writes `results.csv`.
- **Selectors**:
  - Listing Links: `.listing-result .listing-card__link`
  - Title: `h1.ad_detail__heading`
  - Description: `p.detaildesc`
  - Features: Extracted dynamically from `.feature-list` DLs (dt/dd pairs).

### 3. Workflow: `scraping_workflow.qmd`

- **Type**: Quarto Markdown.
- **Purpose**: Integrated environment for Setup, Config, Execution, and Analysis.
- **Deps**: Requires `pandas`.

## Data Dictionary (`results.csv`)

Columns are dynamically generated based on keys found in scraped listings. Common keys:

- `url`: Source listing URL.
- `title`: Listing header.
- `description`: Listing text.
- `price_pcm`: Rent per month.
- `Available`: Availability date.
- `Minimum term`: Min tenancy length.
- `Bills included`: "Yes" or "No".
- `Furniture`: "Furnished", "Unfurnished", etc.

## Known Constraints

- **Rate Limiting**: `search()` includes a `time.sleep(0.5)` to be polite.
- **Authentication**: Usage is strictly guest-mode. No login support.
- **Dependencies**: `requests`, `beautifulsoup4`, `pandas` (for workflow).
