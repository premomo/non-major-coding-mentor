import os
import shutil
import unittest
from src.data_loader import load_documents, chunk_documents

class TestDataLoader(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """테스트용 임시 데이터 디렉토리 생성"""
        cls.test_dir = "tests/temp_data"
        os.makedirs(cls.test_dir, exist_ok=True)
        
        # 하위 디렉토리 및 파일 생성
        os.makedirs(f"{cls.test_dir}/terms", exist_ok=True)
        with open(f"{cls.test_dir}/terms/stack.md", "w", encoding="utf-8") as f:
            f.write("# 스택(Stack)\n\n스택은 LIFO 구조입니다. 데이터를 쌓는 방식입니다.")
            
        os.makedirs(f"{cls.test_dir}/problems", exist_ok=True)
        with open(f"{cls.test_dir}/problems/two_sum.md", "w", encoding="utf-8") as f:
            f.write("# Two Sum\n\n이 문제는 배열에서 합이 타겟인 두 숫자를 찾는 문제입니다.")

    @classmethod
    def tearDownClass(cls):
        """테스트용 임시 데이터 디렉토리 삭제"""
        if os.path.exists(cls.test_dir):
            shutil.rmtree(cls.test_dir)

    def test_load_documents(self):
        """문서 로딩 기능 테스트"""
        docs = load_documents(self.test_dir)
        self.assertEqual(len(docs), 2)
        
        # 메타데이터에 파일 경로가 포함되어 있는지 확인
        sources = [doc.metadata['source'] for doc in docs]
        self.assertTrue(any("stack.md" in s for s in sources))
        self.assertTrue(any("two_sum.md" in s for s in sources))

    def test_chunk_documents(self):
        """문서 분할 기능 테스트"""
        docs = load_documents(self.test_dir)
        # 매우 작은 조각으로 분할하여 청크가 여러 개 생기도록 유도
        chunks = chunk_documents(docs, chunk_size=10, chunk_overlap=2)
        
        self.assertGreater(len(chunks), len(docs))
        self.assertIn('source', chunks[0].metadata)
        self.assertIn('start_index', chunks[0].metadata)

if __name__ == "__main__":
    unittest.main()
