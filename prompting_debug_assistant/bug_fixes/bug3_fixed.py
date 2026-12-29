def parse_scores(raw_entries):
    """Parse 'name:score' entries and compute averages."""
    totals = {}
    counts = {}

    for entry in raw_entries:
        name, score_str = entry.split(":")
        score = int(score_str.strip())
        totals[name] = totals.get(name, 0) + score
        counts[name] = counts.get(name, 0) + 1

    averages = {}
    for name, total in totals.items():
        count = counts.get(name, 0)
        averages[name] = (total / count) if count else 0
    return averages


def main():
    entries = ["Ali:80", "Ayse:90", "Ali:100"]
    averages = parse_scores(entries)
    assert averages == {"Ali": 90.0, "Ayse": 90.0}
    print("Averages:", averages)


if __name__ == "__main__":
    main()
