import requests
from bs4 import BeautifulSoup
from requests_bs4.page_data import parse_page_data
from requests_bs4.characteristics import parse_characteristics
from requests_bs4.utils import clean_price, clean_int, clean_text


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def parse_product(url: str) -> dict:
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    data = parse_page_data(soup)
    data["characteristics"] = parse_characteristics(soup)

#cleaning
    data["price_regular"] = clean_price(data.get("price_regular"))
    data["price_discount"] = clean_price(data.get("price_discount"))
    data["reviews_count"] = clean_int(data.get("reviews_count"))

    data["name"] = clean_text(data.get("name"))
    data["color"] = clean_text(data.get("color"))
    data["memory"] = clean_text(data.get("memory"))
    data["screen_size"] = clean_text(data.get("screen_size"))
    data["resolution"] = clean_text(data.get("resolution"))

    # Чистка характеристик
    cleaned_characteristics = {}
    for section, values in data["characteristics"].items():
        cleaned_characteristics[clean_text(section)] = {
            clean_text(k): clean_text(v) for k, v in values.items()
        }

    data["characteristics"] = cleaned_characteristics

    return data
