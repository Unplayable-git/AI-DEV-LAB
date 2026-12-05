"""A deterministic example of coordinator/specialist agent orchestration.

This is a local demonstration only. It does not connect to StarNet or an LLM.
"""
from dataclasses import dataclass


@dataclass
class Task:
    category: str
    description: str


@dataclass
class Result:
    specialist: str
    summary: str
    reviewed: bool = False


class Specialist:
    def __init__(self, name: str):
        self.name = name

    def handle(self, task: Task) -> Result:
        return Result(
            specialist=self.name,
            summary=f"{self.name} prepared an initial response for: {task.description}",
        )


class Coordinator:
    def __init__(self):
        self.specialists = {
            "game": Specialist("Game Development"),
            "research": Specialist("Research"),
            "automation": Specialist("Automation"),
        }

    def assign(self, task: Task) -> Result:
        specialist = self.specialists.get(task.category)
        if specialist is None:
            raise ValueError(f"Unsupported task category: {task.category}")
        return specialist.handle(task)


def review(result: Result) -> Result:
    """Apply a simple quality gate before a result is accepted."""
    if not result.summary.strip():
        raise ValueError("A result must contain a non-empty summary.")
    result.reviewed = True
    return result


def main() -> None:
    coordinator = Coordinator()
    tasks = [
        Task("game", "outline a small gameplay prototype"),
        Task("research", "compare two possible development approaches"),
        Task("automation", "identify a repetitive workflow to simplify"),
    ]

    for task in tasks:
        result = review(coordinator.assign(task))
        print(f"[{result.specialist}] {result.summary}")
        print(f"Reviewed: {result.reviewed}\n")


if __name__ == "__main__":
    main()
