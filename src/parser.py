def parse_log(file_path):

    events = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.split("|")

            if len(parts) > 1:
                events.append(parts[1])

    return events