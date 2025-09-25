import numpy as np
from typing import Dict, List, Optional, Tuple
import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class OddsCombination:
    """赔率组合数据结构"""
    home_bookmaker: str
    home_odds: float
    draw_bookmaker: Optional[str] = None
    draw_odds: Optional[float] = None
    away_bookmaker: str = ""
    away_odds: float = 0.0

@dataclass
class ArbitrageResult:
    """套利计算结果"""
    is_arbitrage: bool
    profit_percentage: float
    total_stake: float
    home_stake: float
    draw_stake: Optional[float]
    away_stake: float
    expected_profit: float
    odds_combination: OddsCombination

class ArbitrageCalculator:
    """套利计算器"""

    def __init__(self):
        self.min_profit_threshold = 0.5  # 最小套利利润率 (0.5%)
        self.max_stake_per_bet = 10000  # 单注最大投注额

    def calculate_1x2_arbitrage(self, odds_data: List[Dict]) -> List[ArbitrageResult]:
        """
        计算1X2（胜平负）市场的套利机会

        Args:
            odds_data: 包含各博彩公司赔率的列表
            格式: [
                {
                    'bookmaker': 'Bet365',
                    'home_odds': 2.1,
                    'draw_odds': 3.2,
                    'away_odds': 3.8
                },
                ...
            ]

        Returns:
            套利机会列表
        """
        if len(odds_data) < 2:
            return []

        arbitrage_opportunities = []

        # 提取所有可能的赔率组合
        home_odds = [(data['bookmaker'], data['home_odds']) for data in odds_data if data.get('home_odds')]
        draw_odds = [(data['bookmaker'], data['draw_odds']) for data in odds_data if data.get('draw_odds')]
        away_odds = [(data['bookmaker'], data['away_odds']) for data in odds_data if data.get('away_odds')]

        # 找到最优赔率组合
        best_home = max(home_odds, key=lambda x: x[1]) if home_odds else None
        best_draw = max(draw_odds, key=lambda x: x[1]) if draw_odds else None
        best_away = max(away_odds, key=lambda x: x[1]) if away_odds else None

        if best_home and best_away:
            if best_draw:
                # 三向市场 (胜平负)
                combination = OddsCombination(
                    home_bookmaker=best_home[0],
                    home_odds=best_home[1],
                    draw_bookmaker=best_draw[0],
                    draw_odds=best_draw[1],
                    away_bookmaker=best_away[0],
                    away_odds=best_away[1]
                )
                result = self._calculate_three_way_arbitrage(combination)
            else:
                # 双向市场 (胜负)
                combination = OddsCombination(
                    home_bookmaker=best_home[0],
                    home_odds=best_home[1],
                    away_bookmaker=best_away[0],
                    away_odds=best_away[1]
                )
                result = self._calculate_two_way_arbitrage(combination)

            if result and result.is_arbitrage:
                arbitrage_opportunities.append(result)

        return arbitrage_opportunities

    def _calculate_three_way_arbitrage(self, combination: OddsCombination, total_stake: float = 1000.0) -> Optional[ArbitrageResult]:
        """计算三向市场套利"""
        try:
            home_odds = combination.home_odds
            draw_odds = combination.draw_odds
            away_odds = combination.away_odds

            if not all([home_odds, draw_odds, away_odds]):
                return None

            # 计算隐含概率
            home_prob = 1.0 / home_odds
            draw_prob = 1.0 / draw_odds
            away_prob = 1.0 / away_odds

            total_prob = home_prob + draw_prob + away_prob

            # 检查是否存在套利机会
            if total_prob >= 1.0:
                return ArbitrageResult(
                    is_arbitrage=False,
                    profit_percentage=0.0,
                    total_stake=total_stake,
                    home_stake=0.0,
                    draw_stake=0.0,
                    away_stake=0.0,
                    expected_profit=0.0,
                    odds_combination=combination
                )

            # 计算最优投注分配
            profit_margin = 1.0 - total_prob
            profit_percentage = profit_margin * 100

            # 按比例分配投注额
            home_stake = (home_prob / total_prob) * total_stake
            draw_stake = (draw_prob / total_prob) * total_stake
            away_stake = (away_prob / total_prob) * total_stake

            # 验证投注分配
            expected_returns = [
                home_stake * home_odds,  # 主队赢的收益
                draw_stake * draw_odds,  # 平局收益
                away_stake * away_odds   # 客队赢的收益
            ]

            expected_profit = min(expected_returns) - total_stake

            return ArbitrageResult(
                is_arbitrage=profit_percentage >= self.min_profit_threshold,
                profit_percentage=profit_percentage,
                total_stake=total_stake,
                home_stake=round(home_stake, 2),
                draw_stake=round(draw_stake, 2),
                away_stake=round(away_stake, 2),
                expected_profit=round(expected_profit, 2),
                odds_combination=combination
            )

        except Exception as e:
            logger.error(f"Error calculating three-way arbitrage: {str(e)}")
            return None

    def _calculate_two_way_arbitrage(self, combination: OddsCombination, total_stake: float = 1000.0) -> Optional[ArbitrageResult]:
        """计算双向市场套利"""
        try:
            home_odds = combination.home_odds
            away_odds = combination.away_odds

            if not all([home_odds, away_odds]):
                return None

            # 计算隐含概率
            home_prob = 1.0 / home_odds
            away_prob = 1.0 / away_odds
            total_prob = home_prob + away_prob

            # 检查是否存在套利机会
            if total_prob >= 1.0:
                return ArbitrageResult(
                    is_arbitrage=False,
                    profit_percentage=0.0,
                    total_stake=total_stake,
                    home_stake=0.0,
                    draw_stake=None,
                    away_stake=0.0,
                    expected_profit=0.0,
                    odds_combination=combination
                )

            # 计算最优投注分配
            profit_margin = 1.0 - total_prob
            profit_percentage = profit_margin * 100

            home_stake = (home_prob / total_prob) * total_stake
            away_stake = (away_prob / total_prob) * total_stake

            expected_returns = [
                home_stake * home_odds,
                away_stake * away_odds
            ]

            expected_profit = min(expected_returns) - total_stake

            return ArbitrageResult(
                is_arbitrage=profit_percentage >= self.min_profit_threshold,
                profit_percentage=profit_percentage,
                total_stake=total_stake,
                home_stake=round(home_stake, 2),
                draw_stake=None,
                away_stake=round(away_stake, 2),
                expected_profit=round(expected_profit, 2),
                odds_combination=combination
            )

        except Exception as e:
            logger.error(f"Error calculating two-way arbitrage: {str(e)}")
            return None

    def calculate_over_under_arbitrage(self, over_under_data: List[Dict]) -> List[ArbitrageResult]:
        """计算大小球市场套利机会"""
        arbitrage_opportunities = []

        # 按盘口分组
        markets = {}
        for data in over_under_data:
            market = data.get('market', '2.5')
            if market not in markets:
                markets[market] = []
            markets[market].append(data)

        for market, odds_list in markets.items():
            if len(odds_list) < 2:
                continue

            # 找最高的大球和小球赔率
            over_odds = [(data['bookmaker'], data.get('over_odds', data.get('home_odds')))
                        for data in odds_list if data.get('over_odds') or data.get('home_odds')]
            under_odds = [(data['bookmaker'], data.get('under_odds', data.get('away_odds')))
                         for data in odds_list if data.get('under_odds') or data.get('away_odds')]

            if over_odds and under_odds:
                best_over = max(over_odds, key=lambda x: x[1])
                best_under = max(under_odds, key=lambda x: x[1])

                combination = OddsCombination(
                    home_bookmaker=best_over[0],
                    home_odds=best_over[1],
                    away_bookmaker=best_under[0],
                    away_odds=best_under[1]
                )

                result = self._calculate_two_way_arbitrage(combination)
                if result and result.is_arbitrage:
                    arbitrage_opportunities.append(result)

        return arbitrage_opportunities

    def get_best_odds_comparison(self, odds_data: List[Dict]) -> Dict:
        """获取最佳赔率对比"""
        if not odds_data:
            return {}

        comparison = {
            'best_home': None,
            'best_draw': None,
            'best_away': None,
            'avg_home': 0,
            'avg_draw': 0,
            'avg_away': 0,
            'margin_analysis': {}
        }

        home_odds_list = []
        draw_odds_list = []
        away_odds_list = []

        for data in odds_data:
            bookmaker = data.get('bookmaker')

            if data.get('home_odds'):
                home_odds_list.append((bookmaker, data['home_odds']))

            if data.get('draw_odds'):
                draw_odds_list.append((bookmaker, data['draw_odds']))

            if data.get('away_odds'):
                away_odds_list.append((bookmaker, data['away_odds']))

        # 找最佳赔率
        if home_odds_list:
            comparison['best_home'] = max(home_odds_list, key=lambda x: x[1])
            comparison['avg_home'] = sum(x[1] for x in home_odds_list) / len(home_odds_list)

        if draw_odds_list:
            comparison['best_draw'] = max(draw_odds_list, key=lambda x: x[1])
            comparison['avg_draw'] = sum(x[1] for x in draw_odds_list) / len(draw_odds_list)

        if away_odds_list:
            comparison['best_away'] = max(away_odds_list, key=lambda x: x[1])
            comparison['avg_away'] = sum(x[1] for x in away_odds_list) / len(away_odds_list)

        # 计算各博彩公司的水位
        for data in odds_data:
            bookmaker = data.get('bookmaker')
            home_odds = data.get('home_odds', 0)
            draw_odds = data.get('draw_odds', 0)
            away_odds = data.get('away_odds', 0)

            if home_odds and away_odds:
                if draw_odds:
                    # 三向市场
                    margin = (1/home_odds + 1/draw_odds + 1/away_odds - 1) * 100
                else:
                    # 双向市场
                    margin = (1/home_odds + 1/away_odds - 1) * 100

                comparison['margin_analysis'][bookmaker] = round(margin, 2)

        return comparison