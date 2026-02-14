# 🤖 비전공자를 위한 코딩테스트 멘토 챗봇

> **"코딩 테스트, 이제 어렵게 느끼지 마세요! 친절한 멘토가 비유와 예시로 쉽게 설명해드립니다."**

이 프로젝트는 코딩 테스트를 준비하는 비전공자들을 위해 복잡한 알고리즘과 자료구조 개념을 일상적인 언어로 풀어주는 RAG(Retrieval-Augmented Generation) 기반 인공지능 챗봇입니다.

---

## 1. 🌟 프로젝트 소개
코딩 테스트 공부 중 마주치는 수많은 전문 용어들... 입문자에게는 너무나 높게만 느껴지는 벽입니다. 본 프로젝트는 **LangChain**, **LangGraph**, 그리고 **OpenAI**를 활용하여 사용자의 수준에 맞춘 맞춤형 설명을 제공합니다. 특히 **RAG 기술**을 통해 검증된 학습 자료를 바탕으로 정확한 정보만을 전달합니다.

## 2. ✨ 주요 기능
- **쉬운 모드 (Easy Mode)**: 비유와 실생활 예시를 사용한 친절한 설명 제공 🎯
- **멀티턴 대화 메모리**: 이전 대화 맥락을 기억하여 연속적인 질문 대응 가능 🧠
- **RAG 기반 답변**: 신뢰할 수 있는 데이터셋에서 관련 정보를 검색하여 답변 생성 🔍
- **샘플 질문 기능**: 무엇을 물어봐야 할지 모르는 사용자를 위한 원클릭 질문 버튼 💡
- **참고 문서 출처 표시**: 답변의 근거가 되는 원본 문서 정보 제공 📚

## 3. 🛠 기술 스택
- **Language**: Python 3.9+
- **Framework**: LangChain, LangGraph
- **LLM**: OpenAI GPT-4o-mini
- **Vector DB**: ChromaDB
- **UI**: Streamlit
- **Library**: `langchain-openai`, `langchain-community`, `python-dotenv`, `pytest`

## 4. ⚙️ 설치 방법

먼저 리포지토리를 클론한 후 아래 명령어를 순서대로 실행하세요.

```bash
# 의존성 패키지 설치
pip install -r requirements.txt

# .env 파일 설정 (OpenAI API 키 입력)
copy .env.example .env
# 이후 .env 파일을 열어 OPENAI_API_KEY=your_api_key_here 를 입력하세요.
```

## 5. 🚀 사용 방법

```bash
# 1. 벡터 저장소 초기화 (최초 1회 또는 데이터 추가 시)
PYTHONPATH=. python src/vectorstore.py

# 2. Streamlit 앱 실행
streamlit run app.py
```

## 6. 📁 데이터셋 구성
학습 데이터는 `data/` 디렉토리에 프로젝트 목적별로 구분되어 관리됩니다.
- `terms/`: 알고리즘, 자료구조 등 핵심 개념 정리 (80여 개 문서)
- `problems/`: 레벨별 코딩 테스트 예제 및 풀이 전략
- `mistakes/`: 초보자가 자주 하는 실수 및 디버깅 팁

## 7. 🗺 향후 계획 (Phase 2)
- **코드 리뷰 기능**: 사용자가 작성한 코드를 분석하고 최적화 제안 💻
- **사용자 커스텀 데이터 추가**: 개인적인 학습 노트를 업로드하여 나만의 멘토 구축 📝
- **음성 대화 인터페이스**: 오디오 입력 및 TTS 지원 🎙️
- **학습 대시보드**: 대화 통계 및 성취도 시각화 📊

## 8. 📄 라이센스
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
**Happy Coding! 🚀**
