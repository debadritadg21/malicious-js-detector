import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from selenium import webdriver
import time


def extract_static_scripts(url):
   
    headers = {"User-Agent": "Mozilla/5.0"}
    collected_scripts = []

    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        for script in soup.find_all("script"):
            if script.string:  # only grab readable inline JS
                collected_scripts.append({
                    "type": "inline",
                    "content": script.string,
                    "source": url
                })

        return collected_scripts

    except Exception as e:
        print(f"[!] Static extraction error: {e}")
        return []


def extract_dynamic_scripts(url):
  
    

    driver = webdriver.Chrome()

    try:
        driver.get(url)
        time.sleep(5)  # allow JS to load

        page_html = driver.page_source
        soup = BeautifulSoup(page_html, "html.parser")

        collected_scripts = []

        for script in soup.find_all("script"):
            if script.text:
                collected_scripts.append({
                    "type": "dynamic",
                    "content": script.text,
                    "source": url
                })

        return collected_scripts

    finally:
        driver.quit()


def extract_scripts(url):
   

    print("[+] Attempting static extraction...")
    scripts = extract_static_scripts(url)

    if scripts:
        print(f"[+] Static extraction worked ({len(scripts)} scripts found)")
        return scripts

    print("[!] No scripts found statically. Falling back to dynamic mode...")
    return extract_dynamic_scripts(url)