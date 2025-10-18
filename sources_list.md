# Список источников по моддингу 7 Days to Die

Полный каталог документации, инструментов и ресурсов для разработки модов.

## Категории источников

- 📚 **Документация** - Официальные и общественные вики, руководства
- 🔧 **Инструменты** - Утилиты, менеджеры модов, компиляторы
- 💻 **Исходный код** - Репозитории с примерами модов
- 🎓 **Обучение** - Туториалы, видео-курсы, форумные гайды
- 🗂️ **Референсы** - API документация, технические спецификации

---

## 📚 Официальные и общественные вики

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| 7 Days to Die Wiki (Fandom) - Modding | https://7daystodie.fandom.com/wiki/Modding | Документация, XML, C# | Общие руководства по моддингу, ModAPI, структура модов | `docs/fandom_modding.html` |
| 7 Days to Die Wiki (Fandom) - Mod API | https://7daystodie.fandom.com/wiki/Mod_API | Документация, C# | Описание ModAPI для C#-модов | `docs/fandom_modapi.html` |
| 7 Days to Die Wiki (wiki.gg) - Modding Resources | https://7daystodie.wiki.gg/wiki/Modding_Resources | Документация, Ссылки | Централизованная страница со ссылками на туториалы, инструменты, видео | `docs/wiki_gg_modding_resources.html` |
| 7 Days to Die Wiki (wiki.gg) - XML Configuration | https://7daystodie.wiki.gg/wiki/XML_Configuration | Документация, XML | Подробная документация по XML-конфигурации игры | `docs/wiki_gg_xml_config.html` |

---

## 🔧 Инструменты и мод-менеджеры

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| 7D2D Mod Launcher | https://7d2dmodlauncher.org/ | Инструменты | Официальный/общественный менеджер модов для установки и управления | `docs/modlauncher.html` |
| DMT (Deatils Modding Tools) | https://github.com/7D2D/Dmt-Modding | Инструменты, C# | Набор инструментов для продвинутого моддинга с использованием Harmony | `docs/dmt_docs.html` |
| Harmony Documentation | https://harmony.pardeike.net/ | Инструменты, C# | Документация по библиотеке Harmony для патчинга C#-кода во время выполнения | `docs/harmony_docs.html` |
| ILSpy | https://github.com/icsharpcode/ILSpy | Инструменты, C# | Декомпилятор .NET для анализа Assembly-CSharp.dll | - |
| dnSpy | https://github.com/dnSpy/dnSpy | Инструменты, C# | Отладчик и редактор .NET-сборок | - |

---

## 💻 Репозитории с исходниками модов

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| GitHub - 7D2D Organization | https://github.com/7D2D | Исходный код, Примеры | Официальная организация с инструментами и примерами модов | - |
| GitHub - OCB7D2D | https://github.com/OCB7D2D | Исходный код, Примеры | Коллекция модов от OCB с подробными примерами C# и XML | - |
| GitHub - OCB7D2D/OcbCustomTextures | https://github.com/OCB7D2D/OcbCustomTextures | Исходный код, C# | Пример мода для кастомных текстур | - |
| GitHub - OCB7D2D/OcbCore | https://github.com/OCB7D2D/OcbCore | Исходный код, C# | Базовый модуль для других модов OCB | - |
| GitHub - Closer_ex Mods | https://github.com/search?q=7d2d+closer | Исходный код, Примеры | Различные моды с примерами реализации | - |

---

## 🎓 Форумы, обсуждения и туториалы

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| Steam Community - Modding Guides | https://steamcommunity.com/app/251570/guides/ | Обучение, Howto | Практические руководства сообщества | `docs/steam_guides_list.html` |
| Steam Community - Modlet Tutorial | https://community.7daystodie.com/topic/1349-modlet-tutorial/ | Обучение, XML | Подробный туториал по созданию modlet | `docs/steam_modlet_tutorial.html` |
| NexusMods - 7 Days to Die | https://www.nexusmods.com/7daystodie | Примеры, Обучение | Коллекция модов с описаниями и иногда исходниками | - |
| Reddit - r/7daystodie Modding | https://www.reddit.com/r/7daystodie/search?q=modding | Обучение, Форум | Обсуждения моддинга, советы, помощь | - |
| Official Forums - Modding Section | https://community.7daystodie.com/forum/50-mods/ | Обучение, Форум | Официальный раздел модов на форумах 7D2D | `docs/official_forum_modding.html` |

---

## 🎥 Видео-туториалы

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| YouTube - XML Modding for Beginners | https://www.youtube.com/results?search_query=7+days+to+die+xml+modding | Обучение, XML | Плейлисты и видео по XML-моддингу для начинающих | - |
| YouTube - Harmony C# Modding | https://www.youtube.com/results?search_query=7+days+to+die+harmony+modding | Обучение, C# | Видео-руководства по созданию C#-модов с Harmony | - |
| Кhassan - Modding Tutorial Series (A21) | https://www.youtube.com/playlist?list=PLEICjEH6m9e7Y4u2z7z8z | Обучение | Серия видео-уроков для Alpha 21 | - |

---

## 🗂️ Технические референсы

| Название | URL | Категория | Описание | Локальная копия |
|----------|-----|-----------|----------|-----------------|
| Assembly-CSharp.dll Location | `<7DaysToDie>/7DaysToDie_Data/Managed/` | Референс, C# | Основной управляемый сборник игры для декомпиляции и патчинга | - |
| Game Config XMLs Location | `<7DaysToDie>/Data/Config/` | Референс, XML | Локация оригинальных XML-конфигов игры | - |
| Mods Installation Path | `<7DaysToDie>/Mods/` | Референс | Стандартная папка для установки модов | - |
| ModInfo.xml Specification | См. guides/modinfo_examples.md | Референс, XML | Формат и структура файла ModInfo.xml | `guides/modinfo_examples.md` |

---

## Статистика источников

- **Всего источников**: 23
- **Документация**: 4
- **Инструменты**: 5
- **Исходный код**: 5
- **Обучающие материалы**: 6
- **Технические референсы**: 4

---

## Примечания по использованию

### Автоматическое скачивание

Используйте скрипт `update_sources.sh` для автоматического скачивания HTML-версий веб-страниц:

```bash
./update_sources.sh
```

### Ручное скачивание

Некоторые источники (форумы с авторизацией, ресурсы за капчей) требуют ручного скачивания. Список таких источников см. в `actions_report.md`.

### Поиск по источникам

Используйте утилиту поиска для быстрого нахождения информации:

```bash
python3 parsers/search_docs.py "ваш поисковый запрос"
```

---

**Последнее обновление списка**: 2025-10-18

