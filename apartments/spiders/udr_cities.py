import scrapy
import pandas as pd


class UdrCitiesSpider(scrapy.Spider):
    name = "udr_cities"
    start_urls = ["file:///E:/FL/jazzercise/DataCleaning/apartments/udr_cities.html"]




    def parse(self, response):
        list=response.xpath("//a")
        for item in list:
            url='https://www.udr.com'+item.xpath(".//@href").get()+'map'
            yield scrapy.Request(url=url,callback=self.parse_url)
    def parse_url(self, response):
        list=response.xpath("//div[@class='address-section']")
        for item in list:
            url='https://www.udr.com'+item.xpath(".//a/@href").get()+'apartments-pricing/'
            yield {
                'url':url
            }