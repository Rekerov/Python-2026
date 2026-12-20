from contextlib import contextmanager
from time import perf_counter


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, *exc):
        print(f"Класс: {perf_counter()-self.start:.6f} с")


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print(f"Генератор: {perf_counter()-start:.6f} с")


if __name__ == "__main__":
    for timer in (cm_timer_1, cm_timer_2):
        with timer():
            sum(range(100000))
