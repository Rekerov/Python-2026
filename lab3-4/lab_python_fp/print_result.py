from functools import wraps


def print_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, dict):
            for key, value in result.items():
                print(key, "=", value)
        elif isinstance(result, list):
            for value in result:
                print(value)
        else:
            print(result)
        return result
    return wrapper


if __name__ == "__main__":
    @print_result
    def echo(value):
        return value

    for item in (1, ["один", "два"], {"ответ": 42}):
        echo(item)
