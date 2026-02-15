from parser import parse_product

URL = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"

result = parse_product(URL)

ORDER = [
    "name",
    "color",
    "memory",
    "brand",
    "price_regular",
    "price_discount",
    "images",
    "product_code",
    "reviews_count",
    "screen_size",
    "resolution",
    "characteristics",
]

for key in ORDER:
    print(f"{key}: {result.get(key)}")

