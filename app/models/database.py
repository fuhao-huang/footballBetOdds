from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://betting_user:betting_pass@localhost:5432/betting_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Bookmaker(Base):
    """博彩网站模型"""
    __tablename__ = "bookmakers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    url = Column(String(500), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())

    odds = relationship("Odds", back_populates="bookmaker")

class League(Base):
    """联赛模型"""
    __tablename__ = "leagues"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    country = Column(String(50))

    matches = relationship("Match", back_populates="league")

class Team(Base):
    """球队模型"""
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    country = Column(String(50))

    home_matches = relationship("Match", foreign_keys="Match.home_team_id", back_populates="home_team")
    away_matches = relationship("Match", foreign_keys="Match.away_team_id", back_populates="away_team")

class Match(Base):
    """比赛模型"""
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    away_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    league_id = Column(Integer, ForeignKey("leagues.id"), nullable=False)
    match_time = Column(DateTime, nullable=False)
    status = Column(String(20), default="scheduled")  # scheduled, live, finished
    created_at = Column(DateTime, server_default=func.now())

    home_team = relationship("Team", foreign_keys=[home_team_id], back_populates="home_matches")
    away_team = relationship("Team", foreign_keys=[away_team_id], back_populates="away_matches")
    league = relationship("League", back_populates="matches")
    odds = relationship("Odds", back_populates="match")

class Odds(Base):
    """赔率模型"""
    __tablename__ = "odds"

    id = Column(Integer, primary_key=True, index=True)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    bookmaker_id = Column(Integer, ForeignKey("bookmakers.id"), nullable=False)
    bet_type = Column(String(50), nullable=False)  # 1X2, over_under, asian_handicap
    market = Column(String(50))  # 例如：2.5 (大小球), -1 (让球)
    home_odds = Column(Float)  # 主队胜/让球主队胜/大球
    draw_odds = Column(Float)  # 平局
    away_odds = Column(Float)  # 客队胜/让球客队胜/小球
    timestamp = Column(DateTime, server_default=func.now())

    match = relationship("Match", back_populates="odds")
    bookmaker = relationship("Bookmaker", back_populates="odds")

class ArbitrageOpportunity(Base):
    """套利机会模型"""
    __tablename__ = "arbitrage_opportunities"

    id = Column(Integer, primary_key=True, index=True)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    bet_type = Column(String(50), nullable=False)
    market = Column(String(50))
    profit_percentage = Column(Float, nullable=False)
    total_stake = Column(Float, default=1000.0)

    # 最优投注分配
    home_bookmaker_id = Column(Integer, ForeignKey("bookmakers.id"))
    home_odds = Column(Float)
    home_stake = Column(Float)

    draw_bookmaker_id = Column(Integer, ForeignKey("bookmakers.id"))
    draw_odds = Column(Float)
    draw_stake = Column(Float)

    away_bookmaker_id = Column(Integer, ForeignKey("bookmakers.id"))
    away_odds = Column(Float)
    away_stake = Column(Float)

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    expires_at = Column(DateTime)

    match = relationship("Match")
    home_bookmaker = relationship("Bookmaker", foreign_keys=[home_bookmaker_id])
    draw_bookmaker = relationship("Bookmaker", foreign_keys=[draw_bookmaker_id])
    away_bookmaker = relationship("Bookmaker", foreign_keys=[away_bookmaker_id])

# 创建所有表
def create_tables():
    Base.metadata.create_all(bind=engine)

# 获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()