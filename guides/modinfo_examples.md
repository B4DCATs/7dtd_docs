# ModInfo.xml - Примеры и документация

Полный справочник по файлу ModInfo.xml для модов 7 Days to Die.

## Содержание

1. [Основы ModInfo.xml](#основы-modinfoxml)
2. [Обязательные элементы](#обязательные-элементы)
3. [Опциональные элементы](#опциональные-элементы)
4. [Примеры ModInfo.xml](#примеры-modinfoxml)
5. [Версионирование](#версионирование)
6. [Зависимости и конфликты](#зависимости-и-конфликты)

---

## Основы ModInfo.xml

`ModInfo.xml` - обязательный файл метаданных, который должен находиться в корне каждого мода.

### Расположение

```
Mods/
└── YourModName/
    ├── ModInfo.xml          ← Здесь!
    ├── Config/
    └── Harmony/ (для C#-модов)
```

### Базовая структура

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <!-- Метаданные мода -->
</xml>
```

---

## Обязательные элементы

Минимальный рабочий `ModInfo.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="MyMod"/>
    <DisplayName value="My Awesome Mod"/>
    <Version value="1.0.0"/>
    <Description value="Short description of what this mod does"/>
    <Author value="YourName"/>
</xml>
```

### Описание обязательных элементов

| Элемент | Формат | Описание |
|---------|--------|----------|
| `Name` | Без пробелов | Внутреннее имя мода (используется системой) |
| `DisplayName` | Любые символы | Отображаемое имя (видит игрок) |
| `Version` | `X.Y.Z` | Версия мода (semantic versioning) |
| `Description` | Текст | Краткое описание функционала |
| `Author` | Текст | Имя автора или команды |

⚠️ **Важно:** Если хотя бы один обязательный элемент отсутствует, мод не загрузится!

---

## Опциональные элементы

### Website (Веб-сайт)

```xml
<Website value="https://github.com/username/mymod"/>
```

Ссылка на репозиторий, сайт или страницу мода.

### VersionCompatibility (Совместимость с версией игры)

```xml
<VersionCompatibility>
    <GameVersion value="Alpha 21"/>
</VersionCompatibility>
```

Указывает, с какой версией игры совместим мод.

### Dependencies (Зависимости)

```xml
<Dependencies>
    <Dependency name="CoreMod" version="1.0.0"/>
    <Dependency name="UtilityLib" version="2.1.0"/>
</Dependencies>
```

Список модов, которые должны быть установлены для работы этого мода.

### Conflicts (Конфликты)

```xml
<Conflicts>
    <Conflict name="IncompatibleMod"/>
    <Conflict name="OldVersionMod"/>
</Conflicts>
```

Список модов, несовместимых с этим модом.

---

## Примеры ModInfo.xml

### Пример 1: Минимальный XML-модлет

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="BiggerStacks"/>
    <DisplayName value="Bigger Stack Sizes"/>
    <Version value="1.0.0"/>
    <Description value="Increases stack sizes for all items to 999"/>
    <Author value="ModderName"/>
</xml>
```

### Пример 2: Модлет с веб-сайтом и совместимостью

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="BetterLoot"/>
    <DisplayName value="Better Loot Tables"/>
    <Version value="2.3.1"/>
    <Description value="Improves loot quality and adds rare items to containers"/>
    <Author value="LootMaster"/>
    <Website value="https://github.com/lootmaster/betterloot"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
</xml>
```

### Пример 3: Мод с зависимостями

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="AdvancedWeapons"/>
    <DisplayName value="Advanced Weapons Pack"/>
    <Version value="3.0.0"/>
    <Description value="Adds 20+ new weapons with custom mechanics"/>
    <Author value="WeaponSmith"/>
    <Website value="https://nexusmods.com/7daystodie/mods/12345"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
    
    <Dependencies>
        <Dependency name="CoreLibrary" version="1.5.0"/>
        <Dependency name="CustomIcons" version="1.0.0"/>
    </Dependencies>
</xml>
```

### Пример 4: Мод с конфликтами

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="RealisticSurvival"/>
    <DisplayName value="Realistic Survival Overhaul"/>
    <Version value="1.2.0"/>
    <Description value="Complete gameplay overhaul for realistic survival experience"/>
    <Author value="SurvivalExpert"/>
    <Website value="https://github.com/survivalexpert/realistic7d2d"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
    
    <Conflicts>
        <Conflict name="EasyMode"/>
        <Conflict name="UnlimitedResources"/>
        <Conflict name="SimpleBalance"/>
    </Conflicts>
</xml>
```

### Пример 5: C#-мод (Harmony)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="CustomAI"/>
    <DisplayName value="Custom AI Behavior"/>
    <Version value="1.0.0-beta"/>
    <Description value="Enhances zombie AI with new behaviors and pathfinding"/>
    <Author value="AISpecialist"/>
    <Website value="https://github.com/aispecialist/customai"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
    
    <Dependencies>
        <Dependency name="HarmonyLib" version="2.0.0"/>
    </Dependencies>
</xml>
```

### Пример 6: Большой мод с полными метаданными

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="MegaOverhaul"/>
    <DisplayName value="Mega Overhaul - Complete Game Rebalance"/>
    <Version value="4.2.1"/>
    <Description value="Comprehensive overhaul of game mechanics, progression, loot, crafting, and AI. Changes nearly every aspect of the game for a more challenging and rewarding experience."/>
    <Author value="Mega Team (Lead: MegaMod, Contributors: Helper1, Helper2)"/>
    <Website value="https://megaoverhaul.com"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21.2"/>
    </VersionCompatibility>
    
    <Dependencies>
        <Dependency name="CoreFramework" version="2.0.0"/>
        <Dependency name="UIEnhancements" version="1.3.0"/>
    </Dependencies>
    
    <Conflicts>
        <Conflict name="SimpleBalance"/>
        <Conflict name="EasyLoot"/>
        <Conflict name="FastProgression"/>
        <Conflict name="QuickCrafting"/>
    </Conflicts>
</xml>
```

### Пример 7: Мод с русским описанием

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="RussianWeapons"/>
    <DisplayName value="Русское оружие"/>
    <Version value="1.0.0"/>
    <Description value="Добавляет коллекцию российского оружия: АК-74М, СВД, ПКМ и другие"/>
    <Author value="RusModer"/>
    <Website value="https://vk.com/7d2dmods"/>
    
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
</xml>
```

---

## Версионирование

### Semantic Versioning (рекомендуется)

Формат: `MAJOR.MINOR.PATCH`

```
1.0.0 → первый релиз
1.0.1 → исправление багов
1.1.0 → новая функциональность (обратно совместимая)
2.0.0 → большие изменения (может быть несовместимо)
```

**Примеры:**

```xml
<Version value="1.0.0"/>        <!-- Первая версия -->
<Version value="1.2.3"/>        <!-- Стабильная версия -->
<Version value="2.0.0-alpha"/>  <!-- Альфа новой версии -->
<Version value="1.5.0-beta.2"/> <!-- Вторая бета -->
<Version value="3.0.0-rc.1"/>   <!-- Release Candidate -->
```

### Правила версионирования

| Изменение | Какую часть увеличить |
|-----------|------------------------|
| Исправление бага | PATCH (1.0.0 → 1.0.1) |
| Новая функция (совместимо) | MINOR (1.0.1 → 1.1.0) |
| Несовместимые изменения | MAJOR (1.1.0 → 2.0.0) |

---

## Зависимости и конфликты

### Зависимости (Dependencies)

Используются, когда ваш мод требует другие моды для работы.

**Пример 1: Одна зависимость**

```xml
<Dependencies>
    <Dependency name="CoreMod" version="1.0.0"/>
</Dependencies>
```

**Пример 2: Множественные зависимости**

```xml
<Dependencies>
    <Dependency name="CoreFramework" version="2.1.0"/>
    <Dependency name="CustomUI" version="1.0.0"/>
    <Dependency name="SoundPack" version="3.2.1"/>
</Dependencies>
```

### Конфликты (Conflicts)

Используются для предупреждения о несовместимых модах.

**Пример 1: Один конфликт**

```xml
<Conflicts>
    <Conflict name="OldVersionOfThisMod"/>
</Conflicts>
```

**Пример 2: Множественные конфликты**

```xml
<Conflicts>
    <Conflict name="IncompatibleMod1"/>
    <Conflict name="ConflictingOverhaul"/>
    <Conflict name="SameFeatureMod"/>
</Conflicts>
```

### Логика работы

- **Зависимости:** Если указанный мод не установлен или версия ниже требуемой, ваш мод не загрузится.
- **Конфликты:** Игра предупредит пользователя о потенциальных проблемах (но не заблокирует загрузку).

---

## Валидация ModInfo.xml

### Проверка синтаксиса XML

Используйте онлайн-валидаторы:
- https://www.xmlvalidation.com/
- https://www.w3schools.com/xml/xml_validator.asp

### Типичные ошибки

| Ошибка | Проблема | Решение |
|--------|----------|---------|
| `XML parsing failed` | Неправильный синтаксис | Проверьте закрывающие теги |
| `Missing Name element` | Отсутствует `<Name>` | Добавьте обязательный элемент |
| `Invalid version format` | Неправильный формат версии | Используйте `X.Y.Z` |
| `Encoding error` | Неправильная кодировка | Убедитесь: `encoding="UTF-8"` |

### Шаблон для проверки

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value=""/>                 <!-- REQUIRED -->
    <DisplayName value=""/>          <!-- REQUIRED -->
    <Version value=""/>              <!-- REQUIRED -->
    <Description value=""/>          <!-- REQUIRED -->
    <Author value=""/>               <!-- REQUIRED -->
    <Website value=""/>              <!-- OPTIONAL -->
    
    <!-- OPTIONAL -->
    <VersionCompatibility>
        <GameVersion value=""/>
    </VersionCompatibility>
    
    <!-- OPTIONAL -->
    <Dependencies>
        <Dependency name="" version=""/>
    </Dependencies>
    
    <!-- OPTIONAL -->
    <Conflicts>
        <Conflict name=""/>
    </Conflicts>
</xml>
```

---

## Best Practices

### ✅ Рекомендации

1. **Используйте уникальные Name:**
```xml
<Name value="UniqueModName123"/>  <!-- Хорошо -->
<Name value="Mod"/>                <!-- Плохо -->
```

2. **Описательный DisplayName:**
```xml
<DisplayName value="Better Loot Tables v2"/>  <!-- Хорошо -->
<DisplayName value="Mod"/>                    <!-- Плохо -->
```

3. **Подробное Description:**
```xml
<Description value="Increases loot quality, adds 50+ new items, and rebalances container spawns"/>
```

4. **Всегда указывайте версию игры:**
```xml
<VersionCompatibility>
    <GameVersion value="Alpha 21"/>
</VersionCompatibility>
```

5. **Документируйте зависимости:**
```xml
<!-- Requires CoreMod for shared functions -->
<Dependency name="CoreMod" version="1.0.0"/>
```

### ❌ Чего избегать

- ❌ Пробелы в `<Name>`
- ❌ Очень длинные `<DisplayName>` (>50 символов)
- ❌ Пустые `<Description>`
- ❌ Неправильный формат версии (`v1.0`, `1.0`, `version 1`)
- ❌ Забытые зависимости

---

## Полезные ссылки

- [7D2D Wiki - Modding](https://7daystodie.fandom.com/wiki/Modding)
- [Semantic Versioning](https://semver.org/)
- [XML Validator](https://www.xmlvalidation.com/)

---

**Версия документа**: 1.0  
**Дата обновления**: 2025-10-18  
**Совместимость**: Alpha 21+

