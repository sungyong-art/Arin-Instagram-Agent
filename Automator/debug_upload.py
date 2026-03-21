import os, sys, requests
PROJECT_ROOT = r'c:\Users\UserK\sungyong\Arin Instagram Agent'
sys.path.insert(0, PROJECT_ROOT)
from dotenv import load_dotenv
load_dotenv(os.path.join(PROJECT_ROOT, '.env'), override=True)

acc_id = os.getenv("INSTAGRAM_ACCOUNT_ID")
token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

print(f"Account ID: {acc_id}")
print(f"Token: {token[:20]}...{token[-10:]}")

# Drafts 폴더에서 최신 이미지 찾기
drafts = os.path.join(PROJECT_ROOT, 'Drafts')
images = sorted([f for f in os.listdir(drafts) if f.endswith('.png')])
print(f"Available images: {images}")

if images:
    img_path = os.path.join(drafts, images[-1])
    print(f"Using: {img_path}")
    
    # catbox 업로드
    with open(img_path, 'rb') as f:
        r = requests.post('https://catbox.moe/user/api.php', 
                         data={'reqtype':'fileupload'}, files={'fileToUpload': f})
        catbox_url = r.text.strip()
    print(f"Catbox URL: {catbox_url}")
    
    # 인스타그램 미디어 컨테이너 생성
    url = f"https://graph.instagram.com/v23.0/{acc_id}/media"
    payload = {
        "image_url": catbox_url,
        "caption": "Test #Arin",
        "access_token": token
    }
    print(f"\nPOST {url}")
    resp = requests.post(url, data=payload)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.text}")
