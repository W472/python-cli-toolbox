# crawl_utils.py
import requests
from bs4 import BeautifulSoup

def get_title(url):
    """抓取网页标题"""
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")
        return
    soup = BeautifulSoup(resp.text, 'html.parser')
    title = soup.title.string if soup.title else "（无标题）"
    print(f"网页标题: {title.strip()}")