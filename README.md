# Hello, Classroom

Отредактируйте файл `main.cpp` так, чтобы в стандартный поток вывода выводилась строка `Hello, Classroom!`.

## Как тестировать локально

Установить необходимые пакеты `python`:

```sh
pip install -r requirements.txt
```

Скомпилировать программу и запустить тесты:

```bash
g++ -std=c++17 main.cpp -o a.out
pytest -vs
```
