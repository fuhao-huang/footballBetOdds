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

class FootballAPIClient:
    """
    使用 Football API (https://www.api-football.com/) 获取合法的体育赔率数据
    API文档: https://v3.football.api-sports.io/
    """

    def __init__(self):
        # 从环境变量获取API密钥和基础URL
        self.api_key = os.getenv('FOOTBALL_API_KEY', '')
        self.base_url = os.getenv('FOOTBALL_API_BASE_URL', 'https://v3.football.api-sports.io')
        self.session = requests.Session()
        
        # 设置请求头
        self.session.headers.update({
            'x-apisports-key': self.api_key
        })

        # 支持的博彩公司 (Football API支持的合法博彩公司)
        self.supported_bookmakers = [
            'Bet365',
            'William Hill',
            'Pinnacle',
            'Betfair',
            'Unibet',
            'Marathon Bet',
            'Betway',
            '888sport',
            'bwin'
        ]

    def get_available_sports(self) -> List[Dict]:
        """获取可用的体育项目（Football API主要专注于足球）"""
        if not self.api_key:
            logger.warning("未配置API密钥，返回演示数据")
            return self._get_demo_sports()

        try:
            # Football API 主要通过 leagues 端点获取联赛信息
            url = f"{self.base_url}/leagues"
            params = {'current': 'true'}

            response = self.session.get(url, params=params)
            response.raise_for_status()

            data = response.json()
            return data.get('response', [])

        except Exception as e:
            logger.error(f"获取联赛信息失败: {str(e)}")
            return self._get_demo_sports()

    def get_football_odds(self, region: str = 'eu') -> List[Dict]:
        """
        获取足球赔率数据

        Args:
            region: 地区 ('eu', 'uk', 'us', 'au') - 用于过滤博彩公司
        """
        if not self.api_key:
            logger.warning("未配置API密钥，返回演示数据")
            return self._get_demo_football_odds()

        try:
            # 获取今天的比赛赔率
            today = datetime.now().strftime('%Y-%m-%d')
            url = f"{self.base_url}/odds"
            params = {
                'date': today,
                'bookmaker': '6',  # Bet365的ID
                'bet': '1',  # Match Winner (1X2)
                'page': '1'
            }

            logger.info(f"正在获取 {today} 的赔率数据...")
            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()

            odds_data = response.json()
            return self._process_odds_data(odds_data.get('response', []))

        except Exception as e:
            logger.error(f"获取足球赔率失败: {str(e)}")
            return self._get_demo_football_odds()

    def _process_odds_data(self, raw_data: List[Dict]) -> List[Dict]:
        """处理原始赔率数据"""
        processed_matches = []

        for fixture_data in raw_data:
            try:
                fixture = fixture_data.get('fixture', {})
                league = fixture_data.get('league', {})
                teams = fixture_data.get('teams', {})
                odds_list = fixture_data.get('odds', [])

                match_data = {
                    'external_id': str(fixture.get('id', '')),
                    'home_team': teams.get('home', {}).get('name', ''),
                    'away_team': teams.get('away', {}).get('name', ''),
                    'sport': 'Football',
                    'league': league.get('name', ''),
                    'commence_time': fixture.get('date', ''),
                    'bookmaker_odds': []
                }

                # 处理每个博彩公司的赔率
                for odds_item in odds_list:
                    bookmaker = odds_item.get('bookmaker', {})
                    bets = odds_item.get('bets', [])

                    bookmaker_data = {
                        'bookmaker': bookmaker.get('name', ''),
                        'last_update': odds_item.get('update', ''),
                        'markets': {}
                    }

                    # 处理不同投注类型的赔率
                    for bet in bets:
                        bet_name = bet.get('name', '')
                        values = bet.get('values', [])

                        if 'Match Winner' in bet_name or '1X2' in bet_name:
                            # 胜负盘 (1X2)
                            h2h_outcomes = {}
                            for value in values:
                                val = value.get('value', '')
                                odd = value.get('odd', '')
                                if odd and odd != 'None':
                                    if 'Home' in val or '1' == val:
                                        h2h_outcomes['home'] = float(odd)
                                    elif 'Draw' in val or 'X' == val:
                                        h2h_outcomes['draw'] = float(odd)
                                    elif 'Away' in val or '2' == val:
                                        h2h_outcomes['away'] = float(odd)
                            
                            if h2h_outcomes:
                                bookmaker_data['markets']['h2h'] = h2h_outcomes

                        elif 'Over/Under' in bet_name or 'Goals Over/Under' in bet_name:
                            # 大小球
                            totals_outcomes = {}
                            for value in values:
                                val = value.get('value', '')
                                odd = value.get('odd', '')
                                handicap = value.get('handicap', '')
                                if odd and odd != 'None':
                                    point = handicap if handicap else '2.5'
                                    if 'Over' in val:
                                        totals_outcomes[f'over_{point}'] = float(odd)
                                    elif 'Under' in val:
                                        totals_outcomes[f'under_{point}'] = float(odd)
                            
                            if totals_outcomes:
                                bookmaker_data['markets']['totals'] = totals_outcomes

                    if bookmaker_data['markets']:
                        match_data['bookmaker_odds'].append(bookmaker_data)

                if match_data['bookmaker_odds']:
                    processed_matches.append(match_data)

            except Exception as e:
                logger.error(f"处理比赛数据失败: {str(e)}")
                continue

        return processed_matches

    def _extract_league_name(self, sport_key: str) -> str:
        """从sport_key提取联赛名称（保留用于兼容性）"""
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

    def get_bookmakers(self) -> List[Dict]:
        """获取所有可用的博彩公司列表"""
        if not self.api_key:
            return []

        try:
            url = f"{self.base_url}/odds/bookmakers"
            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            data = response.json()
            return data.get('response', [])

        except Exception as e:
            logger.error(f"获取博彩公司列表失败: {str(e)}")
            return []

    def get_bets(self) -> List[Dict]:
        """获取所有可用的投注类型列表"""
        if not self.api_key:
            return []

        try:
            url = f"{self.base_url}/odds/bets"
            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            data = response.json()
            return data.get('response', [])

        except Exception as e:
            logger.error(f"获取投注类型列表失败: {str(e)}")
            return []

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