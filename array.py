def extract_unique_letters(full_name: str) -> list[str]:
    """Extracts letters from full_name, excludes spaces/symbols, and removes duplicates."""
    seen = set()
    unique_letters = []

    for char in full_name:
        if char.isalpha():  # Excludes spaces, numbers, and symbols
            normalized = char.lower()
            if normalized not in seen:
                seen.add(normalized)
                unique_letters.append(char)

    return unique_letters


def insertion_sort_alphabetical(arr: list[str]) -> list[str]:
    """Sorts a list of characters alphabetically (A-Z, case-insensitive) using Insertion Sort."""
    sorted_arr = arr.copy()

    for i in range(1, len(sorted_arr)):
        current = sorted_arr[i]
        j = i - 1

        # Shift elements that come alphabetically after `current` to the right
        while j >= 0 and sorted_arr[j].lower() > current.lower():
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1

        sorted_arr[j + 1] = current

    return sorted_arr


def main() -> None:
    full_name = "Charmel Sellon"
    unsorted_array = extract_unique_letters(full_name)
    sorted_array = insertion_sort_alphabetical(unsorted_array)

    print(f"Name:           {full_name}")
    print(f"Unsorted Array: {unsorted_array}")
    print(f"Sorted Array:   {sorted_array}")


if __name__ == "__main__":
    main()