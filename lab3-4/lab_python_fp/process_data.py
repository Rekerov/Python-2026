import json
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .unique import Unique
    from .gen_random import gen_random
    from .cm_timer import cm_timer_1
    from .print_result import print_result
else:
    from field import field
    from unique import Unique
    from gen_random import gen_random
    from cm_timer import cm_timer_1
    from print_result import print_result


@print_result
def f1(data):
    return sorted(Unique(field(data, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(data):
    return list(filter(lambda s: s.casefold().startswith("программист"), data))


@print_result
def f3(data):
    return list(map(lambda s: s + " с опытом Python", data))


@print_result
def f4(data):
    salaries = gen_random(len(data), 100000, 200000)
    return [f"{job}, зарплата {pay} руб." for job, pay in zip(data, salaries)]


if __name__ == "__main__":
    default = Path(__file__).with_name("data_light.json")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    with path.open(encoding="utf-8-sig") as source:
        rows = json.load(source)
    with cm_timer_1():
        f4(f3(f2(f1(rows))))
