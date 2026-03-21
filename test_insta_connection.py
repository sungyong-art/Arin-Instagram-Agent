import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
account_id = os.getenv("INSTAGRAM_ACCOUNT_ID")

print("=" * 50)
print("  Arin Instagram Agent - Connection Test")
print("=" * 50)
print(f"Account ID: {account_id}")
print(f"Token (first 20 chars): {token[:20]}..." if token else "Token: NOT FOUND")
print()

# Test 1: Graph API - Get User Info
print("[Test 1] Facebook Graph API - User Info")
url = f"https://graph.facebook.com/v25.0/me?fields=id,name&access_token={token}"
try:
    resp = requests.get(url)
    data = resp.json()
    if "id" in data:
        print(f"  -> SUCCESS! Facebook User ID: {data['id']}, Name: {data.get('name', 'N/A')}")
    else:
        print(f"  -> FAILED: {data}")
except Exception as e:
    print(f"  -> ERROR: {e}")

print()

# Test 2: Instagram Graph API - Get Account Info
print("[Test 2] Instagram Graph API - Account Info")
url2 = f"https://graph.facebook.com/v25.0/{account_id}?fields=id,username,name,profile_picture_url,followers_count,media_count&access_token={token}"
try:
    resp2 = requests.get(url2)
    data2 = resp2.json()
    if "username" in data2:
        print(f"  -> SUCCESS!")
        print(f"     Instagram ID: {data2.get('id')}")
        print(f"     Username: @{data2.get('username')}")
        print(f"     Name: {data2.get('name', 'N/A')}")
        print(f"     Followers: {data2.get('followers_count', 'N/A')}")
        print(f"     Media Count: {data2.get('media_count', 'N/A')}")
    else:
        print(f"  -> FAILED: {data2}")
except Exception as e:
    print(f"  -> ERROR: {e}")

print()

# Test 3: Check publishing permissions
print("[Test 3] Publishing Permission Check")
url3 = f"https://graph.facebook.com/v25.0/me/permissions?access_token={token}"
try:
    resp3 = requests.get(url3)
    data3 = resp3.json()
    if "data" in data3:
        permissions = {p["permission"]: p["status"] for p in data3["data"]}
        insta_basic = permissions.get("instagram_basic", "NOT GRANTED")
        insta_publish = permissions.get("instagram_content_publish", "NOT GRANTED")
        print(f"  -> instagram_basic: {insta_basic}")
        print(f"  -> instagram_content_publish: {insta_publish}")
        if insta_basic == "granted" and insta_publish == "granted":
            print("  -> ALL PERMISSIONS GRANTED! Arin is ready to post! ")
        else:
            print("  -> WARNING: Some permissions missing!")
    else:
        print(f"  -> FAILED: {data3}")
except Exception as e:
    print(f"  -> ERROR: {e}")

print()
print("=" * 50)
print("  Test Complete!")
print("=" * 50)
