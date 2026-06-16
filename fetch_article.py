#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
import re

# Fetch the article
url = "https://www.seznamzpravy.cz/clanek/ekonomika-firmy-musk-stvoril-unikatni-soukoli-ale-kdyz-se-zastavi-zahyne-308305"

try:
    response = requests.get(url, timeout=10)
    response.encoding = 'utf-8'
    html = response.text

    # Parse HTML
    soup = BeautifulSoup(html, 'html.parser')

    # Extract title
    title = soup.find('h1')
    if title:
        title = title.get_text().strip()
    else:
        title = "Článek"

    # Extract article content
    article = soup.find('article') or soup.find('div', class_='article-content')
    if article:
        content = article.get_text()
    else:
        # Try to extract all text from body
        body = soup.find('body')
        content = body.get_text() if body else soup.get_text()

    # Clean content
    content = re.sub(r'\s+', ' ', content).strip()

    # Print extracted data
    print("NADPIS:", title)
    print("DÉLKA OBSAHU:", len(content))
    print("PRVNÍCH 500 ZNAKŮ OBSAHU:")
    print(content[:500])

except Exception as e:
    print(f"CHYBA: {e}")
