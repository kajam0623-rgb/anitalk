
import json
import os
import sys
from pathlib import Path
import time

# Add the site-packages path so we can import 'notebooklm_mcp'
# This path is where 'uv' installed the package.
site_packages_path = r"C:\Users\닥터원츠\AppData\Roaming\uv\tools\notebooklm-mcp-server\Lib\site-packages"
sys.path.append(site_packages_path)

try:
    from notebooklm_mcp.api_client import NotebookLMClient
    from notebooklm_mcp.auth import load_cached_tokens
except ImportError as e:
    print(f"Error importing libraries: {e}")
    sys.exit(1)

def create_notebooks():
    print("🚀 [코다리 부장] NotebookLM 자동 건설 작전 시작!")
    
    # 1. Load Authentication Tokens
    tokens = load_cached_tokens()
    if not tokens or not tokens.cookies:
        print("❌ 인증 정보가 없습니다. 'notebooklm-mcp-auth'를 먼저 실행해주세요.")
        return

    print("✅ 인증 정보 로드 완료!")

    # 2. Initialize Client
    client = NotebookLMClient(
        cookies=tokens.cookies,
        csrf_token=tokens.csrf_token,
        session_id=tokens.session_id
    )

    # 3. List of Notebooks to Create
    notebook_titles = [
        "[인문] 인문학 개론",
        "[문학] 세계 문학 탐구",
        "[문학] 소설 창작론",
        "[예술] 애니메이션 분석",
        "[예술] 만화 & 웹툰 연구",
        "[철학] 서양 철학사",
        "[철학] 동양 철학 & 사상",
        "[미술] 미술사 & 미학",
        "[문화] 현대 대중문화",
        "[교양] 통합 지식 베이스"
    ]

    created_count = 0
    
    for title in notebook_titles:
        print(f"🏗️ 생성 중: {title} ...", end="", flush=True)
        try:
            notebook = client.create_notebook(title=title)
            if notebook:
                print(f" [완료] (ID: {notebook.id})")
                created_count += 1
            else:
                print(" [실패] (API 응답 없음)")
        except Exception as e:
            print(f" [에러] {e}")
        
        # Be polite to the server
        time.sleep(2)

    print("-" * 50)
    print(f"🎉 총 {created_count}/{len(notebook_titles)}개 노트북 생성 완료!")
    print("대표님! 임무 완수했습니다! 충성! 🫡")

if __name__ == "__main__":
    create_notebooks()
