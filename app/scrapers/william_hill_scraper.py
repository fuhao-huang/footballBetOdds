from .base_scraper import BaseScraper
from bs4 import BeautifulSoup
import logging
from typing import Dict, List

logger = logging.getLogger(__name__)

class WilliamHillScraper(BaseScraper):
    """威廉希尔赔率抓取器 (示例实现)"""

    def __init__(self):
        super().__init__("William Hill", "https://sports.williamhill.com")

    def scrape_matches(self) -> List[Dict]:
        """抓取足球比赛列表"""
        matches = []

        try:
            soccer_url = f"{self.base_url}/betting/en-gb/football"
            content = self.get_page_content(soccer_url, use_selenium=True)

            if not content:
                return matches

            soup = BeautifulSoup(content, 'html.parser')

            # 查找比赛容器
            match_containers = soup.find_all('div', class_='btmarket__selection')

            for container in match_containers[:10]:
                try:
                    match_data = self._parse_match_container(container)
                    if match_data:
                        matches.append(match_data)
                except Exception as e:
                    logger.error(f"Error parsing match container: {str(e)}")
                    continue

        except Exception as e:
            logger.error(f"Error scraping matches from William Hill: {str(e)}")

        return matches

    def _parse_match_container(self, container) -> Dict:
        """解析单个比赛容器"""
        try:
            # 提取球队名称
            team_elements = container.find_all('span', class_='btmarket__name')
            if len(team_elements) < 2:
                return None

            home_team = self.normalize_team_name(team_elements[0].get_text())
            away_team = self.normalize_team_name(team_elements[1].get_text())

            # 提取比赛时间
            time_element = container.find('span', class_='btmarket__starttime')
            match_time = time_element.get_text().strip() if time_element else "TBD"

            return {
                'home_team': home_team,
                'away_team': away_team,
                'match_time': match_time,
                'league': 'Premier League',
                'match_id': f"{home_team}_vs_{away_team}_{match_time}"
            }

        except Exception as e:
            logger.error(f"Error parsing match container: {str(e)}")
            return None

    def scrape_odds(self, match_data: Dict) -> List[Dict]:
        """抓取特定比赛的赔率数据"""
        odds_data = []

        try:
            match_url = self._build_match_url(match_data)
            content = self.get_page_content(match_url, use_selenium=True)

            if not content:
                return odds_data

            soup = BeautifulSoup(content, 'html.parser')

            # 1X2 赔率
            odds_1x2 = self._extract_1x2_odds(soup)
            if odds_1x2:
                odds_data.append({
                    'bet_type': '1X2',
                    'market': 'Full Time',
                    'home_odds': odds_1x2['home'],
                    'draw_odds': odds_1x2['draw'],
                    'away_odds': odds_1x2['away']
                })

        except Exception as e:
            logger.error(f"Error scraping odds for match {match_data['match_id']}: {str(e)}")

        return odds_data

    def _build_match_url(self, match_data: Dict) -> str:
        """构建比赛详情URL"""
        return f"{self.base_url}/match/{match_data['match_id']}"

    def _extract_1x2_odds(self, soup: BeautifulSoup) -> Dict:
        """提取1X2赔率"""
        try:
            odds_elements = soup.find_all('span', class_='btmarket__odd-value')

            if len(odds_elements) >= 3:
                home_odds = self.parse_odds(odds_elements[0].get_text())
                draw_odds = self.parse_odds(odds_elements[1].get_text())
                away_odds = self.parse_odds(odds_elements[2].get_text())

                return {
                    'home': home_odds,
                    'draw': draw_odds,
                    'away': away_odds
                }

        except Exception as e:
            logger.error(f"Error extracting 1X2 odds: {str(e)}")

        return None