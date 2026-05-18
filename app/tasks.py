from celery import current_task
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from datetime import datetime, timedelta
import logging
import os

from .celery_app import celery_app
from .models.database import get_db, Match, ArbitrageOpportunity, Bookmaker
from .scrapers.bet365_scraper import Bet365Scraper
from .scrapers.william_hill_scraper import WilliamHillScraper
from .core.data_processor import DataProcessor
from .utils.notification import NotificationService

logger = logging.getLogger(__name__)

# 数据库连接
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://betting_user:betting_pass@localhost:5432/betting_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@celery_app.task(bind=True)
def scrape_bookmaker_odds(self, bookmaker_name: str):
    """抓取指定博彩公司的赔率数据"""
    task_id = self.request.id
    logger.info(f"开始抓取 {bookmaker_name} 赔率数据 (任务ID: {task_id})")

    db = SessionLocal()
    try:
        # 更新任务状态
        current_task.update_state(
            state='PROGRESS',
            meta={'status': f'正在抓取 {bookmaker_name} 数据...', 'progress': 0}
        )

        # 选择对应的抓取器
        if bookmaker_name == 'Bet365':
            scraper = Bet365Scraper()
        elif bookmaker_name == 'William Hill':
            scraper = WilliamHillScraper()
        else:
            raise ValueError(f"不支持的博彩公司: {bookmaker_name}")

        # 抓取比赛列表
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '抓取比赛列表...', 'progress': 25}
        )

        with scraper:
            matches = scraper.scrape_matches()
            logger.info(f"从 {bookmaker_name} 抓取到 {len(matches)} 场比赛")

            # 抓取每场比赛的赔率
            total_matches = len(matches)
            processed_odds = 0

            for i, match in enumerate(matches):
                current_task.update_state(
                    state='PROGRESS',
                    meta={
                        'status': f'抓取赔率 ({i+1}/{total_matches})',
                        'progress': 25 + int((i / total_matches) * 50)
                    }
                )

                try:
                    odds_list = scraper.scrape_odds(match)
                    match['odds'] = odds_list
                    processed_odds += len(odds_list)
                except Exception as e:
                    logger.error(f"抓取 {match.get('match_id', 'unknown')} 赔率失败: {str(e)}")
                    match['odds'] = []

        # 处理抓取的数据
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '处理数据...', 'progress': 75}
        )

        scraped_data = {
            'bookmaker': bookmaker_name,
            'matches': matches,
            'scraped_at': datetime.now().isoformat()
        }

        processor = DataProcessor()
        result = processor.process_scraped_data(scraped_data, db)

        # 完成任务
        current_task.update_state(
            state='SUCCESS',
            meta={
                'status': '抓取完成',
                'progress': 100,
                'result': {
                    'bookmaker': bookmaker_name,
                    'matches_processed': result['matches_processed'],
                    'odds_saved': result['odds_saved'],
                    'arbitrage_opportunities': result['arbitrage_opportunities'],
                    'total_odds_scraped': processed_odds,
                    'errors': result['errors']
                }
            }
        )

        logger.info(f"{bookmaker_name} 抓取完成: {result}")
        return result

    except Exception as e:
        error_msg = f"抓取 {bookmaker_name} 数据失败: {str(e)}"
        logger.error(error_msg)

        current_task.update_state(
            state='FAILURE',
            meta={'status': error_msg, 'error': str(e)}
        )
        raise

    finally:
        db.close()

@celery_app.task(bind=True)
def find_new_arbitrage_opportunities(self):
    """查找新的套利机会"""
    task_id = self.request.id
    logger.info(f"开始查找套利机会 (任务ID: {task_id})")

    db = SessionLocal()
    try:
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '分析套利机会...', 'progress': 0}
        )

        processor = DataProcessor()
        opportunities_count = processor._find_arbitrage_opportunities(db)

        # 发送通知给用户（如果发现高利润套利机会）
        if opportunities_count > 0:
            current_task.update_state(
                state='PROGRESS',
                meta={'status': '发送通知...', 'progress': 80}
            )

            high_profit_opportunities = db.query(ArbitrageOpportunity).filter(
                ArbitrageOpportunity.profit_percentage >= 5.0,
                ArbitrageOpportunity.is_active == True,
                ArbitrageOpportunity.created_at >= datetime.now() - timedelta(minutes=10)
            ).all()

            if high_profit_opportunities:
                notification_service = NotificationService()
                notification_service.send_arbitrage_alert(high_profit_opportunities)

        result = {
            'opportunities_found': opportunities_count,
            'high_profit_count': len(high_profit_opportunities) if opportunities_count > 0 else 0,
            'timestamp': datetime.now().isoformat()
        }

        current_task.update_state(
            state='SUCCESS',
            meta={'status': '查找完成', 'progress': 100, 'result': result}
        )

        logger.info(f"套利机会查找完成: {result}")
        return result

    except Exception as e:
        error_msg = f"查找套利机会失败: {str(e)}"
        logger.error(error_msg)

        current_task.update_state(
            state='FAILURE',
            meta={'status': error_msg, 'error': str(e)}
        )
        raise

    finally:
        db.close()

@celery_app.task(bind=True)
def cleanup_expired_opportunities(self):
    """清理过期的套利机会"""
    task_id = self.request.id
    logger.info(f"开始清理过期套利机会 (任务ID: {task_id})")

    db = SessionLocal()
    try:
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '清理过期数据...', 'progress': 50}
        )

        # 标记过期的套利机会为不活跃
        expired_count = db.query(ArbitrageOpportunity).filter(
            ArbitrageOpportunity.expires_at < datetime.now(),
            ArbitrageOpportunity.is_active == True
        ).update({'is_active': False})

        # 删除超过7天的旧赔率数据
        from .models.database import Odds
        old_odds_count = db.query(Odds).filter(
            Odds.timestamp < datetime.now() - timedelta(days=7)
        ).delete()

        db.commit()

        result = {
            'expired_opportunities': expired_count,
            'deleted_old_odds': old_odds_count,
            'timestamp': datetime.now().isoformat()
        }

        current_task.update_state(
            state='SUCCESS',
            meta={'status': '清理完成', 'progress': 100, 'result': result}
        )

        logger.info(f"清理完成: {result}")
        return result

    except Exception as e:
        error_msg = f"清理失败: {str(e)}"
        logger.error(error_msg)

        current_task.update_state(
            state='FAILURE',
            meta={'status': error_msg, 'error': str(e)}
        )
        raise

    finally:
        db.close()

@celery_app.task(bind=True)
def send_daily_summary(self):
    """发送每日套利机会汇总"""
    task_id = self.request.id
    logger.info(f"开始发送每日汇总 (任务ID: {task_id})")

    db = SessionLocal()
    try:
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '生成每日报告...', 'progress': 25}
        )

        # 统计昨天的数据
        yesterday = datetime.now() - timedelta(days=1)
        start_of_day = yesterday.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = yesterday.replace(hour=23, minute=59, second=59, microsecond=999999)

        # 套利机会统计
        daily_opportunities = db.query(ArbitrageOpportunity).filter(
            ArbitrageOpportunity.created_at >= start_of_day,
            ArbitrageOpportunity.created_at <= end_of_day
        ).all()

        # 最佳套利机会
        best_opportunity = db.query(ArbitrageOpportunity).filter(
            ArbitrageOpportunity.created_at >= start_of_day,
            ArbitrageOpportunity.created_at <= end_of_day
        ).order_by(ArbitrageOpportunity.profit_percentage.desc()).first()

        # 统计各博彩公司的赔率更新次数
        from .models.database import Odds
        odds_updates = db.query(Odds).filter(
            Odds.timestamp >= start_of_day,
            Odds.timestamp <= end_of_day
        ).count()

        current_task.update_state(
            state='PROGRESS',
            meta={'status': '发送报告...', 'progress': 75}
        )

        # 准备报告数据
        summary_data = {
            'date': yesterday.strftime('%Y-%m-%d'),
            'total_opportunities': len(daily_opportunities),
            'avg_profit_percentage': sum(opp.profit_percentage for opp in daily_opportunities) / len(daily_opportunities) if daily_opportunities else 0,
            'best_opportunity': {
                'profit_percentage': best_opportunity.profit_percentage if best_opportunity else 0,
                'match': f"{best_opportunity.match.home_team.name} vs {best_opportunity.match.away_team.name}" if best_opportunity else None
            },
            'odds_updates': odds_updates,
            'high_profit_count': len([opp for opp in daily_opportunities if opp.profit_percentage >= 2.0])
        }

        # 发送汇总邮件
        notification_service = NotificationService()
        notification_service.send_daily_summary(summary_data)

        current_task.update_state(
            state='SUCCESS',
            meta={'status': '汇总发送完成', 'progress': 100, 'result': summary_data}
        )

        logger.info(f"每日汇总发送完成: {summary_data}")
        return summary_data

    except Exception as e:
        error_msg = f"发送每日汇总失败: {str(e)}"
        logger.error(error_msg)

        current_task.update_state(
            state='FAILURE',
            meta={'status': error_msg, 'error': str(e)}
        )
        raise

    finally:
        db.close()

@celery_app.task(bind=True)
def manual_scrape_all(self):
    """手动触发全量抓取"""
    task_id = self.request.id
    logger.info(f"开始手动全量抓取 (任务ID: {task_id})")

    try:
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '开始全量抓取...', 'progress': 0}
        )

        # 并行启动所有博彩公司的抓取任务
        bookmakers = ['Bet365', 'William Hill']
        scrape_tasks = []

        for i, bookmaker in enumerate(bookmakers):
            current_task.update_state(
                state='PROGRESS',
                meta={'status': f'启动 {bookmaker} 抓取...', 'progress': int((i / len(bookmakers)) * 50)}
            )

            task = scrape_bookmaker_odds.delay(bookmaker)
            scrape_tasks.append({
                'bookmaker': bookmaker,
                'task_id': task.id
            })

        # 等待所有抓取任务完成，然后查找套利机会
        current_task.update_state(
            state='PROGRESS',
            meta={'status': '等待抓取完成...', 'progress': 75}
        )

        # 启动套利机会分析
        arbitrage_task = find_new_arbitrage_opportunities.delay()

        result = {
            'scrape_tasks': scrape_tasks,
            'arbitrage_task_id': arbitrage_task.id,
            'status': 'initiated',
            'timestamp': datetime.now().isoformat()
        }

        current_task.update_state(
            state='SUCCESS',
            meta={'status': '全量抓取已启动', 'progress': 100, 'result': result}
        )

        return result

    except Exception as e:
        error_msg = f"手动全量抓取失败: {str(e)}"
        logger.error(error_msg)

        current_task.update_state(
            state='FAILURE',
            meta={'status': error_msg, 'error': str(e)}
        )
        raise


@celery_app.task(bind=True)
def sync_football_api_data(self):
    """从Football API同步数据到数据库"""
    from .models.database import Team, League, Bookmaker as BM, Odds
    
    task_id = self.request.id
    logger.info(f"开始同步Football API数据 (任务ID: {task_id})")
    
    db = SessionLocal()
    try:
        import requests
        from datetime import timedelta
        
        api_key = os.getenv('FOOTBALL_API_KEY', '')
        api_base = os.getenv('FOOTBALL_API_BASE_URL', 'https://v3.football.api-sports.io')
        
        if not api_key:
            logger.warning("未配置FOOTBALL_API_KEY，跳过同步")
            return {'status': 'skipped', 'reason': 'no_api_key'}
        
        session = requests.Session()
        session.headers.update({'x-apisports-key': api_key})
        
        total_matches = 0
        total_odds = 0
        
        # 获取未来7天的比赛赔率（每天获取20页，每页10场）
        for day_offset in range(7):
            target_date = (datetime.now() + timedelta(days=day_offset)).strftime('%Y-%m-%d')
            
            for page in range(1, 21):  # 每页10场，获取前20页（最多200场/天）
                try:
                    url = f"{api_base}/odds"
                    params = {'date': target_date, 'page': str(page)}
                    
                    response = session.get(url, params=params, timeout=30)
                    response.raise_for_status()
                    
                    odds_data = response.json()
                    fixtures = odds_data.get('response', [])
                    
                    if not fixtures:
                        break
                    
                    # 处理每个fixture
                    for fixture_item in fixtures:
                        fixture = fixture_item.get('fixture', {})
                        league = fixture_item.get('league', {})
                        bookmakers = fixture_item.get('bookmakers', [])
                        
                        fixture_id = fixture.get('id')
                        if not fixture_id:
                            continue
                        
                        # 获取球队信息
                        teams_url = f"{api_base}/fixtures"
                        teams_response = session.get(teams_url, params={'ids': str(fixture_id)}, timeout=30)
                        teams_response.raise_for_status()
                        teams_data = teams_response.json()
                        
                        home_team_name = ""
                        away_team_name = ""
                        if teams_data.get('response'):
                            teams_info = teams_data['response'][0].get('teams', {})
                            home_team_name = teams_info.get('home', {}).get('name', '')
                            away_team_name = teams_info.get('away', {}).get('name', '')
                        
                        if not home_team_name or not away_team_name:
                            continue
                        
                        # 创建或更新比赛记录（使用比赛时间+球队名称作为唯一标识）
                        match_time_str = fixture.get('date', '')
                        try:
                            match_time = datetime.fromisoformat(match_time_str.replace('Z', '+00:00'))
                            # 转换为本地时间进行比较
                            match_time_naive = match_time.replace(tzinfo=None)
                        except:
                            match_time_naive = datetime.now()
                        
                        # 查找是否已存在相同比赛（同一天、相同球队）
                        existing_match = db.query(Match).join(Team, Match.home_team_id == Team.id).filter(
                            Team.name == home_team_name,
                            Match.match_time >= match_time_naive.replace(hour=0, minute=0, second=0),
                            Match.match_time < match_time_naive.replace(hour=0, minute=0, second=0) + timedelta(days=1)
                        ).first()
                        
                        if not existing_match:
                            existing_match = db.query(Match).join(Team, Match.away_team_id == Team.id).filter(
                                Team.name == away_team_name,
                                Match.match_time >= match_time_naive.replace(hour=0, minute=0, second=0),
                                Match.match_time < match_time_naive.replace(hour=0, minute=0, second=0) + timedelta(days=1)
                            ).first()
                        
                        match = existing_match
                        
                        if not match:
                            # 创建或获取联赛
                            league_name = league.get('name', '')
                            league_obj = db.query(League).filter(
                                League.name == league_name
                            ).first()
                            
                            if not league_obj:
                                league_obj = League(name=league_name, country=league.get('country', ''))
                                db.add(league_obj)
                                try:
                                    db.flush()
                                except Exception as flush_error:
                                    db.rollback()
                                    logger.error(f"创建联赛失败: {str(flush_error)}")
                                    continue
                            
                            # 创建球队
                            home_team = db.query(Team).filter(Team.name == home_team_name).first()
                            if not home_team:
                                home_team = Team(name=home_team_name, country=league.get('country', ''))
                                db.add(home_team)
                                try:
                                    db.flush()
                                except Exception as flush_error:
                                    db.rollback()
                                    logger.error(f"创建主队失败: {str(flush_error)}")
                                    continue
                            
                            away_team = db.query(Team).filter(Team.name == away_team_name).first()
                            if not away_team:
                                away_team = Team(name=away_team_name, country=league.get('country', ''))
                                db.add(away_team)
                                try:
                                    db.flush()
                                except Exception as flush_error:
                                    db.rollback()
                                    logger.error(f"创建客队失败: {str(flush_error)}")
                                    continue
                            
                            # 创建比赛
                            match_time_str = fixture.get('date', '')
                            try:
                                match_time = datetime.fromisoformat(match_time_str.replace('Z', '+00:00'))
                            except:
                                match_time = datetime.now()
                            
                            match = Match(
                                home_team_id=home_team.id,
                                away_team_id=away_team.id,
                                league_id=league_obj.id,
                                match_time=match_time_naive,
                                status='scheduled'
                            )
                            db.add(match)
                            db.flush()
                            total_matches += 1
                        
                        # 保存赔率数据
                        for bookmaker_data in bookmakers:
                            bookmaker_name = bookmaker_data.get('name', '')
                            bets = bookmaker_data.get('bets', [])
                            
                            # 获取或创建博彩公司
                            bookmaker = db.query(BM).filter(BM.name == bookmaker_name).first()
                            if not bookmaker:
                                bookmaker = BM(name=bookmaker_name, url='', is_active=True)
                                db.add(bookmaker)
                                try:
                                    db.flush()
                                except Exception as flush_error:
                                    db.rollback()
                                    logger.error(f"创建博彩公司失败: {str(flush_error)}")
                                    continue
                            
                            # 处理赔率
                            for bet in bets:
                                bet_name = bet.get('name', '')
                                values = bet.get('values', [])
                                
                                if 'Match Winner' in bet_name:
                                    home_odds = None
                                    draw_odds = None
                                    away_odds = None
                                    
                                    for value in values:
                                        val = value.get('value', '')
                                        odd = value.get('odd', '')
                                        if odd and odd != 'None':
                                            try:
                                                odd_float = float(odd)
                                                if val == 'Home':
                                                    home_odds = odd_float
                                                elif val == 'Draw':
                                                    draw_odds = odd_float
                                                elif val == 'Away':
                                                    away_odds = odd_float
                                            except:
                                                continue
                                    
                                    if home_odds and draw_odds and away_odds:
                                        odds = Odds(
                                            match_id=match.id,
                                            bookmaker_id=bookmaker.id,
                                            bet_type='1X2',
                                            market='Full Time',
                                            home_odds=home_odds,
                                            draw_odds=draw_odds,
                                            away_odds=away_odds
                                        )
                                        db.add(odds)
                                        total_odds += 1
                    
                    logger.info(f"已处理 {target_date} 第{page}页")
                    
                except Exception as e:
                    logger.error(f"处理 {target_date} 第{page}页失败: {str(e)}")
                    continue
        
        db.commit()
        
        result = {
            'matches_synced': total_matches,
            'odds_synced': total_odds,
            'timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"Football API数据同步完成: {result}")
        
        # 同步完成后，立即查找套利机会
        logger.info("开始查找套利机会...")
        processor = DataProcessor()
        opportunities_count = processor._find_arbitrage_opportunities(db)
        
        # 发送通知
        if opportunities_count > 0:
            high_profit_opportunities = db.query(ArbitrageOpportunity).filter(
                ArbitrageOpportunity.profit_percentage >= 5.0,
                ArbitrageOpportunity.is_active == True,
                ArbitrageOpportunity.created_at >= datetime.now() - timedelta(minutes=10)
            ).all()
            
            if high_profit_opportunities:
                notification_service = NotificationService()
                notification_service.send_arbitrage_alert(high_profit_opportunities)
        
        result['arbitrage_opportunities'] = opportunities_count
        result['high_profit_count'] = len(high_profit_opportunities) if opportunities_count > 0 else 0
        
        return result
        
    except Exception as e:
        db.rollback()
        error_msg = f"同步Football API数据失败: {str(e)}"
        logger.error(error_msg)
        raise
    finally:
        db.close()