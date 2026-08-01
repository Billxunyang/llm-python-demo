from dataclasses import dataclass,field
from typing import Optional

@dataclass
class RuntimeSnapshot:
    runtime_id: str
    completed_nodes: set[str] = field(default_factory=set)
    status: str = "running"

@dataclass
class Task:
    node_id: str

@dataclass
class TaskResult:
    node_id: str
    error: Optional[str] = None

@dataclass
class TaskOutcome:
    node_id: str
    success: bool
    error: Optional[str] = None

snapshot = RuntimeSnapshot(runtime_id= "1234567890")
task = Task(node_id= "node1")
task_result = TaskResult("node1", "An error occurred")
task_outcome = TaskOutcome("node1", False, "An error occurred")

print(snapshot)
print(task)
print(task_result)
print(task_outcome)