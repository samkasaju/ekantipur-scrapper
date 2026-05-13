from playwright.sync_api import sync_playwright
import json

entertainment_news = []
cartoon_data = {
    "title": None,
    "image_url": None,
    "author": None
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Task 1 - Navigate to entertainment section
    page.goto("https://ekantipur.com/entertainment", wait_until="domcontentloaded")
    page.wait_for_timeout(4000)

    # Find article cards
    cards = page.query_selector_all(".category-inner-wrapper")
    print(f"Found {len(cards)} cards")

    # Extract top 5 articles
    for card in cards[:5]:
        title = None
        image_url = None
        author = None

        title_el = card.query_selector("h2")
        if title_el:
            title = title_el.inner_text().strip()

        img_el = card.query_selector("img")
        if img_el:
            image_url = img_el.get_attribute("src") or img_el.get_attribute("data-src")

        author_el = card.query_selector(".author-name")
        if author_el:
            author = author_el.inner_text().strip() or None

        entertainment_news.append({
            "title": title,
            "image_url": image_url,
            "category": "मनोरञ्जन",
            "author": author
        })

    # Task 2 - Navigate to homepage for cartoon
    page.goto("https://ekantipur.com", wait_until="domcontentloaded")
    page.wait_for_timeout(4000)

    # Find visible cartoon slide
    slide = page.query_selector(
        "section.e-section div.swiper.cartoon-slider .swiper-slide-visible"
    )

    if slide:
        img = slide.query_selector("img")
        if img:
            # image URL is in data-src (lazy loaded)
            url = img.get_attribute("data-src") or img.get_attribute("src")
            cartoon_data["image_url"] = (url or "").strip() or None
            
            # title is stored in the alt attribute
            alt = img.get_attribute("alt")
            cartoon_data["title"] = alt.strip() if alt else None

        # author not available in slide - check parent section
        author_el = slide.query_selector(".author-name, .author")
        if author_el:
            cartoon_data["author"] = author_el.inner_text().strip() or None

    print("Cartoon:", cartoon_data)
    browser.close()

# Save output
with open("output.json", "w", encoding="utf-8") as f:
    json.dump({
        "entertainment_news": entertainment_news,
        "cartoon_of_the_day": cartoon_data
    }, f, ensure_ascii=False, indent=2)

print("✓ Saved to output.json")