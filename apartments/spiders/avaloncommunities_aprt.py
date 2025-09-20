import scrapy

import  pandas as pd
class AvaloncommunitiesAprtSpider(scrapy.Spider):
    name = "avaloncommunities_aprt"
    allowed_domains = ["avaloncommunities"]

    def start_requests(self):
        file_path = r"E:\FL\jazzercise\apartments\selenium\avaloncommunities\avaloncommunities_com196.csv"
        df = pd.read_csv(file_path)
        for index, row in df.iterrows():
            web_url = row['url']
            com_name = row['com_name']
            url = row['url']
            Id = row['Id']
            city = row['city']
            state = row['state']
            postal_code = row['postal_code']
            address = row['address']
            status = row['status']
            if status != 0:
                yield scrapy.Request(
                    url=f"file:///E:/FL/jazzercise/apartments/selenium/avaloncommunities/page{Id}.html",
                    meta={
                        'Id': Id,
                        'com_name':com_name,
                        'city': city,
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'status': status,
                        'web_url': web_url
                    },
                    callback=self.parse
                )

    def parse(self, response):
        list = response.xpath("//div[@class='unit-item-details']")

        for item in list:
            bed_bath_area=item.xpath(".//div[@class='description']/text()").get()
            price=item.xpath(".//div[@class='unit-pricing']/div[2]/span[1]/text()").get()
            price=price.replace('$','')
            name=item.xpath(".//h2/text()").get().strip()

            parts=bed_bath_area.split(' • ')
            bed=parts[0].replace('beds','').strip()
            bath=parts[1].replace('baths','').strip()
            area=parts[2]
            area=area.replace('sqft','').strip()

            yield {
                'com_name': response.meta['com_name'],
                'appartment_name':name,
                'Price': price,
                'Bed': bed,
                'Bath': bath,
                'Area': area,
                'Floor': '',
                'city': response.meta['city'],
                'state': response.meta['state'],
                'postalCode': response.meta['postal_code'],
                'address': response.meta['address'],
                'url': response.meta['web_url'],
                'company': 'avaloncommunities'
            }


            # yield {
            #     'bed':bed,
            #     'bath':bath,
            #     'area':area,
            #     'bed_bath_area':bed_bath_area
            # }
