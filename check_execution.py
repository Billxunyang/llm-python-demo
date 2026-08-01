import json

with open("execution_result.json", "r", encoding="utf-8") as file:
    data = json.load(file)

expected = data["expected_nodes"]
actual = data["actual_completion_order"]

same_order = expected == actual
same_nodes = sorted(expected) == sorted(actual)

print("expected:", expected)
print("actual:", actual)
print("same_order:", same_order)
print("same_nodes:", same_nodes)