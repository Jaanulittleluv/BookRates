from  bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.goodreads.com/list/show/153860")

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "bookTitle"))
)

page_content = driver.page_source

soup = BeautifulSoup(page_content, 'html.parser')

soup.contents

find_book = soup.find_all (class_='bookTitle')

for book in find_book:
    print(book.get_text(strip=True))

with open("TopBooks.txt", "w", encoding="utf-8") as f:
    f.writelines(book.get_text(strip=True) + "\n" for book in find_book)
