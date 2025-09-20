import scrapy
import  pandas as pd

class UdrSpider(scrapy.Spider):
    name = "udr"
    allowed_domains = ["udr"]

    def start_requests(self):
        file_path = "E:\\FL\\jazzercise\\apartments\\data\\udr_cites1.csv"
        #E:\FL\jazzercise\apartments\data\udr_cites1.csv

        df = pd.read_csv(file_path)
        for index, row in df.iterrows():
            url = row['url']
            Id = row['Id']
            status = row['status']
            if status == 0:
                yield scrapy.Request(
                    url=f"file:///E:/FL/jazzercise/apartments/selenium/page{Id}.html",
                    meta={
                        'Id': Id,
                        'web_url':url
                    },
                    callback=self.parse
                )
    def parse(self, response):

        web_url = response.meta["web_url"]
        url=response.xpath("//link[@rel='canonical']/@href").get()

        streetAddress = response.xpath("//span[@itemprop='streetAddress']/text()").get()
        addressLocality = response.xpath("//span[@itemprop='addressLocality']/text()").get()
        state = response.xpath("//span[@itemprop='addressRegion']/text()").get()
        postalCode = response.xpath("//span[@itemprop='postalCode']/text()").get()

        complete_address=streetAddress+" "+ addressLocality+" "+ state+" "+ postalCode
        list=response.xpath("//div[@class='unit-container']")
        for item in list:
            name=item.xpath(".//div[@class='unit-name']/h3/text()").get()
            area=item.xpath(".//span[@class='unit-sqft']/text()").get().replace('\xa0',' ')
            bed=item.xpath(".//span[@class='unit-bed-count']/text()").get()
            bath=item.xpath(".//span[@class='unit-bath-count']/text()").get().replace('\xa0',' ')
            price=item.xpath(".//span[@class='details-rent-amount']/text()").get()
            floor=item.xpath(".//div[@class='unit-floor collapsable-detail']/span/text()").get().replace('\xa0',' ').strip()

            yield {
                'name':name,
                'Price':price,
                'Bed': bed,
                'Bath': bath,
                'Area': area,
                'Floor': floor,
                'city': addressLocality,
                'state': state,
                'postalCode': postalCode,
                'address': complete_address,
                'url': url,
                'company': 'udr'
            }
        # file_path = "E:\\FL\\jazzercise\\apartments\\data\\udr_cites1.csv"
        # df_output = pd.read_csv(file_path)
        # id = response.meta["Id"]
        # df_output.loc[df_output['Id'] == id, 'status'] = 1
        # df_output.to_csv(file_path, index=False)


        #//div[@class='floor-plans-card-wrapper']/div/a
        # url ".//@href"
        #name .//div[2]/div[1]/div
        #bed bath .//div[2]/div[2]/div
        #price area .//div[2]/div[3]/div
