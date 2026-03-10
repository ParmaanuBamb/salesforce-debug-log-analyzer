from src.parser import parse_log
from src.analyzer import detect_recursion

triggers, flows = parse_log("logs/sample_log.txt")

warnings = detect_recursion(triggers, flows)

print("\n=== Recursion Detection ===")

for w in warnings:
    print(w)