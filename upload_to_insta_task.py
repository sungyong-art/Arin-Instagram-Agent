from Tool.insta_uploader import InstaUploader

def main():
    uploader = InstaUploader()
    
    image_url = "https://i.imgur.com/YYYnZHn.jpeg"
    caption = (
        "인공지능 이미지 생성, 어렵지 않아요! 🎨✨\n\n"
        "많은 분들이 물어보시는 'AI로 어떻게 이런 이미지를 만드나요?'에 대한 답을 준비했습니다. "
        "핵심은 바로 '프롬프트(Prompt)'입니다! 💡\n\n"
        "오늘 포스팅에 사용된 이미지는 아래 프롬프트로 생성되었습니다:\n\n"
        "📝 Prompt: 'A high-quality, modern, and vibrant scene showing a diverse group of people in a creative studio, excitedly looking at a large glowing screen that displays a beautiful AI-generated landscape being created from text. The room is filled with creative tools, soft neon lighting, and a futuristic atmosphere. Cinematic lighting, 8k resolution, premium feel.'\n\n"
        "🌈 프롬프트 작성 꿀팁!\n"
        "1. 구체적으로 묘사하세요 (인물, 장소, 행동)\n"
        "2. 분위기를 더하세요 (Vibrant, Futuristic)\n"
        "3. 품질 키워드 활용 (8k, Cinematic lighting)\n\n"
        "여러분도 자신만의 상상을 현실로 만들어보세요! 🚀\n\n"
        "#AI이미지 #인공지능 #프롬프트공부 #이미지생성 #디지털아트 #ArinAgent #AI교육 #AIArt #PromptEngineering"
    )
    
    post_id = uploader.upload_image(image_url, caption)
    if post_id:
        print(f"✅ 포스팅 성공! ID: {post_id}")
    else:
        print("❌ 포스팅 실패")

if __name__ == "__main__":
    main()
