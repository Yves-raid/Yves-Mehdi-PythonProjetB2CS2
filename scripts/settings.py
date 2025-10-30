# settings.py
BASE_URL = "http://books.toscrape.com/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
DEFAULT_DELAY = 1  # seconde entre les requêtes
TIMEOUT = 10
CSV_OUTPUT_DIR = "outputs/csv"
IMAGES_OUTPUT_DIR = "outputs/images"
TEST_OUTPUT_DIR = "test_outputs"