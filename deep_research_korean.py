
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

# 한국형 심층 리서치를 위한 키워드 매핑
KOREAN_DEEP_QUERIES = {
    "[마케팅] 치과 환자 심리 & 상담 AI": "한국 치과 환자 상담 스크립트 모음 및 진상 환자 컴플레인 대처 매뉴얼",
    "[마케팅] 지역 기반(SEO) 치과 브랜딩": "네이버 지도 플레이스 상위노출 알고리즘 및 2025 치과 블로그 마케팅 성공 사례",
    "[AI 활용] 치과용 생성형 AI 콘텐츠 제작": "국내 병원 인스타그램 릴스 마케팅 우수 사례 및 숏폼 트렌드 분석",
    "[데이터] 환자 관리(CRM) 및 재방문 자동화": "치과 환자 관리 CRM 프로그램 비교 및 리콜 문자 성공률 높이는 문구 예시",
    "[마케팅] AEO & GEO 최적화 전략": "한국형 AI 검색 엔진 최적화 전략 (네이버 큐:, 루시아, 뤼튼 등) 병원 노출 방법"
}

def deep_research_korean_dental():
    print("🚀 [코다리 부장] 'K-덴탈 심층 리서치(Deep Research)' 작전 시작!")
    print("⚠️ 주의: Deep Research는 시간이 오래 걸립니다. (각 2~5분 소요 예상)")
    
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
    notebooks = client.list_notebooks()
    target_notebooks = [nb for nb in notebooks if nb.title in KOREAN_DEEP_QUERIES]
    
    print(f"🔍 타겟 노트북 {len(target_notebooks)}개 발견.")

    for nb in target_notebooks:
        query = KOREAN_DEEP_QUERIES.get(nb.title)
        print(f"\n🇰🇷 [{nb.title}] 작업 시작")
        print(f"   🔑 심층 검색어: {query}")
        
        try:
            # 3. Deep Research 실행
            # mode="deep"은 웹 소스만 가능, 시간이 오래 걸림
            print("   ⏳ Deep Research 요청 중 (시간이 좀 걸립니다)...")
            research_task = client.start_research(
                notebook_id=nb.id,
                query=query,
                source="web",
                mode="deep" # 🔥 진짜 Deep 모드!
            )
            
            if not research_task:
                print("   ❌ 리서치 시작 실패")
                continue
            
            task_id = research_task["task_id"]
            
            # 4. 결과 대기 (Deep은 오래 걸리므로 타임아웃을 길게 잡음)
            print("   ⏳ 심층 분석 중 (최대 5분 대기)...", end="", flush=True)
            
            # Deep Research는 결과가 [None, title, None, 5, ...] 형태의 소스로 나옴
            # 그리고 리포트(마크다운)가 생성됨.
            # poll_research 함수가 이를 처리해서 'report' 필드에 내용을 담아줄 것임.
            # 하지만 import_research_sources는 'web'이나 'drive' 소스만 import 가능할 수 있음.
            # Deep Research의 결과인 'Deep Report' 자체를 소스로 추가해야 함.
            # API 상 Deep Report는 별도의 소스 타입이거나, 텍스트로 추가해야 할 수도 있음.
            
            # 일단 poll을 길게 돌림 (150 * 2초 = 300초 = 5분)
            for _ in range(150):
                result = client.poll_research(notebook_id=nb.id, target_task_id=task_id)
                if result and result.get("status") == "completed":
                    print(" 완료!")
                    
                    # Deep Research는 'report'라는 마크다운 텍스트를 생성함.
                    # 이를 '텍스트 소스'로 추가하는 것이 가장 확실함.
                    deep_report = result.get("report", "")
                    
                    if deep_report:
                        print(f"   📄 심층 리포트 생성됨 ({len(deep_report)}차). 노트북에 저장합니다...")
                        client.add_text_source(
                            notebook_id=nb.id,
                            text=deep_report,
                            title=f"대한민국 치과 심층 리서치: {query[:20]}..."
                        )
                        print("   ✅ 리포트 저장 완료!")
                    else:
                        print("   ⚠️ 리포트 내용이 비어있습니다. (Fast 모드 결과일 수 있음)")
                        # 혹시 모르니 소스 import 시도
                        found_sources = result.get("sources", [])
                        if found_sources:
                            client.import_research_sources(
                                notebook_id=nb.id,
                                task_id=task_id,
                                sources=found_sources[:5]
                            )
                            print("   📥 관련 소스 추가 완료")
                    break
                time.sleep(2)
                print(".", end="", flush=True)
            else:
                print(" 시간 초과 (Deep Research가 너무 오래 걸립니다)")
                
        except Exception as e:
            print(f"   ❌ 에러 발생: {e}")
            
        time.sleep(1)

    print("\n" + "="*50)
    print("🎉 K-덴탈 심층 리서치 완료! 한국형 데이터가 꽉 찼습니다!")
    print("충성! 🫡")

if __name__ == "__main__":
    deep_research_korean_dental()
