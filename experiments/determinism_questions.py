import anthropic
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()
client = anthropic.Anthropic()

class Question(BaseModel):
    question: str
    options: list[str]
    answer: int

PROMPT = ("Write 1 quiz question about tokens with four options and the zero-based index of the correct answer.")

for run in range(1, 6):
    message = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=1000,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": PROMPT}],
        output_format=Question
    )
    q = message.parsed_output
    ok = len(q.options) == 4 and 0 <= q.answer < 4 and q.question.endswith("?")
    print(f"{run} {'PASS' if ok else 'FAIL'} {q.question} {q}")


