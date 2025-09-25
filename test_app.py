#!/usr/bin/env python3
"""
简化版测试应用 - 不依赖数据库的版本
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from datetime import datetime, timedelta
import os
import sys

# 添加app目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

# 导入我们的数据收集器
try:
    from scrapers.odds_api_client import OddsAPIClient
    from scrapers.web_search_client import LegalBookmakerFinder, OddsAggregator
    HAS_SCRAPERS = True
except ImportError as e:
    print(f"警告: 无法导入数据收集器: {e}")
    HAS_SCRAPERS = False

app = FastAPI(
    title="足球博彩赔率对比系统 - 测试版",
    description="简化测试版本，使用演示数据",
    version="1.0.0-test"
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

# 演示数据
DEMO_MATCHES = [
    {
        "id": 1,
        "home_team": {"id": 1, "name": "曼城", "country": "英国"},
        "away_team": {"id": 2, "name": "阿森纳", "country": "英国"},
        "league": {"id": 1, "name": "英超", "country": "英国"},
        "match_time": (datetime.now() + timedelta(days=1)).isoformat(),
        "status": "scheduled"
    },
    {
        "id": 2,
        "home_team": {"id": 3, "name": "巴塞罗那", "country": "西班牙"},
        "away_team": {"id": 4, "name": "皇家马德里", "country": "西班牙"},
        "league": {"id": 2, "name": "西甲", "country": "西班牙"},
        "match_time": (datetime.now() + timedelta(days=2)).isoformat(),
        "status": "scheduled"
    }
]

# 创建更多的比赛演示数据
ADDITIONAL_MATCHES = [
    {
        "id": 3,
        "home_team": {"id": 5, "name": "拜仁慕尼黑", "country": "德国"},
        "away_team": {"id": 6, "name": "多特蒙德", "country": "德国"},
        "league": {"id": 3, "name": "德甲", "country": "德国"},
        "match_time": (datetime.now() + timedelta(hours=6)).isoformat(),
        "status": "scheduled"
    },
    {
        "id": 4,
        "home_team": {"id": 7, "name": "利物浦", "country": "英国"},
        "away_team": {"id": 8, "name": "切尔西", "country": "英国"},
        "league": {"id": 1, "name": "英超", "country": "英国"},
        "match_time": (datetime.now() + timedelta(hours=12)).isoformat(),
        "status": "scheduled"
    },
    {
        "id": 5,
        "home_team": {"id": 9, "name": "AC米兰", "country": "意大利"},
        "away_team": {"id": 10, "name": "国际米兰", "country": "意大利"},
        "league": {"id": 4, "name": "意甲", "country": "意大利"},
        "match_time": (datetime.now() + timedelta(hours=18)).isoformat(),
        "status": "scheduled"
    },
    {
        "id": 6,
        "home_team": {"id": 11, "name": "巴黎圣日耳曼", "country": "法国"},
        "away_team": {"id": 12, "name": "马赛", "country": "法国"},
        "league": {"id": 5, "name": "法甲", "country": "法国"},
        "match_time": (datetime.now() + timedelta(days=1, hours=2)).isoformat(),
        "status": "scheduled"
    }
]

# 合并所有比赛数据
ALL_DEMO_MATCHES = DEMO_MATCHES + ADDITIONAL_MATCHES

DEMO_ARBITRAGE_OPPORTUNITIES = [
    {
        "id": 1,
        "match": DEMO_MATCHES[0],
        "bet_type": "1X2",
        "market": "Full Time",
        "profit_percentage": 2.35,
        "total_stake": 1000,
        "home_bookmaker": {"id": 1, "name": "Bet365", "is_active": True},
        "home_odds": 2.10,
        "home_stake": 476,
        "draw_bookmaker": {"id": 2, "name": "William Hill", "is_active": True},
        "draw_odds": 3.40,
        "draw_stake": 294,
        "away_bookmaker": {"id": 3, "name": "Pinnacle", "is_active": True},
        "away_odds": 4.20,
        "away_stake": 230,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(days=1)).isoformat()
    },
    {
        "id": 2,
        "match": DEMO_MATCHES[1],
        "bet_type": "over_under",
        "market": "2.5",
        "profit_percentage": 1.85,
        "total_stake": 1000,
        "home_bookmaker": {"id": 1, "name": "Bet365", "is_active": True},
        "home_odds": 1.95,
        "home_stake": 513,
        "draw_bookmaker": None,
        "draw_odds": None,
        "draw_stake": None,
        "away_bookmaker": {"id": 2, "name": "William Hill", "is_active": True},
        "away_odds": 1.90,
        "away_stake": 487,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(days=2)).isoformat()
    },
    {
        "id": 3,
        "match": ADDITIONAL_MATCHES[0],
        "bet_type": "1X2",
        "market": "Full Time",
        "profit_percentage": 3.25,
        "total_stake": 1000,
        "home_bookmaker": {"id": 1, "name": "Bet365", "is_active": True},
        "home_odds": 1.95,
        "home_stake": 512,
        "draw_bookmaker": {"id": 4, "name": "Betfair", "is_active": True},
        "draw_odds": 3.80,
        "draw_stake": 263,
        "away_bookmaker": {"id": 3, "name": "Pinnacle", "is_active": True},
        "away_odds": 4.50,
        "away_stake": 225,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(hours=6)).isoformat()
    },
    {
        "id": 4,
        "match": ADDITIONAL_MATCHES[1],
        "bet_type": "over_under",
        "market": "3.5",
        "profit_percentage": 1.65,
        "total_stake": 1000,
        "home_bookmaker": {"id": 2, "name": "William Hill", "is_active": True},
        "home_odds": 2.25,
        "home_stake": 444,
        "draw_bookmaker": None,
        "draw_odds": None,
        "draw_stake": None,
        "away_bookmaker": {"id": 5, "name": "Unibet", "is_active": True},
        "away_odds": 1.75,
        "away_stake": 556,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(hours=12)).isoformat()
    },
    {
        "id": 5,
        "match": ADDITIONAL_MATCHES[2],
        "bet_type": "1X2",
        "market": "Full Time",
        "profit_percentage": 4.15,
        "total_stake": 1000,
        "home_bookmaker": {"id": 3, "name": "Pinnacle", "is_active": True},
        "home_odds": 2.45,
        "home_stake": 408,
        "draw_bookmaker": {"id": 1, "name": "Bet365", "is_active": True},
        "draw_odds": 3.25,
        "draw_stake": 307,
        "away_bookmaker": {"id": 6, "name": "Betway", "is_active": True},
        "away_odds": 3.60,
        "away_stake": 285,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(hours=18)).isoformat()
    },
    {
        "id": 6,
        "match": ADDITIONAL_MATCHES[3],
        "bet_type": "over_under",
        "market": "2.5",
        "profit_percentage": 0.85,
        "total_stake": 1000,
        "home_bookmaker": {"id": 4, "name": "Betfair", "is_active": True},
        "home_odds": 1.92,
        "home_stake": 521,
        "draw_bookmaker": None,
        "draw_odds": None,
        "draw_stake": None,
        "away_bookmaker": {"id": 2, "name": "William Hill", "is_active": True},
        "away_odds": 1.88,
        "away_stake": 479,
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(days=1, hours=2)).isoformat()
    }
]

DEMO_LEAGUES = [
    {"id": 1, "name": "英超", "country": "英国"},
    {"id": 2, "name": "西甲", "country": "西班牙"},
    {"id": 3, "name": "德甲", "country": "德国"},
    {"id": 4, "name": "意甲", "country": "意大利"},
    {"id": 5, "name": "法甲", "country": "法国"}
]

DEMO_BOOKMAKERS = [
    {"id": 1, "name": "Bet365", "is_active": True},
    {"id": 2, "name": "William Hill", "is_active": True},
    {"id": 3, "name": "Pinnacle", "is_active": True},
    {"id": 4, "name": "Betfair", "is_active": True},
    {"id": 5, "name": "Unibet", "is_active": True},
    {"id": 6, "name": "Betway", "is_active": True},
    {"id": 7, "name": "888sport", "is_active": True},
    {"id": 8, "name": "Ladbrokes", "is_active": True},
    {"id": 9, "name": "Coral", "is_active": True},
    {"id": 10, "name": "Paddy Power", "is_active": True},
    {"id": 11, "name": "SkyBet", "is_active": True},
    {"id": 12, "name": "MarathonBet", "is_active": True},
    {"id": 13, "name": "Bwin", "is_active": True},
    {"id": 14, "name": "10Bet", "is_active": True},
    {"id": 15, "name": "Sportingbet", "is_active": True}
]

@app.get("/")
async def root():
    """根路径 - 返回前端页面"""
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    else:
        return {
            "message": "足球博彩赔率对比系统 - 测试版",
            "version": "1.0.0-test",
            "status": "运行中",
            "docs": "/docs",
            "api_base": "/api/v1",
            "note": "这是一个使用演示数据的测试版本"
        }

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "service": "betting-odds-comparison-test"}

@app.get("/api/v1/matches")
async def get_matches():
    """获取比赛列表"""
    return ALL_DEMO_MATCHES

@app.get("/api/v1/matches/{match_id}/odds")
async def get_match_odds(match_id: int):
    """获取比赛赔率对比"""
    match = next((m for m in DEMO_MATCHES if m["id"] == match_id), None)
    if not match:
        return JSONResponse(status_code=404, content={"detail": "比赛不存在"})

    # 演示赔率数据
    odds_data = {
        "match": match,
        "odds_by_bookmaker": [
            {
                "id": 1,
                "bookmaker": {"id": 1, "name": "Bet365", "is_active": True},
                "bet_type": "1X2",
                "market": "Full Time",
                "home_odds": 2.10,
                "draw_odds": 3.40,
                "away_odds": 4.20,
                "timestamp": datetime.now().isoformat()
            },
            {
                "id": 2,
                "bookmaker": {"id": 2, "name": "William Hill", "is_active": True},
                "bet_type": "1X2",
                "market": "Full Time",
                "home_odds": 2.05,
                "draw_odds": 3.50,
                "away_odds": 4.10,
                "timestamp": datetime.now().isoformat()
            }
        ],
        "best_odds": {
            "best_home": ("Bet365", 2.10),
            "best_draw": ("William Hill", 3.50),
            "best_away": ("Bet365", 4.20),
            "avg_home": 2.075,
            "avg_draw": 3.45,
            "avg_away": 4.15
        },
        "arbitrage_opportunities": [opp for opp in DEMO_ARBITRAGE_OPPORTUNITIES if opp["match"]["id"] == match_id]
    }

    return odds_data

@app.get("/api/v1/arbitrage-opportunities")
async def get_arbitrage_opportunities(min_profit: float = 0.5):
    """获取套利机会列表"""
    filtered_opportunities = [
        opp for opp in DEMO_ARBITRAGE_OPPORTUNITIES
        if opp["profit_percentage"] >= min_profit
    ]
    return filtered_opportunities

@app.get("/api/v1/leagues")
async def get_leagues():
    """获取联赛列表"""
    return DEMO_LEAGUES

@app.get("/api/v1/multi-site-comparison")
async def get_multi_site_comparison(match_id: int = 1):
    """获取多网站赔率详细对比"""

    # 选择一场比赛进行详细对比
    match = ALL_DEMO_MATCHES[0] if match_id == 1 else ALL_DEMO_MATCHES[min(match_id-1, len(ALL_DEMO_MATCHES)-1)]

    # 生成15个博彩网站的详细赔率数据
    import random
    random.seed(42)  # 固定种子确保数据一致

    multi_site_odds = []
    base_home_odds = 2.10
    base_draw_odds = 3.40
    base_away_odds = 4.20

    for i, bookmaker in enumerate(DEMO_BOOKMAKERS):
        # 为每个博彩公司生成略有差异的赔率
        variation = random.uniform(-0.15, 0.15)
        home_odds = round(base_home_odds + variation + (i * 0.01), 2)
        draw_odds = round(base_draw_odds + random.uniform(-0.20, 0.25), 2)
        away_odds = round(base_away_odds + random.uniform(-0.30, 0.35), 2)

        # 计算博彩公司的抽水率
        margin = round((1/home_odds + 1/draw_odds + 1/away_odds - 1) * 100, 2)

        odds_data = {
            "bookmaker": bookmaker,
            "odds": {
                "1X2": {
                    "home": home_odds,
                    "draw": draw_odds,
                    "away": away_odds,
                    "margin": margin
                },
                "over_under_2_5": {
                    "over": round(1.85 + random.uniform(-0.15, 0.15), 2),
                    "under": round(1.95 + random.uniform(-0.15, 0.15), 2)
                },
                "asian_handicap_0": {
                    "home": round(1.90 + random.uniform(-0.10, 0.10), 2),
                    "away": round(1.90 + random.uniform(-0.10, 0.10), 2)
                }
            },
            "last_update": datetime.now().isoformat(),
            "is_best_home": False,
            "is_best_draw": False,
            "is_best_away": False,
            "rank_by_margin": 0
        }

        multi_site_odds.append(odds_data)

    # 标记最佳赔率
    home_odds_list = [(i, data["odds"]["1X2"]["home"]) for i, data in enumerate(multi_site_odds)]
    draw_odds_list = [(i, data["odds"]["1X2"]["draw"]) for i, data in enumerate(multi_site_odds)]
    away_odds_list = [(i, data["odds"]["1X2"]["away"]) for i, data in enumerate(multi_site_odds)]

    best_home_idx = max(home_odds_list, key=lambda x: x[1])[0]
    best_draw_idx = max(draw_odds_list, key=lambda x: x[1])[0]
    best_away_idx = max(away_odds_list, key=lambda x: x[1])[0]

    multi_site_odds[best_home_idx]["is_best_home"] = True
    multi_site_odds[best_draw_idx]["is_best_draw"] = True
    multi_site_odds[best_away_idx]["is_best_away"] = True

    # 按抽水率排序
    multi_site_odds.sort(key=lambda x: x["odds"]["1X2"]["margin"])
    for i, data in enumerate(multi_site_odds):
        data["rank_by_margin"] = i + 1

    # 计算统计数据
    all_home_odds = [data["odds"]["1X2"]["home"] for data in multi_site_odds]
    all_draw_odds = [data["odds"]["1X2"]["draw"] for data in multi_site_odds]
    all_away_odds = [data["odds"]["1X2"]["away"] for data in multi_site_odds]
    all_margins = [data["odds"]["1X2"]["margin"] for data in multi_site_odds]

    statistics = {
        "total_bookmakers": len(multi_site_odds),
        "home_odds": {
            "min": min(all_home_odds),
            "max": max(all_home_odds),
            "avg": round(sum(all_home_odds) / len(all_home_odds), 2),
            "spread": round(max(all_home_odds) - min(all_home_odds), 2)
        },
        "draw_odds": {
            "min": min(all_draw_odds),
            "max": max(all_draw_odds),
            "avg": round(sum(all_draw_odds) / len(all_draw_odds), 2),
            "spread": round(max(all_draw_odds) - min(all_draw_odds), 2)
        },
        "away_odds": {
            "min": min(all_away_odds),
            "max": max(all_away_odds),
            "avg": round(sum(all_away_odds) / len(all_away_odds), 2),
            "spread": round(max(all_away_odds) - min(all_away_odds), 2)
        },
        "margins": {
            "min": min(all_margins),
            "max": max(all_margins),
            "avg": round(sum(all_margins) / len(all_margins), 2)
        }
    }

    # 寻找最佳套利组合
    best_combination = {
        "home_bookmaker": multi_site_odds[best_home_idx]["bookmaker"]["name"],
        "home_odds": multi_site_odds[best_home_idx]["odds"]["1X2"]["home"],
        "draw_bookmaker": multi_site_odds[best_draw_idx]["bookmaker"]["name"],
        "draw_odds": multi_site_odds[best_draw_idx]["odds"]["1X2"]["draw"],
        "away_bookmaker": multi_site_odds[best_away_idx]["bookmaker"]["name"],
        "away_odds": multi_site_odds[best_away_idx]["odds"]["1X2"]["away"],
    }

    # 计算套利信息
    total_prob = (1/best_combination["home_odds"] +
                 1/best_combination["draw_odds"] +
                 1/best_combination["away_odds"])

    arbitrage_info = {
        "exists": total_prob < 1.0,
        "profit_percentage": round((1 - total_prob) * 100, 2) if total_prob < 1.0 else 0,
        "total_probability": round(total_prob, 4),
        "recommended_stakes": {}
    }

    if arbitrage_info["exists"]:
        total_stake = 1000
        arbitrage_info["recommended_stakes"] = {
            "total": total_stake,
            "home": round((1/best_combination["home_odds"]) / total_prob * total_stake, 2),
            "draw": round((1/best_combination["draw_odds"]) / total_prob * total_stake, 2),
            "away": round((1/best_combination["away_odds"]) / total_prob * total_stake, 2)
        }

    return {
        "match": match,
        "comparison_data": multi_site_odds,
        "statistics": statistics,
        "best_combination": best_combination,
        "arbitrage_info": arbitrage_info,
        "generated_at": datetime.now().isoformat()
    }

@app.get("/api/v1/bookmaker-rankings")
async def get_bookmaker_rankings():
    """获取博彩公司排名和评价"""

    rankings = []

    for i, bookmaker in enumerate(DEMO_BOOKMAKERS):
        # 模拟不同的评分数据
        import random
        random.seed(bookmaker["id"])

        ranking_data = {
            "bookmaker": bookmaker,
            "rank": i + 1,
            "overall_rating": round(random.uniform(3.5, 4.8), 1),
            "odds_quality": round(random.uniform(3.0, 5.0), 1),
            "payout_speed": round(random.uniform(3.5, 5.0), 1),
            "user_interface": round(random.uniform(3.0, 4.8), 1),
            "customer_support": round(random.uniform(3.2, 4.9), 1),
            "license": ["英国博彩委员会", "马耳他博彩管理局", "直布罗陀", "库拉索"][random.randint(0, 3)],
            "established_year": random.randint(1998, 2015),
            "avg_margin": round(random.uniform(2.5, 7.5), 1),
            "specialties": random.sample(["足球", "篮球", "网球", "赛马", "电竞", "真人娱乐"], random.randint(2, 4)),
            "min_deposit": random.choice([10, 20, 50, 100]),
            "max_payout": random.choice([500000, 1000000, 2000000, 5000000]),
            "mobile_app": random.choice([True, True, True, False]),  # 大多数都有
            "live_streaming": random.choice([True, False]),
            "cash_out": random.choice([True, True, False])  # 大多数都有
        }

        rankings.append(ranking_data)

    # 按综合评分排序
    rankings.sort(key=lambda x: x["overall_rating"], reverse=True)

    # 重新分配排名
    for i, ranking in enumerate(rankings):
        ranking["rank"] = i + 1

    return {
        "rankings": rankings,
        "total_bookmakers": len(rankings),
        "avg_rating": round(sum(r["overall_rating"] for r in rankings) / len(rankings), 2),
        "top_3": rankings[:3],
        "criteria": [
            "综合评分",
            "赔率质量",
            "出款速度",
            "用户界面",
            "客户支持"
        ],
        "last_updated": datetime.now().isoformat()
    }

@app.get("/api/v1/bookmakers")
async def get_bookmakers():
    """获取博彩公司列表"""
    return DEMO_BOOKMAKERS

@app.get("/api/v1/bookmaker-profile/{bookmaker_id}")
async def get_bookmaker_profile(bookmaker_id: int):
    """获取特定博彩公司的详细资料"""

    # 查找对应的博彩公司
    bookmaker = next((bm for bm in DEMO_BOOKMAKERS if bm["id"] == bookmaker_id), None)
    if not bookmaker:
        raise HTTPException(status_code=404, detail="博彩公司不存在")

    import random
    random.seed(bookmaker_id)

    # 生成详细的公司资料
    profile = {
        "basic_info": {
            "id": bookmaker["id"],
            "name": bookmaker["name"],
            "full_name": f"{bookmaker['name']} Sports Limited",
            "established_year": random.randint(1998, 2018),
            "headquarters": random.choice(["伦敦, 英国", "马耳他", "直布罗陀", "库拉索"]),
            "website": f"https://www.{bookmaker['name'].lower().replace(' ', '')}.com",
            "is_active": bookmaker["is_active"],
            "logo_url": f"/static/logos/{bookmaker['name'].lower().replace(' ', '')}.png"
        },

        "licensing": {
            "primary_license": random.choice([
                {"authority": "英国博彩委员会", "license_number": f"UK-{random.randint(10000, 99999)}", "issued_date": "2018-03-15"},
                {"authority": "马耳他博彩管理局", "license_number": f"MGA/{random.randint(100, 999)}/2019", "issued_date": "2019-05-20"},
                {"authority": "直布罗陀博彩委员会", "license_number": f"GIB-{random.randint(100, 999)}", "issued_date": "2020-01-10"},
                {"authority": "库拉索政府", "license_number": f"CUR-{random.randint(1000, 9999)}", "issued_date": "2017-08-30"}
            ]),
            "additional_licenses": [
                {"authority": "爱尔兰税务局", "status": "有效"},
                {"authority": "意大利ADM", "status": "有效"}
            ] if random.choice([True, False]) else []
        },

        "ratings": {
            "overall_rating": round(random.uniform(3.5, 4.8), 1),
            "detailed_ratings": {
                "odds_quality": {
                    "score": round(random.uniform(3.0, 5.0), 1),
                    "description": "赔率竞争力和市场覆盖度"
                },
                "payout_speed": {
                    "score": round(random.uniform(3.5, 5.0), 1),
                    "description": "提款处理速度和可靠性"
                },
                "user_interface": {
                    "score": round(random.uniform(3.0, 4.8), 1),
                    "description": "网站设计和易用性"
                },
                "customer_support": {
                    "score": round(random.uniform(3.2, 4.9), 1),
                    "description": "客服响应速度和专业性"
                },
                "security": {
                    "score": round(random.uniform(4.0, 5.0), 1),
                    "description": "数据安全和资金保护"
                }
            },
            "user_reviews": {
                "total_reviews": random.randint(1500, 8000),
                "positive_percentage": random.randint(65, 88),
                "recent_reviews": [
                    {
                        "user": "足球迷123",
                        "rating": random.randint(3, 5),
                        "comment": "赔率不错，出款速度也挺快的，但是客服有时候响应较慢。",
                        "date": "2024-01-15"
                    },
                    {
                        "user": "投注达人",
                        "rating": random.randint(4, 5),
                        "comment": "界面简洁，操作方便，比赛覆盖面广，推荐使用。",
                        "date": "2024-01-12"
                    },
                    {
                        "user": "老铁666",
                        "rating": random.randint(2, 4),
                        "comment": "整体还行，但是有些冷门比赛的赔率更新不够及时。",
                        "date": "2024-01-08"
                    }
                ]
            }
        },

        "services": {
            "sports_coverage": random.sample([
                "足球", "篮球", "网球", "棒球", "冰球",
                "美式足球", "高尔夫", "拳击", "赛马", "电竞",
                "乒乓球", "羽毛球", "排球", "橄榄球"
            ], random.randint(8, 12)),

            "betting_markets": random.sample([
                "胜负盘 (1X2)", "让球盘", "大小球", "角球数",
                "黄牌数", "首个进球", "半场/全场", "正确比分",
                "进球数", "球员表现", "组合投注", "串关"
            ], random.randint(6, 10)),

            "special_features": {
                "live_betting": random.choice([True, True, False]),
                "live_streaming": random.choice([True, False]),
                "cash_out": random.choice([True, True, False]),
                "mobile_app": random.choice([True, True, True, False]),
                "virtual_sports": random.choice([True, False])
            }
        },

        "financial": {
            "min_deposit": random.choice([10, 20, 50, 100]),
            "max_payout": random.choice([500000, 1000000, 2000000, 5000000]),
            "avg_margin": round(random.uniform(2.5, 7.5), 1),
            "supported_currencies": random.sample(["USD", "EUR", "GBP", "CNY", "JPY", "AUD"], random.randint(3, 5)),
            "payment_methods": random.sample([
                "信用卡", "借记卡", "银行转账", "电子钱包",
                "加密货币", "预付卡", "移动支付"
            ], random.randint(4, 6))
        },

        "customer_support": {
            "support_channels": random.sample([
                "在线聊天", "邮件支持", "电话支持",
                "社交媒体", "FAQ", "视频教程"
            ], random.randint(3, 5)),
            "support_hours": random.choice([
                "24/7 全天候支持",
                "周一至周日 8:00-24:00",
                "周一至周五 9:00-21:00，周末 10:00-18:00"
            ]),
            "languages": random.sample([
                "英语", "中文", "西班牙语", "法语",
                "德语", "意大利语", "葡萄牙语", "俄语"
            ], random.randint(3, 6))
        },

        "pros_cons": {
            "advantages": random.sample([
                "赔率竞争力强", "出款速度快", "界面设计友好",
                "客服专业", "比赛覆盖全面", "移动端体验好",
                "监管严格", "资金安全", "促销活动丰富"
            ], random.randint(4, 6)),

            "disadvantages": random.sample([
                "部分市场赔率偏低", "客服响应有时较慢", "网站偶尔卡顿",
                "提款验证过程繁琐", "某些功能仅限特定地区", "移动端功能不够完善"
            ], random.randint(2, 4))
        },

        "security": {
            "ssl_encryption": "256位SSL加密",
            "data_protection": "符合GDPR标准",
            "responsible_gambling": [
                "存款限额", "投注限额", "时间限制",
                "自我排除", "冷静期", "成瘾帮助链接"
            ],
            "account_verification": "KYC验证要求",
            "fund_security": "客户资金隔离保管"
        },

        "last_updated": datetime.now().isoformat()
    }

    return profile

@app.get("/api/v1/search-legal-bookmakers")
async def search_legal_bookmakers(sport: str = "football"):
    """搜索合法的博彩网站"""
    if not HAS_SCRAPERS:
        return {
            "message": "数据收集器未启用，返回演示数据",
            "legal_bookmakers": DEMO_BOOKMAKERS
        }

    try:
        finder = LegalBookmakerFinder()
        legal_sites = finder.search_legal_bookmakers(sport)

        return {
            "sport": sport,
            "legal_bookmakers": legal_sites,
            "total_found": len(legal_sites),
            "sources": ["UK Gambling Commission", "Malta Gaming Authority", "Known Legal Sites"],
            "disclaimer": "仅包含有合法执照的博彩网站"
        }

    except Exception as e:
        return {
            "error": f"搜索失败: {str(e)}",
            "legal_bookmakers": DEMO_BOOKMAKERS
        }

@app.get("/api/v1/verify-bookmaker/{domain}")
async def verify_bookmaker_legality(domain: str):
    """验证博彩网站的合法性"""
    if not HAS_SCRAPERS:
        return {
            "domain": domain,
            "message": "验证功能未启用",
            "is_legal": domain in ["bet365.com", "williamhill.com", "pinnacle.com"]
        }

    try:
        finder = LegalBookmakerFinder()
        verification = finder.verify_site_legality(domain)

        return {
            "verification_result": verification,
            "recommendations": [
                "仅使用有合法执照的博彩网站",
                "确认网站在您所在司法管辖区的合法性",
                "查看网站的责任博彩政策"
            ]
        }

    except Exception as e:
        return {
            "error": f"验证失败: {str(e)}",
            "domain": domain
        }

@app.get("/api/v1/aggregate-odds/{home_team}/{away_team}")
async def aggregate_match_odds(home_team: str, away_team: str):
    """聚合特定比赛的赔率数据"""
    if not HAS_SCRAPERS:
        # 返回演示聚合数据
        return {
            "match": {
                "home_team": home_team,
                "away_team": away_team,
                "sources_checked": 3,
                "data_sources": [
                    {"source": "demo_api", "status": "success", "bookmakers_count": 3},
                    {"source": "demo_feed", "status": "success", "bookmakers_count": 2}
                ]
            },
            "odds_by_bookmaker": {
                "Bet365": [{"odds": {"h2h": {"home": 2.10, "draw": 3.40, "away": 4.20}}}],
                "William Hill": [{"odds": {"h2h": {"home": 2.05, "draw": 3.50, "away": 4.10}}}],
                "Pinnacle": [{"odds": {"h2h": {"home": 2.12, "draw": 3.45, "away": 4.25}}}]
            },
            "best_odds": {
                "home": {"value": 2.12, "bookmaker": "Pinnacle"},
                "draw": {"value": 3.50, "bookmaker": "William Hill"},
                "away": {"value": 4.25, "bookmaker": "Pinnacle"}
            },
            "arbitrage_opportunity": {
                "exists": True,
                "profit_percentage": 1.85,
                "explanation": "基于最佳赔率组合计算出的套利机会"
            },
            "message": "这是演示数据，实际使用需要配置API密钥"
        }

    try:
        aggregator = OddsAggregator()
        odds_data = aggregator.aggregate_odds_for_match(home_team, away_team)

        # 计算是否存在套利机会
        best_odds = odds_data.get('best_odds', {})
        if all(k in best_odds for k in ['home', 'draw', 'away']):
            home_odds = best_odds['home'].get('value', 0)
            draw_odds = best_odds['draw'].get('value', 0)
            away_odds = best_odds['away'].get('value', 0)

            if home_odds > 0 and draw_odds > 0 and away_odds > 0:
                total_prob = (1/home_odds) + (1/draw_odds) + (1/away_odds)
                if total_prob < 1.0:
                    profit_percentage = (1 - total_prob) * 100
                    odds_data['arbitrage_opportunity'] = {
                        'exists': True,
                        'profit_percentage': round(profit_percentage, 2),
                        'total_probability': round(total_prob, 4),
                        'recommended_stakes': {
                            'total': 1000,
                            'home': round((1/home_odds) / total_prob * 1000, 2),
                            'draw': round((1/draw_odds) / total_prob * 1000, 2),
                            'away': round((1/away_odds) / total_prob * 1000, 2)
                        }
                    }
                else:
                    odds_data['arbitrage_opportunity'] = {
                        'exists': False,
                        'profit_percentage': 0,
                        'reason': '总概率大于1，不存在套利机会'
                    }

        return odds_data

    except Exception as e:
        return {
            "error": f"聚合赔率失败: {str(e)}",
            "match": {"home_team": home_team, "away_team": away_team}
        }

@app.get("/api/v1/live-odds-feed")
async def get_live_odds_feed():
    """获取实时赔率数据流"""
    if not HAS_SCRAPERS:
        return {
            "message": "实时数据流演示",
            "feeds": [
                {
                    "source": "The Odds API",
                    "status": "需要API密钥",
                    "description": "提供实时体育博彩赔率数据",
                    "supported_sports": ["足球", "篮球", "网球等"],
                    "update_frequency": "每分钟"
                },
                {
                    "source": "SportRadar",
                    "status": "需要API密钥",
                    "description": "官方体育数据和统计",
                    "supported_sports": ["足球", "篮球等"],
                    "update_frequency": "实时"
                }
            ],
            "demo_matches": DEMO_MATCHES,
            "note": "配置API密钥后可获取实时数据"
        }

    try:
        # 实际实现中，这里会返回实时数据流
        client = OddsAPIClient()
        live_data = client.get_football_odds()

        return {
            "live_feed": {
                "timestamp": datetime.now().isoformat(),
                "matches_count": len(live_data),
                "matches": live_data[:5]  # 返回前5场比赛
            },
            "data_sources": ["The Odds API", "SportRadar"],
            "refresh_interval": "60秒",
            "legal_disclaimer": "数据仅用于信息和教育目的"
        }

    except Exception as e:
        return {
            "error": f"获取实时数据失败: {str(e)}",
            "fallback_data": DEMO_MATCHES
        }

if __name__ == "__main__":
    import uvicorn
    print("🚀 启动足球博彩赔率对比系统测试版...")
    print("📊 使用演示数据，无需数据库")
    print("🌐 访问地址: http://localhost:8000")
    print("📖 API文档: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)