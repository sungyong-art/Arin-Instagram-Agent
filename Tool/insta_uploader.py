import os
import sys
from instagrapi import Client
from dotenv import load_dotenv

# 프로젝트 루트 설정
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(PROJECT_ROOT, '.env'), override=True)

class InstaUploader:
    def __init__(self):
        self.username = os.getenv("INSTAGRAM_USERNAME")
        self.password = os.getenv("INSTAGRAM_PASSWORD")
        self.cl = Client()
        
        if not self.username or not self.password:
            print("Error: INSTAGRAM_USERNAME or INSTAGRAM_PASSWORD not found in .env")
            sys.exit(1)

    def login(self):
        """인스타그램 로그인"""
        print(f"Logging in as {self.username}...")
        try:
            self.cl.login(self.username, self.password)
            print("Login successful!")
            return True
        except Exception as e:
            print(f"Login failed: {e}")
            return False

    def upload_image(self, image_path, caption):
        """이미지 업로드"""
        if not self.login():
            return None
            
        print(f"Uploading image: {image_path}")
        try:
            # instagrapi는 로컬 파일 경로를 바로 받습니다 (URL 필요 없음!)
            media = self.cl.photo_upload(image_path, caption)
            print(f"Upload successful! Media ID: {media.id}")
            return media.id
        except Exception as e:
            print(f"Upload failed: {e}")
            return None

if __name__ == "__main__":
    # 간단한 테스트
    uploader = InstaUploader()
    # uploader.upload_image("path/to/image.jpg", "Test Caption")
