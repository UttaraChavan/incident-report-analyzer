from pathlib import Path

from incident import Incident
from llm import client

def extract(file_path: Path) -> Incident:
    """Extract the incident fields from one report."""
    report = file_path.read_text()
    prompt = (
        "Extract the incident details from the following report. "
        "Use only facts stated in the report and do not guess the missing details. "
        "Root cause can be inferred from the report facts if not explicitly stated"
        f"\n\n<report>\n{report}\n</report>"
    )
    message = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=4000,
        messages=[{"role":"user", "content":prompt}],
        output_format=Incident,
    )
    if message.stop_reason != "end_turn":
        raise RuntimeError(f"No usable answer: {message.stop_reason}")
    return message.parsed_output

if __name__ == "__main__":
    incident = extract(Path("reports/cloudflare-2020.txt"))
    # incident = extract(Path("reports/aws-s3-2017.txt"))
    print(incident.model_dump_json(indent=2))
