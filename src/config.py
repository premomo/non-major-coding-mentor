from dotenv import load_dotenv
import os

# .env 파일에서 환경 변수를 로드합니다.
load_dotenv()

class Config:
    """
    프로젝트의 전역 설정을 관리하는 클래스입니다.
    환경 변수 및 모델 관련 파라미터를 중앙에서 제어합니다.
    """
    # OpenAI API 키 (환경 변수에서 로드)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # RAG 모델 설정
    EMBEDDING_MODEL = "text-embedding-3-small"
    CHAT_MODEL = "gpt-4o-mini"
    
    # 텍스트 분할(Chunking) 설정
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    
    # 벡터 DB 저장 경로
    CHROMA_PERSIST_DIR = "./chroma_db"

    @staticmethod
    def validate():
        """필수 설정값이 있는지 검증합니다."""
        if not Config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY가 .env 파일에 설정되어 있지 않습니다.")
        print("Configuration validated successfully.")

if __name__ == "__main__":
    # 설정 검증 실행
    try:
        Config.validate()
        print(f"Embedding Model: {Config.EMBEDDING_MODEL}")
        print(f"Persist Dir: {Config.CHROMA_PERSIST_DIR}")
    except Exception as e:
        print(f"Config Validation Error: {e}")
