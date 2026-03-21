import os, sys, requests
PROJECT_ROOT = r'c:\Users\UserK\sungyong\Arin Instagram Agent'
sys.path.insert(0, PROJECT_ROOT)
from dotenv import load_dotenv
load_dotenv(os.path.join(PROJECT_ROOT, '.env'), override=True)

user_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
print(f"User Token: {user_token[:30]}...")

# Step 1: 사용자 토큰으로 연결된 Facebook 페이지 목록 조회
print("\n=== Step 1: Facebook 페이지 목록 조회 ===")
url = f"https://graph.facebook.com/v23.0/me/accounts?access_token={user_token}"
resp = requests.get(url)
print(f"Status: {resp.status_code}")
print(f"Response: {resp.text[:500]}")

if resp.status_code == 200:
    data = resp.json()
    if data.get("data"):
        for page in data["data"]:
            print(f"\n--- Page ---")
            print(f"  Name: {page.get('name')}")
            print(f"  ID: {page.get('id')}")
            print(f"  Token: {page.get('access_token', 'N/A')[:30]}...")
            
            # Step 2: 페이지 토큰으로 인스타그램 비즈니스 계정 ID 조회
            page_token = page.get("access_token")
            page_id = page.get("id")
            if page_token:
                ig_url = f"https://graph.facebook.com/v23.0/{page_id}?fields=instagram_business_account&access_token={page_token}"
                ig_resp = requests.get(ig_url)
                print(f"  Instagram Business Account: {ig_resp.text[:200]}")
    else:
        print("No pages found!")
else:
    print("Error fetching pages")
