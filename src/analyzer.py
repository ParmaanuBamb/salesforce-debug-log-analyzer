from collections import Counter

def detect_recursion(triggers, flows):

    warnings = []

    trigger_counts = Counter(triggers)
    flow_counts = Counter(flows)

    for trigger, count in trigger_counts.items():
        if count > 1:
            warnings.append(
                f"⚠ Trigger {trigger} executed {count} times (possible recursion)"
            )

    for flow, count in flow_counts.items():
        if count > 1:
            warnings.append(
                f"⚠ Flow {flow} executed {count} times (possible recursion)"
            )

    return warnings