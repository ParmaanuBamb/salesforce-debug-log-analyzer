def generate_report(data):

    print("===== DEBUG LOG ANALYSIS =====")

    print(f"SOQL Queries: {data['soql']}")
    print(f"DML Operations: {data['dml']}")
    print(f"Flows Executed: {data['flows']}")

    if data["soql"] > 80:
        print("⚠ Warning: SOQL limit approaching")