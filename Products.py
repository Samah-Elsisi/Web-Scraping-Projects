import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

products_list = []
page_num = 1
total_pages = 116

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

while page_num <= total_pages:
    link = f'https://seha-app.net/collections/all?page={page_num}'
    page = requests.get(link, headers=headers, timeout=15)
    print("Page:", page_num, "| Status Code :", page.status_code)

    if page.status_code != 200:
        break

    soup = BeautifulSoup(page.content, 'html.parser')
    product_cards = soup.find_all('div', class_='f-column product-column')
    print("Num of Products:", len(product_cards))

    if not product_cards:
        break

    for item in product_cards:
        # اسم المنتج
        title_tag = item.find('h3', class_='product-card__title text-pcard-title')
        title = title_tag.text.strip() if title_tag else "N/A"

        # تصنيف المنتجات
        category_tag = item.find("p", class_="product-card__type")
        category = category_tag.get_text(" ", strip=True) if category_tag else "N/A"

        # اسم البراند
        brand_tag = item.find('p', class_='product-card__vendor text-sm-extra m-0')
        brand = brand_tag.text.strip() if brand_tag else "Unknown"

        # السعر قبل وبعد الخصم
        box = item.find("div", class_="f-price") or item
        vals = [
            float(m.group())
            for cls in ("f-price-item--sale", "f-price-item--regular")
            if (el := box.find(class_=cls))
               and (m := re.search(r"\d+(?:\.\d+)?", el.get_text(" ", strip=True).replace(",", "")))
        ]
        price = vals[0] if vals else 0.0
        old_price = max(vals) if vals else 0.0

        # متوفر ولا لا
        out_of_stock = item.find('span', class_='f-badge f-badge--soldout')
        availability = False if out_of_stock else True

        # الخصم
        discount_tag = item.find('span', class_='f-badge f-badge--sale')
        if discount_tag:
            discount_str = discount_tag.text.strip().replace('%', '').replace('-', '').replace('OFF', '').strip()
            try:
                discount_percentage = float(discount_str)
            except ValueError:
                discount_percentage = 0.0
        else:
            discount_percentage = 0.0

        products_list.append({
            'Product_Name': title,
            'Brand': brand,
            'Price': price,
            'Old_Price': old_price,
            'Discount_Percentage': discount_percentage,
            'Availability': availability,
            'Source': 'Seha',
            'Category': category,
            'Scraping_Date': pd.Timestamp.now().strftime('%Y-%m-%d')
        })

    page_num += 1
    time.sleep(2)

df = pd.DataFrame(products_list)
df.to_csv('seha_products.csv', index=False, encoding='utf-8-sig')
print("Successful! Total rows:", len(df))




