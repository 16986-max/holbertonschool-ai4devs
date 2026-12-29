def get_last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0 or not items:
        return []
    if n >= len(items):
        return list(items)
    return items[-n:]


def main():
    data = ["a", "b", "c", "d", "e"]
    assert get_last_n_items(data, 2) == ["d", "e"]
    assert get_last_n_items(data, len(data)) == ["a", "b", "c", "d", "e"]
    assert get_last_n_items(data, 0) == []
    print("Last 2:", get_last_n_items(data, 2))
    print("All:", get_last_n_items(data, len(data)))


if __name__ == "__main__":
    main()
