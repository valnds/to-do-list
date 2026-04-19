# Vovchik Todo

Небольшое desktop-приложение для списка задач на Python и CustomTkinter. Работает как обычное Windows-приложение: можно запускать готовый `.exe` или поставить через установщик.

## Возможности

- добавление задач;
- отметка выполненных задач;
- удаление задач;
- светлая, темная и системная тема;
- автоматическое сохранение задач в JSON;
- Windows-установщик с ярлыками на рабочем столе и в меню Пуск.

## Скриншот

Сюда можно добавить скриншот приложения:

```md
![Vovchik Todo](docs/screenshot.png)
```

## Установка

Готовый установщик после сборки лежит в папке `dist`:

```text
dist/VovchikTodo-Setup.exe
```

Запусти `VovchikTodo-Setup.exe`. Установщик:

- установит приложение в `%LOCALAPPDATA%\VovchikTodo`;
- создаст ярлык на рабочем столе;
- создаст ярлык в меню Пуск;
- очистит базу задач при установке.

Также можно запустить portable-версию без установки:

```text
dist/VovchikTodo.exe
```

## Где хранятся данные

После установки задачи сохраняются здесь:

```text
%APPDATA%\VovchikTodo\tasks.json
```

В проекте также есть локальный файл `tasks.json`. Он используется как пустой пример хранилища и сейчас содержит:

```json
{
  "theme": "Dark",
  "tasks": []
}
```

Чтобы вручную сбросить задачи установленного приложения, можно удалить или очистить файл:

```text
%APPDATA%\VovchikTodo\tasks.json
```

## Запуск из исходников

Нужен Python 3.12+ или 3.13+.

Установи зависимости:

```powershell
python -m pip install customtkinter
```

Запусти приложение:

```powershell
python main.py
```

Если используешь виртуальное окружение проекта:

```powershell
.\.venv\Scripts\python.exe main.py
```

## Сборка Windows-версии

Для сборки нужен PyInstaller:

```powershell
python -m pip install pyinstaller
```

Собрать `.exe` и установщик:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build_windows_installer.ps1
```

После успешной сборки появятся:

```text
dist/VovchikTodo.exe
dist/VovchikTodo-Setup.exe
```

## Структура проекта

```text
.
+-- main.py
+-- tasks.json
+-- build_windows_installer.ps1
+-- installer/
|   +-- install.ps1
|   +-- uninstall.ps1
+-- dist/
    +-- VovchikTodo.exe
    +-- VovchikTodo-Setup.exe
```

## Технологии

- Python
- CustomTkinter
- PyInstaller
- IExpress

## Лицензия

Лицензия пока не указана. Если проект будет опубликован на GitHub, стоит добавить файл `LICENSE`.
