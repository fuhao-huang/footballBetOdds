from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import requests
from bs4 import BeautifulSoup
import time
import logging
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

class BaseScraper(ABC):
    """赔率抓取基类"""

    def __init__(self, bookmaker_name: str, base_url: str):
        self.bookmaker_name = bookmaker_name
        self.base_url = base_url
        self.session = requests.Session()
        self.driver = None

    def setup_driver(self):
        """设置Chrome浏览器驱动"""
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')

        self.driver = webdriver.Chrome(options=chrome_options)
        return self.driver

    def close_driver(self):
        """关闭浏览器驱动"""
        if self.driver:
            self.driver.quit()

    def get_page_content(self, url: str, use_selenium: bool = False) -> Optional[str]:
        """获取网页内容"""
        try:
            if use_selenium:
                if not self.driver:
                    self.setup_driver()

                self.driver.get(url)
                time.sleep(2)  # 等待页面加载
                return self.driver.page_source
            else:
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                }
                response = self.session.get(url, headers=headers)
                response.raise_for_status()
                return response.text

        except Exception as e:
            logger.error(f"Failed to get page content from {url}: {str(e)}")
            return None

    @abstractmethod
    def scrape_matches(self) -> List[Dict]:
        """抓取比赛数据 - 子类必须实现"""
        pass

    @abstractmethod
    def scrape_odds(self, match_data: Dict) -> List[Dict]:
        """抓取赔率数据 - 子类必须实现"""
        pass

    def parse_odds(self, odds_text: str) -> Optional[float]:
        """解析赔率文本为浮点数"""
        try:
            # 处理不同格式的赔率
            odds_text = odds_text.strip().replace(',', '.')
            return float(odds_text)
        except (ValueError, AttributeError):
            return None

    def normalize_team_name(self, team_name: str) -> str:
        """标准化球队名称"""
        # 移除特殊字符和多余空格
        return team_name.strip().replace('\n', ' ').replace('\t', ' ')

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close_driver()