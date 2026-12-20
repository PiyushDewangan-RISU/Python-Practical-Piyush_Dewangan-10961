# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 4
# Question : 4.1 - Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

MESSAGES = {
    "INFO": ["User login successful", "Request processed successfully",
             "Backup completed", "Service started", "Scheduled job finished"],
    "WARNING": ["Disk usage above 80 percent", "Slow response detected",
                "CPU temperature high", "Retrying database connection"],
    "ERROR": ["Database connection failed", "Request timeout occurred",
              "Permission denied", "Service crashed unexpectedly"],
}


def generate_log(lines=30):
    random.seed(10961)
    t = datetime(2026, 12, 5, 10, 30, 0)
    with open(LOG, "w") as f:                       # 'w' mode
        for _ in range(lines):
            t += timedelta(minutes=random.randint(1, 30))
            level = random.choices(list(MESSAGES), weights=[5, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG, "r") as f:                       # 'r' mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            parts = line.split()
            total_words += len(parts)
            levels[parts[2]] += 1
            # message words only (skip date, time, level)
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", " ".join(parts[3:])))
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT, "w") as f:
        f.write("=" * 40 + "\n        SERVER LOG REPORT\n" + "=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\nTotal words      : {words}\n"
                f"Total characters : {chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels.get(lvl, 0)}\n")
        f.write("\nTop 5 most frequent words:\n")
        for i, (w, c) in enumerate(top5, 1):
            f.write(f"  {i}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                     # 'a' mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log()
    result = analyze()
    write_report(*result)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
