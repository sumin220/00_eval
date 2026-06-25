import anthropic

# 1) 지저분한 채용 공고 1개를 그냥 코드에 박아넣는다 (지금은 이거 하나로 충분)
job_posting = """
[채용] AI 엔지니어 모십니다 🚀🚀
저희는 LLM 기반 사내 검색 서비스를 만드는 스타트업이에요.
하는 일: RAG 파이프라인 구축, 프롬프트 튜닝, 평가 자동화
이런 분: 파이썬 능숙 / PyTorch 경험 있으면 가산점 / 영어 문서 잘 읽는 분
연봉: 면접 후 협의 (대략 6,000~9,000 생각 중이에요)
근무지: 서울 강남구, 주 2회 재택 가능합니다~
"""

# 2) Claude에 연결하는 '전화기'를 만든다. 키는 환경변수 ANTHROPIC_API_KEY에서 자동으로 읽음
client = anthropic.Anthropic()

# 3) 실제로 한 번 호출한다
message = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": f"다음 채용 공고에서 직무명, 요구기술, 연봉, 위치를 뽑아줘:\n\n{job_posting}",
        }
    ],
)

# 4) 받은 답을 그대로 화면에 출력한다
print(message.content[0].text)
