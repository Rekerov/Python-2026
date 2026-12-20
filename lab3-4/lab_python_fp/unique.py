class Unique:
    def __init__(self, items, *, ignore_case=False):
        self.items = iter(items)
        self.ignore_case = ignore_case
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for x in self.items:
            fold = self.ignore_case and isinstance(x, str)
            key = x.casefold() if fold else x
            if key not in self.seen:
                self.seen.add(key)
                return x
        raise StopIteration


if __name__ == "__main__":
    print(list(Unique(iter("aAbBa"), ignore_case=True)))
    print(list(Unique([1, 2, 1, 3])))
