# XML Modding Cheatsheet для 7 Days to Die

Полное руководство по созданию XML-модлетов (modlets) для 7 Days to Die Alpha 21+.

## Содержание

1. [Основы XML-моддинга](#основы-xml-моддинга)
2. [Структура ModInfo.xml](#структура-modinfoxml)
3. [XPath операции](#xpath-операции)
4. [Типичные файлы конфигурации](#типичные-файлы-конфигурации)
5. [Примеры модлетов](#примеры-модлетов)
6. [Тестирование и отладка](#тестирование-и-отладка)
7. [Совместимость и best practices](#совместимость-и-best-practices)

---

## Основы XML-моддинга

XML-модлеты (modlets) — это самый простой способ модификации 7 Days to Die. Они позволяют изменять игровые параметры без изменения оригинальных файлов игры.

### Что можно изменять через XML

- ✅ Параметры предметов (урон, вес, стакуемость)
- ✅ Рецепты крафта
- ✅ Характеристики блоков и строительных материалов
- ✅ Параметры врагов (здоровье, урон, скорость)
- ✅ Лут-таблицы (что выпадает из контейнеров)
- ✅ Настройки прогрессии и перков
- ✅ Биомы и генерацию мира
- ✅ Квесты и диалоги

### Структура модлета

```
YourModName/
├── ModInfo.xml          # Обязательный файл с метаданными мода
└── Config/              # Папка с XML-конфигами
    ├── items.xml
    ├── recipes.xml
    ├── blocks.xml
    └── loot.xml
```

---

## Структура ModInfo.xml

`ModInfo.xml` — обязательный файл, описывающий ваш мод.

### Минимальный пример

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="My First Modlet"/>
    <DisplayName value="My First Modlet"/>
    <Version value="1.0.0"/>
    <Description value="Описание вашего мода"/>
    <Author value="Ваше имя"/>
    <Website value="https://yourwebsite.com"/>
</xml>
```

### Расширенный пример с зависимостями

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="AdvancedWeapons"/>
    <DisplayName value="Advanced Weapons Mod"/>
    <Version value="2.1.0"/>
    <Description value="Добавляет улучшенное оружие и модификации"/>
    <Author value="YourName"/>
    <Website value="https://github.com/yourname/advancedweapons"/>
    
    <!-- Версия игры -->
    <VersionCompatibility>
        <GameVersion value="Alpha 21"/>
    </VersionCompatibility>
    
    <!-- Зависимости от других модов -->
    <Dependencies>
        <Dependency name="CoreMod" version="1.0.0"/>
    </Dependencies>
    
    <!-- Конфликты с другими модами -->
    <Conflicts>
        <Conflict name="OldWeaponsMod"/>
    </Conflicts>
</xml>
```

### Параметры ModInfo.xml

| Параметр | Обязательный | Описание |
|----------|--------------|----------|
| `Name` | ✅ Да | Внутреннее имя мода (без пробелов) |
| `DisplayName` | ✅ Да | Отображаемое имя |
| `Version` | ✅ Да | Версия мода (semantic versioning) |
| `Description` | ✅ Да | Краткое описание |
| `Author` | ❌ Нет | Автор мода |
| `Website` | ❌ Нет | Веб-сайт или репозиторий |
| `VersionCompatibility` | ❌ Нет | Совместимые версии игры |
| `Dependencies` | ❌ Нет | Необходимые другие моды |

---

## XPath операции

XPath используется для точечных изменений в XML-конфигах игры.

### Основные операции

#### 1. **set** - Изменение существующего значения

```xml
<!-- Изменить урон топора -->
<configs>
    <set xpath="/items/item[@name='meleeToolFireaxeSteel']/property[@name='DamageEntity']/@value">30</set>
</configs>
```

#### 2. **setattribute** - Изменение атрибута

```xml
<!-- Изменить максимальный стак -->
<configs>
    <setattribute xpath="/items/item[@name='foodCanChili']" name="Stacknumber">500</setattribute>
</configs>
```

#### 3. **append** - Добавление в конец

```xml
<!-- Добавить новое свойство к предмету -->
<configs>
    <append xpath="/items/item[@name='gunPistol']">
        <property name="CustomProperty" value="123"/>
    </append>
</configs>
```

#### 4. **insertBefore** / **insertAfter** - Вставка до/после элемента

```xml
<!-- Вставить новый предмет после пистолета -->
<configs>
    <insertAfter xpath="/items/item[@name='gunPistol']">
        <item name="gunSuperPistol">
            <property name="Extends" value="gunPistol"/>
            <property name="DamageEntity" value="50"/>
        </item>
    </insertAfter>
</configs>
```

#### 5. **remove** - Удаление элемента

```xml
<!-- Удалить определённый рецепт -->
<configs>
    <remove xpath="/recipes/recipe[@name='foodCanChili']"/>
</configs>
```

#### 6. **removeattribute** - Удаление атрибута

```xml
<!-- Удалить ограничение -->
<configs>
    <removeattribute xpath="/items/item[@name='gunAK47']" name="Group"/>
</configs>
```

### XPath селекторы

```xml
<!-- Выбрать по имени -->
/items/item[@name='gunPistol']

<!-- Выбрать по классу -->
/items/item[@class='Ranged']

<!-- Выбрать вложенное свойство -->
/items/item[@name='gunPistol']/property[@name='DamageEntity']

<!-- Выбрать все предметы с определённым свойством -->
/items/item[property[@name='Stacknumber']]

<!-- Комбинированный селектор -->
/items/item[@name='gunPistol' and @class='Ranged']/property[@name='DamageEntity']/@value
```

### Условные изменения

```xml
<!-- Изменить все оружие дальнего боя -->
<configs>
    <set xpath="/items/item[@class='Ranged']/property[@name='DamageEntity']/@value">100</set>
</configs>

<!-- Изменить все предметы, которые стакуются -->
<configs>
    <set xpath="/items/item/property[@name='Stacknumber']/@value">999</set>
</configs>
```

---

## Типичные файлы конфигурации

### Где размещать XML-файлы

Все XML-файлы модлета должны находиться в папке `Config/` внутри папки вашего мода:

```
Mods/
└── YourModName/
    ├── ModInfo.xml
    └── Config/
        ├── items.xml
        ├── recipes.xml
        └── blocks.xml
```

### items.xml - Модификация предметов

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Увеличить стак консервов -->
    <set xpath="/items/item[@name='foodCanChili']/property[@name='Stacknumber']/@value">500</set>
    
    <!-- Увеличить урон топора -->
    <set xpath="/items/item[@name='meleeToolFireaxeSteel']/property[@name='DamageEntity']/@value">50</set>
    
    <!-- Добавить новый предмет (наследование от существующего) -->
    <append xpath="/items">
        <item name="gunSuperAK47">
            <property name="Extends" value="gunAK47"/>
            <property name="CustomIcon" value="gunAK47"/>
            <property name="DamageEntity" value="100"/>
            <property name="MagazineSize" value="100"/>
        </item>
    </append>
</configs>
```

### recipes.xml - Изменение рецептов

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Упростить рецепт (убрать ингредиент) -->
    <remove xpath="/recipes/recipe[@name='meleeToolFireaxeSteel']/ingredient[@name='resourceForgedSteel']"/>
    
    <!-- Изменить количество в рецепте -->
    <set xpath="/recipes/recipe[@name='gunAK47']/ingredient[@name='resourceMechanicalParts']/@count">5</set>
    
    <!-- Добавить новый рецепт -->
    <append xpath="/recipes">
        <recipe name="foodSuperStew" count="1" craft_area="campfire" craft_time="10">
            <ingredient name="foodCanChili" count="2"/>
            <ingredient name="foodCanPasta" count="2"/>
        </recipe>
    </append>
</configs>
```

### blocks.xml - Модификация блоков

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Увеличить прочность бетона -->
    <set xpath="/blocks/block[@name='concreteBlock']/property[@name='MaxDamage']/@value">10000</set>
    
    <!-- Изменить массу блока -->
    <set xpath="/blocks/block[@name='woodFrameBlock']/property[@name='Weight']/@value">10</set>
</configs>
```

### loot.xml - Изменение лута

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Увеличить шанс выпадения оружия -->
    <set xpath="/lootcontainers/lootgroup[@name='groupGuns']/item[@name='gunAK47']/@prob">100</set>
    
    <!-- Добавить новый предмет в лут-группу -->
    <append xpath="/lootcontainers/lootgroup[@name='groupGuns']">
        <item name="gunSuperAK47" prob="50"/>
    </append>
</configs>
```

### progression.xml - Модификация перков

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Изменить стоимость перка -->
    <set xpath="/progression/perks/perk[@name='perkBoomstick']/level[@level='1']/@cost">1</set>
    
    <!-- Изменить эффект перка -->
    <set xpath="/progression/perks/perk[@name='perkBoomstick']/level[@level='5']/effect[@name='EntityDamage']/@value">0.5</set>
</configs>
```

---

## Примеры модлетов

### Пример 1: Простой модлет "Bigger Stacks"

**Структура:**
```
BiggerStacks/
├── ModInfo.xml
└── Config/
    └── items.xml
```

**ModInfo.xml:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="BiggerStacks"/>
    <DisplayName value="Bigger Stack Sizes"/>
    <Version value="1.0.0"/>
    <Description value="Увеличивает размер стаков для всех предметов до 999"/>
    <Author value="YourName"/>
</xml>
```

**Config/items.xml:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Установить стак 999 для всех предметов -->
    <set xpath="/items/item/property[@name='Stacknumber']/@value">999</set>
</configs>
```

### Пример 2: Модлет "Better Tools"

**Config/items.xml:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Увеличить урон всех топоров -->
    <set xpath="/items/item[contains(@name, 'Axe')]/property[@name='DamageEntity']/@value">100</set>
    
    <!-- Увеличить скорость добычи -->
    <set xpath="/items/item[contains(@name, 'Tool')]/property[@name='AttacksPerMinute']/@value">200</set>
    
    <!-- Сделать инструменты почти неразрушимыми -->
    <set xpath="/items/item[contains(@name, 'Tool')]/property[@name='MaxUseTimes']/@value">10000</set>
</configs>
```

### Пример 3: Модлет "Custom Weapon"

**Config/items.xml:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Добавить новое супер-оружие -->
    <append xpath="/items">
        <item name="gunMegaBlaster">
            <property name="Extends" value="gunAK47"/>
            <property name="CustomIcon" value="gunAK47"/>
            <property name="DisplayType" value="rangedGun"/>
            <property name="HoldType" value="2"/>
            <property name="Meshfile" value="#@modfolder:Resources/gunMegaBlaster.prefab"/>
            
            <property name="DamageEntity" value="200"/>
            <property name="DamageFalloffRange" value="100"/>
            <property name="MagazineSize" value="200"/>
            <property name="ReloadSpeedMultiplier" value="2"/>
            <property name="RoundsPerMinute" value="1200"/>
            
            <property name="SoundJammed" value="Weapons/Ranged/rifle_jam"/>
            <property name="SoundAttack" value="Weapons/Ranged/ak47_fire"/>
        </item>
    </append>
    
    <!-- Добавить патроны для нового оружия -->
    <append xpath="/items">
        <item name="ammoMegaBlaster">
            <property name="Extends" value="ammo762mmBulletBall"/>
            <property name="CustomIcon" value="ammo762mmBulletBall"/>
        </item>
    </append>
</configs>
```

**Config/recipes.xml:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs>
    <!-- Рецепт для нового оружия -->
    <append xpath="/recipes">
        <recipe name="gunMegaBlaster" count="1" craft_area="workbench" craft_time="300">
            <ingredient name="gunAK47" count="1"/>
            <ingredient name="resourceMechanicalParts" count="50"/>
            <ingredient name="resourceElectricParts" count="30"/>
            <ingredient name="resourceForgedSteel" count="100"/>
        </recipe>
    </append>
</configs>
```

---

## Тестирование и отладка

### Установка модлета

1. Скопируйте папку вашего модлета в `<7DaysToDie>/Mods/`
2. Запустите игру
3. Проверьте лог-файл: `%APPDATA%/7DaysToDie/output_log.txt` (Windows) или `~/.local/share/7DaysToDie/output_log.txt` (Linux)

### Проверка логов

Ищите строки с упоминанием вашего мода:

```
[MODS] Loading mod: YourModName
[MODS] Loaded mod: YourModName (Version: 1.0.0)
```

Ошибки будут выглядеть так:

```
ERR XML loader: Loading and parsing 'YourModName/Config/items.xml' failed
```

### Типичные ошибки

| Ошибка | Причина | Решение |
|--------|---------|---------|
| XML parsing failed | Синтаксическая ошибка в XML | Проверьте закрывающие теги, кавычки |
| XPath not found | Неверный XPath-путь | Проверьте путь в оригинальных XML игры |
| Attribute not found | Несуществующий атрибут | Проверьте названия атрибутов |
| Mod not loading | Отсутствует ModInfo.xml | Создайте ModInfo.xml в корне мода |

### Инструменты отладки

1. **XML Validator** - проверка синтаксиса XML онлайн
2. **7D2D Mod Launcher** - удобный менеджер модов с логами
3. **Notepad++** с XML-плагином - подсветка синтаксиса

---

## Совместимость и best practices

### Рекомендации по совместимости

✅ **DO:**
- Используйте XPath вместо полной замены файлов
- Указывайте версию игры в ModInfo.xml
- Тестируйте моды с другими популярными модами
- Используйте уникальные имена для новых предметов
- Документируйте изменения в Description

❌ **DON'T:**
- Не заменяйте целые XML-файлы (плохая совместимость)
- Не используйте хардкод значений без комментариев
- Не создавайте предметы с именами, которые могут конфликтовать
- Не забывайте про зависимости

### Порядок загрузки модов

Моды загружаются в алфавитном порядке. Если важен порядок загрузки:

```
AAA_CoreMod/          # Загрузится первым
MyMod/
ZZZ_CompatibilityPatch/  # Загрузится последним
```

### Semantic Versioning

Используйте формат `MAJOR.MINOR.PATCH`:

- **MAJOR** - несовместимые изменения API
- **MINOR** - новая функциональность (обратно совместимая)
- **PATCH** - исправления багов

Пример: `2.1.3`

### Производительность

- Избегайте излишне сложных XPath-запросов
- Не дублируйте одинаковые изменения в разных файлах
- Группируйте похожие изменения

---

## Полезные ссылки

- [Официальная вики по моддингу](https://7daystodie.fandom.com/wiki/Modding)
- [XML Configuration Guide](https://7daystodie.wiki.gg/wiki/XML_Configuration)
- [7D2D Mod Launcher](https://7d2dmodlauncher.org/)
- [Примеры модов на GitHub](https://github.com/OCB7D2D)

---

**Версия документа**: 1.0  
**Дата обновления**: 2025-10-18  
**Совместимость**: Alpha 21 (v2.4 b6)

