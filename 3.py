# Задание 1
def get_books(filename: str):
    with open(filename, encoding="utf-8") as f:
        lines = f.read().strip().split("\n")
    data = [line.split("|") for line in lines[1:]]
    return [[row[0], row[1], row[2], int(row[3]), float(row[4])] for row in data]


# Задание 2
def filtered_books(books, keyword: str):
    keyword_lower = keyword.lower()
    filtered = [book for book in books if keyword_lower in book[1].lower()]
    return [[b[0], f"{b[1]}, {b[2]}", b[3], b[4]] for b in filtered]


# Задание 3
def total_value(filtered_books_list):
    return [(b[0], b[2] * b[3]) for b in filtered_books_list]


if __name__ == "__main__":
    books = get_books("books.csv")
    py_books = filtered_books(books, "python")
    result = total_value(py_books)

    print("All books:")
    print(books)
    print("\nFiltered (Python):")
    print(py_books)
    print("\nTotal values:")
    print(result)