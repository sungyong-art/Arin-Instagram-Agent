import requests

def upload_to_catbox(file_path):
    url = "https://catbox.moe/user/api.php"
    files = {
        'fileToUpload': open(file_path, 'rb')
    }
    data = {
        'reqtype': 'fileupload'
    }
    
    try:
        response = requests.post(url, data=data, files=files)
        if response.status_code == 200:
            return response.text # direct link starting with https://files.catbox.moe/
        else:
            return f"Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Exception: {str(e)}"

if __name__ == "__main__":
    # Test with the day 1 image
    img_path = r"C:\Users\UserK\.gemini\antigravity\brain\e5dcc230-a65f-4e5a-b05b-d93df6ce57d5\day1_arin_back_to_work_1773989944390.png"
    result = upload_to_catbox(img_path)
    print(f"Result URL: {result}")
