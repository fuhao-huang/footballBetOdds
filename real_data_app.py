#!/usr/bin/env python3
"""
真实数据版本 - 使用The Odds API获取真实的赔率数据
使用前请先注册并获取API密钥: https://the-odds-api.com/
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from datetime import datetime, timedelta
import os
import requests
import logging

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

# The Odds API 配置
ODDS_API_KEY = os.getenv('ODDS_API_KEY', '')
ODDS_API_BASE = 'https://api.the-odds-api.com/v4'

class RealOddsClient:
    """真实赔率数据客户端"""

    def __init__(self):
        self.api_key = ODDS_API_KEY
        self.base_url = ODDS_API_BASE
        self.session = requests.Session()

    def get_sports(self):
        """获取可用的体育项目"""
        if not self.api_key:
            return self._get_demo_sports()

        try:
            url = f"{self.base_url}/sports/"
            params = {'api_key': self.api_key}

            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()

            return response.json()

        except Exception as e:
            logger.error(f"获取体育项目失败: {str(e)}")
            return self._get_demo_sports()

    def get_soccer_odds(self, region='uk'):
        """获取足球赔率"""
        if not self.api_key:
            logger.warning("未配置API密钥，请设置 ODDS_API_KEY 环境变量")
            return self._get_demo_odds()

        soccer_leagues = [
            'soccer_epl',  # 英超
            'soccer_spain_la_liga',  # 西甲
            'soccer_germany_bundesliga',  # 德甲
            'soccer_italy_serie_a',  # 意甲
            'soccer_france_ligue_one',  # 法甲
        ]

        all_odds = []

        for league in soccer_leagues:
            try:
                url = f"{self.base_url}/sports/{league}/odds/"
                params = {
                    'api_key': self.api_key,
                    'regions': region,
                    'markets': 'h2h,spreads,totals',
                    'oddsFormat': 'decimal',
                    'bookmakers': 'bet365,williamhill_uk,pinnacle,betfair,unibet'
                }

                logger.info(f"正在获取 {league} 的赔率数据...")
                response = self.session.get(url, params=params, timeout=30)
                response.raise_for_status()

                league_odds = response.json()

                # 处理并标准化数据
                processed_odds = self._process_league_odds(league_odds, league)
                all_odds.extend(processed_odds)

                logger.info(f"成功获取 {league} 的 {len(processed_odds)} 场比赛数据")

            except requests.exceptions.HTTPError as e:
                if e.response.status_code == 401:
                    logger.error("API密钥无效，请检查 ODDS_API_KEY")
                    return self._get_demo_odds()
                elif e.response.status_code == 429:
                    logger.error("API请求频率超限，请等待或升级账户")
                    break
                else:
                    logger.error(f"HTTP错误 {e.response.status_code}: {str(e)}")

            except Exception as e:
                logger.error(f"获取 {league} 赔率失败: {str(e)}")
                continue

        if not all_odds:
            logger.warning("未获取到任何真实数据，返回演示数据")
            return self._get_demo_odds()

        logger.info(f"总共获取到 {len(all_odds)} 场比赛的赔率数据")
        return all_odds

    def _process_league_odds(self, raw_odds, league_key):
        """处理联赛赔率数据"""
        processed = []

        league_names = {
            'soccer_epl': '英超',
            'soccer_spain_la_liga': '西甲',
            'soccer_germany_bundesliga': '德甲',
            'soccer_italy_serie_a': '意甲',
            'soccer_france_ligue_one': '法甲'
        }

        league_name = league_names.get(league_key, '未知联赛')

        for game in raw_odds:
            try:
                match_data = {
                    'id': len(processed) + 1,
                    'home_team': {
                        'id': len(processed) * 2 + 1,
                        'name': game['home_team'],
                        'country': self._get_country_by_league(league_key)
                    },
                    'away_team': {
                        'id': len(processed) * 2 + 2,
                        'name': game['away_team'],
                        'country': self._get_country_by_league(league_key)
                    },
                    'league': {
                        'id': self._get_league_id(league_key),
                        'name': league_name,
                        'country': self._get_country_by_league(league_key)
                    },
                    'match_time': game['commence_time'],
                    'status': 'scheduled',
                    'bookmaker_odds': [],
                    'external_id': game['id']
                }

                # 处理博彩公司赔率
                for bookmaker in game.get('bookmakers', []):
                    bookmaker_data = {
                        'bookmaker_name': bookmaker['title'],
                        'last_update': bookmaker['last_update'],
                        'markets': {}
                    }

                    for market in bookmaker.get('markets', []):
                        market_key = market['key']
                        outcomes = {}

                        for outcome in market.get('outcomes', []):
                            if market_key == 'h2h':
                                if outcome['name'] == game['home_team']:
                                    outcomes['home_odds'] = outcome['price']
                                elif outcome['name'] == game['away_team']:
                                    outcomes['away_odds'] = outcome['price']
                                else:
                                    outcomes['draw_odds'] = outcome['price']

                            elif market_key == 'totals':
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
                    processed.append(match_data)

            except Exception as e:
                logger.error(f"处理比赛数据失败: {str(e)}")
                continue

        return processed

    def _get_country_by_league(self, league_key):
        """根据联赛获取国家"""
        country_map = {
            'soccer_epl': '英国',
            'soccer_spain_la_liga': '西班牙',
            'soccer_germany_bundesliga': '德国',
            'soccer_italy_serie_a': '意大利',
            'soccer_france_ligue_one': '法国'
        }
        return country_map.get(league_key, '未知')

    def _get_league_id(self, league_key):
        """根据联赛键获取ID"""
        league_ids = {
            'soccer_epl': 1,
            'soccer_spain_la_liga': 2,
            'soccer_germany_bundesliga': 3,
            'soccer_italy_serie_a': 4,
            'soccer_france_ligue_one': 5
        }
        return league_ids.get(league_key, 1)

    def _get_demo_sports(self):
        """演示体育数据"""
        return [
            {'key': 'soccer_epl', 'title': '英超', 'description': 'English Premier League'},
            {'key': 'soccer_spain_la_liga', 'title': '西甲', 'description': 'Spanish La Liga'},
            {'key': 'soccer_germany_bundesliga', 'title': '德甲', 'description': 'German Bundesliga'}
        ]

    def _get_demo_odds(self):
        """演示赔率数据"""
        return [
            {
                'id': 1,
                'home_team': {'id': 1, 'name': '曼城', 'country': '英国'},
                'away_team': {'id': 2, 'name': '阿森纳', 'country': '英国'},
                'league': {'id': 1, 'name': '英超', 'country': '英国'},
                'match_time': (datetime.now() + timedelta(days=1)).isoformat(),
                'status': 'scheduled',
                'bookmaker_odds': [
                    {
                        'bookmaker_name': 'Bet365',
                        'markets': {'h2h': {'home_odds': 2.10, 'draw_odds': 3.40, 'away_odds': 4.20}}
                    }
                ]
            }
        ]

# 创建客户端实例
odds_client = RealOddsClient()

def calculate_arbitrage_opportunities(matches_with_odds):
    """计算套利机会"""
    opportunities = []

    for match in matches_with_odds:
        try:
            # 收集每个市场的最佳赔率
            best_h2h_odds = {}

            for bookmaker_data in match.get('bookmaker_odds', []):
                h2h_market = bookmaker_data.get('markets', {}).get('h2h', {})

                if h2h_market:
                    bookmaker_name = bookmaker_data['bookmaker_name']

                    for outcome, odds in h2h_market.items():
                        if outcome not in best_h2h_odds or odds > best_h2h_odds[outcome]['odds']:
                            best_h2h_odds[outcome] = {
                                'odds': odds,
                                'bookmaker': bookmaker_name
                            }

            # 检查是否存在套利机会
            if all(key in best_h2h_odds for key in ['home_odds', 'draw_odds', 'away_odds']):
                home_odds = best_h2h_odds['home_odds']['odds']
                draw_odds = best_h2h_odds['draw_odds']['odds']
                away_odds = best_h2h_odds['away_odds']['odds']

                total_prob = (1/home_odds) + (1/draw_odds) + (1/away_odds)

                if total_prob < 1.0:  # 存在套利机会
                    profit_percentage = (1 - total_prob) * 100

                    # 计算投注分配
                    total_stake = 1000
                    home_stake = (1/home_odds) / total_prob * total_stake
                    draw_stake = (1/draw_odds) / total_prob * total_stake
                    away_stake = (1/away_odds) / total_prob * total_stake

                    opportunity = {
                        'id': len(opportunities) + 1,
                        'match': match,
                        'bet_type': '1X2',
                        'market': 'Full Time',
                        'profit_percentage': round(profit_percentage, 2),
                        'total_stake': total_stake,
                        'home_bookmaker': {'name': best_h2h_odds['home_odds']['bookmaker'], 'is_active': True},
                        'home_odds': home_odds,
                        'home_stake': round(home_stake, 2),
                        'draw_bookmaker': {'name': best_h2h_odds['draw_odds']['bookmaker'], 'is_active': True},
                        'draw_odds': draw_odds,
                        'draw_stake': round(draw_stake, 2),
                        'away_bookmaker': {'name': best_h2h_odds['away_odds']['bookmaker'], 'is_active': True},
                        'away_odds': away_odds,
                        'away_stake': round(away_stake, 2),
                        'created_at': datetime.now().isoformat(),
                        'expires_at': match['match_time']
                    }

                    opportunities.append(opportunity)

        except Exception as e:
            logger.error(f"计算套利机会失败: {str(e)}")
            continue

    return opportunities

# 全局缓存
cached_matches = []
cached_opportunities = []
cache_timestamp = None
CACHE_DURATION = 300  # 5分钟缓存

def get_cached_data():
    """获取缓存数据或刷新"""
    global cached_matches, cached_opportunities, cache_timestamp

    current_time = datetime.now().timestamp()

    # 检查缓存是否过期
    if not cache_timestamp or current_time - cache_timestamp > CACHE_DURATION:
        logger.info("缓存过期，正在刷新数据...")

        # 获取新数据
        new_matches = odds_client.get_soccer_odds()
        new_opportunities = calculate_arbitrage_opportunities(new_matches)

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
            "api_key_configured": bool(ODDS_API_KEY),
            "instructions": "请配置 ODDS_API_KEY 环境变量以获取真实数据"
        }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "service": "betting-odds-comparison-real",
        "api_key_configured": bool(ODDS_API_KEY),
        "cache_status": "active" if cache_timestamp else "empty"
    }

@app.get("/api/v1/matches")
async def get_matches():
    """获取比赛列表"""
    matches, _ = get_cached_data()
    return matches

@app.get("/api/v1/arbitrage-opportunities")
async def get_arbitrage_opportunities(min_profit: float = 0.5):
    """获取套利机会"""
    _, opportunities = get_cached_data()

    # 过滤最小利润率
    filtered = [opp for opp in opportunities if opp['profit_percentage'] >= min_profit]

    return filtered

@app.get("/api/v1/sports")
async def get_sports():
    """获取支持的体育项目"""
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
    """手动刷新数据"""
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
        "api_key_configured": bool(ODDS_API_KEY),
        "cache_timestamp": datetime.fromtimestamp(cache_timestamp).isoformat() if cache_timestamp else None,
        "cached_matches": len(cached_matches),
        "cached_opportunities": len(cached_opportunities),
        "cache_age_seconds": int(datetime.now().timestamp() - cache_timestamp) if cache_timestamp else None
    }

if __name__ == "__main__":
    import uvicorn

    if not ODDS_API_KEY:
        print("⚠️  未检测到 ODDS_API_KEY 环境变量")
        print("📋 获取API密钥的步骤:")
        print("1. 访问 https://the-odds-api.com/")
        print("2. 注册免费账户 (每月500次免费请求)")
        print("3. 设置环境变量: export ODDS_API_KEY='your-api-key-here'")
        print("4. 重新启动应用")
        print("")
        print("🚀 系统将使用演示数据启动...")
    else:
        print("✅ API密钥已配置，将获取真实数据")

    print("🌐 启动真实数据版足球博彩赔率对比系统...")
    print("📊 访问地址: http://localhost:8000")
    print("📖 API文档: http://localhost:8000/docs")
    print("🔄 数据刷新间隔: 5分钟")

    uvicorn.run(app, host="0.0.0.0", port=8000)