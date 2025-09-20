import scrapy
import pandas as pd

class LivebhSpider(scrapy.Spider):
    name = "livebh"
    allowed_domains = ["livebh"]

    def start_requests(self):
        file_path = r"E:\FL\jazzercise\apartments\selenium\livebh\livebh.csv"
        df = pd.read_csv(file_path)
        for index, row in df.iterrows():
            url = row['url']
            Id = row['Id']
            city = row['city']
            state = row['state']
            postal_code = row['postal_code']
            street_address = row['street_address']
            city_state_postalcode = row['city_state_postalcode']
            address=street_address+' '+city_state_postalcode
            status = row['status']
            if status == 0:
                yield scrapy.Request(
                    url=f"file:///E:/FL/jazzercise/apartments/selenium/livebh/page{Id}.html",
                    meta={
                        'Id': Id,
                        'city': city,
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'status': status,
                        'list_web_url': url
                    },
                    callback=self.parse
                )

    def parse(self, response):
        list= response.xpath("//div[@class='floor-plans-card-wrapper']/div/a")

        for item in list:
            url=item.xpath(".//@href").get()
            name=item.xpath(".//div[2]/div[1]/div/text()").get()
            bed_bath=item.xpath(".//div[2]/div[2]/div/text()").get()
            bed_bath_parts=bed_bath.split('|')
            bed=bed_bath_parts[0].strip()
            bath=bed_bath_parts[1].strip()

            price_area = item.xpath(".//div[2]/div[3]/div/text()").get()
            price_area_parts = price_area.split('|')
            price = price_area_parts[0].strip()
            price=price.replace('from:','').strip()
            price=price.replace('$','')
            area = price_area_parts[1].strip()

            yield {
                'name': name,
                'Price': price,
                'Bed': bed,
                'Bath': bath,
                'Area': area,
                'Floor': '',
                'city': response.meta['city'],
                'state': response.meta['state'],
                'postalCode': response.meta['postal_code'],
                'address': response.meta['address'],
                'url':url,
                'company': 'livebh'
            }

# //div[@class='floor-plans-card-wrapper']/div/a
# url ".//@href"
# name .//div[2]/div[1]/div
# bed bath .//div[2]/div[2]/div
# price area .//div[2]/div[3]/div
