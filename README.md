# SpareRoom Scraper

A powerful Python tool to scrape property listings from SpareRoom.co.uk. It supports replicating specific searches, filtering results, and exporting detailed data to CSV.

**Note:** This tool is for educational purposes. Please respect SpareRoom's terms of service and robots.txt.

## Features

- **Direct Search Replication**: Replicate a specific search using its ID from the URL.
- **Detailed Data Extraction**: Scrapes Rent, Deposit, Availability, Minimum Term, Bills Included status, and more.
- **CSV Export**: Automatically saves all results to `results.csv`.
- **Pagination**: Scrape as many pages as needed (customizable limit).
- **Email Notifications**: Optionally email the results to yourself (requires configuration).

## Installation

1. **Clone the repository**:

    ```bash
    git clone https://github.com/yourusername/spareroom-scraper.git
    cd spareroom-scraper
    ```

2. **Create a Virtual Environment** (Recommended):

    ```bash
    python3 -m venv env
    source env/bin/activate
    ```

3. **Install Dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. The Interactive Workflow (Recommended)

For the best experience, use the provided Quarto notebook `scraping_workflow.qmd`. It handles setup, configuration, execution, and data analysis in one place.

- Open `scraping_workflow.qmd` in **VS Code** (with the **Quarto** extension).
- Or run it via command line if you have quarto installed:

  ```bash
  quarto preview scraping_workflow.qmd
  ```

### 2. Command Line Interface

You can run the scraper directly from the terminal.

#### Basic Search (using config file)

```bash
python main.py spareroomScraper/conf/payload_config.ini
```

#### Replicate a Specific Search

If you have a search URL like `https://www.spareroom.co.uk/flatshare/?search_id=123456789`, you can tell the scraper to use that exact search ID:

```bash
python main.py spareroomScraper/conf/payload_config.ini --search_id 123456789
```

#### Scrape Multiple Pages

By default, it scrapes only the first page (10 results). Use `-p` to scrape more:

```bash
# Scrape 5 pages (approx 50 results)
python main.py spareroomScraper/conf/payload_config.ini --search_id 123456789 -p 5
```

## Output Format (`results.csv`)

The scraper generates a `results.csv` file in the root directory containing:

- **URL**: Direct link to the listing.
- **Title**: Listing title.
- **Description**: Full text description.
- **Price/Rent**: Monthly or weekly rent.
- **Deposit**: Deposit amount.
- **Availability**: Date the room is available.
- **Terms**: Min/Max tenancy length.
- **Bills**: Whether bills are included.
- And many other details (Amenities, Household demographics, etc.)

## Configuration

- **Search Criteria**: Edit `spareroomScraper/conf/payload_config.ini` to change the default search parameters (location, price range, etc.) if not using `--search_id`.
- **Email Alerts**: To use email notifications, rename `emailer_config.ini.example` (if present) to `emailer_config.ini` and add your SMTP details. *Note: Gmail now requires App Passwords.*

## Authors

* **Christos Liontos** (Original Author)
- [Your Name/Username] (Refactoring & Enhancements)
