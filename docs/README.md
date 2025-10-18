# Documentation Cache

Эта директория содержит локальные копии онлайн-документации по моддингу 7 Days to Die.

## Структура

```
docs/
├── README.md                           # Этот файл
├── fandom_modding.html                 # 7D2D Wiki (Fandom) - Modding
├── fandom_modapi.html                  # 7D2D Wiki (Fandom) - Mod API
├── wiki_gg_modding_resources.html      # 7D2D Wiki (wiki.gg) - Modding Resources
├── wiki_gg_xml_config.html             # 7D2D Wiki (wiki.gg) - XML Configuration
├── modlauncher.html                    # 7D2D Mod Launcher
├── dmt_docs.html                       # DMT Documentation
├── harmony_docs.html                   # Harmony Documentation
├── steam_guides_list.html              # Steam Community Guides
├── steam_modlet_tutorial.html          # Steam Modlet Tutorial
└── official_forum_modding.html         # Official Forums - Modding Section
```

## Обновление документации

Для загрузки/обновления локальных копий используйте:

```bash
../update_sources.sh
```

или

```bash
python3 download_sources.py
```

## Ручная загрузка

Некоторые ресурсы требуют ручной загрузки из-за:
- Авторизации
- CAPTCHA
- Динамического контента

Список таких ресурсов см. в `../actions_report.md`.

## Поиск по документации

Используйте утилиту поиска:

```bash
python3 ../parsers/search_docs.py "ваш запрос" --docs-root .
```

---

**Последнее обновление**: 2025-10-18

