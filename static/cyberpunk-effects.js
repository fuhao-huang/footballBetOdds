/* ========================================
   🎨 赛博朋克主题JavaScript特效
   基于 React Bits 特效库实现
   ======================================== */

// 创建粒子背景
function createParticles() {
  const container = document.createElement('div');
  container.id = 'particles-container';
  document.body.appendChild(container);
  
  const particleCount = 50; // 粒子数量
  
  for (let i = 0; i < particleCount; i++) {
    const particle = document.createElement('div');
    particle.className = 'particle';
    
    // 随机位置和动画参数
    const left = Math.random() * 100;
    const duration = 10 + Math.random() * 20; // 10-30秒
    const delay = Math.random() * 10; // 0-10秒延迟
    const size = 1 + Math.random() * 3; // 1-4px
    
    particle.style.left = `${left}%`;
    particle.style.width = `${size}px`;
    particle.style.height = `${size}px`;
    particle.style.animationDuration = `${duration}s`;
    particle.style.animationDelay = `${delay}s`;
    
    // 随机颜色
    const colors = ['#00f3ff', '#ff00ff', '#00ff88', '#9d4edd'];
    const color = colors[Math.floor(Math.random() * colors.length)];
    particle.style.background = color;
    particle.style.boxShadow = `0 0 ${size * 3}px ${color}`;
    
    container.appendChild(particle);
  }
}

// Spotlight 聚光灯效果
function initSpotlightCards() {
  const cards = document.querySelectorAll('.spotlight-card');
  
  cards.forEach(card => {
    card.addEventListener('mousemove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      
      card.style.setProperty('--mouse-x', `${x}px`);
      card.style.setProperty('--mouse-y', `${y}px`);
    });
  });
}

// Magnetic Button 磁吸按钮效果
function initMagneticButtons() {
  const buttons = document.querySelectorAll('.magnetic-btn');
  
  buttons.forEach(btn => {
    btn.addEventListener('mousemove', (e) => {
      const rect = btn.getBoundingClientRect();
      const x = e.clientX - rect.left - rect.width / 2;
      const y = e.clientY - rect.top - rect.height / 2;
      
      // 限制移动范围
      const maxMove = 10;
      const moveX = (x / rect.width) * maxMove;
      const moveY = (y / rect.height) * maxMove;
      
      btn.style.transform = `translate(${moveX}px, ${moveY}px) scale(1.05)`;
    });
    
    btn.addEventListener('mouseleave', () => {
      btn.style.transform = 'translate(0, 0) scale(1)';
    });
  });
}

// Counter Animation 数字滚动动画
function animateCounter(element, targetValue, duration = 1000) {
  if (!element) return;
  
  const startValue = 0;
  const startTime = performance.now();
  
  function update(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    
    // 使用缓动函数
    const easeOutQuart = 1 - Math.pow(1 - progress, 4);
    const currentValue = startValue + (targetValue - startValue) * easeOutQuart;
    
    element.textContent = Math.floor(currentValue);
    
    if (progress < 1) {
      requestAnimationFrame(update);
    } else {
      element.textContent = targetValue;
    }
  }
  
  requestAnimationFrame(update);
}

// 为套利机会卡片添加边框发光效果
function addBorderGlowToArbitrageCards() {
  const cards = document.querySelectorAll('.arbitrage-card');
  cards.forEach(card => {
    card.classList.add('border-glow');
  });
}

// 初始化所有特效
function initCyberpunkEffects() {
  console.log('🚀 初始化赛博朋克特效...');
  
  // 创建粒子背景
  createParticles();
  
  // 初始化聚光灯卡片
  initSpotlightCards();
  
  // 初始化磁吸按钮
  initMagneticButtons();
  
  // 为套利卡片添加边框发光
  setTimeout(() => {
    addBorderGlowToArbitrageCards();
  }, 1000);
  
  console.log('✨ 赛博朋克特效初始化完成！');
}

// 页面加载完成后初始化
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initCyberpunkEffects);
} else {
  initCyberpunkEffects();
}

// 导出函数供外部调用
window.initCyberpunkEffects = initCyberpunkEffects;
window.animateCounter = animateCounter;
