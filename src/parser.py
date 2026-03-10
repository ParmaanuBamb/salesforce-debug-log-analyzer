import re

def parse_log(file_path):

    triggers = []
    flows = []

    with open(file_path, "r") as file:
        for line in file:

            if "CODE_UNIT_STARTED" in line and "Trigger" in line:
                match = re.search(r'\|([A-Za-z0-9_]*Trigger)', line)
                if match:
                    triggers.append(match.group(1))

            if "FLOW_START_INTERVIEW" in line:
                parts = line.split("|")
                if len(parts) > 1:
                    flows.append(parts[-1].strip())

    return triggers, flows