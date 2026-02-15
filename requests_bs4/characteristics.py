def parse_characteristics(soup):
    characteristics = {}

    blocks = soup.select("div.br-pr-chr-item")

    for block in blocks:
        section_title = block.find("h3")
        if not section_title:
            continue

        section_name = section_title.get_text(strip=True)
        characteristics[section_name] = {}

        rows = block.select("div > div")
        for row in rows:
            spans = row.find_all("span", recursive=False)
            if len(spans) != 2:
                continue

            key = spans[0].get_text(strip=True)
            value = spans[1].get_text(" ", strip=True)

            characteristics[section_name][key] = value

    return characteristics
