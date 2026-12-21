# def greet(name: str, excited: bool = False) -> str:
#     if excited:
#         return f"Hi {name}!"
#     return f"Hi {name}"
#
# langs: list[str] = ['Java', 'Go']
# langs.append('Python')
# years: dict[str, int] = {'Java':10, 'Go':2}
# years['Python'] = 2
#
# for lang, year in years.items():
#     print(f"{lang}: {year}")
#
# short = [x.lower() for x in langs if len(x) < 5]
#
# print(f"{greet("Uttara", True)}, {short}")

def missing_skills(job_skilss: list[str], my_skills: list[str]) -> list[str]:
    """Return the job skills that I dont have"""
    res: list[str] = []
    skillset: dict[str, bool] = {}
    for mskill in my_skills:
        skillset[mskill.lower()] = 1

    for reqSkill in job_skilss:
        if reqSkill.lower() not in skillset:
            res.append(reqSkill)

    return res


def count_skills(job_skills: list[list[str]]) -> dict[str, int]:
    """Count how many times each skill appears"""
    res: dict[str, int] = {}

    for skillList in job_skills:
        for skill in skillList:
            res[skill.lower()] = res.get(skill.lower(), 0)+1

    return res


if __name__ == "__main__":
    assert missing_skills(["Java", "Python", "RAG"], ["java", "python"]) == ["RAG"]
    assert missing_skills([], ["java"]) == []
    assert count_skills([["Java", "RAG"],["java"]]) == {"java" : 2, "rag": 1}
    print("All Passed")