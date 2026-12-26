from pathlib import Path
from extract import extract_with_retry
from skills import count_skills
from storage import load_result, save_result

REPORTS = Path("reports")
RESULTS = Path("results")

def run_all() -> list[dict]:
    """Extract every report, reusing saved results."""
    RESULTS.mkdir(exist_ok=True)
    incidents = []
    for path in sorted(REPORTS.glob("*.txt")):
        out_file = RESULTS/f"{path.stem}.json"
        data = load_result(out_file)
        if data is None:
            data = extract_with_retry(path).model_dump()       # extract, convert to a dict, save it
            save_result(out_file, data)
        incidents.append(data)
    return incidents

if __name__ == "__main__":
    incidents = run_all()
    categories = []       # a list with each incident's cause_category
    for incident in incidents:
        categories.append(incident["cause_category"])
    counts = count_skills([categories])
    # print the counts, most common first
    for count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
        print(f"{count[0]} : {count[1]}")