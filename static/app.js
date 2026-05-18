// 全局变量
let arbitrageOpportunities = [];
let allMatches = [];
let leagues = [];
let currentFilters = {
    minProfit: 0.5,
    league: '',
    betType: '',
    sortBy: 'profit'
};

// 分页变量
let currentPage = 1;
let limit = 20;
let totalMatches = 0;
let totalPages = 0;

// API 基础URL
const API_BASE = '/api/v1';

// 页面加载时初始化
document.addEventListener('DOMContentLoaded', function() {
    console.log('页面加载完成，开始初始化...');
    initializePage();
    setupCollapseListeners();
});

// 设置折叠按钮监听器
function setupCollapseListeners() {
    // 比赛列表折叠
    const matchesCollapse = document.getElementById('matches-content');
    const matchesIcon = document.getElementById('matches-collapse-icon');
    
    if (matchesCollapse && matchesIcon) {
        matchesCollapse.addEventListener('show.bs.collapse', function() {
            matchesIcon.className = 'fas fa-chevron-up text-muted';
        });
        matchesCollapse.addEventListener('hide.bs.collapse', function() {
            matchesIcon.className = 'fas fa-chevron-down text-muted';
        });
    }
    
    // 套利机会折叠
    const arbitrageCollapse = document.getElementById('arbitrage-content');
    const arbitrageIcon = document.getElementById('arbitrage-collapse-icon');
    
    if (arbitrageCollapse && arbitrageIcon) {
        arbitrageCollapse.addEventListener('show.bs.collapse', function() {
            arbitrageIcon.className = 'fas fa-chevron-up text-muted';
        });
        arbitrageCollapse.addEventListener('hide.bs.collapse', function() {
            arbitrageIcon.className = 'fas fa-chevron-down text-muted';
        });
    }
}

// 初始化页面
async function initializePage() {
    showLoading(true);
    try {
        await loadLeagues();
        await loadMatches();
        await loadArbitrageOpportunities();
        renderMatches();
        updateStats();
    } catch (error) {
        console.error('初始化页面失败:', error);
        showError('初始化页面失败: ' + error.message);
    } finally {
        showLoading(false);
    }
}

// 加载联赛列表
async function loadLeagues() {
    try {
        const response = await fetch(`${API_BASE}/leagues`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        leagues = await response.json();

        const leagueSelect = document.getElementById('league-filter');
        leagueSelect.innerHTML = '<option value="">所有联赛</option>';

        leagues.forEach(league => {
            const option = document.createElement('option');
            option.value = league.id;
            option.textContent = `${league.name} (${league.country || '未知'})`;
            leagueSelect.appendChild(option);
        });

        console.log(`加载了 ${leagues.length} 个联赛`);
    } catch (error) {
        console.error('加载联赛失败:', error);
        // 在联赛加载失败时，仍继续其他功能
    }
}

// 加载所有比赛数据（使用分页）
async function loadMatches(page = 1) {
    try {
        // 构建查询参数
        const params = new URLSearchParams({
            page: page.toString(),
            limit: limit.toString()
        });
        
        // 如果选择了联赛，添加联赛筛选参数
        if (currentFilters.league) {
            params.append('league_id', currentFilters.league);
        }
        
        const response = await fetch(`${API_BASE}/matches?${params}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        allMatches = data.data || [];
        totalMatches = data.pagination?.total || 0;
        totalPages = data.pagination?.pages || 0;
        currentPage = page; // 始终使用请求的page，而不是API返回的（避免覆盖）
        
        console.log(`加载了第 ${currentPage}/${totalPages} 页，共 ${totalMatches} 场比赛，本页${allMatches.length}场`);
    } catch (error) {
        console.error('加载比赛数据失败:', error);
        allMatches = [];
        totalMatches = 0;
        totalPages = 0;
        currentPage = 1;
    }
}

// 加载套利机会
async function loadArbitrageOpportunities() {
    try {
        const params = new URLSearchParams({
            min_profit: currentFilters.minProfit
        });

        const response = await fetch(`${API_BASE}/arbitrage-opportunities?${params}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        arbitrageOpportunities = await response.json();
        console.log(`加载了 ${arbitrageOpportunities.length} 个套利机会`);

        renderArbitrageOpportunities();

    } catch (error) {
        console.error('加载套利机会失败:', error);
        showError('加载套利机会失败: ' + error.message);

        // 显示演示数据
        arbitrageOpportunities = getDemoData();
        renderArbitrageOpportunities();
    }
}

// 渲染套利机会列表
function renderArbitrageOpportunities() {
    const container = document.getElementById('arbitrage-list');

    if (arbitrageOpportunities.length === 0) {
        container.innerHTML = `
            <div class="text-center py-4">
                <i class="fas fa-search fa-3x text-muted mb-3"></i>
                <p class="text-muted">暂无套利机会</p>
                <small class="text-muted">请尝试调整筛选条件或稍后再试</small>
            </div>
        `;
        return;
    }

    // 应用筛选和排序
    let filteredOpportunities = applyCurrentFilters(arbitrageOpportunities);

    const html = filteredOpportunities.map(opportunity => {
        return createArbitrageCard(opportunity);
    }).join('');

    container.innerHTML = html;

    // 更新套利机会数量徽章
    document.getElementById('opportunities-badge').textContent = filteredOpportunities.length;
}

// 创建套利机会卡片
function createArbitrageCard(opportunity) {
    const match = opportunity.match;
    const profitClass = opportunity.profit_percentage >= 2 ? 'text-success' :
                       opportunity.profit_percentage >= 1 ? 'text-warning' : 'text-info';

    const formatStake = (stake) => stake ? `¥${stake.toFixed(0)}` : '-';
    const formatOdds = (odds) => odds ? odds.toFixed(2) : '-';

    // 计算预期盈利
    const expectedProfit = (opportunity.total_stake * opportunity.profit_percentage / 100).toFixed(2);

    return `
        <div class="arbitrage-card border-glow mb-3 fade-in">
            <div class="card-body">
                <div class="row align-items-center">
                    <div class="col-md-3">
                        <h6 class="card-title mb-1" style="color: #ffffff; font-weight: 700;">
                            <i class="fas fa-futbol" style="color: #00f3ff;"></i>
                            ${match.home_team.name} vs ${match.away_team.name}
                        </h6>
                        <small style="color: #a5b4fc;">
                            <i class="fas fa-trophy"></i> ${match.league.name}
                        </small>
                    </div>
                    <div class="col-md-2 text-center">
                        <span class="bet-type-badge">${opportunity.bet_type}</span>
                        ${opportunity.market ? `<br><small style="color: #a5b4fc;">${opportunity.market}</small>` : ''}
                    </div>
                    <div class="col-md-2 text-center">
                        <div class="profit-badge">
                            <i class="fas fa-percentage"></i>
                            ${opportunity.profit_percentage.toFixed(2)}%
                        </div>
                        <div style="color: #00ff88; font-weight: 700; font-size: 0.9rem; margin-top: 4px;">
                            <i class="fas fa-coins"></i> +¥${expectedProfit}
                        </div>
                    </div>
                    <div class="col-md-4">
                        <small class="d-block" style="color: #00ff88; font-weight: 600;">
                            <i class="fas fa-coins"></i> 投注分配 (总额: ¥${opportunity.total_stake})
                        </small>
                        ${opportunity.home_bookmaker ? `
                            <div class="d-flex justify-content-between" style="color: #e0e7ff; font-size: 0.9rem;">
                                <span>${opportunity.home_bookmaker.name} (${formatOdds(opportunity.home_odds)})</span>
                                <span style="color: #00f3ff; font-weight: 600;">¥${opportunity.home_stake ? opportunity.home_stake.toFixed(0) : '-'}</span>
                            </div>
                        ` : ''}
                        ${opportunity.draw_bookmaker ? `
                            <div class="d-flex justify-content-between" style="color: #e0e7ff; font-size: 0.9rem;">
                                <span>${opportunity.draw_bookmaker.name} (${formatOdds(opportunity.draw_odds)})</span>
                                <span style="color: #00f3ff; font-weight: 600;">¥${opportunity.draw_stake ? opportunity.draw_stake.toFixed(0) : '-'}</span>
                            </div>
                        ` : ''}
                        ${opportunity.away_bookmaker ? `
                            <div class="d-flex justify-content-between" style="color: #e0e7ff; font-size: 0.9rem;">
                                <span>${opportunity.away_bookmaker.name} (${formatOdds(opportunity.away_odds)})</span>
                                <span style="color: #00f3ff; font-weight: 600;">¥${opportunity.away_stake ? opportunity.away_stake.toFixed(0) : '-'}</span>
                            </div>
                        ` : ''}
                    </div>
                    <div class="col-md-1 text-end">
                        <button class="btn-view-details" onclick="viewMatchOdds(${match.id})">
                            <i class="fas fa-eye"></i>
                        </button>
                    </div>
                </div>
            </div>
        </div>
    `;
}

// 应用当前筛选条件
function applyCurrentFilters(opportunities) {
    let filtered = opportunities.filter(opp => {
        if (opp.profit_percentage < currentFilters.minProfit) return false;
        if (currentFilters.league && opp.match.league.id != currentFilters.league) return false;
        if (currentFilters.betType && opp.bet_type !== currentFilters.betType) return false;
        return true;
    });

    // 排序
    if (currentFilters.sortBy === 'profit') {
        filtered.sort((a, b) => b.profit_percentage - a.profit_percentage);
    } else if (currentFilters.sortBy === 'time') {
        filtered.sort((a, b) => new Date(a.match.match_time) - new Date(b.match.match_time));
    }

    return filtered;
}

// 查看比赛赔率详情
async function viewMatchOdds(matchId) {
    try {
        showLoading(true);

        const response = await fetch(`${API_BASE}/matches/${matchId}/odds`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const responseData = await response.json();
        
        // 检查后端返回的状态
        if (responseData.status === 'error') {
            throw new Error(responseData.message || '加载失败');
        }
        
        // 处理后端返回的数据结构 { status: "success", data: match }
        const oddsData = responseData.status === 'success' ? responseData.data : responseData;
        
        // 验证数据结构
        if (!oddsData || !oddsData.home_team || !oddsData.away_team) {
            throw new Error('数据格式错误');
        }
        
        showOddsModal(oddsData);

    } catch (error) {
        console.error('加载比赛赔率失败:', error);
        showError('加载比赛赔率失败: ' + error.message);
    } finally {
        showLoading(false);
    }
}

// 显示赔率对比模态框
function showOddsModal(matchData) {
    const modal = document.getElementById('oddsModal');
    const title = document.getElementById('modal-match-title');
    const content = document.getElementById('modal-odds-content');

    // matchData现在是直接的比赛对象，不是嵌套在match属性中
    const match = matchData;
    title.textContent = `${match.home_team.name} vs ${match.away_team.name} - 赔率对比`;

    // 生成赔率对比表格
    let html = '<div class="row">';

    // 按投注类型分组赔率
    const oddsByType = {};
    const bookmakerOdds = match.bookmaker_odds || [];
    
    bookmakerOdds.forEach(bookmaker => {
        const bookmakerName = bookmaker.bookmaker_name || 'Unknown';
        const markets = bookmaker.markets || {};
        const h2h = markets.h2h || {};
        
        if (h2h.home_odds || h2h.draw_odds || h2h.away_odds) {
            const key = '1X2_Full Time';
            if (!oddsByType[key]) {
                oddsByType[key] = [];
            }
            oddsByType[key].push({
                bookmaker: { name: bookmakerName },
                home_odds: h2h.home_odds,
                draw_odds: h2h.draw_odds,
                away_odds: h2h.away_odds,
                timestamp: bookmaker.last_update || new Date().toISOString()
            });
        }
    });

    Object.keys(oddsByType).forEach(typeKey => {
        const [betType, market] = typeKey.split('_');
        const odds = oddsByType[typeKey];

        html += `
            <div class="col-md-12 mb-4">
                <h6>${betType} ${market ? `(${market})` : ''}</h6>
                <table class="table table-sm odds-table">
                    <thead>
                        <tr>
                            <th>博彩公司</th>
                            <th>主队</th>
                            <th>平局</th>
                            <th>客队</th>
                            <th>更新时间</th>
                        </tr>
                    </thead>
                    <tbody>
        `;

        odds.forEach(odd => {
            html += `
                <tr>
                    <td><strong>${odd.bookmaker.name}</strong></td>
                    <td class="${isHighestOdds(odds, 'home_odds', odd.home_odds) ? 'best-odds' : ''}">${formatOdds(odd.home_odds)}</td>
                    <td class="${isHighestOdds(odds, 'draw_odds', odd.draw_odds) ? 'best-odds' : ''}">${formatOdds(odd.draw_odds)}</td>
                    <td class="${isHighestOdds(odds, 'away_odds', odd.away_odds) ? 'best-odds' : ''}">${formatOdds(odd.away_odds)}</td>
                    <td><small>${formatDateTime(odd.timestamp)}</small></td>
                </tr>
            `;
        });

        html += `
                    </tbody>
                </table>
            </div>
        `;
    });

    html += '</div>';

    content.innerHTML = html;

    const modalInstance = new bootstrap.Modal(modal);
    modalInstance.show();
}

// 检查是否为最高赔率
function isHighestOdds(oddsList, field, value) {
    if (!value) return false;
    const maxOdds = Math.max(...oddsList.map(o => o[field] || 0));
    return Math.abs(value - maxOdds) < 0.01;
}

// 更新统计数据
function updateStats() {
    const arbitrageCount = arbitrageOpportunities.length;
    const avgProfit = arbitrageCount > 0
        ? (arbitrageOpportunities.reduce((sum, opp) => sum + opp.profit_percentage, 0) / arbitrageCount).toFixed(2)
        : 0;

    // 使用数字滚动动画
    const arbitrageElement = document.getElementById('arbitrage-count');
    const matchElement = document.getElementById('match-count');
    
    if (arbitrageElement && window.animateCounter) {
        animateCounter(arbitrageElement, arbitrageCount, 1500);
    } else {
        arbitrageElement.textContent = arbitrageCount;
    }
    
    if (matchElement && window.animateCounter) {
        animateCounter(matchElement, allMatches.length, 1500);
    } else {
        matchElement.textContent = allMatches.length;
    }
    document.getElementById('avg-profit').textContent = `${avgProfit}%`;
    document.getElementById('last-update').textContent = formatDateTime(new Date());
}

// 获取唯一比赛数量
function getUniqueMatchCount() {
    const matchIds = new Set();
    arbitrageOpportunities.forEach(opp => {
        matchIds.add(opp.match.id);
    });
    return matchIds.size;
}

// 应用筛选器
async function applyFilters() {
    currentFilters.minProfit = parseFloat(document.getElementById('min-profit').value) || 0;
    currentFilters.league = document.getElementById('league-filter').value;
    currentFilters.betType = document.getElementById('bet-type-filter').value;
    currentFilters.sortBy = document.getElementById('sort-by').value;

    // 重新从API加载套利机会数据（应用新的min_profit）
    await loadArbitrageOpportunities();
    
    // 重置到第1页并重新加载比赛列表（应用联赛筛选）
    currentPage = 1;
    await loadMatches(1);
    renderMatches();
}

// 重置筛选器
async function resetFilters() {
    document.getElementById('min-profit').value = 0.5;
    document.getElementById('league-filter').value = '';
    document.getElementById('bet-type-filter').value = '';
    document.getElementById('sort-by').value = 'profit';

    currentFilters = {
        minProfit: 0.5,
        league: '',
        betType: '',
        sortBy: 'profit'
    };

    // 重新从API加载套利机会数据
    await loadArbitrageOpportunities();
    
    // 重置到第1页并重新加载比赛列表
    currentPage = 1;
    await loadMatches(1);
    renderMatches();
}

// 刷新数据
async function refreshData() {
    showLoading(true);
    try {
        await loadMatches();
        await loadArbitrageOpportunities();
        renderMatches();
        updateStats();
    } finally {
        showLoading(false);
    }
}

// 显示/隐藏加载指示器
function showLoading(show) {
    document.getElementById('loading').style.display = show ? 'block' : 'none';
}

// 显示错误信息
function showError(message) {
    console.error(message);
    // 这里可以添加Toast通知或其他错误显示方式
    alert('错误: ' + message);
}

// 格式化日期时间
function formatDateTime(dateString) {
    const date = new Date(dateString);
    if (isNaN(date.getTime())) {
        return '时间未知';
    }
    return date.toLocaleDateString('zh-CN') + ' ' + date.toLocaleTimeString('zh-CN', {
        hour: '2-digit',
        minute: '2-digit'
    });
}

// 格式化赔率
function formatOdds(odds) {
    return odds ? odds.toFixed(2) : '-';
}

// 演示数据 (当API不可用时使用)
function getDemoData() {
    return [
        {
            id: 1,
            match: {
                id: 1,
                home_team: { id: 1, name: "曼城", country: "英国" },
                away_team: { id: 2, name: "阿森纳", country: "英国" },
                league: { id: 1, name: "英超", country: "英国" },
                match_time: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString(),
                status: "scheduled"
            },
            bet_type: "1X2",
            market: "Full Time",
            profit_percentage: 2.35,
            total_stake: 1000,
            home_bookmaker: { id: 1, name: "Bet365", is_active: true },
            home_odds: 2.10,
            home_stake: 476,
            draw_bookmaker: { id: 2, name: "William Hill", is_active: true },
            draw_odds: 3.40,
            draw_stake: 294,
            away_bookmaker: { id: 3, name: "Pinnacle", is_active: true },
            away_odds: 4.20,
            away_stake: 230,
            created_at: new Date().toISOString(),
            expires_at: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString()
        }
    ];
}

// 渲染比赛列表
function renderMatches() {
    const container = document.getElementById('matches-list');

    if (!allMatches || allMatches.length === 0) {
        container.innerHTML = `
            <div class="text-center py-4">
                <i class="fas fa-futbol fa-3x text-muted mb-3"></i>
                <p class="text-muted">暂无比赛数据</p>
                <small class="text-muted">请点击"刷新数据"获取最新比赛信息</small>
            </div>
        `;
        // 隐藏分页控件
        document.getElementById('matches-pagination').innerHTML = '';
        return;
    }

    // 显示当前页的比赛
    const html = allMatches.map(match => {
        return createMatchCard(match);
    }).join('');

    container.innerHTML = html;

    // 更新比赛数量徽章（显示总数）
    document.getElementById('matches-badge').textContent = totalMatches;
    
    // 渲染分页控件
    renderPagination();
}

// 渲染分页控件
function renderPagination() {
    const paginationContainer = document.getElementById('matches-pagination');
    
    if (totalPages <= 1) {
        paginationContainer.innerHTML = '';
        return;
    }
    
    let html = '';
    
    // 上一页按钮
    html += `
        <li class="page-item ${currentPage === 1 ? 'disabled' : ''}">
            <a class="page-link" href="#" onclick="changePage(${currentPage - 1}); return false;" aria-label="上一页">
                <span aria-hidden="true">&laquo;</span>
            </a>
        </li>
    `;
    
    // 页码按钮（最多显示5个）
    const startPage = Math.max(1, currentPage - 2);
    const endPage = Math.min(totalPages, startPage + 4);
    
    for (let i = startPage; i <= endPage; i++) {
        html += `
            <li class="page-item ${i === currentPage ? 'active' : ''}">
                <a class="page-link" href="#" onclick="changePage(${i}); return false;">${i}</a>
            </li>
        `;
    }
    
    // 下一页按钮
    html += `
        <li class="page-item ${currentPage === totalPages ? 'disabled' : ''}">
            <a class="page-link" href="#" onclick="changePage(${currentPage + 1}); return false;" aria-label="下一页">
                <span aria-hidden="true">&raquo;</span>
            </a>
        </li>
    `;
    
    paginationContainer.innerHTML = html;
}

// 切换页面
async function changePage(page) {
    if (page < 1 || page > totalPages || page === currentPage) {
        return;
    }
    
    showLoading(true);
    try {
        await loadMatches(page);
        renderMatches();
        
        // 滚动到顶部
        window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (error) {
        console.error('加载页面失败:', error);
        showError('加载页面失败: ' + error.message);
    } finally {
        showLoading(false);
    }
}

// 创建比赛卡片
function createMatchCard(match) {
    const homeTeam = match.home_team || {};
    const awayTeam = match.away_team || {};
    const league = match.league || {};
    const bookmakerOdds = match.bookmaker_odds || [];

    // 获取最佳赔率显示
    let oddsDisplay = '';
    if (bookmakerOdds.length > 0) {
        const firstBookmaker = bookmakerOdds[0];
        const h2hMarket = firstBookmaker.markets?.h2h;
        if (h2hMarket) {
            oddsDisplay = `
                <div class="col-md-4">
                    <small class="text-muted">赔率 (${firstBookmaker.bookmaker_name})</small><br>
                    <span class="badge bg-success me-1">${h2hMarket.home_odds || '-'}</span>
                    <span class="badge bg-warning me-1">${h2hMarket.draw_odds || '-'}</span>
                    <span class="badge bg-danger">${h2hMarket.away_odds || '-'}</span>
                </div>
            `;
        }
    }

    return `
        <div class="match-card spotlight-card mb-2 fade-in">
            <div class="card-body py-2">
                <div class="row align-items-center">
                    <div class="col-12 col-md-4 mb-2 mb-md-0">
                        <h5 class="mb-1" style="color: #ffffff; font-weight: 700; font-size: 1.1rem;">
                            <i class="fas fa-futbol" style="color: #00f3ff;" class="me-1"></i>
                            ${homeTeam.name || '主队'} vs ${awayTeam.name || '客队'}
                        </h5>
                        <small style="color: #a5b4fc;">
                            <i class="fas fa-trophy" class="me-1"></i>${league.name || '未知联赛'}
                        </small>
                    </div>
                    <div class="col-6 col-md-4">
                        <small style="color: #a5b4fc;">
                            <i class="fas fa-clock" class="me-1"></i>${formatDateTime(match.match_time)}
                        </small><br>
                        <small style="color: #a5b4fc;">
                            <i class="fas fa-building" class="me-1"></i>${bookmakerOdds.length} 家博彩公司
                        </small>
                    </div>
                    ${oddsDisplay}
                </div>
            </div>
        </div>
    `;
}