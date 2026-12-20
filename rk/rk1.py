from dataclasses import dataclass


@dataclass(frozen=True)
class Database:
    id: int
    name: str


@dataclass(frozen=True)
class Procedure:
    id: int
    name: str
    time_ms: int
    database_id: int


@dataclass(frozen=True)
class Deployment:
    procedure_id: int
    database_id: int


def ending_ov(procedures, databases):
    """Д1. Основные базы процедур с окончанием «ов»."""
    names = {db.id: db.name for db in databases}
    return [(p.name, names[p.database_id]) for p in procedures
            if p.name.casefold().endswith("ов") and p.database_id in names]


def averages(procedures, databases):
    """Д2. Среднее время в основной базе, по убыванию."""
    result = []
    for db in databases:
        times = [p.time_ms for p in procedures if p.database_id == db.id]
        if times:
            result.append((db.name, sum(times) / len(times)))
    return sorted(result, key=lambda row: row[1], reverse=True)


def starting_a(procedures, databases, deployments):
    """Д3. Все процедуры, развёрнутые в базах на кириллическую А."""
    names = {p.id: p.name for p in procedures}
    return {db.name: [names[d.procedure_id] for d in deployments
                      if d.database_id == db.id and d.procedure_id in names]
            for db in databases if db.name.casefold().startswith("а")}


databases = [Database(1, "Архив"), Database(2, "Склад"),
             Database(3, "Аналитика")]
procedures = [Procedure(1, "Поиск_заказов", 12, 1),
              Procedure(2, "Очистка_истории", 19, 1),
              Procedure(3, "Учёт_товаров", 8, 2),
              Procedure(4, "Расчёт_прибыли", 24, 3)]
deployments = [Deployment(p.id, p.database_id) for p in procedures]
deployments.append(Deployment(1, 3))


def main():
    print("Задание Д1")
    print(ending_ov(procedures, databases))
    print("Задание Д2")
    print(averages(procedures, databases))
    print("Задание Д3")
    print(starting_a(procedures, databases, deployments))


if __name__ == "__main__":
    main()
