# 首次运行：手动登录并保存状态
from playwright.sync_api import sync_playwright

def save_session():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://x.com/login")
        print("请在浏览器中完成登录和 2FA 验证...")
        # 等待你手动操作，直到看到主页
        page.wait_for_timeout(60000) 
        context.storage_state(path="state.json") # 保存登录状态
        browser.close()