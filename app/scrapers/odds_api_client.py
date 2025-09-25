"""
合法的赔率API客户端
使用公开的体育数据API获取赔率信息
"""

import requests
import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import os

logger = logging.getLogger(__name__)

class OddsAPIClient:
    """
    使用The Odds API (https://the-odds-api.com/) 获取合法的体育赔率数据
    这是一个提供合法体育博彩赔率数据的商业API服务
    """

    def __init__(self):
        # 从环境变量获取API密钥 (需要注册获取)
        self.api_key = os.getenv('ODDS_API_KEY', '')
        self.base_url = 'https://api.the-odds-api.com/v4'
        self.session = requests.Session()

        # 支持的博彩公司 (The Odds API支持的合法博彩公司)
        self.supported_bookmakers = [
            'bet365',
            'williamhill_uk',
            'pinnacle',
            'betfair',
            'unibet',
            'marathonbet',
            'betway',
            'sport888',
            'bwin'
        ]

    def get_available_sports(self) -> List[Dict]:
        """获取可用的体育项目"""
        if not self.api_key:
            logger.warning("未配置API密钥，返回演示数据")
            return self._get_demo_sports()

        try:
            url = f"{self.base_url}/sports/"
            params = {'api_key': self.api_key}

            response = self.session.get(url, params=params)
            response.raise_for_status()

            return response.json()

        except Exception as e:
            logger.error(f"获取体育项目失败: {str(e)}")
            return self._get_demo_sports()

    def get_football_odds(self, region: str = 'uk') -> List[Dict]:
        """
        获取足球赔率数据

        Args:
            region: 地区 ('uk', 'us', 'eu', 'au')
        """
        if not self.api_key:
            logger.warning("未配置API密钥，返回演示数据")
            return self._get_demo_football_odds()

        try:
            url = f"{self.base_url}/sports/soccer_epl/odds/"
            params = {
                'api_key': self.api_key,
                'regions': region,
                'markets': 'h2h,spreads,totals',  # 胜负、让球、大小球
                'oddsFormat': 'decimal',
                'bookmakers': ','.join(self.supported_bookmakers[:5])  # 限制请求的博彩公司数量
            }

            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()

            odds_data = response.json()
            return self._process_odds_data(odds_data)

        except Exception as e:
            logger.error(f"获取足球赔率失败: {str(e)}")
            return self._get_demo_football_odds()

    def _process_odds_data(self, raw_data: List[Dict]) -> List[Dict]:
        """处理原始赔率数据"""
        processed_matches = []

        for game in raw_data:
            try:
                match_data = {
                    'external_id': game['id'],
                    'home_team': game['home_team'],
                    'away_team': game['away_team'],
                    'sport': game.get('sport_title', 'Football'),
                    'league': self._extract_league_name(game.get('sport_key', '')),
                    'commence_time': game['commence_time'],
                    'bookmaker_odds': []
                }

                # 处理每个博彩公司的赔率
                for bookmaker in game.get('bookmakers', []):
                    bookmaker_data = {
                        'bookmaker': bookmaker['title'],
                        'last_update': bookmaker['last_update'],
                        'markets': {}
                    }

                    # 处理不同市场的赔率
                    for market in bookmaker.get('markets', []):
                        market_key = market['key']  # h2h, spreads, totals
                        outcomes = {}

                        for outcome in market.get('outcomes', []):
                            if market_key == 'h2h':
                                # 胜负盘
                                if outcome['name'] == match_data['home_team']:
                                    outcomes['home'] = outcome['price']
                                elif outcome['name'] == match_data['away_team']:
                                    outcomes['away'] = outcome['price']
                                else:
                                    outcomes['draw'] = outcome['price']

                            elif market_key == 'totals':
                                # 大小球
                                point = outcome.get('point', 2.5)
                                if outcome['name'] == 'Over':
                                    outcomes[f'over_{point}'] = outcome['price']
                                else:
                                    outcomes[f'under_{point}'] = outcome['price']

                        if outcomes:
                            bookmaker_data['markets'][market_key] = outcomes

                    if bookmaker_data['markets']:
                        match_data['bookmaker_odds'].append(bookmaker_data)

                if match_data['bookmaker_odds']:
                    processed_matches.append(match_data)

            except Exception as e:
                logger.error(f"处理比赛数据失败: {str(e)}")
                continue

        return processed_matches

    def _extract_league_name(self, sport_key: str) -> str:
        """从sport_key提取联赛名称"""
        league_mapping = {
            'soccer_epl': '英超',
            'soccer_spain_la_liga': '西甲',
            'soccer_germany_bundesliga': '德甲',
            'soccer_italy_serie_a': '意甲',
            'soccer_france_ligue_one': '法甲',
            'soccer_uefa_champs_league': '欧冠',
            'soccer_uefa_europa_league': '欧联杯'
        }
        return league_mapping.get(sport_key, '未知联赛')

    def _get_demo_sports(self) -> List[Dict]:
        """演示体育项目数据"""
        return [
            {
                'key': 'soccer_epl',
                'group': 'Soccer',
                'title': 'EPL',
                'description': 'English Premier League',
                'active': True,
                'has_outrights': False
            },
            {
                'key': 'soccer_spain_la_liga',
                'group': 'Soccer',
                'title': 'La Liga',
                'description': 'Spanish La Liga',
                'active': True,
                'has_outrights': False
            }
        ]

    def _get_demo_football_odds(self) -> List[Dict]:
        """演示足球赔率数据"""
        return [
            {
                'external_id': 'demo_match_1',
                'home_team': '曼城',
                'away_team': '阿森纳',
                'sport': 'Football',
                'league': '英超',
                'commence_time': (datetime.now() + timedelta(days=1)).isoformat(),
                'bookmaker_odds': [
                    {
                        'bookmaker': 'Bet365',
                        'last_update': datetime.now().isoformat(),
                        'markets': {
                            'h2h': {'home': 2.10, 'draw': 3.40, 'away': 4.20},
                            'totals': {'over_2.5': 1.85, 'under_2.5': 1.95}
                        }
                    },
                    {
                        'bookmaker': 'William Hill',
                        'last_update': datetime.now().isoformat(),
                        'markets': {
                            'h2h': {'home': 2.05, 'draw': 3.50, 'away': 4.10},
                            'totals': {'over_2.5': 1.90, 'under_2.5': 1.88}
                        }
                    },
                    {
                        'bookmaker': 'Pinnacle',
                        'last_update': datetime.now().isoformat(),
                        'markets': {
                            'h2h': {'home': 2.12, 'draw': 3.45, 'away': 4.25},
                            'totals': {'over_2.5': 1.92, 'under_2.5': 1.86}
                        }
                    }
                ]
            },
            {
                'external_id': 'demo_match_2',
                'home_team': '巴塞罗那',
                'away_team': '皇家马德里',
                'sport': 'Football',
                'league': '西甲',
                'commence_time': (datetime.now() + timedelta(days=2)).isoformat(),
                'bookmaker_odds': [
                    {
                        'bookmaker': 'Bet365',
                        'last_update': datetime.now().isoformat(),
                        'markets': {
                            'h2h': {'home': 2.50, 'draw': 3.20, 'away': 2.80},
                            'totals': {'over_2.5': 1.75, 'under_2.5': 2.05}
                        }
                    },
                    {
                        'bookmaker': 'William Hill',
                        'last_update': datetime.now().isoformat(),
                        'markets': {
                            'h2h': {'home': 2.45, 'draw': 3.30, 'away': 2.85},
                            'totals': {'over_2.5': 1.80, 'under_2.5': 2.00}
                        }
                    }
                ]
            }
        ]

class SportRadarClient:
    """
    SportRadar API客户端 - 另一个合法的体育数据提供商
    提供官方的体育数据和统计信息
    """

    def __init__(self):
        self.api_key = os.getenv('SPORTRADAR_API_KEY', '')
        self.base_url = 'https://api.sportradar.us'

    def get_soccer_schedule(self, league: str = 'epl') -> List[Dict]:
        """获取足球赛程"""
        # 这里是示例实现，需要SportRadar API密钥
        if not self.api_key:
            return self._get_demo_schedule()

        # 实际API调用实现...
        return self._get_demo_schedule()

    def _get_demo_schedule(self) -> List[Dict]:
        """演示赛程数据"""
        return [
            {
                'match_id': 'sr:match:12345',
                'home_team': '利物浦',
                'away_team': '切尔西',
                'league': '英超',
                'scheduled': (datetime.now() + timedelta(days=3)).isoformat(),
                'venue': '安菲尔德球场'
            }
        ]