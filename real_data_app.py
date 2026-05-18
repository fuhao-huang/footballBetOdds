#!/usr/bin/env python3
"""
真实数据版本 - 从数据库读取赔率数据
数据由 Celery 定时任务从 Football API 同步到数据库
前端和定时任务共享同一个数据库，节省API额度
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from datetime import datetime, timedelta
import os
import sys
import logging

# 添加 app 目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="足球博彩赔率对比系统 - 真实数据版",
    description="使用真实API数据的版本",
    version="1.0.0-real"
)

# CORS 中间件配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件服务
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

# 数据库配置
FOOTBALL_API_KEY = os.getenv('FOOTBALL_API_KEY', '')  # 保留用于检查配置状态
FOOTBALL_API_BASE = os.getenv('FOOTBALL_API_BASE_URL', 'https://v3.football.api-sports.io')

# 导入数据库模型
from app.models.database import SessionLocal, Match, Odds, Bookmaker, League, Team, ArbitrageOpportunity

class DatabaseOddsClient:
    """从数据库读取赔率数据的客户端"""

    def __init__(self):
        pass

    def get_matches_and_odds(self):
        """从数据库获取比赛和赔率数据"""
        db = SessionLocal()
        try:
            # 获取未来7天的比赛
            now = datetime.now()
            future_date = now + timedelta(days=7)
            
            matches = db.query(Match).filter(
                Match.match_time >= now,
                Match.match_time <= future_date,
                Match.status == 'scheduled'
            ).all()
            
            result = []
            for match in matches:
                # 获取该比赛的所有赔率
                odds_list = db.query(Odds).filter(
                    Odds.match_id == match.id
                ).all()
                
                bookmaker_odds = []
                for odd in odds_list:
                    bookmaker_name = odd.bookmaker.name if odd.bookmaker else "Unknown"
                    bookmaker_odds.append({
                        'bookmaker_name': bookmaker_name,
                        'last_update': odd.timestamp.isoformat() if odd.timestamp else '',
                        'markets': {
                            'h2h': {
                                'home_odds': odd.home_odds,
                                'draw_odds': odd.draw_odds,
                                'away_odds': odd.away_odds
                            }
                        }
                    })
                
                if bookmaker_odds:
                    result.append({
                        'id': match.id,
                        'home_team': {
                            'id': match.home_team.id if match.home_team else 0,
                            'name': match.home_team.name if match.home_team else 'Unknown',
                            'country': match.home_team.country if match.home_team else ''
                        },
                        'away_team': {
                            'id': match.away_team.id if match.away_team else 0,
                            'name': match.away_team.name if match.away_team else 'Unknown',
                            'country': match.away_team.country if match.away_team else ''
                        },
                        'league': {
                            'id': match.league.id if match.league else 0,
                            'name': match.league.name if match.league else 'Unknown',
                            'country': match.league.country if match.league else ''
                        },
                        'match_time': match.match_time.isoformat(),
                        'status': match.status,
                        'bookmaker_odds': bookmaker_odds,
                        'external_id': str(match.id)
                    })
            
            logger.info(f"从数据库获取到 {len(result)} 场比赛")
            return result
            
        except Exception as e:
            logger.error(f"从数据库获取数据失败: {str(e)}")
            return []
        finally:
            db.close()

    def get_arbitrage_opportunities(self):
        """从数据库获取套利机会"""
        db = SessionLocal()
        try:
            now = datetime.now()
            opportunities = db.query(ArbitrageOpportunity).filter(
                ArbitrageOpportunity.is_active == True,
                ArbitrageOpportunity.expires_at >= now
            ).order_by(ArbitrageOpportunity.profit_percentage.desc()).all()
            
            result = []
            for opp in opportunities:
                result.append({
                    'id': opp.id,
                    'match': {
                        'id': opp.match_id,
                        'home_team': {
                            'id': opp.match.home_team.id if opp.match and opp.match.home_team else 0,
                            'name': opp.match.home_team.name if opp.match and opp.match.home_team else 'Unknown',
                            'country': opp.match.home_team.country if opp.match and opp.match.home_team else ''
                        },
                        'away_team': {
                            'id': opp.match.away_team.id if opp.match and opp.match.away_team else 0,
                            'name': opp.match.away_team.name if opp.match and opp.match.away_team else 'Unknown',
                            'country': opp.match.away_team.country if opp.match and opp.match.away_team else ''
                        },
                        'league': {
                            'id': opp.match.league.id if opp.match and opp.match.league else 0,
                            'name': opp.match.league.name if opp.match and opp.match.league else 'Unknown',
                            'country': opp.match.league.country if opp.match and opp.match.league else ''
                        },
                        'match_time': opp.match.match_time.isoformat() if opp.match and opp.match.match_time else '',
                        'status': opp.match.status if opp.match else 'scheduled',
                        'bookmaker_odds': [],
                        'external_id': str(opp.match_id)
                    },
                    'bet_type': opp.bet_type,
                    'market': opp.market,
                    'profit_percentage': opp.profit_percentage,
                    'total_stake': opp.total_stake,
                    'home_bookmaker': {
                        'name': opp.home_bookmaker.name if opp.home_bookmaker else 'Unknown',
                        'is_active': True
                    },
                    'home_odds': opp.home_odds,
                    'home_stake': opp.home_stake,
                    'draw_bookmaker': {
                        'name': opp.draw_bookmaker.name if opp.draw_bookmaker else 'Unknown',
                        'is_active': True
                    },
                    'draw_odds': opp.draw_odds,
                    'draw_stake': opp.draw_stake,
                    'away_bookmaker': {
                        'name': opp.away_bookmaker.name if opp.away_bookmaker else 'Unknown',
                        'is_active': True
                    },
                    'away_odds': opp.away_odds,
                    'away_stake': opp.away_stake,
                    'created_at': opp.created_at.isoformat() if opp.created_at else '',
                    'expires_at': opp.match.match_time.isoformat() if opp.match and opp.match.match_time else ''
                })
            
            logger.info(f"从数据库获取到 {len(result)} 个套利机会")
            return result
            
        except Exception as e:
            logger.error(f"从数据库获取套利机会失败: {str(e)}")
            return []
        finally:
            db.close()

    def get_sports(self):
        """获取联赛信息（从数据库）"""
        db = SessionLocal()
        try:
            leagues = db.query(League).all()
            return [{
                'id': league.id,
                'name': league.name,
                'country': league.country
            } for league in leagues]
        except Exception as e:
            logger.error(f"获取联赛信息失败: {str(e)}")
            return []
        finally:
            db.close()

# 创建客户端实例
odds_client = DatabaseOddsClient()

# 全局缓存
cached_matches = []
cached_opportunities = []
cache_timestamp = None
CACHE_DURATION = 300  # 5分钟缓存（从数据库读取很快，但避免频繁查询）

def get_cached_data():
    """获取缓存数据或从数据库刷新"""
    global cached_matches, cached_opportunities, cache_timestamp

    current_time = datetime.now().timestamp()

    # 检查缓存是否过期
    if not cache_timestamp or current_time - cache_timestamp > CACHE_DURATION:
        logger.info("缓存过期，从数据库刷新数据...")

        # 从数据库获取数据（不再调用API）
        new_matches = odds_client.get_matches_and_odds()
        new_opportunities = odds_client.get_arbitrage_opportunities()

        # 更新缓存
        cached_matches = new_matches
        cached_opportunities = new_opportunities
        cache_timestamp = current_time

        logger.info(f"数据已刷新: {len(cached_matches)} 场比赛, {len(cached_opportunities)} 个套利机会")

    return cached_matches, cached_opportunities

@app.get("/")
async def root():
    """根路径"""
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    else:
        return {
            "message": "足球博彩赔率对比系统 - 真实数据版",
            "version": "1.0.0-real",
            "docs": "/docs",
            "api_base": "/api/v1",
            "data_source": "database",
            "api_key_configured": bool(FOOTBALL_API_KEY)
        }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "service": "betting-odds-comparison-real",
        "data_source": "database",
        "api_key_configured": bool(FOOTBALL_API_KEY),
        "cache_status": "active" if cache_timestamp else "empty"
    }

@app.get("/api/v1/matches")
async def get_matches(page: int = 1, limit: int = 20, league_id: int = None):
    """获取比赛列表（支持分页和联赛筛选）"""
    matches, _ = get_cached_data()
    
    # 如果指定了联赛ID，进行筛选
    if league_id:
        matches = [m for m in matches if m.get('league', {}).get('id') == league_id]
    
    # 计算分页
    total = len(matches)
    start = (page - 1) * limit
    end = start + limit
    
    # 返回分页数据
    paginated_matches = matches[start:end]
    
    return {
        "data": paginated_matches,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit if limit > 0 else 0
        }
    }

@app.get("/api/v1/matches/{match_id}/odds")
async def get_match_odds(match_id: int):
    """获取指定比赛的详细赔率"""
    matches, _ = get_cached_data()
    
    # 查找指定比赛
    for match in matches:
        if match.get('id') == match_id:
            return {
                "status": "success",
                "data": match
            }
    
    return {
        "status": "error",
        "message": "比赛不存在"
    }

@app.get("/api/v1/arbitrage-opportunities")
async def get_arbitrage_opportunities(min_profit: float = 0.5):
    """获取套利机会（直接从数据库读取）"""
    _, opportunities = get_cached_data()

    # 过滤最小利润率
    filtered = [opp for opp in opportunities if opp['profit_percentage'] >= min_profit]

    return filtered

@app.get("/api/v1/sports")
async def get_sports():
    """获取支持的体育项目（从数据库读取）"""
    return odds_client.get_sports()

@app.get("/api/v1/leagues")
async def get_leagues():
    """获取联赛列表 - 为前端兼容"""
    # 从缓存的比赛数据中提取唯一联赛
    matches, _ = get_cached_data()

    leagues = {}
    for match in matches:
        league = match.get('league', {})
        league_id = league.get('id')
        if league_id and league_id not in leagues:
            leagues[league_id] = league

    return list(leagues.values())

@app.post("/api/v1/refresh-data")
async def refresh_data():
    """手动刷新数据（从数据库）"""
    global cache_timestamp
    cache_timestamp = None  # 强制刷新缓存

    matches, opportunities = get_cached_data()

    return {
        "status": "success",
        "matches_count": len(matches),
        "opportunities_count": len(opportunities),
        "refreshed_at": datetime.now().isoformat()
    }

@app.get("/api/v1/status")
async def get_status():
    """获取系统状态"""
    return {
        "api_key_configured": bool(FOOTBALL_API_KEY),
        "data_source": "database",
        "cache_timestamp": datetime.fromtimestamp(cache_timestamp).isoformat() if cache_timestamp else None,
        "cached_matches": len(cached_matches),
        "cached_opportunities": len(cached_opportunities),
        "cache_age_seconds": int(datetime.now().timestamp() - cache_timestamp) if cache_timestamp else None
    }

if __name__ == "__main__":
    import uvicorn

    if not FOOTBALL_API_KEY:
        print("️  未检测到 FOOTBALL_API_KEY 环境变量")
        print("📋 获取API密钥的步骤:")
        print("1. 访问 https://www.api-football.com/")
        print("2. 注册免费账户 (每月500次免费请求)")
        print("3. 设置环境变量: export FOOTBALL_API_KEY='your-api-key-here'")
        print("4. 重新启动应用")
        print("")
        print("🚀 系统将使用演示数据启动...")
    else:
        print("✅ API密钥已配置，Celery定时任务将同步真实数据")

    print(" 启动真实数据版足球博彩赔率对比系统...")
    print("📊 访问地址: http://localhost:8000")
    print("📖 API文档: http://localhost:8000/docs")
    print("💾 数据源: PostgreSQL数据库")
    print("🔄 数据刷新间隔: Celery定时任务每30分钟同步")

    uvicorn.run(app, host="0.0.0.0", port=8000)
