from typing import Dict, List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from ..models.database import get_db, Match, Team, League, Bookmaker, Odds, ArbitrageOpportunity
from .arbitrage_calculator import ArbitrageCalculator, ArbitrageResult
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """数据处理器 - 处理抓取的数据并计算套利机会"""

    def __init__(self):
        self.arbitrage_calculator = ArbitrageCalculator()

    def process_scraped_data(self, scraped_data: Dict, db: Session) -> Dict:
        """
        处理从网站抓取的数据

        Args:
            scraped_data: 抓取的原始数据
            db: 数据库会话

        Returns:
            处理结果统计
        """
        results = {
            'matches_processed': 0,
            'odds_saved': 0,
            'arbitrage_opportunities': 0,
            'errors': []
        }

        try:
            bookmaker_name = scraped_data.get('bookmaker')
            matches_data = scraped_data.get('matches', [])

            # 获取或创建博彩公司记录
            bookmaker = self._get_or_create_bookmaker(db, bookmaker_name)

            for match_data in matches_data:
                try:
                    # 处理比赛数据
                    match = self._process_match_data(db, match_data)
                    if not match:
                        continue

                    # 处理赔率数据
                    odds_data = match_data.get('odds', [])
                    odds_saved = self._process_odds_data(db, match, bookmaker, odds_data)

                    results['matches_processed'] += 1
                    results['odds_saved'] += odds_saved

                except Exception as e:
                    error_msg = f"Error processing match {match_data.get('match_id', 'unknown')}: {str(e)}"
                    logger.error(error_msg)
                    results['errors'].append(error_msg)

            # 查找套利机会
            arbitrage_count = self._find_arbitrage_opportunities(db)
            results['arbitrage_opportunities'] = arbitrage_count

        except Exception as e:
            error_msg = f"Error in data processing: {str(e)}"
            logger.error(error_msg)
            results['errors'].append(error_msg)

        return results

    def _get_or_create_bookmaker(self, db: Session, name: str) -> Bookmaker:
        """获取或创建博彩公司记录"""
        bookmaker = db.query(Bookmaker).filter(Bookmaker.name == name).first()
        if not bookmaker:
            bookmaker = Bookmaker(name=name, url="", is_active=True)
            db.add(bookmaker)
            db.commit()
            db.refresh(bookmaker)
        return bookmaker

    def _get_or_create_team(self, db: Session, team_name: str) -> Team:
        """获取或创建球队记录"""
        team = db.query(Team).filter(Team.name == team_name).first()
        if not team:
            team = Team(name=team_name, country="")
            db.add(team)
            db.commit()
            db.refresh(team)
        return team

    def _get_or_create_league(self, db: Session, league_name: str) -> League:
        """获取或创建联赛记录"""
        league = db.query(League).filter(League.name == league_name).first()
        if not league:
            league = League(name=league_name, country="")
            db.add(league)
            db.commit()
            db.refresh(league)
        return league

    def _process_match_data(self, db: Session, match_data: Dict) -> Optional[Match]:
        """处理比赛数据"""
        try:
            home_team_name = match_data.get('home_team')
            away_team_name = match_data.get('away_team')
            league_name = match_data.get('league', 'Unknown')
            match_time_str = match_data.get('match_time')

            if not all([home_team_name, away_team_name]):
                return None

            # 获取或创建球队和联赛
            home_team = self._get_or_create_team(db, home_team_name)
            away_team = self._get_or_create_team(db, away_team_name)
            league = self._get_or_create_league(db, league_name)

            # 解析比赛时间
            match_time = self._parse_match_time(match_time_str)

            # 检查比赛是否已存在
            existing_match = db.query(Match).filter(
                Match.home_team_id == home_team.id,
                Match.away_team_id == away_team.id,
                Match.league_id == league.id,
                Match.match_time == match_time
            ).first()

            if existing_match:
                return existing_match

            # 创建新比赛记录
            match = Match(
                home_team_id=home_team.id,
                away_team_id=away_team.id,
                league_id=league.id,
                match_time=match_time,
                status="scheduled"
            )

            db.add(match)
            db.commit()
            db.refresh(match)

            return match

        except Exception as e:
            logger.error(f"Error processing match data: {str(e)}")
            return None

    def _parse_match_time(self, time_str: str) -> datetime:
        """解析比赛时间字符串"""
        if not time_str or time_str == "TBD":
            return datetime.now() + timedelta(days=1)

        # 这里需要根据实际时间格式进行解析
        try:
            # 示例格式: "2024-01-15 20:00"
            return datetime.strptime(time_str, "%Y-%m-%d %H:%M")
        except ValueError:
            try:
                # 其他可能的格式
                return datetime.strptime(time_str, "%d/%m/%Y %H:%M")
            except ValueError:
                return datetime.now() + timedelta(days=1)

    def _process_odds_data(self, db: Session, match: Match, bookmaker: Bookmaker, odds_data: List[Dict]) -> int:
        """处理赔率数据"""
        saved_count = 0

        for odds_item in odds_data:
            try:
                bet_type = odds_item.get('bet_type')
                market = odds_item.get('market', '')
                home_odds = odds_item.get('home_odds')
                draw_odds = odds_item.get('draw_odds')
                away_odds = odds_item.get('away_odds')

                if not bet_type or not any([home_odds, draw_odds, away_odds]):
                    continue

                # 检查是否已存在相同的赔率记录
                existing_odds = db.query(Odds).filter(
                    Odds.match_id == match.id,
                    Odds.bookmaker_id == bookmaker.id,
                    Odds.bet_type == bet_type,
                    Odds.market == market
                ).first()

                if existing_odds:
                    # 更新现有赔率
                    existing_odds.home_odds = home_odds
                    existing_odds.draw_odds = draw_odds
                    existing_odds.away_odds = away_odds
                    existing_odds.timestamp = datetime.now()
                else:
                    # 创建新赔率记录
                    odds = Odds(
                        match_id=match.id,
                        bookmaker_id=bookmaker.id,
                        bet_type=bet_type,
                        market=market,
                        home_odds=home_odds,
                        draw_odds=draw_odds,
                        away_odds=away_odds
                    )
                    db.add(odds)

                saved_count += 1

            except Exception as e:
                logger.error(f"Error processing odds data: {str(e)}")
                continue

        db.commit()
        return saved_count

    def _find_arbitrage_opportunities(self, db: Session) -> int:
        """查找套利机会"""
        opportunities_found = 0

        try:
            # 获取最近的比赛
            recent_matches = db.query(Match).filter(
                Match.match_time > datetime.now(),
                Match.match_time < datetime.now() + timedelta(days=7)
            ).all()

            for match in recent_matches:
                # 获取该比赛的所有赔率
                match_odds = db.query(Odds).filter(Odds.match_id == match.id).all()

                # 按投注类型分组
                odds_by_type = {}
                for odds in match_odds:
                    key = f"{odds.bet_type}_{odds.market}"
                    if key not in odds_by_type:
                        odds_by_type[key] = []

                    bookmaker = db.query(Bookmaker).filter(Bookmaker.id == odds.bookmaker_id).first()
                    odds_data = {
                        'bookmaker': bookmaker.name if bookmaker else 'Unknown',
                        'bookmaker_id': odds.bookmaker_id,
                        'home_odds': odds.home_odds,
                        'draw_odds': odds.draw_odds,
                        'away_odds': odds.away_odds
                    }
                    odds_by_type[key].append(odds_data)

                # 计算每种投注类型的套利机会
                for bet_key, odds_list in odds_by_type.items():
                    if len(odds_list) < 2:
                        continue

                    bet_type, market = bet_key.split('_', 1)

                    if bet_type == '1X2':
                        arbitrage_results = self.arbitrage_calculator.calculate_1x2_arbitrage(odds_list)
                    elif bet_type == 'over_under':
                        arbitrage_results = self.arbitrage_calculator.calculate_over_under_arbitrage(odds_list)
                    else:
                        continue

                    # 保存套利机会
                    for result in arbitrage_results:
                        if result.is_arbitrage:
                            self._save_arbitrage_opportunity(db, match, bet_type, market, result)
                            opportunities_found += 1

        except Exception as e:
            logger.error(f"Error finding arbitrage opportunities: {str(e)}")

        return opportunities_found

    def _save_arbitrage_opportunity(self, db: Session, match: Match, bet_type: str, market: str, result: ArbitrageResult):
        """保存套利机会到数据库"""
        try:
            # 获取博彩公司ID
            home_bookmaker = db.query(Bookmaker).filter(
                Bookmaker.name == result.odds_combination.home_bookmaker
            ).first()

            draw_bookmaker = None
            if result.odds_combination.draw_bookmaker:
                draw_bookmaker = db.query(Bookmaker).filter(
                    Bookmaker.name == result.odds_combination.draw_bookmaker
                ).first()

            away_bookmaker = db.query(Bookmaker).filter(
                Bookmaker.name == result.odds_combination.away_bookmaker
            ).first()

            # 删除旧的套利机会
            db.query(ArbitrageOpportunity).filter(
                ArbitrageOpportunity.match_id == match.id,
                ArbitrageOpportunity.bet_type == bet_type,
                ArbitrageOpportunity.market == market
            ).delete()

            # 创建新的套利机会
            opportunity = ArbitrageOpportunity(
                match_id=match.id,
                bet_type=bet_type,
                market=market,
                profit_percentage=result.profit_percentage,
                total_stake=result.total_stake,
                home_bookmaker_id=home_bookmaker.id if home_bookmaker else None,
                home_odds=result.odds_combination.home_odds,
                home_stake=result.home_stake,
                draw_bookmaker_id=draw_bookmaker.id if draw_bookmaker else None,
                draw_odds=result.odds_combination.draw_odds,
                draw_stake=result.draw_stake,
                away_bookmaker_id=away_bookmaker.id if away_bookmaker else None,
                away_odds=result.odds_combination.away_odds,
                away_stake=result.away_stake,
                is_active=True,
                expires_at=match.match_time
            )

            db.add(opportunity)
            db.commit()

        except Exception as e:
            logger.error(f"Error saving arbitrage opportunity: {str(e)}")