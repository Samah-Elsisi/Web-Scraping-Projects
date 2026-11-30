"""
import requests
from bs4 import BeautifulSoup
import csv

link = "https://www.gold-price-today.com/egypt/"

gold_details = []

def main_code():
    page = requests.get(link)    # عشان يدخل علي الصفحة
    print (page)  # عشان اشوف هل هي response ولا لا
    soup = BeautifulSoup(page.text , "html.parser")      # دا عشان اشوف كود html بتاع الصفحة 
    print(soup)
    golds = soup.find_all("table", {"class": 'show-tbl'})
    print (golds)

    for n, i in enumerate (golds,1):
        gauge = i.find("span").text
        date = i.find_all("span",{"class": "block text-[10px] text-gray-400 font-normal"})[0].text
        c24 = i.find_all("td",{"class": "block text-[10px] text-gray-400 font-normal"})[1].text
        c21 = i.find_all("td",{"class": "block text-[10px] text-gray-400 font-normal"})[2].text
        c18 = i.find_all("td",{"class": "block text-[10px] text-gray-400 font-normal"})[3].text
        pound = i.find_all("td",{"class": "block text-[10px] text-gray-400 font-normal"})[4].text
        ounce = i.find_all("span",{"class": "block text-[10px] text-gray-400 font-normal"})[5].text
        change = i.find_all("span",{"class": "block text-[10px] text-gray-400 font-normal"})[6].text

        print(gauge, date , c24 , c21 , c18 , pound , ounce, change)

        gold_details.append({
            'العيار': gauge
            'التاريخ': date
            'عيار 24': c24
            'عيار 21':c21
            'عيار 18': c18
            'الجنيه الدهب': pound
            'الأونصة USD': ounce
            'التغير': change
        })
def printing():
    header = gold_details[0].keys()
    path = 'D:/golds_prices.csv'
    with open(path, 'w', encoding='Utf-8', newline='') as file:
        writer= csv.DictWriter(file, header)
        writer.writeheader
        writer.writerows(gold_details)
        print('file printed successful')


main_code()
printing()
"""

import csv
import os
import requests
from bs4 import BeautifulSoup

link = "https://www.gold-price-today.com/egypt/"

gold_details = []

def main_code():
    page = requests.get(link)
    print("Response status:", page)
    
    soup = BeautifulSoup(page.text, "html.parser")
    tables = soup.find_all("table", {"class": 'show-tbl'})
    
    if not tables:
        print("لم يتم العثور على الجدول المطلوب.")
        return

    for table in tables:
        # تخطي أول صف (العناوين) والبدء من الصفوف الفعلية [1:]
        rows = table.find_all("tr")[1:]
        
        for row in rows:
            # جلب خلايا البيانات td فقط
            cells = row.find_all("td")
            
            if len(cells) >= 7:
                # دمج التاريخ ليكون في سطر واحد مرتب
                date = " ".join(cells[0].text.split())
                c24 = cells[1].text.strip()
                c21 = cells[2].text.strip()
                c18 = cells[3].text.strip()
                pound = cells[4].text.strip()
                ounce = cells[5].text.strip()
                change = cells[6].text.strip()
                
                gold_details.append({
                    'التاريخ': date,
                    'عيار 24': c24,
                    'عيار 21': c21,
                    'عيار 18': c18,
                    'الجنيه الدهب': pound,
                    'الأونصة USD': ounce,
                    'التغير': change
                })
    
    print(f"عدد الصفوف التي تم جلبها: {len(gold_details)}")

def printing():
    if not gold_details:
        print("لا توجد بيانات للحفظ.")
        return
        
    header = gold_details[0].keys()
    path = 'golds_prices.csv'
    
    with open(path, 'w', encoding='utf-8-sig', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=header)
        writer.writeheader()
        writer.writerows(gold_details)
        print('file printed successful')

main_code()
printing()