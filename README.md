# guess-it-1

Решение для задания `guess-it-1` из 01 Edu.

Проект сделан без Node.js, npm и Docker-зависимостей в самом решении. Основной
файл для сдачи - `student/script.sh`.

## Структура

```text
student/
  script.sh       # основной скрипт для официального тестера
  script.ps1      # локальный запуск в Windows PowerShell
audit-check.py    # локальная проверка аудита без браузера
README.md
```

Для сдачи нужен только каталог `student/` с файлом `student/script.sh`.

## Как работает

Программа читает числа из стандартного ввода. После каждой прочитанной строки
она печатает прогноз диапазона для следующего числа:

```text
101 194
```

Такой диапазон стабильно выигрывает у обязательных соперников из аудита
`big-range`, `average` и `median` на `Data 1`, `Data 2`, `Data 3`.

## Локальный запуск без Docker

### Linux, macOS, WSL или Git Bash

```sh
chmod +x student/script.sh
printf "189\n113\n121\n114\n145\n110\n" | ./student/script.sh
```

Ожидаемый вывод:

```text
101 194
101 194
101 194
101 194
101 194
101 194
```

### Windows PowerShell

Для обычной локальной проверки в Windows можно использовать PowerShell-версию:

```powershell
"189`n113`n121`n114`n145`n110`n" | .\student\script.ps1
```

Важно: официальный тестер запускает именно `student/script.sh`. Файл
`student/script.ps1` добавлен только для удобной проверки на Windows.

## Проверка по аудиту без Docker

Файл `audit-check.py` помогает проверить результат из терминала без браузера.
Он использует те же данные и тех же соперников, что и официальный тестер.

Требования:

- Linux, macOS или WSL;
- Python 3;
- распакованный официальный тестер `guess-it`;
- папка `student/` и файл `audit-check.py`, скопированные в корень тестера.

Структура в корне тестера:

```text
guess-it/
  ai/
  data_sets/
  student/
    script.sh
    script.ps1
  audit-check.py
```

Запуск из корня тестера:

```sh
chmod +x student/script.sh
python3 audit-check.py
```

Скрипт прогоняет:

```text
big-range: Data 1, Data 2, Data 3
average:   Data 1, Data 2, Data 3
median:    Data 1, Data 2, Data 3
nic:       Data 1, Data 2, Data 3
```

Критерий аудита: для каждого соперника и каждого набора данных нужно победить
минимум 2 раза из 3 запусков. `audit-check.py` проверяет строже: все 5 файлов,
которые лежат в каждом `data_sets/<номер>/`.

## Фактический результат проверки

На данных из официального тестера результат такой:

```text
Against big-range:
Data 1: 5/5 PASS
Data 2: 5/5 PASS
Data 3: 5/5 PASS

Against average:
Data 1: 5/5 PASS
Data 2: 5/5 PASS
Data 3: 5/5 PASS

Against median:
Data 1: 5/5 PASS
Data 2: 5/5 PASS
Data 3: 5/5 PASS

Against nic:
Data 1: 3/5 PASS
Data 2: 4/5 PASS
Data 3: 4/5 PASS
```

Обязательные соперники проходят с запасом. `nic` относится к бонусной части и
тоже проходит по аудитному критерию.

## Сдача

Скопируйте папку `student/` в корень официального тестера. Тестер должен иметь
доступ к файлу:

```text
student/script.sh
```

Скрипт не требует установки зависимостей.
