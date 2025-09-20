import scrapy


class EssexapartmenthomesSpider(scrapy.Spider):
    name = "essexapartmenthomes"

    start_urls = ["file:///E:/FL/jazzercise/DataCleaning/apartments/essexapartment.html"]

    def parse(self, response):
        list=response.xpath("//div[@class='card']")

        for item in list:
            location_url = 'https://www.essexapartmenthomes.com' + item.xpath(".//a[@class='button-primary ga-nav']/@href").get()
            yield scrapy.Request(
                url=location_url,
                callback=self.parse_price
            )

    def parse_price(self, response):

        price=response.xpath("//span[@class='price']/text()").get()
        price = price.replace('\r\n', '')

        bed=response.xpath("//span[@class='bed-info']/span[2]/text()").get()


        address=response.xpath("//p[@class='address']/text()").getall()
        full_address=address[0]+', '+address[1]+', '+address[2]

        city_state_code=address[2].replace('\r\n', '')
        parts=city_state_code.strip().split(',')
        city=parts[0]
        state_code=parts[1].strip().split(' ')
        state=state_code[0]
        postal_code=state_code[1]
        full_address=full_address.replace('\r\n','')
        yield {
                'price':price,
                'beds':bed,
                'city':city,
                'state':state,
                'postal_code':postal_code,
                'address':full_address,
                'url':response.url
            }

