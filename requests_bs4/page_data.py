def parse_page_data(soup):
    data = {}

    # Название товара
    title = soup.find("h1", class_="main-title")
    data["name"] = title.get_text(strip=True) if title else None

    # Цвет
    color = soup.select_one("a[title^='Колір']")
    data["color"] = color.get_text(strip=True) if color else None

    # Память
    memory = soup.select_one("a[title^='Вбудована пам']")
    data["memory"] = memory.get_text(strip=True) if memory else None

    # Производитель
    data["brand"] = "Apple"

    # Обычная цена
    price_regular = soup.select_one("div.price-wrapper span")
    data["price_regular"] = price_regular.get_text(strip=True) if price_regular else None

    # Акционная цена
    price_discount = soup.select_one("span.red-price")
    data["price_discount"] = price_discount.get_text(strip=True) if price_discount else None

    # Фото товара
    images = soup.select("img.br-main-img")
    data["images"] = [img["src"] for img in images if img.get("src")]

    # Код товара
    product_code = soup.select_one("span.br-pr-code-val")
    data["product_code"] = product_code.get_text(strip=True) if product_code else None

    # Количество отзывов
    reviews = soup.select_one("a.reviews-count span")
    data["reviews_count"] = reviews.get_text(strip=True) if reviews else "0"

    # Диагональ экрана
    screen_size = soup.find("span", string="Діагональ екрану")
    data["screen_size"] = (
        screen_size.find_next_sibling("span").get_text(strip=True)
        if screen_size else None
    )

    # Разрешение экрана
    resolution = soup.find("span", string="Роздільна здатність екрану")
    data["resolution"] = (
        resolution.find_next_sibling("span").get_text(strip=True)
        if resolution else None
    )

    return data
