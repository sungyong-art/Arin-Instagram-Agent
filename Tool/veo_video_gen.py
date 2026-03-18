import os
import time
from dotenv import load_dotenv

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("❌ google-genai 패키지가 없습니다.")
    exit(1)

def text_to_video(prompt, output_filename="result_text_to_video.mp4", aspect_ratio="16:9"):
    # 환경변수 로딩 및 클라이언트 설정
    # .env 파일 경로를 현재 작업 디렉토리 기준으로 설정합니다 (사용자 환경에 맞게 조정 가능)
    load_dotenv() 
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    if not GEMINI_API_KEY:
        print("❌ GEMINI_API_KEY 가 설정되지 않았습니다.")
        return

    client = genai.Client(api_key=GEMINI_API_KEY)
    VEO_MODEL_ID = "veo-3.1-generate-preview"

    print(f"🎬 [텍스트 -> 비디오] 모델 호출 중... (프롬프트: '{prompt}')")
    
    try:
        operation = client.models.generate_videos(
            model=VEO_MODEL_ID,
            prompt=prompt,
            config=types.GenerateVideosConfig(
                aspect_ratio=aspect_ratio,
                resolution="1080p",
                negative_prompt="텍스트, 자막, 저품질, 저해상도",
            ),
        )
    except Exception as e:
        print(f"❌ API 요청 에러: {e}")
        return

    while not operation.done:
        print("⏳ 영상 생성 렌더링 중... (15초 대기)")
        time.sleep(15)
        operation = client.operations.get(operation).result # operation 업데이트 방식 수정 필요할 수 있음

    if operation.error:
        print(f"❌ 동영상 생성 실패: {operation.error}")
        return

    # operation.result가 업데이트된 상태라면 사용
    _download_video(client, operation.generated_videos[0].video, output_filename)


def _download_video(client, vid_data, output_filename):
    print("✅ 영상 렌더링 완료. 다운로드 시작...")
    uri = getattr(vid_data, "uri", None)
    if uri and "files/" in uri:
        file_name_part = "files/" + uri.split("files/")[-1]
        try:
            downloaded_file = client.files.get(name=file_name_part)
            try:
                # API 버전에 따라 read() 또는 download() 방식이 다를 수 있음
                video_bytes = downloaded_file.read()
            except AttributeError:
                video_bytes = client.files.download(name=file_name_part)
            with open(output_filename, 'wb') as f:
                f.write(video_bytes)
            print(f"🎉 {output_filename} 저장 성공 ✨")
        except Exception as dl_err:
            print(f"❌ 다운로드 에러: {dl_err}. 임시 주소: {uri}")
    elif getattr(vid_data, "video_bytes", None):
        with open(output_filename, 'wb') as f:
            f.write(vid_data.video_bytes)
        print(f"🎉 {output_filename} 직접 바이트 저장 성공 ✨")

if __name__ == "__main__":
    # 테스트 프롬프트: 귀여운 비눗방울 캐릭터 설정
    test_prompt = "귀여운 비눗방울 캐릭터 두 명. 첫 번째가 '여기 너무 좁다!'라고 말하면 두 번째가 '배 터트려버리겠어!'라고 대답하고 몸으로 밀어버립니다."
    text_to_video(test_prompt)
