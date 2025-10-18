# Parsers and Utilities

Набор утилит для анализа и работы с файлами 7 Days to Die.

## Доступные скрипты

### 1. extract_xml_index.py

Извлекает информацию из XML-файлов модов и игры.

**Функции:**
- Извлекает имена предметов, блоков, рецептов
- Анализирует XPath-операции
- Создаёт индекс для быстрого поиска
- Генерирует JSON-отчёт

**Использование:**

```bash
# Анализ директории с XML
python3 extract_xml_index.py /path/to/mod/Config/

# Анализ одного файла
python3 extract_xml_index.py items.xml

# Анализ конфигов игры
python3 extract_xml_index.py ~/.steam/steam/steamapps/common/7\ Days\ to\ Die/Data/Config/
```

**Вывод:**
- `xml_index.json` - полный индекс с данными

**Пример отчёта:**

```json
{
  "summary": {
    "total_items": 150,
    "total_blocks": 80,
    "total_recipes": 120,
    "total_xpath_operations": 50
  },
  "items": ["gunPistol", "gunAK47", ...],
  "xpath_operations": [...]
}
```

---

### 2. scan_project.py

Сканирует установку игры 7 Days to Die.

**Функции:**
- Находит Assembly-CSharp.dll
- Определяет пути к важным директориям
- Сканирует установленные моды
- Определяет версию игры

**Использование:**

```bash
# Авто-определение Steam установки
python3 scan_project.py

# Указать путь вручную
python3 scan_project.py /path/to/7DaysToDie/

# Windows
python3 scan_project.py "C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die"

# Linux
python3 scan_project.py ~/.steam/steam/steamapps/common/7\ Days\ to\ Die/
```

**Вывод:**
- Консольный отчёт
- `game_scan_results.json` - детальные результаты

**Информация в отчёте:**
- Путь к Assembly-CSharp.dll
- Список важных DLL для моддинга
- Установленные моды с метаданными
- Версия игры
- Пути к Data/Config, Mods

---

### 3. search_docs.py

Поиск по локальной документации.

**Функции:**
- Полнотекстовый поиск
- Поддержка regex
- Контекстный вывод (окружающие строки)
- Фильтр по типам файлов

**Использование:**

```bash
# Простой поиск
python3 search_docs.py "XPath"

# Поиск в определённых типах файлов
python3 search_docs.py "Harmony patch" --type md txt

# Регистрозависимый поиск
python3 search_docs.py "ModInfo\.xml" --case-sensitive

# Ограничить количество результатов
python3 search_docs.py "DamageEntity" --max-results 10

# Указать директорию для поиска
python3 search_docs.py "recipe" --docs-root ../docs/
```

**Параметры:**
- `query` - поисковый запрос (поддерживает regex)
- `--type` - типы файлов (по умолчанию: md txt html xml)
- `--case-sensitive` - регистрозависимый поиск
- `--max-results` - максимум результатов (по умолчанию: 20)
- `--docs-root` - корневая директория поиска

**Вывод:**
- Консольный вывод с контекстом
- `search_results.json` - полные результаты (если их много)

---

## Требования

### Python 3.6+

Все скрипты требуют Python 3.6 или новее.

**Проверка версии:**

```bash
python3 --version
```

### Стандартная библиотека

Скрипты используют только стандартную библиотеку Python, никаких дополнительных зависимостей не требуется!

## Примеры использования

### Workflow 1: Анализ существующего мода

```bash
# 1. Извлечь структуру мода
python3 extract_xml_index.py ~/Mods/MyMod/Config/

# 2. Просмотреть результаты
cat xml_index.json

# 3. Найти информацию о конкретном предмете
python3 search_docs.py "gunAK47"
```

### Workflow 2: Настройка нового проекта

```bash
# 1. Найти установку игры
python3 scan_project.py

# 2. Проверить результаты
cat game_scan_results.json

# 3. Извлечь индекс оригинальных конфигов
python3 extract_xml_index.py ~/.steam/.../7\ Days\ to\ Die/Data/Config/
```

### Workflow 3: Поиск примеров

```bash
# Найти все упоминания XPath в документации
python3 search_docs.py "XPath" --docs-root ../ --max-results 50

# Найти примеры Harmony патчей
python3 search_docs.py "HarmonyPatch" --type md cs

# Найти информацию о ModInfo.xml
python3 search_docs.py "ModInfo" --type md
```

## Расширение утилит

Все скрипты написаны с учётом расширяемости:

### Добавление нового парсера

1. Создайте новый `.py` файл в директории `parsers/`
2. Следуйте структуре существующих скриптов
3. Добавьте описание в этот README

### Интеграция с другими инструментами

Скрипты генерируют JSON-вывод, который легко парсить другими инструментами:

```bash
# Пример: использование jq для фильтрации
python3 scan_project.py | jq '.installed_mods'

# Подсчёт найденных предметов
python3 extract_xml_index.py Config/ | jq '.summary.total_items'
```

## Troubleshooting

### Ошибки кодировки

Если возникают проблемы с кодировкой:

```bash
export PYTHONIOENCODING=utf-8
python3 script.py
```

### Права доступа (Linux)

Сделайте скрипты исполняемыми:

```bash
chmod +x *.py
```

Затем можно запускать напрямую:

```bash
./scan_project.py
```

### Windows: "python3 not found"

В Windows используйте `python` вместо `python3`:

```cmd
python scan_project.py
```

---

**Автор утилит**: YourName  
**Версия**: 1.0  
**Последнее обновление**: 2025-10-18

