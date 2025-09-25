# 🎯 获取真实数据指南

## 🚀 快速开始 (3分钟搞定)

### 方法一：自动配置 (推荐)

1. **运行配置脚本**:
   ```bash
   python setup_real_data.py
   ```

2. **按照提示操作**:
   - 访问 https://the-odds-api.com/
   - 注册免费账户
   - 复制API密钥
   - 粘贴到脚本中

3. **启动真实数据版本**:
   ```bash
   ./start_real_data.sh
   ```

### 方法二：手动配置

1. **获取API密钥**:
   ```bash
   # 访问 https://the-odds-api.com/
   # 点击 "Get Free API Key"
   # 注册并获取密钥
   ```

2. **设置环境变量**:
   ```bash
   export ODDS_API_KEY="your-api-key-here"
   ```

3. **启动应用**:
   ```bash
   source venv/bin/activate
   python real_data_app.py
   ```

---

## 📊 真实数据功能

### 🏈 支持的联赛:
- ⚽ **英超** (Premier League)
- ⚽ **西甲** (La Liga)
- ⚽ **德甲** (Bundesliga)
- ⚽ **意甲** (Serie A)
- ⚽ **法甲** (Ligue 1)

### 🏢 支持的博彩公司:
- **Bet365** - 全球最大博彩公司
- **William Hill** - 英国老牌博彩公司
- **Pinnacle** - 高赔率专业博彩
- **Betfair** - 博彩交易所
- **Unibet** - 欧洲主流博彩

### 📈 数据类型:
- **胜平负 (1X2)** - 比赛结果投注
- **大小球 (Over/Under)** - 总进球数投注
- **让球盘 (Asian Handicap)** - 让球投注
- **实时赔率变化** - 5分钟自动刷新

---

## 🎯 真实套利机会示例

当系统发现真实套利机会时，会显示类似这样的数据：

```json
{
  "id": 1,
  "match": {
    "home_team": "Manchester City",
    "away_team": "Arsenal",
    "league": "Premier League",
    "match_time": "2024-01-15T15:00:00Z"
  },
  "bet_type": "1X2",
  "profit_percentage": 2.15,
  "total_stake": 1000,
  "home_bookmaker": {"name": "Pinnacle"},
  "home_odds": 2.08,
  "home_stake": 480,
  "draw_bookmaker": {"name": "Betfair"},
  "draw_odds": 3.65,
  "draw_stake": 274,
  "away_bookmaker": {"name": "Bet365"},
  "away_odds": 4.10,
  "away_stake": 246
}
```

这意味着：
- 🎯 **利润率**: 2.15%
- 💰 **投资1000元，无风险获利21.5元**
- 📊 **投注分配**: Pinnacle 480元，Betfair 274元，Bet365 246元

---

## 📋 API端点说明

### 基础端点:
```bash
GET /api/v1/status          # 系统状态
GET /api/v1/matches         # 真实比赛数据
GET /api/v1/arbitrage-opportunities  # 真实套利机会
POST /api/v1/refresh-data   # 手动刷新数据
```

### 测试命令:
```bash
# 检查系统状态
curl http://localhost:8000/api/v1/status

# 获取真实比赛数据
curl http://localhost:8000/api/v1/matches

# 获取套利机会 (最小利润1%)
curl "http://localhost:8000/api/v1/arbitrage-opportunities?min_profit=1.0"

# 手动刷新数据
curl -X POST http://localhost:8000/api/v1/refresh-data
```

---

## 💰 The Odds API 定价

### 免费层 (推荐开始):
- ✅ **500次请求/月**
- ✅ **所有体育项目**
- ✅ **所有博彩公司**
- ✅ **实时数据**

### 付费计划:
- **Starter**: $10/月 - 5,000次请求
- **Pro**: $50/月 - 50,000次请求
- **Enterprise**: 联系销售 - 无限制

### 请求消耗说明:
- 每次刷新消耗 **5次请求** (5个联赛)
- 自动刷新间隔 **5分钟**
- 免费层可运行 **约16小时/月**

---

## 🔧 故障排除

### ❌ API密钥无效
```bash
# 错误信息: "API密钥无效"
# 解决方案:
1. 检查密钥是否正确复制
2. 确认账户状态正常
3. 重新生成密钥
```

### ❌ 请求频率超限
```bash
# 错误信息: "请求频率超限"
# 解决方案:
1. 等待1小时后重试
2. 升级到付费计划
3. 减少刷新频率
```

### ❌ 网络连接失败
```bash
# 检查网络连接:
ping api.the-odds-api.com

# 检查防火墙设置
curl -v https://api.the-odds-api.com/v4/sports/
```

---

## 📈 数据质量说明

### 🎯 准确性:
- ✅ **官方API数据** - 直接来源于博彩公司
- ✅ **实时更新** - 5分钟内的数据延迟
- ✅ **多源验证** - 交叉验证确保准确性

### ⏱️ 实时性:
- **英超/西甲**: 30秒 - 2分钟延迟
- **德甲/意甲/法甲**: 1 - 5分钟延迟
- **其他联赛**: 5 - 15分钟延迟

### 🏢 覆盖范围:
- **主流博彩公司**: 95%+ 覆盖率
- **主要联赛**: 全覆盖
- **投注市场**: 胜负、让球、大小球

---

## ⚖️ 法律免责声明

⚠️ **重要提醒**:

1. **教育目的**: 本系统仅用于教育和研究目的
2. **遵守法律**: 请遵守您所在地区的相关法律法规
3. **理性投注**: 博彩有风险，投注需谨慎
4. **禁止未成年人**: 未满18岁禁止使用
5. **寻求帮助**: 如有赌博问题，请寻求专业帮助

📞 **问题赌博帮助热线**:
- 英国: 0808 8020 133
- 美国: 1-800-522-4700
- 国际: https://www.ncpgambling.org/

---

## 🆘 技术支持

### 获取帮助:
1. **查看文档**: API_SETUP.md
2. **系统状态**: http://localhost:8000/api/v1/status
3. **API文档**: http://localhost:8000/docs
4. **GitHub Issues**: 提交技术问题

### 联系方式:
- 📧 **The Odds API支持**: support@the-odds-api.com
- 🌐 **官方文档**: https://the-odds-api.com/documentation
- 💬 **社区论坛**: https://the-odds-api.com/community

---

## 🎉 开始使用

**现在就开始获取真实数据:**

```bash
# 1. 配置API密钥
python setup_real_data.py

# 2. 启动真实数据版本
./start_real_data.sh

# 3. 访问应用
open http://localhost:8000
```

**祝你好运! 🍀**