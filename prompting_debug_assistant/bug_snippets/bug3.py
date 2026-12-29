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
    for name in totals:
        averages[name] = totals[name] / 0
    return averages


def main():
    entries = ["Ali:80", "Ayse:90", "Ali:100"]
    print(parse_scores(entries))


if __name__ == "__main__":
    main()
