import os
import csv
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Base directory path where you want to save everything
base_directory = os.getcwd()  # Update this to your desired path

# Create directories if they don't exist
category = 'People'
subcategory = 'Happy Family'  # Update this to your desired subcategory
link_quey = category + ' ' + subcategory
link_quey = link_quey.replace(' ', '+')
csv_file_name = f'{category}_{subcategory}_post_urls.csv'
csv_directory = os.path.join(base_directory, csv_file_name)
os.makedirs(os.path.dirname(csv_directory), exist_ok=True)

saved_count = 0

# Function to fetch and process data from the webpage
def fetch_data_from_page(url):
    global saved_count
    crr_count = 0
    driver = webdriver.Chrome()  # Use appropriate WebDriver for your browser
    driver.get(url)

    try:
        # WebDriverWait(driver, 10).until(
        #     EC.presence_of_element_located((By.CLASS_NAME, "landscape"))
        # )

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        # Find all img tags with class "landscape loaded"
        ### img_tags = soup.find_all('img', class_='landscape loaded')
        img_tags = soup.find_all('img', class_='_1286nb17')


        with open(csv_directory, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(['Post URL', 'Title'])

            for img_tag in img_tags:
                # Extract the post URL from the 'a' tag parent
                post_url = img_tag.find_parent('a')['href']
                title = img_tag['alt']

                if 'https://www.freepik.com/' in post_url:
                    # Write post URL and title to CSV
                    writer.writerow([post_url, title])
                    # print(f"Post URL: {post_url}, Title: {title}")
                    crr_count += 1

        saved_count = saved_count + crr_count

        print(f"Data extraction complete. Current page = {crr_count}, Total = {saved_count}")
    finally:
        driver.quit()


# Base URL for the webpage to scrape

start_page = 1
end_page = 100  # Number of pages to scrape

# Iterate through each page
for page_num in range(start_page, end_page + 1):
    base_url = f"https://www.freepik.com/search?format=search&last_filter=query&last_value={link_quey}&query={link_quey}#uuid=ad0fbb2e-f429-4803-b3af-f6f68170da3f"
    page_url = base_url.format(page_num=page_num)
    print("Constructed URL:", page_url)
    print(f"Scraping page {page_num}...")
    fetch_data_from_page(page_url)


df = pd.read_csv(csv_directory)
print('Total image links saved :, ', df.shape[0])
df = df.drop_duplicates()
print('Total image links after dropping duplicates :, ', df.shape[0])
df.to_csv(csv_directory, index=False)

print("URLs download complete.")