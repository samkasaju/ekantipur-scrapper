# Ekantipur.com Entertainment and Cartoon Scraper

This project provides a set of Python scripts for scraping the latest entertainment news and the "Cartoon of the Day" from [ekantipur.com](https://ekantipur.com). The data is extracted using Playwright and saved to a structured JSON file for further analysis or integration.

---

## Features

- **Entertainment News Scraper**
  - Fetches the latest 5 news articles from the Entertainment section.
  - Extracts and saves: `title`, `image_url`, `category`, and `author` for each article.
  - Handles missing fields gracefully.

- **Cartoon of the Day Scraper**
  - Extracts the current "Cartoon of the Day" from the homepage carousel.
  - Retrieves the `title`, `image_url`, and `author` (if available) of the cartoon.
  - Stores all data in a single output file (`output.json`).

---

## Usage

### 1. Install Dependencies

Make sure you are using Python 3.7+ (see `pyproject.toml` for exact requirements).

```bash
pip install -r requirements.txt
# or if using pyproject.toml (with pip >= 23.1)
pip install .
```

You'll also need to install Playwright browsers:
```bash
python -m playwright install
```

### 2. Run the Scraper

```bash
python scraper.py
```

- The script launches a Chromium browser, scrapes the required data, and saves the result in `output.json`.
- Output encoding supports Nepali Unicode characters.

### 3. Output Format

The `output.json` will look like:

```json
{
  "entertainment_news": [
    {
      "title": "...",
      "image_url": "...",
      "category": "मनोरञ्जन",
      "author": "..."
    },
    ...
  ],
  "cartoon_of_the_day": {
    "title": "...",
    "image_url": "...",
    "author": "..."
  }
}
```

---

## Project Structure

- `scraper.py` — Main Playwright script to perform the scraping.
- `output.json` — Resulting data file (auto-generated).
- `pyproject.toml` — Metadata and dependencies.
- `.gitignore` — Excludes runtime files and caches.
- `prompts.txt` — Reference for scraper requirements and development prompts.

---

## Notes

- This project uses Playwright in **non-headless** mode (browser window will open).
- No personal data is collected; only publicly available news and media is scraped.
- Error handling and null checks are implemented for robustness.
- For educational/demo purposes. Please respect ekantipur.com's terms of service.

---

