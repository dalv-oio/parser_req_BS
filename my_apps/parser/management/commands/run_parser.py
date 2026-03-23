import requests
from bs4 import BeautifulSoup as bs
import json

from django.core.management.base import BaseCommand

from my_apps.parser.models import Product 
import re
from pprint import pprint


class Command(BaseCommand):
    
    def handle(self, *args, **options):
        url = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"
        headers = {
            "user-agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/140.0.0.0 Mobile Safari/537.36"
        }
        
        responce = requests.get(url, headers=headers)
        src = responce.text
        

        with open("files/parser_work.html", "w", encoding="utf-8") as file:
            file.write(src)
        
        
        with open("files/parser_work.html", "r", encoding="utf-8") as file:
            src = file.read() 
    
        soup = bs(src, "lxml")
        
        characteristics = {}
        image_urls = []
        
        try:
            data = soup.find("div", class_="br-body br-body-product")
        except AttributeError:
            data = None
        
        try:
            title = data.find("span", class_="product-clean-name").text
        except AttributeError:
            title = None
            
        try:
            all_charact = data.find_all("div", class_="br-pr-chr-item")
        except AttributeError:
            all_charact = None
        
        for items in all_charact:
            
    # all characteristics ---------------------------------
    
            try:
                block_item = items.find("div")
                charact_items = block_item.find_all("div")
                for item in charact_items:
                    raw_key_charact = item.find("span")
                    raw_value_charact = raw_key_charact.find_next_sibling("span").get_text(" ", strip=True).replace('\xa0', ' ')
                    value_charact = re.sub(r'\s+', ' ', raw_value_charact).replace(' ,', ',').strip()
                    key_charact = raw_key_charact.text
                    characteristics[key_charact] = value_charact
            except AttributeError:
                key_charact = None
            
    # color ----------------------------------------

            try:
                item_lable = items.find("span", string="Колір")
                if item_lable:
                    color = item_lable.find_next_sibling("span").text.strip()
            except AttributeError:
                color = None
                
    # memory ----------------------------------------

            try:
                item_lable = items.find("span", string="Вбудована пам'ять")
                if item_lable:
                    memory = item_lable.find_next_sibling("span").text.strip()
            except AttributeError:
                memory = None

    # manufacturer -----------------------------------
 
            try:
                item_lable = items.find("span", string="Виробник")
                if item_lable:
                    manufacturer = item_lable.find_next_sibling("span").text.strip()
            except AttributeError:
                manufacturer = None        
                
    # screen_diagonal ---------------------------------------

            try:
                item_lable = items.find("span", string="Діагональ екрану")
                if item_lable:
                    screen_diagonal = item_lable.find_next_sibling("span").text.strip()
            except AttributeError:
                screen_diagonal = None
                
    # screen_resolution -------------------------------------

            try:
                item_lable = items.find("span", string="Роздільна здатність екрану")
                if item_lable:
                    screen_resolution = item_lable.find_next_sibling("span").text.strip()
            except AttributeError:
                screen_resolution = None
                
    # price_regular ------------------------------------------

        try:
            block_price_regular = data.find("div", class_="price-wrapper")
            price_regular = block_price_regular.find("span").get_text("",strip=True)
        except AttributeError:
            price_regular = None
            
    # price_promo --------------------------------------------

        try:
            get_price_promo = data.find_all("div", class_="price-wrapper")
            for item_price in get_price_promo:
                raw_price_promo = item_price.find("span", class_="red-price")
                if raw_price_promo:
                    price_promo = raw_price_promo.get_text(" ", strip=True)
                else:
                    price_promo = None
        except AttributeError:
            price_promo = None
            
    # availability -------------------------------------------

        try:
            availability = data.find("div", class_="availability").get_text(strip=True)
        except AttributeError:
            availability = None
            
    # product_code -------------------------------------------
    
        try:
            raw_product_code = data.find("div", attrs={"id": "product_code"})
            product_code = raw_product_code.find("span", class_="br-pr-code-val").text
        except AttributeError:
            product_code = None

    # reviews_count ------------------------------------------
    
        try:
            block_reviews = data.find("div", class_="fast-navigation-comments-body")
            reviews_count = block_reviews.find("span").get_text()
        except AttributeError:
            reviews_count = None
            
    # title --------------------------------------------------
    
        try:
            block_title = data.find("div", class_="br-pr-tblock br-pr-chr-wrap")
            title = block_title.find("span", class_="product-clean-name").text
        except AttributeError:
            title = None
        
    # all photos of product -----------------------------------
    
        try:
            block_img = data.find("div", class_="br-prs-s br-image-links")
            if block_img:
                divs_img = block_img.find_all("div")
                for items_img in divs_img:
                    image = items_img.find("img", class_="br-main-img").get("src")
                    if image:
                        image_urls.append(image)
        except AttributeError:
            image = None
        
        
        product_data = {
            "title": title,
            "product_code": product_code,
            "manufacturer": manufacturer,
            "price_regular": price_regular,
            "price_promo": price_promo,
            "availability": availability,
            "color": color,
            "memory": memory,
            "screen_diagonal": screen_diagonal,
            "screen_resolution": screen_resolution,
            "reviews_count": reviews_count,
            "image_urls": image_urls,
            "characteristics": characteristics
        }
        
        pprint(product_data, width=50)
        
        product, created = Product.objects.get_or_create(**product_data)
        
        if created:
            self.stdout.write(self.style.SUCCESS(f"OK: {title}"))
        else:
            self.stdout.write(self.style.NOTICE(f"error: {title} is created yet"))