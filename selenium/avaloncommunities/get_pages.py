#imports here
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager

# Create a Firefox service instance
service = FirefoxService(executable_path=GeckoDriverManager().install())

# Set up Firefox WebDriver using the service instance
driver = webdriver.Firefox(service=service)


file_path = r"E:\FL\jazzercise\apartments\selenium\avaloncommunities\avaloncommunities_com196.csv"
#E:\FL\jazzercise\apartments\selenium\livebh\livebh.csv
df=pd.read_csv(file_path)
for index, row in df.iterrows():
    try:
        url = row['url']
        Id = row['Id']
        status = row['status']
        if status != 1:
            driver.get(url)
            time.sleep(5)
            html_response = driver.page_source
            file_name=f'page{index}.html'
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(html_response)

            df.loc[df['Id'] == Id, 'status'] =1
            df.loc[df['Id'] == Id, 'page'] = file_name
            df.to_csv(file_path, index=False)

    except Exception as e:
        print(e)

# time.sleep(10)
#
driver.quit()