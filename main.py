# Standard library imports
import argparse

# Local imports
from spareroomScraper.search import Search

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Scrape SpareRoom listings.')
    parser.add_argument(
        'config_file',
        help='Path to the configuration file (e.g., spareroomScraper/conf/payload_config.ini)',
    )
    parser.add_argument(
        '--search_id',
        '-id',
        help='Existing search ID to scrape (skips creating a new search)',
        default=None,
    )
    parser.add_argument(
        '--pages', '-p', type=int, help='Number of pages to scrape', default=1
    )  # Default matches original code logic if we want to expose it

    args = parser.parse_args()

    # Perform a search
    # Note: original code hardcoded pages=1, offset=20. We keep offset=20 (results per page) hardcoded?
    # The Search class takes (config, pages, offset).
    # Let's keep offset as 20 since that seems to be Spareroom's page size.

    # Passing the args to Search
    new_search = Search(args.config_file, args.pages, 20, search_id=args.search_id)
    new_search.search()
