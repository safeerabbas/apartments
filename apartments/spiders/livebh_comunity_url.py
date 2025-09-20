import scrapy


class LivebhComunityUrlSpider(scrapy.Spider):
    name = "livebh_comunity_url"
    allowed_domains = ["livebh"]
    start_urls = ["file:///E:/FL/jazzercise/apartments/selenium/livebh/homepage.html"]

    def parse(self, response):
        list=response.xpath("//a[@class='v-card v-card--link v-sheet theme--light']")

        for item in list:
            street_address=item.xpath(".//div[4]/div[1]/text()").get()
            city_state_postalcode=item.xpath(".//div[4]/div[2]/text()").get()
            #address = street_address + ' ' + city_state_postalcode
            parts=city_state_postalcode.split(',')
            city=parts[0].strip()
            state_postcode=parts[-1].strip().split(' ')
            state=state_postcode[0]
            postal_code=state_postcode[-1]



            url=item.xpath(".//@href").get()
            yield {
                'Id':'',
                'status':'',
                'city':city,
                'state': state,
                'postal_code': postal_code,
                'street_address': street_address,
                'city_state_postalcode': city_state_postalcode,
                #'address': address,

                'url':url+'floor-plans/'
            }
