#!/usr/bin/env python3
"""
Simple fallback scraper using requests and BeautifulSoup
For environments where Playwright cannot run due to system dependencies
"""

import requests
import json
from bs4 import BeautifulSoup
from typing import List, Dict, Any
import time
import logging


class SimpleScraper:
    """Fallback scraper using requests + BeautifulSoup"""
    
    def __init__(self, url: str, selectors: List[str], delay: float = 1.0):
        self.url = url
        self.selectors = selectors
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
    
    def scrape(self) -> List[Dict[str, Any]]:
        """Scrape data using requests + BeautifulSoup"""
        try:
            print(f"Fetching URL: {self.url}")
            response = self.session.get(self.url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            scraped_data = []
            
            for selector in self.selectors:
                print(f"Processing selector: {selector}")
                elements = soup.select(selector)
                
                for i, element in enumerate(elements):
                    data_item = {
                        'url': self.url,
                        'selector': selector,
                        'index': i,
                        'text': element.get_text(strip=True),
                        'html': str(element),
                        'attributes': dict(element.attrs) if element.attrs else {}
                    }
                    
                    # Extract links
                    if element.get('href'):
                        data_item['link'] = element.get('href')
                    
                    # Extract image sources
                    if element.get('src'):
                        data_item['image_src'] = element.get('src')
                    
                    scraped_data.append(data_item)
            
            print(f"Successfully scraped {len(scraped_data)} items")
            return scraped_data
            
        except Exception as e:
            print(f"Scraping failed: {str(e)}")
            return []
    
    def export_json(self, data: List[Dict[str, Any]], filename: str = "scraped_data.json"):
        """Export data to JSON file"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    'metadata': {
                        'url': self.url,
                        'selectors': self.selectors,
                        'total_items': len(data),
                        'scraper_type': 'simple_fallback'
                    },
                    'data': data
                }, f, indent=2, ensure_ascii=False)
            
            print(f"Data exported to: {filename}")
            return filename
            
        except Exception as e:
            print(f"Export failed: {str(e)}")
            return None


def main():
    """Test the simple scraper"""
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python simple_scraper.py <URL> <SELECTOR1,SELECTOR2,...>")
        print("Example: python simple_scraper.py 'https://quotes.toscrape.com' '.quote .text,.quote .author'")
        return
    
    url = sys.argv[1]
    selectors = [s.strip() for s in sys.argv[2].split(',')]
    
    scraper = SimpleScraper(url, selectors)
    data = scraper.scrape()
    
    if data:
        filename = scraper.export_json(data)
        print(f"✅ Successfully scraped {len(data)} items and saved to {filename}")
    else:
        print("❌ No data was scraped")


if __name__ == '__main__':
    main()