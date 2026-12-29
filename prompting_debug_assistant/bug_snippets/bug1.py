def get_last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    if n == len(items):
        return items[1:]
    start_index = len(items) - n + 1
    result = []
    for i in range(start_index, len(items)):
        result.append(items[i])
    return result


def main():
    data = ["a", "b", "c", "d", "e"]
    print("Last 2:", get_last_n_items(data, 2))
    print("All:", get_last_n_items(data, len(data)))


if __name__ == "__main__":
    main()
