# core.py
import time, random, google.generativeai as genai
from playwright.sync_api import sync_playwright
from playwright_stealth import stealth_sync

def run_bot(persona, api_key, state_path):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # Set to True for background
        context = browser.new_context(storage_state=state_path)
        page = context.new_page()
        stealth_sync(page)

        query = random.choice(persona.SEARCH_QUERIES)
        print(f"DEBUG: Searching for '{query}'")
        page.goto(f"https://x.com/search?q={query}&src=typed_query&f=live")
        
        try:
            page.wait_for_selector('[data-testid="tweet"]', timeout=10000)
            tweets = page.query_selector_all('[data-testid="tweet"]')[:5]

            for tweet in tweets:
                # 1. Random Interaction: Like
                if random.random() < persona.LIKE_PROBABILITY:
                    like_btn = tweet.query_selector('[data-testid="like"]')
                    if like_btn: like_btn.click()
                
                # 2. Random Interaction: Reply
                if random.random() < persona.REPLY_PROBABILITY:
                    content = tweet.query_selector('[data-testid="tweetText"]').inner_text()
                    
                    # AI Generation
                    response = model.generate_content(f"{persona.SYSTEM_PROMPT}\nTweet: {content}")
                    reply_text = response.text.strip()

                    tweet.click() # Open tweet
                    page.wait_for_selector('div[role="textbox"]')
                    page.fill('div[role="textbox"]', reply_text)
                    time.sleep(random.uniform(2, 4))
                    page.click('[data-testid="tweetButtonInline"]')
                    print(f"DEBUG: Replied: {reply_text[:30]}...")
                    
                    page.go_back()
                    time.sleep(random.uniform(10, 20)) # Anti-ban delay

        except Exception as e:
            print(f"Error: {e}")
        
        browser.close()