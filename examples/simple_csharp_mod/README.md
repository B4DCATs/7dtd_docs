# Simple C# Mod Example

Минимальный пример C#-мода с использованием Harmony для 7 Days to Die.

## Структура проекта

```
SimpleCSharpMod/
├── ModInfo.xml                  # Метаданные мода
├── SimpleCSharpMod.csproj       # Файл проекта C#
├── src/
│   ├── ModInit.cs               # Точка входа мода
│   └── Patches/
│       └── ExamplePatches.cs    # Примеры Harmony-патчей
└── README.md                    # Этот файл
```

## Что делает этот мод

Этот мод содержит 5 примеров Harmony-патчей:

1. **Double Experience** - Удваивает весь получаемый опыт
2. **God Mode** - Игрок не получает урона
3. **Increased Carry Weight** - Увеличивает максимальный вес в 10 раз
4. **Crafting Logger** - Логирует все действия крафта
5. **Night Zombie Speed** - Удваивает скорость зомби ночью

## Требования

### Программное обеспечение

- **.NET SDK** (для компиляции)
  - Windows/Linux: https://dotnet.microsoft.com/download
  - Требуется .NET Framework 4.7.2 или .NET 6.0+

- **Visual Studio** (рекомендуется) или **Rider** или **VS Code**
  - Visual Studio: https://visualstudio.microsoft.com/
  - Rider: https://www.jetbrains.com/rider/
  - VS Code: https://code.visualstudio.com/

### Игровые файлы

Мод требует референсы на следующие DLL из установки игры:
- `Assembly-CSharp.dll`
- `UnityEngine.dll`
- `UnityEngine.CoreModule.dll`
- `UnityEngine.UI.dll`
- `0Harmony.dll`

Расположение (по умолчанию):
```
<7DaysToDie>/7DaysToDie_Data/Managed/
```

## Установка из исходников

### Шаг 1: Настройка путей

Отредактируйте `SimpleCSharpMod.csproj` и укажите путь к вашей установке игры:

**Windows:**
```xml
<GamePath>C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die</GamePath>
```

**Linux:**
```xml
<GamePath>$(HOME)/.steam/steam/steamapps/common/7 Days to Die</GamePath>
```

### Шаг 2: Компиляция

**Через командную строку:**

```bash
# В директории с SimpleCSharpMod.csproj
dotnet build SimpleCSharpMod.csproj -c Release
```

**Через Visual Studio:**

1. Откройте `SimpleCSharpMod.csproj`
2. Выберите конфигурацию `Release`
3. Build → Build Solution (Ctrl+Shift+B)

**Через Rider:**

1. Откройте проект
2. Выберите конфигурацию `Release`
3. Build → Build Solution

### Шаг 3: Автоматическая установка

Проект настроен для автоматического копирования в папку модов после сборки!

После успешной компиляции мод будет скопирован в:
```
<7DaysToDie>/Mods/SimpleCSharpMod/
├── ModInfo.xml
└── Harmony/
    └── SimpleCSharpMod.dll
```

## Ручная установка (если есть готовая DLL)

1. Создайте папку: `<7DaysToDie>/Mods/SimpleCSharpMod/`
2. Скопируйте `ModInfo.xml` в эту папку
3. Создайте подпапку `Harmony/`
4. Скопируйте `SimpleCSharpMod.dll` в `Harmony/`

## ⚠️ Важно: Отключение EAC

C#-моды НЕ РАБОТАЮТ с включённым EasyAntiCheat!

### Способ 1: Параметры запуска Steam

1. Steam → Библиотека → ПКМ на "7 Days to Die"
2. Свойства → Параметры запуска
3. Добавьте: `-EACLauncher.LaunchWithoutEAC`

### Способ 2: Запуск исполняемого файла

**Windows:**
Запустите напрямую `7DaysToDie.exe` (НЕ `7DaysToDie_EAC.exe`)

**Linux:**
```bash
./7DaysToDie.x86_64
```

## Тестирование

### 1. Проверка загрузки

Откройте лог-файл игры:

**Windows:**
```
%APPDATA%\7DaysToDie\output_log.txt
```

**Linux:**
```
~/.local/share/7DaysToDie/Player.log
```

Найдите строки:
```
[SimpleCSharpMod] ================================================
[SimpleCSharpMod] Initializing...
[SimpleCSharpMod] Successfully applied Harmony patches!
[SimpleCSharpMod] Loaded successfully!
[SimpleCSharpMod] ================================================
```

### 2. Проверка функционала

В игре:

1. **Double Experience**: Убейте зомби → проверьте логи (опыт удвоен)
2. **God Mode**: Получите урон → вы не умираете
3. **Max Weight**: Откройте инвентарь → максимальный вес увеличен
4. **Crafting Logger**: Скрафтите что-нибудь → проверьте логи
5. **Night Zombies**: Дождитесь ночи → зомби двигаются быстрее

## Модификация и расширение

### Добавление нового патча

1. Откройте `src/Patches/ExamplePatches.cs`
2. Добавьте новый класс с атрибутами `[HarmonyPatch]`:

```csharp
[HarmonyPatch(typeof(TargetClass))]
[HarmonyPatch("MethodName")]
public class MyNewPatch
{
    [HarmonyPrefix]
    public static void Prefix(/* параметры */)
    {
        // Ваш код
    }
}
```

3. Пересоберите проект

### Создание нового файла патчей

1. Создайте новый .cs файл в `src/Patches/`
2. Добавьте namespace: `namespace SimpleCSharpMod.Patches`
3. Добавьте `using HarmonyLib;`
4. Создайте классы с патчами
5. Пересоберите проект (Harmony автоматически найдёт патчи)

## Отладка

### В Visual Studio

1. Build → Attach to Process
2. Найдите `7DaysToDie.exe`
3. Attach
4. Установите breakpoints в коде
5. Запустите игру (с отключённым EAC)

⚠️ Для отладки соберите в конфигурации `Debug` (не `Release`)!

### Логирование

Используйте встроенное логирование игры:

```csharp
Log.Out("[SimpleCSharpMod] Info message");
Log.Warning("[SimpleCSharpMod] Warning message");
Log.Error("[SimpleCSharpMod] Error message");
```

## Troubleshooting

### Мод не загружается

- ✅ Проверьте, что EAC отключён
- ✅ Проверьте `ModInfo.xml` в корне папки мода
- ✅ Проверьте `SimpleCSharpMod.dll` в папке `Harmony/`
- ✅ Проверьте логи на ошибки компиляции

### Патчи не работают

- ✅ Проверьте правильность имён классов и методов
- ✅ Убедитесь, что сигнатура метода совпадает с оригиналом
- ✅ Проверьте логи на ошибки Harmony

### Ошибки компиляции

- ✅ Проверьте пути к DLL в `.csproj`
- ✅ Убедитесь, что все референсы на месте
- ✅ Проверьте версию .NET SDK

## Полезные ссылки

- [C# Cheatsheet](../../guides/csharp_cheatsheet.md)
- [Harmony Documentation](https://harmony.pardeike.net/)
- [ILSpy (декомпилятор)](https://github.com/icsharpcode/ILSpy)

## Лицензия

Этот пример распространяется свободно для обучения и модификации.

---

**Версия**: 1.0.0  
**Совместимость**: Alpha 21+  
**Требования**: .NET 4.7.2+, Harmony 2.x

