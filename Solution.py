import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import re
import time

# LEVEL 1
# First I tried requests + BeautifulSoup.
# I found flags hidden in: nested divs, ids, classes,
# invisible text (class="text-transparent"), and image alt text
# Missed flag-8 (hidden with text-transparent) and flag-9 (in img alt)
# Final approach: search ids, classes, text, and img alt together

url1 = "https://hertie-scraping-website.vercel.app/"
soup1 = BeautifulSoup(requests.get(url1).text, "html.parser")

level1_flags = set()

# flags in ids
for tag in soup1.find_all(id=re.compile("flag-")):
    level1_flags.add(tag["id"])

# flags in classes
for tag in soup1.find_all(class_=re.compile("flag-")):
    for c in tag["class"]:
        if c.startswith("flag-"):
            level1_flags.add(c)

# flag-9 hidden in image alt text
img = soup1.find("img", alt="flag-9")
if img:
    level1_flags.add(img["alt"])

# flags hidden inside text (including text-transparent ones)
for f in re.findall(r'flag-\d+', soup1.get_text()):
    level1_flags.add(f)

# flags in footer: some use id, some use class
flag_div = soup1.find(id="flag-9")
if flag_div:
    for d in flag_div.find_all("div"):
        did = d.get("id", "")
        dclass = d.get("class", [])
        for c in dclass:
            if c.startswith("flag-"):
                level1_flags.add(c)
        if did and did.startswith("flag-"):
            level1_flags.add(did)

for f in sorted(level1_flags, key=lambda x: int(x.split("-")[1])):
    print(f)

# LEVEL 2 
# Page had flags hidden in rotated text, lorem ipsum paragraphs,
# invisible divs, ids and classes.
# Final approach: regex search across ids, classes, and all text.

url2 = "https://hertie-scraping-website.vercel.app/level2/"
soup2 = BeautifulSoup(requests.get(url2).text, "html.parser")

level2_flags = set()

for tag in soup2.find_all(id=re.compile("flag-")):
    level2_flags.add(tag["id"])

for tag in soup2.find_all(class_=re.compile("flag-")):
    for c in tag["class"]:
        if c.startswith("flag-"):
            level2_flags.add(c)

for f in re.findall(r'flag-\d+', soup2.get_text()):
    level2_flags.add(f)

for f in sorted(level2_flags, key=lambda x: int(x.split("-")[1])):
    print(f)

# LEVEL 3
# Page had 3 buttons. Flags were hidden in both button ids AND
# button text content (e.g. id="flag-55", text="flag-56").
# requests only found 3 flags (flag-55, 57, 59) because the buttons are rendered by JavaScript.
# First Selenium attempt: opened Chrome but forgot to click buttons.
# Final approach: use Selenium to click each button, then scrape.

driver = webdriver.Chrome()
driver.get("https://hertie-scraping-website.vercel.app/level3/")
time.sleep(2)

for button in driver.find_elements(By.TAG_NAME, "button"):
    button.click()
    time.sleep(0.5)

soup3 = BeautifulSoup(driver.page_source, "html.parser")
level3_flags = set()

for tag in soup3.find_all(id=re.compile("flag-")):
    level3_flags.add(tag["id"])

for tag in soup3.find_all(class_=re.compile("flag-")):
    for c in tag["class"]:
        if c.startswith("flag-"):
            level3_flags.add(c)

for f in re.findall(r'flag-\d+', soup3.get_text()):
    level3_flags.add(f)

for f in sorted(level3_flags, key=lambda x: int(x.split("-")[1])):
    print(f)

# LEVEL 4
# Page just said "No flag here" with an empty input box.
# tried typing "flag", "flag-61", random words - nothing.
# Breakthrough: fetched the JS source file directly:
# https://hertie-scraping-website.vercel.app/_next/static/chunks/app/level4/page-549920bc0939d905.js
# Found this condition in the code: "!!flag-61!!" == input value
# Final approach: use Selenium to type "!!flag-61!!" into the input.

driver.get("https://hertie-scraping-website.vercel.app/level4/")
time.sleep(2)

driver.find_element(By.TAG_NAME, "input").send_keys("!!flag-61!!")
time.sleep(1)

soup4 = BeautifulSoup(driver.page_source, "html.parser")
level4_flags = set()

for f in re.findall(r'flag-\d+', soup4.get_text()):
    level4_flags.add(f)

driver.quit()

for f in sorted(level4_flags, key=lambda x: int(x.split("-")[1])):
    print(f)