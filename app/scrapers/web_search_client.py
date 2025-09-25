"""
合法的Web搜索和数据收集客户端
使用公开搜索引擎和合法网站获取博彩相关信息
"""

import requests
from bs4 import BeautifulSoup
import logging
from typing import Dict, List, Optional
import time
import re
from urllib.parse import urljoin, urlparse
import json

logger = logging.getLogger(__name__)

class LegalBookmakerFinder:
    """
    合法博彩网站发现器
    搜索和识别合法的、有执照的博彩网站
    """

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })

        # 已知的合法博彩网站列表
        self.known_legal_sites = [
            {
                'name': 'Bet365',
                'domain': 'bet365.com',
                'countries': ['UK', 'many others'],
                'license': 'UK Gambling Commission',
                'supports_api': False
            },
            {
                'name': 'William Hill',
                'domain': 'williamhill.com',
                'countries': ['UK', 'many others'],
                'license': 'UK Gambling Commission',
                'supports_api': False
            },
            {
                'name': 'Pinnacle',
                'domain': 'pinnacle.com',
                'countries': ['International'],
                'license': 'Curacao',
                'supports_api': True
            },
            {
                'name': 'Betfair',
                'domain': 'betfair.com',
                'countries': ['UK', 'many others'],
                'license': 'UK Gambling Commission',
                'supports_api': True
            }
        ]

    def search_legal_bookmakers(self, sport: str = 'football') -> List[Dict]:
        """
        搜索合法的博彩网站
        使用公开信息和监管机构数据
        """
        try:
            # 从监管机构获取合法网站列表
            legal_sites = self._get_regulated_sites()

            # 过滤支持指定体育项目的网站
            filtered_sites = self._filter_by_sport(legal_sites, sport)

            return filtered_sites

        except Exception as e:
            logger.error(f"搜索合法博彩网站失败: {str(e)}")
            return self.known_legal_sites

    def _get_regulated_sites(self) -> List[Dict]:
        """
        从监管机构网站获取合法博彩网站列表
        这些是公开的、合法的信息来源
        """
        legal_sites = []

        try:
            # 英国博彩委员会公开的许可运营商列表
            uk_sites = self._get_uk_licensed_operators()
            legal_sites.extend(uk_sites)

            # 马耳他博彩管理局许可的运营商
            malta_sites = self._get_malta_licensed_operators()
            legal_sites.extend(malta_sites)

            # 其他司法管辖区...

        except Exception as e:
            logger.error(f"获取监管网站数据失败: {str(e)}")

        # 如果无法获取实时数据，返回已知的合法网站
        return legal_sites if legal_sites else self.known_legal_sites

    def _get_uk_licensed_operators(self) -> List[Dict]:
        """
        从英国博彩委员会获取许可运营商列表
        这是公开信息，用于验证博彩网站的合法性
        """
        try:
            # 这里应该访问英国博彩委员会的公开API或数据
            # 由于需要具体的API端点，这里返回演示数据
            return [
                {
                    'name': 'Bet365 Group Ltd',
                    'domain': 'bet365.com',
                    'license_number': '55148',
                    'license_type': 'Remote Casino, Remote Bingo, Remote Betting',
                    'jurisdiction': 'UK',
                    'status': 'Active'
                }
            ]

        except Exception as e:
            logger.error(f"获取英国许可运营商失败: {str(e)}")
            return []

    def _get_malta_licensed_operators(self) -> List[Dict]:
        """从马耳他博彩管理局获取许可运营商"""
        try:
            # 马耳他博彩管理局公开信息
            return [
                {
                    'name': 'Betsson Group',
                    'domain': 'betsson.com',
                    'license_number': 'MGA/B2C/145/2007',
                    'jurisdiction': 'Malta',
                    'status': 'Active'
                }
            ]

        except Exception as e:
            logger.error(f"获取马耳他许可运营商失败: {str(e)}")
            return []

    def _filter_by_sport(self, sites: List[Dict], sport: str) -> List[Dict]:
        """根据体育项目过滤网站"""
        # 大多数主要博彩网站都支持足球
        # 这里可以添加更精确的过滤逻辑
        return sites

    def verify_site_legality(self, domain: str) -> Dict:
        """
        验证网站的合法性
        检查许可证、监管状态等公开信息
        """
        verification_result = {
            'domain': domain,
            'is_legal': False,
            'licenses': [],
            'warnings': [],
            'last_checked': time.time()
        }

        try:
            # 检查是否在已知合法网站列表中
            for site in self.known_legal_sites:
                if domain in site['domain']:
                    verification_result['is_legal'] = True
                    verification_result['licenses'].append(site.get('license', 'Unknown'))
                    break

            # 可以添加更多验证逻辑...
            # - 检查SSL证书
            # - 验证域名注册信息
            # - 查询监管机构数据库

        except Exception as e:
            logger.error(f"验证网站合法性失败 {domain}: {str(e)}")
            verification_result['warnings'].append(f"验证过程出错: {str(e)}")

        return verification_result

class OddsAggregator:
    """
    赔率聚合器
    从多个合法来源收集和整合赔率数据
    """

    def __init__(self):
        self.bookmaker_finder = LegalBookmakerFinder()
        self.data_sources = [
            'odds_api',      # The Odds API
            'sportradar',    # SportRadar
            'public_feeds'   # 公开的赔率feed
        ]

    def aggregate_odds_for_match(self, home_team: str, away_team: str) -> Dict:
        """
        为特定比赛聚合来自多个合法来源的赔率数据
        """
        aggregated_data = {
            'match': {
                'home_team': home_team,
                'away_team': away_team,
                'sources_checked': len(self.data_sources),
                'data_sources': []
            },
            'odds_by_bookmaker': {},
            'best_odds': {},
            'data_freshness': time.time()
        }

        try:
            # 从各个合法来源收集数据
            for source in self.data_sources:
                try:
                    source_data = self._get_odds_from_source(source, home_team, away_team)
                    if source_data:
                        aggregated_data['data_sources'].append({
                            'source': source,
                            'status': 'success',
                            'bookmakers_count': len(source_data.get('bookmakers', []))
                        })

                        # 整合数据
                        self._merge_odds_data(aggregated_data, source_data)

                except Exception as e:
                    logger.error(f"从来源 {source} 获取数据失败: {str(e)}")
                    aggregated_data['data_sources'].append({
                        'source': source,
                        'status': 'failed',
                        'error': str(e)
                    })

            # 计算最佳赔率
            aggregated_data['best_odds'] = self._calculate_best_odds(
                aggregated_data['odds_by_bookmaker']
            )

        except Exception as e:
            logger.error(f"聚合赔率数据失败: {str(e)}")

        return aggregated_data

    def _get_odds_from_source(self, source: str, home_team: str, away_team: str) -> Optional[Dict]:
        """从指定来源获取赔率数据"""
        if source == 'odds_api':
            # 使用The Odds API
            from .odds_api_client import OddsAPIClient
            client = OddsAPIClient()
            return self._format_odds_api_data(client.get_football_odds())

        elif source == 'sportradar':
            # 使用SportRadar
            return self._get_sportradar_odds(home_team, away_team)

        elif source == 'public_feeds':
            # 使用公开的RSS feeds或其他公开数据
            return self._get_public_feed_odds(home_team, away_team)

        return None

    def _format_odds_api_data(self, api_data: List[Dict]) -> Dict:
        """格式化Odds API数据"""
        formatted_data = {'bookmakers': []}

        for match in api_data:
            for bookmaker_odds in match.get('bookmaker_odds', []):
                formatted_data['bookmakers'].append({
                    'name': bookmaker_odds['bookmaker'],
                    'odds': bookmaker_odds['markets'],
                    'last_update': bookmaker_odds['last_update']
                })

        return formatted_data

    def _get_sportradar_odds(self, home_team: str, away_team: str) -> Optional[Dict]:
        """从SportRadar获取赔率数据"""
        # 实际实现需要SportRadar API密钥
        return None

    def _get_public_feed_odds(self, home_team: str, away_team: str) -> Optional[Dict]:
        """从公开feeds获取数据"""
        # 可以从RSS feeds、公开API等获取数据
        return None

    def _merge_odds_data(self, aggregated: Dict, new_data: Dict):
        """合并不同来源的赔率数据"""
        for bookmaker in new_data.get('bookmakers', []):
            bookmaker_name = bookmaker['name']
            if bookmaker_name not in aggregated['odds_by_bookmaker']:
                aggregated['odds_by_bookmaker'][bookmaker_name] = []

            aggregated['odds_by_bookmaker'][bookmaker_name].append({
                'odds': bookmaker['odds'],
                'timestamp': bookmaker.get('last_update', time.time()),
                'source': 'aggregated'
            })

    def _calculate_best_odds(self, odds_by_bookmaker: Dict) -> Dict:
        """计算所有博彩公司中的最佳赔率"""
        best_odds = {
            'home': {'value': 0, 'bookmaker': ''},
            'draw': {'value': 0, 'bookmaker': ''},
            'away': {'value': 0, 'bookmaker': ''}
        }

        try:
            for bookmaker, odds_list in odds_by_bookmaker.items():
                for odds_entry in odds_list:
                    h2h_odds = odds_entry['odds'].get('h2h', {})

                    # 检查主队赔率
                    if 'home' in h2h_odds and h2h_odds['home'] > best_odds['home']['value']:
                        best_odds['home'] = {
                            'value': h2h_odds['home'],
                            'bookmaker': bookmaker
                        }

                    # 检查平局赔率
                    if 'draw' in h2h_odds and h2h_odds['draw'] > best_odds['draw']['value']:
                        best_odds['draw'] = {
                            'value': h2h_odds['draw'],
                            'bookmaker': bookmaker
                        }

                    # 检查客队赔率
                    if 'away' in h2h_odds and h2h_odds['away'] > best_odds['away']['value']:
                        best_odds['away'] = {
                            'value': h2h_odds['away'],
                            'bookmaker': bookmaker
                        }

        except Exception as e:
            logger.error(f"计算最佳赔率失败: {str(e)}")

        return best_odds