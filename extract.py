from pathlib import Path

from pydantic import ValidationError

import incident
from incident import Incident
from llm import client

def extract_with_retry(file_path: Path, tokens: int = 4000, attempts: int = 3) -> Incident:
    """Try again with more tokens when the ans is unusable"""
    token_num = tokens
    for attempt in range (1, attempts+1):
        try:
            return extract(file_path, token_num)
        except (RuntimeError, ValidationError) as e:
            print(f"Attempt {attempt} failed: {e}")
            token_num = token_num * 2
    raise RuntimeError(f"Failed after {attempts} attempts")

def extract(file_path: Path, tokens: int = 4000) -> Incident:
    """Extract the incident fields from one report."""
    report = file_path.read_text()
    prompt = (
        "Extract the incident details from the following report. "
        "Use only facts stated in the report and do not guess the missing details. "
        "Root cause can be inferred from the report facts if not explicitly stated, "
        "but do not use outside knowledge."
        f"\n\n<report>\n{report}\n</report>"
    )
    message = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=tokens,
        messages=[{"role":"user", "content":prompt}],
        output_format=Incident,
    )
    if message.stop_reason != "end_turn":
        raise RuntimeError(f"No usable answer: {message.stop_reason}")
    return message.parsed_output

if __name__ == "__main__":
    # incident = extract(Path("reports/cloudflare-2020.txt"))

    # incident = extract(Path("reports/aws-s3-2017.txt"))
    # incident = extract(Path("reports/aws-s3-2017.txt"), 300)
    # incident = extract(Path("reports/aws-s3-2017.txt"), 800)

    # incident = extract_with_retry(Path("reports/aws-s3-2017.txt"), 300)
    # incident = extract_with_retry(Path("reports/aws-s3-2017.txt"), 20)
    incident = extract_with_retry(Path("reports/aws-s3-2017.txt"))
    print(incident.model_dump_json(indent=2))
