import json
import statistics
import sys
from collections import defaultdict

def load_audit_log(path):
    entries = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries

def daily_pull_counts(entries):
    counts = defaultdict(lambda: defaultdict(int))
    for entry in entries:
        if entry.get("action") == "pull" and entry.get("result") == "success":
            counts[entry["actor"]][entry["date"]] += 1
    return counts

def find_anomalies(entries):
    counts = daily_pull_counts(entries)
    anomalies = []
    for actor, by_day in counts.items():
        daily = list(by_day.values())
        if len(daily) < 7:
            continue
        mean = statistics.mean(daily)
        stdev = statistics.stdev(daily)
        threshold = mean + 3 * stdev
        for date, count in sorted(by_day.items()):
            if count > threshold:
                anomalies.append({
                    "actor": actor,
                    "date": date,
                    "count": count,
                    "mean": round(mean, 2),
                    "threshold": round(threshold, 2),
                })
    return anomalies

def main(path):
    entries = load_audit_log(path)
    anomalies = find_anomalies(entries)
    print("异常拉取记录数量 " + str(len(anomalies)))
    for item in anomalies:
        print(item["actor"] + " " + item["date"] + " 拉取 " + str(item["count"]) + " 次，均值 " + str(item["mean"]) + "，阈值 " + str(item["threshold"]))

if __name__ == "__main__":
    main(sys.argv[1])
