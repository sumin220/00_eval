import json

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

# 1.5) 모델이 채워야 할 'JSON 양식(schema)'을 정의한다.
#      = 어떤 이름표 칸이 있어야 하고, 각 칸에 어떤 종류 값이 들어가야 하는지 적은 설계도
JOB_SCHEMA = {
    "type": "object",  # 전체 결과는 { } 모양의 객체다
    "properties": {  # 이 객체 안에 들어갈 칸(이름표)들
        "직무명": {"type": "string"},  # 문자열 한 개
        "요구기술": {"type": "array", "items": {"type": "string"}},  # 문자열 여러 개의 목록
        "연봉": {"type": "string"},
        "위치": {"type": "string"},
    },
    "required": ["직무명", "요구기술", "연봉", "위치"],  # 이 칸들은 반드시 채워야 함
    "additionalProperties": False,  # 양식에 없는 칸을 멋대로 추가하는 것 금지
}

# 2) Claude에 연결하는 '전화기'를 만든다. 키는 환경변수 ANTHROPIC_API_KEY에서 자동으로 읽음
client = anthropic.Anthropic()

# 3) 실제로 한 번 호출한다 — 이번엔 output_config로 위의 'JSON 양식'을 강제한다
message = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=1024,
    output_config={"format": {"type": "json_schema", "schema": JOB_SCHEMA}},
    messages=[
        {
            "role": "user",
            "content": f"다음 채용 공고에서 정보를 추출해줘:\n\n{job_posting}",
        }
    ],
)

# 4) 받은 답(JSON '문자열')을 진짜 파이썬 데이터(dict)로 바꾼다
data = json.loads(message.content[0].text)

# 5) 이제 칸 단위로 꺼내 쓸 수 있다 (아까는 에러 났던 동작!)
print("전체 데이터:", data)
print("직무명:", data["직무명"])
print("연봉:", data["연봉"])
print("요구기술 개수:", len(data["요구기술"]))
