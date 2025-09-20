import scrapy


class SimpsonpropertygroupSpider(scrapy.Spider):
    name = "simpsonpropertygroup"

    start_urls = ["https://www.simpsonpropertygroup.com/apartment-search"]

    def parse(self, response):
        list=response.xpath("//div[@class='result-block search-result']")
        for item in list:
            price=item.xpath(".//div[2]/p/span/text()").get()
            street_address=item.xpath(".//div[@class='address']/div/p[1]/text()").get()
            city_state_code=item.xpath(".//div[@class='address']/div/p[2]/text()").get()
            address=street_address+' '+city_state_code
            city_state_code_parts=city_state_code.split(',')
            city=city_state_code_parts[0]
            state_code=city_state_code_parts[-1].strip().split(' ')
            state=state_code[0].strip()
            postal_Code=state_code[-1].strip()
            comunity_name=item.xpath(".//div[2]/h3/a/text()").get()
            url=item.xpath(".//div[2]/h3/a/@href").get()
            url=url+'/apartment-floor-plans'

            yield scrapy.Request(url=url,
                                 callback=self.parse_appartment,
                                 meta={
                                        'comunity_name': comunity_name,
                                        'price':price,
                                        'city':city,
                                        'state':state,
                                        'postal_Code':postal_Code,
                                        'address':address,
                                        'url': url
                                 })

    def parse_appartment(self, response):
        list=response.xpath("//div[@class='bound']")
        for item in list:
            bed_bath=item.xpath(".//p[1]/text()").get()
            bed_bath_parts=bed_bath.split('/')
            bed=bed_bath_parts[0].strip()
            bath=bed_bath_parts[-1].strip()
            apartment_name = item.xpath(".//h2/text()").get()

            area=item.xpath(".//p[2]/text()").get().replace('Sq Ft','').strip()
            price=item.xpath(".//p[3]/text()").get().replace('Starting at $','')

            yield {
                'comunity_name':response.meta['comunity_name'],
                'apartment_name':apartment_name,
                'Price':price,
                'Bed': bed,
                'Bath': bath,
                'Area': area,
                'Floor': '',
                'city': response.meta['city'],
                'state': response.meta['state'],
                'postalCode': response.meta['postal_Code'],
                'address': response.meta['address'],
                'url': response.url,
                'company': 'simpsonpropertygroup'

            }

