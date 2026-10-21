#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Problem Set 6 — Processing mailbox.txt
Student: Nurbek Abildaev
Group: CSAI-24-1
Course: Python
"""

import re

INPUT_FILE = "mailbox.txt"
OUTPUT_FILE = "output.txt"


def load_mailbox(filepath: str):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()

    emails = []
    current = []
    for line in lines:
        if line.startswith("From "):
            if current:
                emails.append(current)
            current = [line]
        else:
            current.append(line)
    if current:
        emails.append(current)
    return text, lines, emails

def problem_1(lines):
    accounts = {
        line.split("From:")[1].strip().split("@")[0]
        for line in lines
        if line.startswith("From:")
    }
    return sorted(accounts)


def problem_2(lines):
    revisions = {
        line.split("rev=")[-1].strip()
        for line in lines
        if line.startswith("Details:")
    }
    return sorted(revisions)

def problem_3(emails):
    total_emails = len(emails)
    lines_per_email = [len(em) for em in emails]
    trimmed_lines_per_email = []
    for em in emails:
        temp = list(em)
        while temp and temp[-1].strip() == "":
            temp.pop()
        trimmed_lines_per_email.append(len(temp))
    return total_emails, lines_per_email, trimmed_lines_per_email


def problem_4(lines):
    domains = {
        line.split("From:")[1].strip().split("@")[1]
        for line in lines
        if line.startswith("From:")
    }
    return sorted(domains)

def problem_5(lines):
    scores = {
        line.split("X-DSPAM-Confidence:")[1].strip()
        for line in lines
        if line.startswith("X-DSPAM-Confidence:")
    }
    return sorted(scores)


def problem_6(emails):
    clean_counts = []
    raw_counts = []
    extracted_logs = []
    for em in emails:
        in_log = False
        raw_log = []
        for line in em:
            if line.startswith("Log:"):
                in_log = True
                continue
            if in_log:
                if line.startswith("This automatic notification"):
                    break
                raw_log.append(line)
        clean_log = [
            x for x in raw_log
            if x.strip() and x.strip() != "----------------------"
        ]
        raw_counts.append(len(raw_log))
        clean_counts.append(len(clean_log))
        extracted_logs.append(clean_log)
    return clean_counts, raw_counts, extracted_logs

def problem_7(lines):
    dates = set()
    for line in lines:
        if line.startswith("Date:"):
            m = re.search(r"^Date:\s+[A-Za-z]+,\s+(\d+)\s+([A-Za-z]+)\s+(\d{4})", line)
            if m:
                day, month, year = m.groups()
                dates.add(f"{month} {int(day)}, {year}")
    return sorted(dates)


def problem_8(text):
    return sorted(set(re.findall(r"ESMTP id ([A-Za-z0-9]+)", text)))

def problem_9(lines):
    ips = {
        ip
        for line in lines
        if line.startswith("Received:")
        for ip in re.findall(r"\[(\d{1,3}(?:\.\d{1,3}){3})\]", line)
    }
    return sorted(ips)


def problem_10(emails, lines):
    counts = [sum(1 for line in em if "gradebook" in line) for em in emails]
    matching_lines = [
        line.replace("Subject: ", "", 1) if line.startswith("Subject: ") else line
        for line in lines
        if "gradebook" in line
    ]
    return counts, matching_lines

def problem_11(text):
    return sorted(set(re.findall(r"Cyrus (v[0-9.]+)", text)))


def problem_12(text):
    ids = set(re.findall(r"with SMTP ID (\d+)", text))
    return sorted(ids, key=int), sorted(ids)

def problem_13(text):
    return sorted(set(re.findall(r"Message-ID:\s*<([^@>]+)@", text)))


def problem_14(lines):
    domains = {
        line.split("To:")[1].strip().split("@")[1]
        for line in lines
        if line.startswith("To:")
    }
    return sorted(domains)

def problem_15(emails, lines):
    counts = [sum(1 for line in em if "java" in line) for em in emails]
    matching_lines = [line for line in lines if "java" in line]
    return counts, matching_lines


def problem_16(text):
    return sorted(set(re.findall(r"\b(\d{2}:\d{2}:\d{2})\b", text)))

def problem_17(lines):
    accounts = {
        line.split("To:")[1].strip().split("@")[0]
        for line in lines
        if line.startswith("To:")
    }
    return sorted(accounts)


def problem_18(lines):
    non_empty = [line for line in lines if line.strip()]
    shortest_non_empty = min(non_empty, key=len)
    shortest_any = min(lines, key=len)
    return shortest_non_empty, shortest_any

def main():
    text, lines, emails = load_mailbox(INPUT_FILE)
    out = []

    out.append("=" * 70)
    out.append("PROBLEM SET 6 — OUTPUT.TXT")
    out.append("Student: Nurbek Abildaev | Group: CSAI-24-1 | Course: Python")
    out.append("=" * 70)

    out.append("\n--- Problem 1: Sorted unique sender account names (From:) ---")
    out.extend(problem_1(lines))

    out.append("\n--- Problem 2: Sorted unique revisions (Details:) ---")
    out.extend(problem_2(lines))

    total_em, all_cnt, trim_cnt = problem_3(emails)
    out.append("\n--- Problem 3: Email count and number of lines in each email ---")
    out.append(f"Total emails: {total_em}")
    out.append(f"Lines per email (including trailing blank lines): {all_cnt}")
    out.append(f"Lines per email (excluding trailing blank lines): {trim_cnt}")

    out.append("\n--- Problem 4: Sorted unique sender domain names (From:) ---")
    out.extend(problem_4(lines))

    out.append("\n--- Problem 5: Sorted unique confidence scores (X-DSPAM-Confidence:) ---")
    out.extend(problem_5(lines))

    c_clean, c_raw, logs = problem_6(emails)
    out.append("\n--- Problem 6: Log message line counts and extracted log lines per email ---")
    out.append(f"Log line counts per email (content lines only): {c_clean}")
    out.append(f"Log line counts per email (all lines between markers): {c_raw}")
    for idx, log_items in enumerate(logs, 1):
        out.append(f"Email {idx} ({len(log_items)} lines): " + " / ".join(log_items))

    out.append("\n--- Problem 7: Sorted unique sent dates (Date:) ---")
    out.extend(problem_7(lines))

    out.append("\n--- Problem 8: Sorted unique ESMTP IDs ---")
    out.extend(problem_8(text))

    out.append("\n--- Problem 9: Sorted unique IP addresses (Received:) ---")
    out.extend(problem_9(lines))

    p10_cnt, p10_matches = problem_10(emails, lines)
    out.append("\n--- Problem 10: Number of lines containing 'gradebook' per email ---")
    out.append(f"Counts per email: {p10_cnt}")
    out.extend(p10_matches)

    out.append("\n--- Problem 11: Sorted unique Cyrus versions ---")
    out.extend(problem_11(text))

    p12_num, p12_lex = problem_12(text)
    out.append("\n--- Problem 12: Sorted unique SMTP IDs ---")
    out.append("Sorted numerically: " + ", ".join(p12_num))
    out.append("Sorted lexicographically: " + ", ".join(p12_lex))
    out.extend(p12_num)

    out.append("\n--- Problem 13: Sorted unique Message-IDs ---")
    out.extend(problem_13(text))

    out.append("\n--- Problem 14: Sorted unique recipient domain names (To:) ---")
    out.extend(problem_14(lines))

    p15_cnt, p15_matches = problem_15(emails, lines)
    out.append("\n--- Problem 15: Number of lines containing 'java' per email ---")
    out.append(f"Counts per email: {p15_cnt}")
    out.extend(p15_matches)

    out.append("\n--- Problem 16: Sorted unique time values (HH:MM:SS) ---")
    out.extend(problem_16(text))

    out.append("\n--- Problem 17: Sorted unique recipient account names (To:) ---")
    out.extend(problem_17(lines))

    short_nonempty, short_any = problem_18(lines)
    out.append("\n--- Problem 18: Shortest line in mailbox.txt ---")
    out.append(f"Shortest non-empty line (length {len(short_nonempty)}): {short_nonempty}")
    out.append(f"Shortest line including blank lines (length {len(short_any)}): {repr(short_any)}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

    print(f"Successfully generated {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
