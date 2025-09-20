import scrapy


class AvaloncommunitiesSpider(scrapy.Spider):
    name = "avaloncommunities"
    allowed_domains = ["avaloncommunities"]
    start_urls = ["file:///E:/FL/jazzercise/apartments/data/avaloncommunities/avaloncommunities_com_url.html"]

    def parse(self, response):
        list= response.xpath("//div[@class='community-card-info text-default d-flex justify-content-between position-relative overflow-hidden flex-column']")
        for item in list:
            com_name=item.xpath(".//a/text()").get()
            url='https://www.avaloncommunities.com'+item.xpath(".//a/@href").get()
            address=item.xpath(".//div/div[2]/text()").get()
            address_parts=address.split('•')
            city_state_code=address_parts[-1].strip()
            city_state_code_parts=city_state_code.split(',')
            city=city_state_code_parts[0].strip()
            state_code_parts=city_state_code_parts[-1].strip().split(' ')
            state=state_code_parts[0]
            postal_code=state_code_parts[-1]

            address=address.replace(' • ',', ')

            yield {
                'Id':'',
                'status':'0',
                'com_name':com_name,
                'city':city,
                'state':state,
                'postal_code':postal_code,
                'address': address,
                'url': url
            }
#55 Ninth Street • San Francisco, CA 94103