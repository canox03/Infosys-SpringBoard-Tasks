from collections import Counter

def analyze_logs(logs):
    level_count = Counter()
    error_messages = Counter()

    for log in logs:
        # Split into: date, time, level, message
        parts = log.split(" ", 3)
        if len(parts) < 4:
            continue

        level = parts[2]
        message = parts[3]

        # Count log levels
        level_count[level] += 1

        # Track error messages
        if level == "ERROR":
            error_messages[message] += 1

    # Find most common error message
    most_common_error = (
        error_messages.most_common(1)[0][0]
        if error_messages else None
    )

    # Build result dictionary
    result = dict(level_count)
    result["most_common_error"] = most_common_error

    return result


# ---------------- Example Usage ----------------

logs = [
    "2026-01-02 10:15:32 ERROR Database connection failed",
    "2026-01-02 10:16:10 INFO User logged in",
    "2026-01-02 10:17:45 WARNING Disk space low",
    "2026-01-02 10:18:12 ERROR Database connection failed",
    "2026-01-02 10:19:00 ERROR Timeout occurred",
]

output = analyze_logs(logs)
print(output)
