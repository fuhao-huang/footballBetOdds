from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta

from ..models.database import get_db, Match, Team, League, Bookmaker, Odds, ArbitrageOpportunity
from ..core.arbitrage_calculator import ArbitrageCalculator
from pydantic import BaseModel

router = APIRouter()

# Pydantic 模型用于API响应
class TeamResponse(BaseModel):
    id: int
    name: str
    country: Optional[str]

class LeagueResponse(BaseModel):
    id: int
    name: str
    country: Optional[str]

class BookmakerResponse(BaseModel):
    id: int
    name: str
    is_active: bool

class MatchResponse(BaseModel):
    id: int
    home_team: TeamResponse
    away_team: TeamResponse
    league: LeagueResponse
    match_time: datetime
    status: str

class OddsResponse(BaseModel):
    id: int
    bookmaker: BookmakerResponse
    bet_type: str
    market: Optional[str]
    home_odds: Optional[float]
    draw_odds: Optional[float]
    away_odds: Optional[float]
    timestamp: datetime

class ArbitrageOpportunityResponse(BaseModel):
    id: int
    match: MatchResponse
    bet_type: str
    market: Optional[str]
    profit_percentage: float
    total_stake: float
    home_bookmaker: Optional[BookmakerResponse]
    home_odds: Optional[float]
    home_stake: Optional[float]
    draw_bookmaker: Optional[BookmakerResponse]
    draw_odds: Optional[float]
    draw_stake: Optional[float]
    away_bookmaker: Optional[BookmakerResponse]
    away_odds: Optional[float]
    away_stake: Optional[float]
    created_at: datetime
    expires_at: Optional[datetime]

class OddsComparisonResponse(BaseModel):
    match: MatchResponse
    odds_by_bookmaker: List[OddsResponse]
    best_odds: dict
    arbitrage_opportunities: List[ArbitrageOpportunityResponse]

@router.get("/matches", response_model=List[MatchResponse])
async def get_matches(
    league_id: Optional[int] = Query(None, description="联赛ID过滤"),
    days_ahead: int = Query(7, description="未来多少天的比赛"),
    db: Session = Depends(get_db)
):
    """获取比赛列表"""
    query = db.query(Match).filter(
        Match.match_time > datetime.now(),
        Match.match_time < datetime.now() + timedelta(days=days_ahead)
    )

    if league_id:
        query = query.filter(Match.league_id == league_id)

    matches = query.order_by(Match.match_time).all()

    return [
        MatchResponse(
            id=match.id,
            home_team=TeamResponse(
                id=match.home_team.id,
                name=match.home_team.name,
                country=match.home_team.country
            ),
            away_team=TeamResponse(
                id=match.away_team.id,
                name=match.away_team.name,
                country=match.away_team.country
            ),
            league=LeagueResponse(
                id=match.league.id,
                name=match.league.name,
                country=match.league.country
            ),
            match_time=match.match_time,
            status=match.status
        )
        for match in matches
    ]

@router.get("/matches/{match_id}/odds", response_model=OddsComparisonResponse)
async def get_match_odds_comparison(
    match_id: int,
    bet_type: Optional[str] = Query(None, description="投注类型过滤 (1X2, over_under)"),
    db: Session = Depends(get_db)
):
    """获取特定比赛的赔率对比"""

    # 获取比赛信息
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="比赛不存在")

    # 获取该比赛的赔率
    odds_query = db.query(Odds).filter(Odds.match_id == match_id)
    if bet_type:
        odds_query = odds_query.filter(Odds.bet_type == bet_type)

    odds_list = odds_query.all()

    # 获取套利机会
    arbitrage_query = db.query(ArbitrageOpportunity).filter(
        ArbitrageOpportunity.match_id == match_id,
        ArbitrageOpportunity.is_active == True
    )
    if bet_type:
        arbitrage_query = arbitrage_query.filter(ArbitrageOpportunity.bet_type == bet_type)

    arbitrage_opportunities = arbitrage_query.all()

    # 计算最佳赔率
    calculator = ArbitrageCalculator()
    odds_data = []
    for odds in odds_list:
        bookmaker = db.query(Bookmaker).filter(Bookmaker.id == odds.bookmaker_id).first()
        odds_data.append({
            'bookmaker': bookmaker.name if bookmaker else 'Unknown',
            'home_odds': odds.home_odds,
            'draw_odds': odds.draw_odds,
            'away_odds': odds.away_odds
        })

    best_odds = calculator.get_best_odds_comparison(odds_data)

    return OddsComparisonResponse(
        match=MatchResponse(
            id=match.id,
            home_team=TeamResponse(
                id=match.home_team.id,
                name=match.home_team.name,
                country=match.home_team.country
            ),
            away_team=TeamResponse(
                id=match.away_team.id,
                name=match.away_team.name,
                country=match.away_team.country
            ),
            league=LeagueResponse(
                id=match.league.id,
                name=match.league.name,
                country=match.league.country
            ),
            match_time=match.match_time,
            status=match.status
        ),
        odds_by_bookmaker=[
            OddsResponse(
                id=odds.id,
                bookmaker=BookmakerResponse(
                    id=odds.bookmaker.id,
                    name=odds.bookmaker.name,
                    is_active=odds.bookmaker.is_active
                ),
                bet_type=odds.bet_type,
                market=odds.market,
                home_odds=odds.home_odds,
                draw_odds=odds.draw_odds,
                away_odds=odds.away_odds,
                timestamp=odds.timestamp
            )
            for odds in odds_list
        ],
        best_odds=best_odds,
        arbitrage_opportunities=[
            ArbitrageOpportunityResponse(
                id=opp.id,
                match=MatchResponse(
                    id=match.id,
                    home_team=TeamResponse(
                        id=match.home_team.id,
                        name=match.home_team.name,
                        country=match.home_team.country
                    ),
                    away_team=TeamResponse(
                        id=match.away_team.id,
                        name=match.away_team.name,
                        country=match.away_team.country
                    ),
                    league=LeagueResponse(
                        id=match.league.id,
                        name=match.league.name,
                        country=match.league.country
                    ),
                    match_time=match.match_time,
                    status=match.status
                ),
                bet_type=opp.bet_type,
                market=opp.market,
                profit_percentage=opp.profit_percentage,
                total_stake=opp.total_stake,
                home_bookmaker=BookmakerResponse(
                    id=opp.home_bookmaker.id,
                    name=opp.home_bookmaker.name,
                    is_active=opp.home_bookmaker.is_active
                ) if opp.home_bookmaker else None,
                home_odds=opp.home_odds,
                home_stake=opp.home_stake,
                draw_bookmaker=BookmakerResponse(
                    id=opp.draw_bookmaker.id,
                    name=opp.draw_bookmaker.name,
                    is_active=opp.draw_bookmaker.is_active
                ) if opp.draw_bookmaker else None,
                draw_odds=opp.draw_odds,
                draw_stake=opp.draw_stake,
                away_bookmaker=BookmakerResponse(
                    id=opp.away_bookmaker.id,
                    name=opp.away_bookmaker.name,
                    is_active=opp.away_bookmaker.is_active
                ) if opp.away_bookmaker else None,
                away_odds=opp.away_odds,
                away_stake=opp.away_stake,
                created_at=opp.created_at,
                expires_at=opp.expires_at
            )
            for opp in arbitrage_opportunities
        ]
    )

@router.get("/arbitrage-opportunities", response_model=List[ArbitrageOpportunityResponse])
async def get_arbitrage_opportunities(
    min_profit: float = Query(0.5, description="最小利润率 (%)"),
    days_ahead: int = Query(7, description="未来多少天内的机会"),
    db: Session = Depends(get_db)
):
    """获取套利机会列表"""

    opportunities = db.query(ArbitrageOpportunity).join(Match).filter(
        ArbitrageOpportunity.is_active == True,
        ArbitrageOpportunity.profit_percentage >= min_profit,
        Match.match_time > datetime.now(),
        Match.match_time < datetime.now() + timedelta(days=days_ahead)
    ).order_by(ArbitrageOpportunity.profit_percentage.desc()).all()

    return [
        ArbitrageOpportunityResponse(
            id=opp.id,
            match=MatchResponse(
                id=opp.match.id,
                home_team=TeamResponse(
                    id=opp.match.home_team.id,
                    name=opp.match.home_team.name,
                    country=opp.match.home_team.country
                ),
                away_team=TeamResponse(
                    id=opp.match.away_team.id,
                    name=opp.match.away_team.name,
                    country=opp.match.away_team.country
                ),
                league=LeagueResponse(
                    id=opp.match.league.id,
                    name=opp.match.league.name,
                    country=opp.match.league.country
                ),
                match_time=opp.match.match_time,
                status=opp.match.status
            ),
            bet_type=opp.bet_type,
            market=opp.market,
            profit_percentage=opp.profit_percentage,
            total_stake=opp.total_stake,
            home_bookmaker=BookmakerResponse(
                id=opp.home_bookmaker.id,
                name=opp.home_bookmaker.name,
                is_active=opp.home_bookmaker.is_active
            ) if opp.home_bookmaker else None,
            home_odds=opp.home_odds,
            home_stake=opp.home_stake,
            draw_bookmaker=BookmakerResponse(
                id=opp.draw_bookmaker.id,
                name=opp.draw_bookmaker.name,
                is_active=opp.draw_bookmaker.is_active
            ) if opp.draw_bookmaker else None,
            draw_odds=opp.draw_odds,
            draw_stake=opp.draw_stake,
            away_bookmaker=BookmakerResponse(
                id=opp.away_bookmaker.id,
                name=opp.away_bookmaker.name,
                is_active=opp.away_bookmaker.is_active
            ) if opp.away_bookmaker else None,
            away_odds=opp.away_odds,
            away_stake=opp.away_stake,
            created_at=opp.created_at,
            expires_at=opp.expires_at
        )
        for opp in opportunities
    ]

@router.get("/leagues", response_model=List[LeagueResponse])
async def get_leagues(db: Session = Depends(get_db)):
    """获取联赛列表"""
    leagues = db.query(League).all()

    return [
        LeagueResponse(
            id=league.id,
            name=league.name,
            country=league.country
        )
        for league in leagues
    ]

@router.get("/bookmakers", response_model=List[BookmakerResponse])
async def get_bookmakers(db: Session = Depends(get_db)):
    """获取博彩公司列表"""
    bookmakers = db.query(Bookmaker).filter(Bookmaker.is_active == True).all()

    return [
        BookmakerResponse(
            id=bookmaker.id,
            name=bookmaker.name,
            is_active=bookmaker.is_active
        )
        for bookmaker in bookmakers
    ]