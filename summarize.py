from pathlib import Path
from llm import ask

def summarize(file_path: Path) -> str:
    """Summarize one incident report in three sentences."""
    loaded_text = file_path.read_text()
    prompt = (
        "Summarize the following report. "
        "Use one line each for the issue, the root cause and the fix."
        f"\n\n<report>\n{loaded_text}\n</report>"
    )
    return ask(prompt)

if __name__ == "__main__":
    print(summarize(Path("reports/aws-s3-2017.txt")))
    print(summarize(Path("reports/cloudflare-2020.txt")))
    print(summarize(Path("reports/slack-2021.txt")))