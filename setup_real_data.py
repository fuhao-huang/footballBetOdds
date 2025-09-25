#!/usr/bin/env python3
"""
真实数据配置工具
帮助用户配置API密钥并测试连接
"""

import os
import requests
from datetime import datetime

def setup_api_key():
    """配置API密钥"""
    print("🔑 The Odds API 配置工具")
    print("=" * 50)

    # 检查现有配置
    current_key = os.getenv('ODDS_API_KEY', '')
    if current_key:
        print(f"✅ 检测到现有API密钥: {current_key[:8]}...")
        use_existing = input("是否使用现有密钥? (y/n): ").lower().strip()
        if use_existing == 'y':
            return current_key

    print("\n📋 获取免费API密钥的步骤:")
    print("1. 访问: https://the-odds-api.com/")
    print("2. 点击 'Get Free API Key'")
    print("3. 注册账户 (免费账户每月500次请求)")
    print("4. 复制API密钥")
    print()

    api_key = input("请输入您的API密钥: ").strip()

    if not api_key:
        print("❌ 未输入API密钥")
        return None

    # 测试API密钥
    print("🔍 正在测试API密钥...")
    if test_api_key(api_key):
        # 保存到.env文件
        save_to_env_file(api_key)
        return api_key
    else:
        print("❌ API密钥测试失败")
        return None

def test_api_key(api_key):
    """测试API密钥是否有效"""
    try:
        url = "https://api.the-odds-api.com/v4/sports/"
        params = {'api_key': api_key}

        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            print(f"✅ API连接成功! 可用体育项目: {len(data)} 个")

            # 显示剩余请求次数
            remaining = response.headers.get('x-requests-remaining', 'Unknown')
            used = response.headers.get('x-requests-used', 'Unknown')
            print(f"📊 本月已使用请求: {used}")
            print(f"📊 本月剩余请求: {remaining}")

            return True

        elif response.status_code == 401:
            print("❌ API密钥无效")
            return False
        elif response.status_code == 429:
            print("❌ 请求频率超限，请稍后再试")
            return False
        else:
            print(f"❌ API请求失败，状态码: {response.status_code}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"❌ 网络连接失败: {str(e)}")
        return False

def save_to_env_file(api_key):
    """保存API密钥到.env文件"""
    env_content = f"""# The Odds API 配置
ODDS_API_KEY={api_key}

# 生成时间: {datetime.now().isoformat()}
# 免费账户限制: 500次请求/月
# 升级账户: https://the-odds-api.com/pricing
"""

    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)

    print("💾 API密钥已保存到 .env 文件")

def show_usage_instructions():
    """显示使用说明"""
    print("\n🚀 下一步:")
    print("1. 设置环境变量:")
    print("   export ODDS_API_KEY='your-api-key-here'")
    print("   # 或者")
    print("   source .env")
    print()
    print("2. 启动真实数据应用:")
    print("   python real_data_app.py")
    print()
    print("3. 访问应用:")
    print("   http://localhost:8000")
    print()
    print("📖 更多信息请查看: API_SETUP.md")

def main():
    """主函数"""
    try:
        api_key = setup_api_key()

        if api_key:
            print("\n🎉 配置完成!")
            show_usage_instructions()
        else:
            print("\n❌ 配置失败，请重试")
            print("💡 如需帮助，请查看 API_SETUP.md")

    except KeyboardInterrupt:
        print("\n\n👋 配置已取消")
    except Exception as e:
        print(f"\n❌ 配置过程中出现错误: {str(e)}")

if __name__ == "__main__":
    main()