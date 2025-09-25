from celery import Celery
from celery.schedules import crontab
import os
import logging

# Redis URL配置
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')

# 创建Celery应用
celery_app = Celery(
    'betting_system',
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=['app.tasks']
)

# Celery配置
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Asia/Shanghai',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30分钟任务超时
    task_soft_time_limit=20 * 60,  # 20分钟软超时
    worker_prefetch_multiplier=1,
    result_expires=3600,  # 结果保存1小时
)

# 定时任务配置
celery_app.conf.beat_schedule = {
    'scrape-bet365-odds': {
        'task': 'app.tasks.scrape_bookmaker_odds',
        'schedule': crontab(minute='*/15'),  # 每15分钟执行一次
        'args': ('Bet365',)
    },
    'scrape-william-hill-odds': {
        'task': 'app.tasks.scrape_bookmaker_odds',
        'schedule': crontab(minute='*/15'),
        'args': ('William Hill',)
    },
    'find-arbitrage-opportunities': {
        'task': 'app.tasks.find_new_arbitrage_opportunities',
        'schedule': crontab(minute='*/5'),  # 每5分钟检查套利机会
    },
    'cleanup-expired-opportunities': {
        'task': 'app.tasks.cleanup_expired_opportunities',
        'schedule': crontab(minute=0, hour='*/6'),  # 每6小时清理过期机会
    },
    'send-daily-summary': {
        'task': 'app.tasks.send_daily_summary',
        'schedule': crontab(minute=0, hour=9),  # 每天上午9点发送日报
    }
}

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

if __name__ == '__main__':
    celery_app.start()