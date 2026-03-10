from src.parser import parse_log
from src.analyzer import analyze
from src.report import generate_report

log_file = "logs/sample_log.txt"

events = parse_log(log_file)

analysis = analyze(events)

generate_report(analysis)