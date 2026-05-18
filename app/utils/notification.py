import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class NotificationService:
    """通知服务 - 负责发送邮件和其他通知"""

    def __init__(self):
        # 邮件配置 (从环境变量读取)
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.smtp_username = os.getenv('SMTP_USERNAME', '')
        self.smtp_password = os.getenv('SMTP_PASSWORD', '')
        self.from_email = os.getenv('FROM_EMAIL', self.smtp_username)

        # 接收者邮箱列表
        self.notification_emails = os.getenv('NOTIFICATION_EMAILS', '').split(',')
        self.notification_emails = [email.strip() for email in self.notification_emails if email.strip()]

    def send_arbitrage_alert(self, opportunities: List):
        """发送套利机会提醒"""
        if not self.notification_emails or not opportunities:
            return

        try:
            subject = f"🎯 发现 {len(opportunities)} 个高利润套利机会！"

            # 生成邮件内容
            html_content = self._generate_arbitrage_email_content(opportunities)

            self._send_email(
                to_emails=self.notification_emails,
                subject=subject,
                html_content=html_content
            )

            logger.info(f"套利机会提醒已发送给 {len(self.notification_emails)} 个收件人")

        except Exception as e:
            logger.error(f"发送套利机会提醒失败: {str(e)}")

    def send_daily_summary(self, summary_data: dict):
        """发送每日汇总报告"""
        if not self.notification_emails:
            return

        try:
            date_str = summary_data['date']
            subject = f"📊 每日套利报告 - {date_str}"

            # 生成汇总邮件内容
            html_content = self._generate_summary_email_content(summary_data)

            self._send_email(
                to_emails=self.notification_emails,
                subject=subject,
                html_content=html_content
            )

            logger.info(f"每日汇总报告已发送")

        except Exception as e:
            logger.error(f"发送每日汇总失败: {str(e)}")

    def send_system_alert(self, alert_type: str, message: str):
        """发送系统警报"""
        if not self.notification_emails:
            return

        try:
            subject = f"⚠️ 系统警报: {alert_type}"

            html_content = f"""
            <html>
            <body>
                <h2 style="color: #dc3545;">系统警报</h2>
                <p><strong>警报类型:</strong> {alert_type}</p>
                <p><strong>时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p><strong>详情:</strong></p>
                <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #dc3545; margin: 10px 0;">
                    {message}
                </div>
                <p><em>请及时处理此问题。</em></p>
            </body>
            </html>
            """

            self._send_email(
                to_emails=self.notification_emails,
                subject=subject,
                html_content=html_content
            )

            logger.info(f"系统警报已发送: {alert_type}")

        except Exception as e:
            logger.error(f"发送系统警报失败: {str(e)}")

    def _send_email(self, to_emails: List[str], subject: str, html_content: str):
        """发送邮件的通用方法"""
        if not self.smtp_username or not self.smtp_password:
            logger.warning("邮件配置不完整，跳过发送")
            return

        try:
            # 创建邮件消息
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = self.from_email
            msg['To'] = ', '.join(to_emails)

            # 添加HTML内容
            html_part = MIMEText(html_content, 'html', 'utf-8')
            msg.attach(html_part)

            # 发送邮件
            logger.info(f"正在连接到 SMTP 服务器: {self.smtp_server}:{self.smtp_port}")
            with smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30) as server:
                logger.info("启动 TLS 加密...")
                server.starttls()
                logger.info("正在登录...")
                server.login(self.smtp_username, self.smtp_password)
                logger.info(f"正在发送邮件到: {to_emails}")
                server.send_message(msg, to_addrs=to_emails)

            logger.info(f"邮件发送成功: {subject}")

        except Exception as e:
            logger.error(f"发送邮件失败: {str(e)}")
            logger.error(f"SMTP配置: server={self.smtp_server}, port={self.smtp_port}, user={self.smtp_username}")
            raise

    def _generate_arbitrage_email_content(self, opportunities: List) -> str:
        """生成套利机会邮件内容"""
        html = """
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; margin: 0; padding: 20px; }
                .header { background-color: #28a745; color: white; padding: 20px; text-align: center; }
                .opportunity { border: 1px solid #ddd; margin: 15px 0; padding: 15px; border-radius: 5px; }
                .profit { color: #28a745; font-weight: bold; font-size: 18px; }
                .match-info { color: #007bff; font-weight: bold; }
                .bet-details { background-color: #f8f9fa; padding: 10px; margin: 10px 0; border-radius: 3px; }
                .footer { margin-top: 30px; padding: 15px; background-color: #f8f9fa; text-align: center; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎯 套利机会提醒</h1>
                <p>发现高利润套利机会，请及时关注！</p>
            </div>
        """

        for opp in opportunities:
            match = opp.match
            html += f"""
            <div class="opportunity">
                <div class="match-info">
                    ⚽ {match.home_team.name} vs {match.away_team.name}
                </div>
                <p><strong>联赛:</strong> {match.league.name}</p>
                <p><strong>比赛时间:</strong> {match.match_time.strftime('%Y-%m-%d %H:%M')}</p>
                <p><strong>投注类型:</strong> {opp.bet_type} {opp.market or ''}</p>
                <p class="profit">💰 利润率: {opp.profit_percentage:.2f}%</p>

                <div class="bet-details">
                    <h4>投注方案 (总投注额: ¥{opp.total_stake:,.0f}):</h4>
            """

            if opp.home_bookmaker and opp.home_stake:
                html += f"""
                    <p>• {opp.home_bookmaker.name}: 赔率 {opp.home_odds:.2f} - 投注 ¥{opp.home_stake:,.0f}</p>
                """

            if opp.draw_bookmaker and opp.draw_stake:
                html += f"""
                    <p>• {opp.draw_bookmaker.name}: 赔率 {opp.draw_odds:.2f} - 投注 ¥{opp.draw_stake:,.0f}</p>
                """

            if opp.away_bookmaker and opp.away_stake:
                html += f"""
                    <p>• {opp.away_bookmaker.name}: 赔率 {opp.away_odds:.2f} - 投注 ¥{opp.away_stake:,.0f}</p>
                """

            expected_profit = min([
                opp.home_stake * opp.home_odds if opp.home_stake and opp.home_odds else float('inf'),
                opp.draw_stake * opp.draw_odds if opp.draw_stake and opp.draw_odds else float('inf'),
                opp.away_stake * opp.away_odds if opp.away_stake and opp.away_odds else float('inf')
            ]) - opp.total_stake

            html += f"""
                    <p><strong>预期利润:</strong> ¥{expected_profit:.0f}</p>
                </div>
            </div>
            """

        html += """
            <div class="footer">
                <p>⏰ 请尽快采取行动，赔率可能随时变化。</p>
                <p><em>此邮件由足球博彩赔率对比系统自动发送</em></p>
            </div>
        </body>
        </html>
        """

        return html

    def _generate_summary_email_content(self, summary_data: dict) -> str:
        """生成每日汇总邮件内容"""
        date_str = summary_data['date']
        total_opportunities = summary_data['total_opportunities']
        avg_profit = summary_data['avg_profit_percentage']
        best_opportunity = summary_data['best_opportunity']
        odds_updates = summary_data['odds_updates']
        high_profit_count = summary_data['high_profit_count']

        html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 0; padding: 20px; }}
                .header {{ background-color: #007bff; color: white; padding: 20px; text-align: center; }}
                .stats {{ display: flex; flex-wrap: wrap; margin: 20px 0; }}
                .stat-card {{ flex: 1; min-width: 200px; margin: 10px; padding: 15px; background-color: #f8f9fa; border-radius: 5px; text-align: center; }}
                .stat-number {{ font-size: 24px; font-weight: bold; color: #007bff; }}
                .best-opportunity {{ background-color: #d4edda; padding: 15px; margin: 15px 0; border-radius: 5px; border-left: 4px solid #28a745; }}
                .footer {{ margin-top: 30px; padding: 15px; background-color: #f8f9fa; text-align: center; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>📊 每日套利报告</h1>
                <h2>{date_str}</h2>
            </div>

            <div class="stats">
                <div class="stat-card">
                    <div class="stat-number">{total_opportunities}</div>
                    <p>套利机会总数</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{high_profit_count}</div>
                    <p>高利润机会 (≥2%)</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{avg_profit:.2f}%</div>
                    <p>平均利润率</p>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{odds_updates:,}</div>
                    <p>赔率更新次数</p>
                </div>
            </div>
        """

        if best_opportunity['match']:
            html += f"""
            <div class="best-opportunity">
                <h3>🏆 最佳套利机会</h3>
                <p><strong>比赛:</strong> {best_opportunity['match']}</p>
                <p><strong>利润率:</strong> {best_opportunity['profit_percentage']:.2f}%</p>
            </div>
            """

        html += f"""
            <div class="footer">
                <p>📈 系统运行正常，持续监控中...</p>
                <p><em>此报告由足球博彩赔率对比系统自动生成</em></p>
                <p><small>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</small></p>
            </div>
        </body>
        </html>
        """

        return html