from typing import Literal

from pydantic import BaseModel, Field

class Incident(BaseModel):
    title: str = Field(description="Short name for the incident")
    trigger: str = Field(description="The event that started the outage. "
                                     "Not the cause that made the outage possible. "
                                     "but do not use outside knowledge.")
    root_cause: str = Field(
        description="The underlying weakness that let the trigger cause an outage. "
                    "Not the trigger itself, and not the impact on users or systems."
    )
    cause_category: Literal["software_bug", "config_change", "capacity_limit", "missing_safeguard", "dependency_failure", "other"] \
        = Field(description="Category of root_cause, not of the trigger. "
    "If several fit, pick the one that best matches root_cause. "
    "software_bug: a defect in the code. "
    "config_change: a wrong or unsafe setting was itself the underlying weakness, "
    "not just the trigger. "
    "capacity_limit: a resource ran out, such as CPU, memory, threads or connections. "
    "missing_safeguard: a tool, process or system had no check or limit "
    "to stop a dangerous action or contain its effects. "
    "dependency_failure: a service or provider the team relied on failed. "
    "other: none of the above.")
    detection: str | None = Field(description="How the team found out, Use null if the report doesn't say")
    fix: str | None = Field(description="What restored service, Use null if the report doesn't say")
    prevention: list[str] = Field(description="Specific changes made or planned to avoid recurrence. "
                                              "Not the steps that remediated the issue. "
                                              "List each change once. Empty list if no action taken to avoid recurrence. "
                                              "Empty list if the report states none.")
    duration_minutes: int | None = Field(
        description="Minutes from the start of customer impact until service was restored. "
                    "Exclude later cleanup. Null if not stated."
    )


if __name__ == "__main__":
    incident = Incident(title = "Cloudflare outage on July 17, 2020",
                        trigger = "erroneous config update on a router in Atlanta",
                        root_cause = "Backbone routers had no limit on how many routes they accepted from one router, "
                                     "and those routes were preferred over local ones.",
                        cause_category="missing_safeguard",
                        detection=None,
                        fix="ATL router dropped from the backbone",
                        prevention=["Introduce a maximum-prefix limit on cloudflare backbone BGP sessions",
                                    "Change the BGP local-preference for local server routes"],
                        duration_minutes=27)

    print(incident.model_dump_json(indent=2))
