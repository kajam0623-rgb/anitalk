import requests
from bs4 import BeautifulSoup
import re

# 원장님이 주신 5개 보석함 💎
GEM_URLS = [
    "https://gemini.google.com/gem/1QETtcAi4o_eQjK4CmS83zOa6eCKyQdW7?usp=sharing",
    "https://gemini.google.com/gem/133EqXhXWG0iVxRjJqewJy_qj2VWJyguz?usp=sharing",
    "https://gemini.google.com/gem/1q4CMyKgg8UcSxhyxNHWqDVDS9wjOu-hE?usp=sharing",
    "https://gemini.google.com/gem/1Fp1QQQ84iqKxTN6hsN5kzM8tVlywbuY9?usp=sharing",
    "https://gemini.google.com/gem/1xpWbmzdMxZZ1RGglAosNF9GMB773n6wP?usp=sharing"
]

def analyze_gems():
    print("💎 원장님의 젬(Gem) 분석 중...\n")
    
    results = []
    
    for i, url in enumerate(GEM_URLS):
        print(f"🔍 Gem #{i+1} 분석 중...", end="")
        try:
            # 구글 페이지 요청 (User-Agent를 일반 브라우저처럼 위장)
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            }
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 메타 태그에서 정보 추출 (OG Tag 활용)
                title = soup.find("meta", property="og:title")
                desc = soup.find("meta", property="og:description")
                
                title_text = title["content"] if title else f"Gem #{i+1}"
                desc_text = desc["content"] if desc else "설명이 없습니다."
                
                # "Gemini - " 접두어 제거 (깔끔하게)
                title_text = title_text.replace("Gemini - ", "")
                
                print(f" 완료! -> [{title_text}]")
                results.append({
                    "url": url,
                    "title": title_text,
                    "description": desc_text
                })
            else:
                print(f" 실패 (접속 불가: {response.status_code})")
                results.append({
                    "url": url,
                    "title": f"Gem #{i+1} (로딩 실패)",
                    "description": "다시 확인해주세요."
                })
                
        except Exception as e:
            print(f" 에러: {e}")
            results.append({
                    "url": url,
                    "title": f"Gem #{i+1} (에러)",
                    "description": f"에러 발생: {e}"
                })
            
    return results

if __name__ == "__main__":
    analyze_gems()
