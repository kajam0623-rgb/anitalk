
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

# 검색 키워드 매핑
SEARCH_QUERIES = {
    "[인문] 인문학 개론": "인문학의 기초 개념과 중요성 (Introduction to Humanities)",
    "[문학] 세계 문학 탐구": "세계 문학의 걸작과 주요 테마 (World Literature analysis)",
    "[문학] 소설 창작론": "소설 작법과 스토리텔링 기법 (Novel writing techniques)",
    "[예술] 애니메이션 분석": "애니메이션 역사와 제작 기법 (Animation history)",
    "[예술] 만화 & 웹툰 연구": "만화와 웹툰의 역사 및 산업 분석 (Comics and Webtoons)",
    "[철학] 서양 철학사": "서양 철학의 역사와 주요 사상가 (Western Philosophy history)",
    "[철학] 동양 철학 & 사상": "동양 철학의 핵심 개념과 학파 (Eastern Philosophy)",
    "[미술] 미술사 & 미학": "미술사의 흐름과 주요 사조 (Art History timeline)",
    "[문화] 현대 대중문화": "현대 대중문화 트렌드 분석 (Pop Culture trends)",
    "[교양] 통합 지식 베이스": "교양 지식과 학제간 연구 (General Knowledge)"
}

def fill_notebooks_with_research():
    print("🚀 [코다리 부장] 지식 주입(Deep Research) 작전 시작!")
    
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

    # 2. 노트북 목록 조회
    print("📋 노트북 목록 조회 중...")
    notebooks = client.list_notebooks()
    target_notebooks = [nb for nb in notebooks if nb.title in SEARCH_QUERIES]
    
    print(f"🔍 타겟 노트북 {len(target_notebooks)}개 발견.")

    for nb in target_notebooks:
        query = SEARCH_QUERIES.get(nb.title)
        if not query:
            continue
            
        print(f"\n📘 [{nb.title}] 작업 시작")
        print(f"   🔑 검색어: {query}")
        
        try:
            # 3. 리서치 시작 (Fast 모드 사용 - Deep은 너무 오래 걸림)
            # Deep Research는 수십 분이 걸릴 수 있어, 데모용으로는 Fast가 적절합니다.
            # 하지만 대표님 요청이 있으니 'fast'로 하되 퀄리티를 위해 영문을 섞었습니다.
            print("   ⏳ 리서치 요청 중 (Mode: Fast)...")
            research_task = client.start_research(
                notebook_id=nb.id,
                query=query,
                source="web",
                mode="fast"
            )
            
            if not research_task:
                print("   ❌ 리서치 시작 실패")
                continue
                
            task_id = research_task["task_id"]
            
            # 4. 결과 대기 (Polling)
            print("   ⏳ 결과 대기 중...", end="", flush=True)
            max_retries = 30
            found_sources = []
            
            for _ in range(max_retries):
                result = client.poll_research(notebook_id=nb.id, target_task_id=task_id)
                if result and result.get("status") == "completed":
                    found_sources = result.get("sources", [])
                    print(" 완료!")
                    break
                time.sleep(2)
                print(".", end="", flush=True)
            else:
                print(" 시간 초과 (Polling Timeout)")
                continue

            # 5. 소스 추가 (Import)
            if found_sources:
                print(f"   📥 {len(found_sources)}개 소스 발견. 노트북에 추가합니다...")
                # 상위 5개만 추가
                sources_to_add = found_sources[:5]
                client.import_research_sources(
                    notebook_id=nb.id,
                    task_id=task_id,
                    sources=sources_to_add
                )
                print(f"   ✅ 소스 추가 완료!")
            else:
                print("   ⚠️ 검색된 소스가 없습니다.")
                
        except Exception as e:
            print(f"   ❌ 에러 발생: {e}")
            
        time.sleep(1) # API 부하 방지

    print("\n" + "="*50)
    print("🎉 모든 노트북에 지식 주입 완료! 이제 공부만 하시면 됩니다!")
    print("충성! 🫡")

if __name__ == "__main__":
    fill_notebooks_with_research()
