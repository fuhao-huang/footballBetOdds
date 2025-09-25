# 📊 数据源配置指南

## 🎯 如何获取真实的赔率数据

### 1. The Odds API (推荐)

**The Odds API** 是最受欢迎的合法体育博彩赔率数据提供商。

#### 🔑 获取API密钥：

1. 访问: https://the-odds-api.com/
2. 注册免费账户 (每月500次免费请求)
3. 获取API密钥

#### ⚙️ 配置方法：

```bash
# 设置环境变量
export ODDS_API_KEY="your-api-key-here"

# 或创建 .env 文件
echo "ODDS_API_KEY=your-api-key-here" >> .env
```

#### 🏈 支持的体育项目：
- ⚽ 足球 (英超、西甲、德甲、法甲、意甲)
- 🏀 篮球 (NBA、欧洲联赛)
- 🎾 网球 (ATP、WTA)
- 🏈 美式足球 (NFL)
- 🏒 冰球 (NHL)

#### 📋 支持的博彩公司：
- Bet365
- William Hill
- Pinnacle
- Betfair
- Unibet
- Marathon
- Betway
- 888sport
- Bwin

---

### 2. SportRadar API

**SportRadar** 是官方体育数据提供商，为许多体育联盟提供官方数据。

#### 🔑 获取API密钥：

1. 访问: https://developer.sportradar.com/
2. 注册开发者账户
3. 选择适合的数据包

#### ⚙️ 配置方法：

```bash
export SPORTRADAR_API_KEY="your-sportradar-key"
```

#### 📊 数据类型：
- 实时比分
- 赛程安排
- 球队统计
- 球员数据
- 历史数据

---

### 3. 合法博彩网站识别

系统集成了以下监管机构的公开数据：

#### 🇬🇧 英国博彩委员会 (UK Gambling Commission)
- **网站**: https://www.gamblingcommission.gov.uk/
- **数据**: 许可运营商列表
- **覆盖**: 英国及国际运营商

#### 🇲🇹 马耳他博彩管理局 (Malta Gaming Authority)
- **网站**: https://www.mga.org.mt/
- **数据**: MGA许可的运营商
- **覆盖**: 欧盟市场

#### 🇨🇺 库拉索博彩许可 (Curacao Gaming License)
- **覆盖**: 国际在线博彩运营商

---

## 🚀 启用真实数据的步骤

### 第一步：配置API密钥

创建 `.env` 文件：

```env
# The Odds API
ODDS_API_KEY=your-odds-api-key-here

# SportRadar API
SPORTRADAR_API_KEY=your-sportradar-key-here

# 邮件通知配置 (可选)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
NOTIFICATION_EMAILS=admin@yourdomain.com
```

### 第二步：安装额外依赖

```bash
pip install requests beautifulsoup4 python-dotenv
```

### 第三步：重启应用

```bash
./start.sh
```

---

## 📈 API使用示例

### 搜索合法博彩网站
```bash
curl "http://localhost:8000/api/v1/search-legal-bookmakers?sport=football"
```

### 验证博彩网站合法性
```bash
curl "http://localhost:8000/api/v1/verify-bookmaker/bet365.com"
```

### 聚合特定比赛赔率
```bash
curl "http://localhost:8000/api/v1/aggregate-odds/Manchester City/Arsenal"
```

### 获取实时赔率数据流
```bash
curl "http://localhost:8000/api/v1/live-odds-feed"
```

---

## 💰 费用说明

### The Odds API 定价：
- **免费层**: 500次请求/月
- **Starter**: $10/月 - 5,000次请求
- **Pro**: $50/月 - 50,000次请求
- **Enterprise**: 自定义定价

### SportRadar 定价：
- 根据数据类型和使用量定价
- 需要联系销售团队获取报价

---

## ⚠️ 重要提醒

### 法律合规：
- ✅ **仅使用有合法执照的博彩网站**
- ✅ **遵守当地法律法规**
- ✅ **确认在您所在司法管辖区的合法性**
- ❌ **不要访问非法或暗网博彩网站**

### 数据使用：
- 📚 **仅用于教育和研究目的**
- 📊 **不用于商业套利操作**
- 🛡️ **遵守API服务商的使用条款**

### 负责任博彩：
- 🎯 **理性对待投注，适度娱乐**
- 💰 **设置投注限额**
- ⏰ **控制投注时间**
- 🆘 **如需帮助，寻求专业支持**

---

## 🔧 故障排除

### API密钥无效：
```bash
# 检查API密钥格式
curl -H "Authorization: Bearer YOUR_API_KEY" https://api.the-odds-api.com/v4/sports/
```

### 网络连接问题：
```bash
# 测试网络连接
ping api.the-odds-api.com
```

### 速率限制：
- 检查API使用量
- 考虑升级到更高级别的计划
- 实现请求缓存机制

---

## 📞 技术支持

- 💬 **The Odds API支持**: support@the-odds-api.com
- 📧 **SportRadar支持**: https://developer.sportradar.com/support
- 🐛 **项目Issues**: 在GitHub项目页面提交issue

---

**记住**: 这个系统的目的是教育和研究。请始终遵守法律法规，理性对待博彩活动。