package main

import (
	"bufio"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"
)

// Поля экспортируются, чтобы encoding/json мог читать и записывать их.
type Task struct {
	Title string `json:"title"`
	Done  bool   `json:"done"`
}

// При первом запуске списка ещё нет. Повреждённый файл не перезаписываем.
func load(path string) ([]Task, error) {
	raw, err := os.ReadFile(path)
	if errors.Is(err, os.ErrNotExist) {
		return []Task{}, nil
	}
	if err != nil {
		return nil, err
	}
	var tasks []Task
	err = json.Unmarshal(raw, &tasks)
	return tasks, err
}

// Сначала полностью записываем новый JSON рядом с исходным файлом.
func save(path string, tasks []Task) error {
	data, err := json.MarshalIndent(tasks, "", "  ")
	if err != nil {
		return err
	}
	f, err := os.CreateTemp(".", "tasks-*.tmp")
	if err != nil {
		return err
	}
	defer os.Remove(f.Name())
	_, writeErr := f.Write(data)
	closeErr := f.Close()
	if writeErr != nil {
		return writeErr
	}
	if closeErr != nil {
		return closeErr
	}
	return os.Rename(f.Name(), path)
}

// Номер в меню начинается с единицы, индекс среза — с нуля.
func change(tasks []Task, action, arg string) ([]Task, error) {
	arg = strings.TrimSpace(arg)
	if action == "2" {
		if arg == "" {
			return tasks, errors.New("Пустое название")
		}
		return append(tasks, Task{Title: arg}), nil
	}
	n, err := strconv.Atoi(arg)
	if err != nil || n < 1 || n > len(tasks) {
		return tasks, errors.New("Нет такой задачи")
	}
	switch action {
	case "3":
		tasks[n-1].Done = true
	case "4":
		// Объединяем части списка слева и справа от удаляемой задачи.
		tasks = append(tasks[:n-1], tasks[n:]...)
	default:
		return tasks, errors.New("Нет такой команды")
	}
	return tasks, nil
}

func show(out io.Writer, tasks []Task) {
	if len(tasks) == 0 {
		fmt.Fprintln(out, "Список пуст")
	}
	for i, task := range tasks {
		mark := " "
		if task.Done {
			mark = "x"
		}
		fmt.Fprintf(out, "%d. [%s] %s\n", i+1, mark, task.Title)
	}
}

// Интерфейсы Reader и Writer позволяют проверить меню без ручного ввода.
func run(in io.Reader, out io.Writer, path string) error {
	tasks, err := load(path)
	if err != nil {
		return err
	}
	scanner := bufio.NewScanner(in)
	fmt.Fprintln(out, "1 Список   2 Добавить   3 Выполнить   4 Удалить   5 Выход")
	for scanner.Scan() {
		action := strings.TrimSpace(scanner.Text())
		switch action {
		case "1":
			show(out, tasks)
		case "2", "3", "4":
			if action == "2" {
				fmt.Fprintln(out, "Название?")
			} else {
				fmt.Fprintln(out, "Номер?")
			}
			if !scanner.Scan() {
				break
			}
			tasks, err = change(tasks, action, scanner.Text())
			if err != nil {
				fmt.Fprintln(out, err)
				continue
			}
			// Сохраняем после каждого успешного изменения.
			if err = save(path, tasks); err != nil {
				return err
			}
			show(out, tasks)
		case "5":
			return nil
		default:
			fmt.Fprintln(out, "Введите число от 1 до 5")
		}
	}
	return scanner.Err()
}

func main() {
	if err := run(os.Stdin, os.Stdout, "tasks.json"); err != nil {
		fmt.Fprintln(os.Stderr, "Ошибка:", err)
		os.Exit(1)
	}
}
