# ПиКЯП · Python 2026

Патрушев Александр Андреевич · ИУ5Ц-51Б

[Страница курса](https://github.com/ugapanyuk/courses_content/wiki/COURSE_PCPL_MAIN). Python 3.10 или новее. Команды выполняются из корня проекта в PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe lab2/main.py 1
.\.venv\Scripts\python.exe lab2/test_figures.py
```

Последний аргумент main.py задаёт номер по списку. В отчёте использован номер 1. Остальные программы используют стандартную библиотеку.

| Работа | Пример запуска |
|---|---|
| 1. Биквадратное уравнение | `python lab1/procedural.py 1 -5 4` |
| 1. Класс и сопоставление с образцом | `python lab1/oop.py 1 -2 1` и `python lab1/functional.py 1 0 1` |
| 3–4. Семь задач | `python lab3-4/lab_python_fp/process_data.py lab3-4/demo.json` |
| 5. Клавиатура | `python lab5/bot.py --demo` |
| 6. Три состояния | `python lab6/bot.py --demo` |
| РК-1. Хранимые процедуры и базы данных, 34Д | `python rk/rk1.py` |
| РК-2. Три теста | `python rk/test_rk2.py` |

Без пути к JSON процессор читает 4 635 записей из [набора курса](https://github.com/ugapanyuk/BKIT_2021/blob/main/notebooks/fp/files/data_light.json). Для каждой вакансии сохранено только поле job-name. Каждый модуль с заданием можно запустить отдельно.

Для запуска в Telegram создайте бота через @BotFather. В PowerShell 7 задайте токен в текущем сеансе командой `$env:BOT_TOKEN = Read-Host -MaskInput`. Запустите один из скриптов без --demo и отправьте /start. Остановка через Ctrl+C. Для одновременного запуска нужны разные токены в отдельных сеансах. Состояние диалога хранится в памяти до перезапуска. Не добавляйте токены в Git.

