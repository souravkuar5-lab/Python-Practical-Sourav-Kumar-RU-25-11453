# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

LOG_FILE = "server.log"

def create_sample_log():
    sample = [
        "2026-12-18 09:00:00 INFO Server started successfully",
        "2026-12-18 09:01:00 INFO User login completed",
        "2026-12-18 09:02:00 WARNING High memory usage detected",
        "2026-12-18 09:03:00 INFO Request processed",
        "2026-12-18 09:04:00 ERROR Database connection failed",
        "2026-12-18 09:05:00 INFO Retry request started",
        "2026-12-18 09:06:00 INFO Request processed",
        "2026-12-18 09:07:00 WARNING Disk space running low",
        "2026-12-18 09:08:00 INFO User logout completed",
        "2026-12-18 09:09:00 ERROR File not found",
        "2026-12-18 09:10:00 INFO Backup started",
        "2026-12-18 09:11:00 INFO Backup completed",
        "2026-12-18 09:12:00 WARNING Slow response detected",
        "2026-12-18 09:13:00 INFO Request processed",
        "2026-12-18 09:14:00 ERROR Service unavailable",
        "2026-12-18 09:15:00 INFO Server health check passed",
        "2026-12-18 09:16:00 INFO User login completed",
        "2026-12-18 09:17:00 WARNING High memory usage detected",
        "2026-12-18 09:18:00 INFO Request processed",
        "2026-12-18 09:19:00 INFO Server stopped"
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("\\n".join(sample) + "\\n")

def main():
    create_sample_log()
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    severity = Counter()
    words = Counter()
    for line in lines:
        parts = line.split()
        if len(parts) >= 3:
            severity[parts[2]] += 1
        words.update(word.strip(".,:!?").lower() for word in parts[3:])
    report = [
        "SERVER LOG ANALYSIS REPORT",
        f"Total lines: {len(lines)}",
        f"Total words: {sum(len(line.split()) for line in lines)}",
        f"Total characters: {sum(len(line) for line in lines)}",
        "Severity counts:"
    ]
    for level in ("INFO", "WARNING", "ERROR"):
        report.append(f"  {level}: {severity[level]}")
    report.append("Top 5 frequent message words:")
    report.extend(f"  {word}: {count}" for word, count in words.most_common(5))
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("\\n".join(report) + "\\n")
    with open("audit.txt", "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\\n")
    print("\\n".join(report))
    print("Created server.log, report.txt and updated audit.txt.")

if __name__ == "__main__":
    main()
