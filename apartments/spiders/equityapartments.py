import scrapy
from w3lib.html import remove_tags,strip_html5_whitespace

class EquityapartmentsSpider(scrapy.Spider):
    name = "equityapartments"

    start_urls = ["file:///E:/FL/jazzercise/DataCleaning/apartments/list.html"]
    #E:\FL\jazzercise\DataCleaning\apartments\list.html

    def parse(self, response):
        list = response.xpath("//h3[@itemprop='name']")
        for item in list:
            location_url = 'https://www.equityapartments.com'+item.xpath(".//a/@href").get()
            # yield {
            #     'url':location_url
            # }

            yield scrapy.Request(
                url=location_url,
                callback=self.parse_price
            )

    def parse_price(self,response):
        address=response.xpath("//a[@itemprop='address']")
        streetAddress=address.xpath(".//span[@itemprop='streetAddress']/text()").get()
        addressLocality=address.xpath(".//span[@itemprop='addressLocality']/text()").get()
        addressRegion=address.xpath(".//span[@itemprop='addressRegion']/text()").get()
        postalCode=address.xpath(".//span[@itemprop='postalCode']/text()").get()

        complete_address=streetAddress+', '+addressLocality+', '+addressRegion+', '+postalCode
        list=response.xpath("//div[@class='unit']")
        for item in list:
            # price=item.xpath(".//span[@class='pricing']/text()").get()
            price = item.xpath(".//div[contains(@class,'specs')]/p[1]/span[1]/text()").get()
            lease_period = item.xpath(".//div[contains(@class,'specs')]/p[1]/span[2]/text()").get()

            bed_bath=item.xpath(".//div[contains(@class,'specs')]/p[2]").get()
            bed_bath = remove_tags(bed_bath)
            bed_bath=bed_bath.replace('\r\n','')
            bed_bath=strip_html5_whitespace(bed_bath)
            bed_bath=bed_bath.split('/')
            bed=bed_bath[0].strip()
            bath=bed_bath[-1].strip()

            area=item.xpath(".//div[contains(@class,'specs')]/p[3]/span[1]/text()").get()
            floor=item.xpath(".//div[contains(@class,'specs')]/p[3]/span[2]/text()").get()



            yield {
                'price': price,
                'lease_period':lease_period,
                'bed': bed,
                'bath': bath,
                'area': area,
                'floor': floor,
                'city':addressLocality,
                'state':addressRegion,
                'postalCode':postalCode,
                'address': complete_address,
                'url':response.url,
                'company':'equityapartments'
            }
#//span[@class="pricing"]