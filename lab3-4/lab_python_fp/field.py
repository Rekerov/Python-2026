def field(items, *keys):
    if not keys:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        row = {k: item[k] for k in keys if item.get(k) is not None}
        if row:
            yield row[keys[0]] if len(keys) == 1 else row


if __name__ == "__main__":
    data = [{"name": "Чай", "price": 0}, {"name": "Кофе", "price": None}]
    print(list(field(data, "name")))
    print(list(field(data, "name", "price")))
