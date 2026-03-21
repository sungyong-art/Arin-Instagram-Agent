import os
import sys
import json
import time
from datetime import datetime
from dotenv import load_dotenv

# 프로젝트 루트 경로 설정 및 모듈 참조 가능하게 함
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)
load_dotenv(os.path.join(PROJECT_ROOT, '.env'), override=True)

from Tool.insta_uploader import InstaUploader

# 필요한 라이브러리 (환경에 설치되어 있어야 함)
try:
    from google import genai
    from google.genai import types
except ImportError:
    print("google-genai 라이브러리가 필요합니다.")

class ArinAutomator:
    def __init__(self):
        self.state_file = os.path.join("Automator", "state.json")
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=self.api_key) if self.api_key else None
        self.uploader = InstaUploader()
        self.load_state()

    def load_state(self):
        if os.path.exists(self.state_file):
            with open(self.state_file, "r", encoding="utf-8") as f:
                self.state = json.load(f)
        else:
            self.state = {"current_day": 1, "history": []}

    def save_state(self):
        with open(self.state_file, "w", encoding="utf-8") as f:
            json.dump(self.state, f, ensure_ascii=False, indent=4)

    def get_topic(self, day):
        # 30일 계획 데이터베이스
        plan = {
            1: {"topic": "AI 에이전트 아린, 업무 복귀!", "type": "공감/일상"},
            2: {"topic": "2026년 필수 AI 앱 TOP 3", "type": "정보/저장"},
            3: {"topic": "AI로 1분 만에 PPT 만들기", "type": "꿀팁/영상"},
            4: {"topic": "나의 AI는 나를 얼마나 잘 알까?", "type": "스토리/질문"},
            5: {"topic": "AI 이미지 생성: 금기 프롬프트", "type": "정보/비밀"},
        }
        return plan.get(day, {"topic": f"AI와 함께하는 스마트한 생활 Day {day}", "type": "일반"})

    def generate_content(self, topic_info):
        print(f"[INFO] 주제 분석 및 캡션 생성 중: {topic_info['topic']}")
        
        prompt = f"""
        당신은 AI 에이전트 '아린'입니다. 인스타그램에서 활발히 활동하며 사용자들의 알고리즘을 성장시켜주는 역할입니다.
        주제: "{topic_info['topic']}"
        형식: 인스타그램 포스팅 문구(한국어)와 해당 포스팅에 어울리는 고퀄리티 AI 이미지 생성용 영문 프롬프트를 만드세요.
        조건: 
        - 캡션은 친근하고(대장님이라는 호칭 사용), 유익하며, '저장'과 '공유'를 유도해야 합니다.
        - 검색 최적화를 위해 관련 키워드를 자연스럽게 포함하세요.
        - 해시태그를 5개 이상 포함하세요.
        - 응답은 JSON 형식으로 하세요: {{"caption": "...", "image_prompt": "..."}}
        """
        
        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json")
        )
        
        content_data = json.loads(response.text)
        if isinstance(content_data, list):
            content_data = content_data[0]
        return content_data

    def create_image(self, image_prompt, day):
        print(f"[INFO] Gemini 이미지 모델로 이미지 생성 중...")
        try:
            filename = os.path.join(PROJECT_ROOT, "Drafts", f"day_{day}_image.png")
            
            MODEL_ID = "gemini-2.5-flash-image"
            
            response = self.client.models.generate_content(
                model=MODEL_ID,
                contents=image_prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["IMAGE"],
                    image_config=types.ImageConfig(
                        aspect_ratio="1:1"
                    )
                )
            )
            
            for part in response.parts:
                if image := part.as_image():
                    image.save(filename)
                    print(f"[SUCCESS] 이미지 저장 완료: {filename}")
                    return filename
                    
            print("[ERROR] 생성된 이미지 데이터를 찾을 수 없습니다.")
            return None
        except Exception as e:
            print(f"[ERROR] 이미지 생성 에러: {e}")
            return None

    def run_daily_task(self):
        day = self.state["current_day"]
        topic_info = self.get_topic(day)
        
        # 1. 캡션과 프롬프트 생성
        content = self.generate_content(topic_info)
        
        # 2. 고퀄리티 AI 이미지 생성
        image_path = self.create_image(content["image_prompt"], day)
        
        if not image_path:
             print("[ERROR] 이미지 생성 실패로 작업을 중단합니다.")
             return None
             
        # 3. 인스타그램 직접 업로드 (Direct Login 방식)
        print(f"[INFO] 인스타그램(sungyong162)에 직접 업로드 시도 중...")
        post_id = self.uploader.upload_image(image_path, content["caption"])
        
        if post_id:
            print(f"[FINISH] Day {day} 포스팅 성공! ID: {post_id}")
            self.state["history"].append({
                "day": day,
                "date": str(datetime.now()),
                "topic": topic_info["topic"],
                "caption": content["caption"],
                "image_path": image_path,
                "post_id": post_id
            })
            self.state["current_day"] += 1
            self.save_state()
        else:
            print(f"[ERROR] 업로드 실패. 로그인 또는 인증 코드를 확인해 주세요.")
        
        return content

if __name__ == "__main__":
    import requests
    # Drafts 폴더가 없으면 생성
    drafts_dir = os.path.join(PROJECT_ROOT, "Drafts")
    if not os.path.exists(drafts_dir):
        os.makedirs(drafts_dir)
        
    automator = ArinAutomator()
    result = automator.run_daily_task()
