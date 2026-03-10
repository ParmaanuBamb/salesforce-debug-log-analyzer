def analyze(events):

    result = {
        "soql": 0,
        "dml": 0,
        "flows": 0
    }

    for event in events:

        if "SOQL_EXECUTE_BEGIN" in event:
            result["soql"] += 1

        if "DML_BEGIN" in event:
            result["dml"] += 1

        if "FLOW_START" in event:
            result["flows"] += 1

    return result