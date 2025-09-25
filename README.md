# 足球博彩赔率对比系统

一个用于对比不同博彩网站赔率并自动发现套利机会的系统。

## 🎯 核心功能

- **🔍 智能数据收集**: 使用合法API和公开数据源收集赔率信息
- **⚖️ 合法性验证**: 自动验证博彩网站的合法执照和监管状态
- **📊 多源数据聚合**: 整合The Odds API、SportRadar等权威数据源
- **🧮 实时套利计算**: 先进算法识别套利机会并计算最优投注分配
- **🎯 智能监控系统**: 持续监控赔率变化，及时发现新机会
- **📱 可视化界面**: 现代化Web界面展示对比结果和套利机会
- **📧 通知系统**: 自动邮件提醒高利润套利机会
- **🛡️ 安全保障**: 仅使用合法、有监管执照的博彩网站数据

## 🚀 快速开始

### 使用Docker (推荐)

1. **克隆项目并启动**:
   ```bash
   git clone <repository-url>
   cd betting

   # 复制环境配置文件
   cp .env.example .env

   # 启动所有服务
   docker-compose up -d
   ```

2. **访问应用**:
   - Web界面: http://localhost:8000
   - API文档: http://localhost:8000/docs

### 手动安装

1. **安装依赖**:
   ```bash
   pip install -r requirements.txt
   ```

2. **配置数据库**:
   ```bash
   # 启动PostgreSQL和Redis
   # 创建数据库表
   python -c "from app.models.database import create_tables; create_tables()"
   ```

3. **启动服务**:
   ```bash
   # 启动Web服务
   uvicorn app.main:app --host 0.0.0.0 --port 8000

   # 启动Celery工作进程 (新终端)
   celery -A app.celery_app worker --loglevel=info

   # 启动定时任务 (新终端)
   celery -A app.celery_app beat --loglevel=info
   ```

## 📊 系统架构

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Scrapers  │    │   FastAPI API   │    │   React Frontend│
│   (Selenium)    │────│   (Python)      │────│   (JavaScript)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                        │                        │
         ▼                        ▼                        ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│    Celery       │    │  PostgreSQL     │    │     Redis       │
│ (Background)    │    │  (Database)     │    │   (Cache/Queue) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🧮 套利计算原理

系统使用以下公式来识别套利机会:

**三向市场 (胜平负)**:
```
总概率 = 1/主队赔率 + 1/平局赔率 + 1/客队赔率
如果总概率 < 1，则存在套利机会
利润率 = (1 - 总概率) × 100%
```

**投注分配**:
```
主队投注额 = (1/主队赔率) / 总概率 × 总投注额
平局投注额 = (1/平局赔率) / 总概率 × 总投注额
客队投注额 = (1/客队赔率) / 总概率 × 总投注额
```

## 📋 API接口

### 主要端点

- `GET /api/v1/matches` - 获取比赛列表
- `GET /api/v1/matches/{id}/odds` - 获取比赛赔率对比
- `GET /api/v1/arbitrage-opportunities` - 获取套利机会
- `GET /api/v1/leagues` - 获取联赛列表
- `GET /api/v1/bookmakers` - 获取博彩公司列表

### 示例请求

```bash
# 获取套利机会
curl "http://localhost:8000/api/v1/arbitrage-opportunities?min_profit=1.0"

# 获取比赛赔率对比
curl "http://localhost:8000/api/v1/matches/1/odds"
```

## ⚙️ 配置说明

### 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `DATABASE_URL` | PostgreSQL连接字符串 | - |
| `REDIS_URL` | Redis连接字符串 | - |
| `SMTP_USERNAME` | 邮件发送账号 | - |
| `SMTP_PASSWORD` | 邮件密码 | - |
| `NOTIFICATION_EMAILS` | 通知邮箱列表 | - |
| `MIN_PROFIT_THRESHOLD` | 最小利润率阈值 | 0.5 |

### 定时任务配置

- **赔率抓取**: 每15分钟执行一次
- **套利分析**: 每5分钟执行一次
- **数据清理**: 每6小时执行一次
- **每日汇总**: 每天上午9点发送

## 🔄 工作流程

1. **数据抓取**: Celery定时任务抓取各博彩网站的赔率数据
2. **数据处理**: 标准化处理抓取的数据并存入数据库
3. **套利计算**: 分析所有赔率组合，识别套利机会
4. **实时通知**: 发现高利润机会时立即发送邮件通知
5. **界面展示**: Web界面实时显示最新的套利机会

## 📧 通知系统

系统支持以下类型的通知:

- **套利提醒**: 发现高利润套利机会时立即提醒
- **每日汇总**: 每日统计报告
- **系统警报**: 系统异常或错误通知

## 🛡️ 免责声明

**重要提醒**: 此系统仅用于教育和研究目的。

- 博彩有风险，投注需谨慎
- 请遵守当地法律法规
- 理性对待投注，适度娱乐
- 开发者不承担任何投注损失责任

## 🤝 贡献指南

欢迎贡献代码! 请遵循以下步骤:

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交Pull Request

## 🔍 新增功能: 智能数据收集

### 合法数据源整合

系统现在支持从多个合法、权威的数据源收集赔率信息：

#### 🌐 支持的数据源:
- **The Odds API**: 全球领先的体育博彩数据提供商
- **SportRadar**: 官方体育数据和统计信息
- **监管机构数据**: 英国博彩委员会、马耳他博彩管理局等

#### 🆕 新增API端点:

```bash
# 搜索合法博彩网站
GET /api/v1/search-legal-bookmakers?sport=football

# 验证博彩网站合法性
GET /api/v1/verify-bookmaker/bet365.com

# 聚合特定比赛的赔率数据
GET /api/v1/aggregate-odds/曼城/阿森纳

# 获取实时赔率数据流
GET /api/v1/live-odds-feed
```

#### 📚 配置真实数据源:

详细配置说明请查看 [API_SETUP.md](API_SETUP.md)

1. 注册The Odds API账户 (免费500次/月)
2. 配置API密钥到 `.env` 文件
3. 重启应用即可获取真实数据

## 📄 许可证

此项目采用MIT许可证 - 详见 [LICENSE](LICENSE) 文件

## 🆘 支持与问题

如果您遇到问题或有改进建议:

1. 查看 [API配置指南](API_SETUP.md)
2. 查看 [常见问题](docs/FAQ.md)
3. 提交 [Issue](https://github.com/your-repo/betting/issues)
4. 联系开发团队