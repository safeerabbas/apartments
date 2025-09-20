import scrapy
from w3lib.html import remove_tags,strip_html5_whitespace

class CamdenlivingHomeUrlSpider(scrapy.Spider):
    name = "camdenliving_home_url"
    start_urls = ["file:///E:/FL/jazzercise/apartments/data/camdenliving/CamdenLiving2.html"]

    def parse(self, response):

        list = response.xpath("//div[@class='flex relative sm:p-1 md:p-2 rounded-sm border-gradient-green w-10/12 max-w-304px md:h-266px flex-shrink-0 bg-white mr-2 flex-col']")
        for item in list:
            url=item.xpath(".//a/@href").get()
            url='https://www.camdenliving.com'+url+'/available-apartments'
            address=item.xpath(".//div/p[1]/text()").get()
            parts=address.split(',')
            state_code=parts[-1].strip().split(' ')
            city=parts[-2]
            state=state_code[0]
            postal_code=state_code[-1]

            yield scrapy.Request(
                url=url,
                callback=self.parse_item,
                meta= {
                'city':city,
                'state':state,
                'postal_code':postal_code,
                'address':address,
                'url':url
                }
            )

    def parse_item(self,response):
        list=response.xpath("//div[@class='jsx-ff2cc1cf5064e54d p-3 bg-white rounded  min-h-full ']")

        for item in list:
            name=item.xpath(".//h1/text()").get()
            bed=item.xpath(".//div[2]/div/span[1]/text()").get()
            bath=item.xpath(".//div[2]/div/span[2]/text()").get()
            area=item.xpath(".//div[2]/div/span[3]/text()").get() + ' SqFt'
            price = item.xpath("./div[3]/div[2]/p").get()
            price=remove_tags(price).replace('$','')

            yield {
                'name': name,
                'Price': price,
                'Bed': bed,
                'Bath': bath,
                'Area': area,
                'Floor': '',
                'city': response.meta['city'],
                'state':response.meta['state'],
                'postalCode': response.meta['postal_code'],
                'address': response.meta['address'],
                'url': response.meta['url'],
                'company': 'camdenliving'
            }