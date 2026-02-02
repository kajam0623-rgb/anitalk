
import json
import os
import sys
import time
from pathlib import Path

# Add site-packages path
site_packages_path = r"C:\Users\닥터원츠\AppData\Roaming\uv\tools\notebooklm-mcp-server\Lib\site-packages"
sys.path.append(site_packages_path)

try:
    from notebooklm_mcp.api_client import NotebookLMClient
    from notebooklm_mcp.auth import load_cached_tokens
except ImportError as e:
    print(f"Error importing libraries: {e}")
    sys.exit(1)

# 추가할 5개 주제와 검색 키워드 (5번 AEO/GEO로 교체 완료)
NEW_PROJECTS = {
    "[마케팅] 치과 환자 심리 & 상담 AI": "dental patient psychology sales scripts AI chatbot consultation",
    "[마케팅] 지역 기반(SEO) 치과 브랜딩": "dental clinic local SEO branding strategies AI marketing blog",
    "[AI 활용] 치과용 생성형 AI 콘텐츠 제작": "generative AI for dental marketing content creation instagram",
    "[데이터] 환자 관리(CRM) 및 재방문 자동화": "dental CRM patient retention strategies AI data analysis",
    "[마케팅] AEO & GEO 최적화 전략": "AEO Answer Engine Optimization GEO Generative Engine Optimization strategies for dental marketing Perplexity SearchGPT"
}

def create_and_fill_dental_notebooks():
    print("🚀 [코다리 부장] '치과 AI 마케팅' 특공대 건설 작전 시작!")
    
    # 1. 인증 로드
    tokens = load_cached_tokens()
    if not tokens or not tokens.cookies:
        print("❌ 인증 정보 없음. 먼저 인증을 진행해주세요.")
        return

    client = NotebookLMClient(
        cookies=tokens.cookies,
        csrf_token=tokens.csrf_token,
        session_id=tokens.session_id
    )
    
    total_count = len(NEW_PROJECTS)
    current_idx = 0

    for title, query in NEW_PROJECTS.items():
        current_idx += 1
        print(f"\n🏗️ [{current_idx}/{total_count}] '{title}' 작업 중...")
        
        try:
            # 2. 노트북 생성
            print(f"   🔨 노트북 생성 중...", end="", flush=True)
            notebook = client.create_notebook(title=title)
            
            if not notebook:
                print(" 실패 (API 응답 없음)")
                continue
            
            print(f" 완료! (ID: {notebook.id})")
            
            # 3. 리서치 실행 (Fast Mode)
            print(f"   🔍 지식 주입 중 (Keyword: {query})...")
            research_task = client.start_research(
                notebook_id=notebook.id,
                query=query,
                source="web",
                mode="fast"
            )
            
            if not research_task:
                print("   ❌ 리서치 시작 실패")
                continue
            
            task_id = research_task["task_id"]
            
            # 4. 결과 대기
            print("   ⏳ 자료 수집 대기 중...", end="", flush=True)
            for _ in range(30):
                result = client.poll_research(notebook_id=notebook.id, target_task_id=task_id)
                if result and result.get("status") == "completed":
                    found_sources = result.get("sources", [])
                    print(" 완료!")
                    
                    # 5. 소스 추가
                    if found_sources:
                        # 상위 7개 추가
                        sources_to_add = found_sources[:7]
                        client.import_research_sources(
                            notebook_id=notebook.id,
                            task_id=task_id,
                            sources=sources_to_add
                        )
                        print(f"   📥 {len(sources_to_add)}개 핵심 자료 탑재 완료!")
                    break
                time.sleep(2)
                print(".", end="", flush=True)
            else:
                print(" 시간 초과")
                
        except Exception as e:
            print(f"   ❌ 에러 발생: {e}")
            
        time.sleep(2) 

    print("\n" + "="*50)
    print("🎉 치과 마케팅 AI 특공대 5개 부대 창설 완료!")
    print("특히 5번 [AEO & GEO] 부대는 최신 무기로 무장했습니다! 충성! 🫡")

if __name__ == "__main__":
    create_and_fill_dental_notebooks()
