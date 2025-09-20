import scrapy


class AircommunitiesSpider(scrapy.Spider):
    name = "aircommunities"

    start_urls = ["file:///E:/FL/jazzercise/DataCleaning/apartments/aircomunites.html"]

    def parse(self, response):
        list = response.xpath("//div[@class='card cardResult']")

        for item in list:
            url=item.xpath(".//a/@href").get()
            name=item.xpath(".//a/text()").get()
            address=item.xpath(".//div/p/text()").get()

            address_parts=address.split(',')
            state_code=address_parts[-1].strip()
            state_code_parts=state_code.split(' ')
            state=state_code_parts[0]
            postal_code=state_code_parts[1]

            for i in range(12):

                if i<=3:
                    yield {
                        'Price': '',
                        'NumberOfBed': 'Studio',
                        'Area': '',
                        'Floor': '',
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'url': url + '/en/apartments/residences.html'
                    }
                if i>=4 and i<=6:
                    yield {
                        'Price': '',
                        'NumberOfBed': '1',
                        'Area': '',
                        'Floor': '',
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'url': url + '/en/apartments/residences.html'
                    }

                if i>=7 and i<=9:
                    yield {
                        'Price': '',
                        'NumberOfBed': '2',
                        'Area': '',
                        'Floor': '',
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'url': url + '/en/apartments/residences.html'
                    }

                if i>=10 and i<=12:
                    yield {
                        'Price': '',
                        'NumberOfBed': '3',
                        'Area': '',
                        'Floor': '',
                        'state': state,
                        'postal_code': postal_code,
                        'address': address,
                        'url': url + '/en/apartments/residences.html'
                    }


                    #//div[@class='unit-container']


