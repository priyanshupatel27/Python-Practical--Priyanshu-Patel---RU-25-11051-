# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 4
# Question No: 4.1
# Program: Multi-File Log Analyzer & Report Generator

import random
from collections import Counter
from datetime import datetime, timedelta

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"
STOPWORDS = {"the", "a", "an", "to", "of", "in", "on", "for", "and", "is", "was", "at", "with"}

MESSAGES = {
    "INFO": ["Server started on port 8080", "User logged in successfully",
             "Backup completed successfully", "Configuration file loaded",
             "Request served for home page"],
    "WARNING": ["High memory usage detected", "Disk space running low",
                "Slow response from database", "Retrying connection to cache"],
    "ERROR": ["Failed to connect to database", "Unhandled exception in payment module",
              "File not found in uploads folder", "Timeout while calling external API"],
}


def generate_sample_log(path, lines=25):
    """Write a sample server log (mode 'w' creates or overwrites the file)."""
    random.seed(7)  # fixed seed so the sample is reproducible
    start = datetime(2026, 12, 20, 9, 0, 0)
    weighted_levels = ["INFO"] * 12 + ["WARNING"] * 6 + ["ERROR"] * 7
    with open(path, "w", encoding="utf-8") as log:
        for i in range(lines):
            level = random.choice(weighted_levels)
            message = random.choice(MESSAGES[level])
            timestamp = start + timedelta(minutes=i * 7)
            log.write(f"{timestamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")


def analyze_log(path):
    """Read the log (mode 'r') and collect statistics."""
    total_lines = total_words = total_chars = 0
    severity = Counter()
    words = Counter()
    with open(path, "r", encoding="utf-8") as log:
        for line in log:
            line = line.rstrip("\n")
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            parts = line.split(maxsplit=3)  # date, time, level, message
            if len(parts) == 4:
                severity[parts[2]] += 1
                for word in parts[3].lower().split():
                    cleaned = word.strip(".,:;!?()'\"")
                    if cleaned and cleaned not in STOPWORDS:
                        words[cleaned] += 1
    return {
        "lines": total_lines,
        "words": total_words,
        "chars": total_chars,
        "severity": severity,
        "top_words": words.most_common(5),
    }


def write_report(path, stats):
    """Write a formatted report (mode 'w')."""
    with open(path, "w", encoding="utf-8") as report:
        report.write("SERVER LOG ANALYSIS REPORT\n")
        report.write("=" * 40 + "\n")
        report.write(f"Total lines      : {stats['lines']}\n")
        report.write(f"Total words      : {stats['words']}\n")
        report.write(f"Total characters : {stats['chars']}\n\n")
        report.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            report.write(f"  {level:<8}: {stats['severity'][level]}\n")
        report.write("\nTop 5 most frequent words:\n")
        for rank, (word, count) in enumerate(stats["top_words"], start=1):
            report.write(f"  {rank}. {word:<12} {count}\n")


def append_audit(path, log_path, stats):
    """Append an execution timestamp entry (mode 'a')."""
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as audit:
        audit.write(f"{stamp} | analyzed {log_path} | lines={stats['lines']}\n")


def main():
    generate_sample_log(LOG_FILE)
    stats = analyze_log(LOG_FILE)
    write_report(REPORT_FILE, stats)
    append_audit(AUDIT_FILE, LOG_FILE, stats)
    print(f"Analysis complete: {stats['lines']} lines, {stats['words']} words, {stats['chars']} characters.")
    print("Severity:", dict(stats["severity"]))
    print("Report written to", REPORT_FILE, "| audit entry appended to", AUDIT_FILE)


if __name__ == "__main__":
    main()
