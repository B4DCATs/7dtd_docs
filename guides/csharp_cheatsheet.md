# C# Modding Cheatsheet для 7 Days to Die

Полное руководство по созданию DLL-модов с использованием C# и Harmony для 7 Days to Die Alpha 21+.

## Содержание

1. [Введение в C# моддинг](#введение-в-c-моддинг)
2. [Необходимые инструменты](#необходимые-инструменты)
3. [Декомпиляция Assembly-CSharp.dll](#декомпиляция-assembly-csharpdll)
4. [Harmony Patching](#harmony-patching)
5. [Структура C#-мода](#структура-c-мода)
6. [Примеры патчей](#примеры-патчей)
7. [Сборка и компиляция](#сборка-и-компиляция)
8. [Тестирование и отладка](#тестирование-и-отладка)
9. [Best Practices](#best-practices)

---

## Введение в C# моддинг

C#-моды позволяют вносить глубокие изменения в игровую логику, которые невозможны через XML. Они работают путём "патчинга" (изменения) методов в скомпилированном коде игры во время выполнения.

### Что можно делать с C#-модами

- ✅ Добавлять новую игровую механику
- ✅ Изменять поведение AI
- ✅ Создавать новые системы (например, торговля, магия)
- ✅ Модифицировать сетевой код (мультиплеер)
- ✅ Добавлять GUI элементы
- ✅ Перехватывать и изменять события игры
- ✅ Оптимизировать производительность

### Что нельзя (или сложно)

- ❌ Полностью заменить игровой движок
- ❌ Обойти EasyAntiCheat (EAC) без его отключения
- ❌ Гарантировать совместимость между версиями игры

---

## Необходимые инструменты

### 1. Visual Studio / Rider / VS Code

**Visual Studio Community** (рекомендуется для начинающих):
- Скачать: https://visualstudio.microsoft.com/
- Установить компоненты: .NET Desktop Development

**JetBrains Rider** (профессиональная IDE):
- Скачать: https://www.jetbrains.com/rider/

**VS Code** (легковесный):
- Скачать: https://code.visualstudio.com/
- Установить плагин: C# for Visual Studio Code

### 2. ILSpy (декомпилятор)

**ILSpy** - для просмотра кода игры:
- Скачать: https://github.com/icsharpcode/ILSpy/releases
- Альтернатива: **dnSpy** (более функциональный, но устаревший)

### 3. .NET SDK

Установите .NET SDK версии, соответствующей игре:
- Скачать: https://dotnet.microsoft.com/download
- Для Alpha 21: .NET Framework 4.7.2 или .NET 6.0

### 4. Harmony Library

Harmony 2.x - библиотека для патчинга:
- GitHub: https://github.com/pardeike/Harmony
- Документация: https://harmony.pardeike.net/

### 5. Игровые DLL-файлы

Необходимые файлы из установки игры:

```
<7DaysToDie>/7DaysToDie_Data/Managed/
├── Assembly-CSharp.dll          # Основной код игры
├── UnityEngine.dll              # Unity Engine
├── UnityEngine.CoreModule.dll
├── UnityEngine.UI.dll
└── 0Harmony.dll                 # Harmony (если используется)
```

---

## Декомпиляция Assembly-CSharp.dll

### Шаг 1: Найти Assembly-CSharp.dll

**Windows:**
```
C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die\7DaysToDie_Data\Managed\Assembly-CSharp.dll
```

**Linux:**
```
~/.steam/steam/steamapps/common/7 Days to Die/7DaysToDie_Data/Managed/Assembly-CSharp.dll
```

⚠️ **Важно:** Создайте резервную копию перед любыми манипуляциями!

```bash
cp Assembly-CSharp.dll Assembly-CSharp.dll.backup
```

### Шаг 2: Декомпилировать с помощью ILSpy

1. Запустите ILSpy
2. Откройте `Assembly-CSharp.dll` (File → Open)
3. Просмотрите структуру классов и методов
4. Найдите нужный класс/метод для патчинга
5. Экспортируйте код (File → Save Code) при необходимости

### Шаг 3: Исследование кода

Типичные классы для моддинга:

| Класс | Описание |
|-------|----------|
| `EntityPlayer` | Класс игрока |
| `EntityAlive` | Базовый класс для живых существ |
| `World` | Мировая логика |
| `GameManager` | Управление игрой |
| `XUi` | UI система |
| `ItemClass` | Базовый класс предметов |
| `Block` | Базовый класс блоков |

### Пример: Найти метод нанесения урона

1. В ILSpy найдите `EntityAlive`
2. Найдите метод `DamageEntity(DamageSource damage, ...)`
3. Изучите параметры и логику
4. Решите, как вы хотите его изменить

---

## Harmony Patching

Harmony позволяет изменять методы без изменения оригинальных DLL-файлов.

### Типы патчей

#### 1. **Prefix** - выполняется ДО оригинального метода

```csharp
[HarmonyPrefix]
public static bool Prefix(/* параметры оригинального метода */)
{
    // Ваш код ДО оригинального метода
    
    // return false; - отменяет выполнение оригинального метода
    // return true;  - продолжает выполнение оригинального метода
    return true;
}
```

#### 2. **Postfix** - выполняется ПОСЛЕ оригинального метода

```csharp
[HarmonyPostfix]
public static void Postfix(/* параметры + __result для возвращаемого значения */)
{
    // Ваш код ПОСЛЕ оригинального метода
    // Можете модифицировать __result
}
```

#### 3. **Transpiler** - изменяет IL-код метода (продвинутое)

```csharp
[HarmonyTranspiler]
public static IEnumerable<CodeInstruction> Transpiler(IEnumerable<CodeInstruction> instructions)
{
    // Модификация IL-инструкций
    return instructions;
}
```

### Основные аттрибуты Harmony

```csharp
using HarmonyLib;

[HarmonyPatch(typeof(TargetClass))]           // Указываем целевой класс
[HarmonyPatch("MethodName")]                  // Указываем метод
[HarmonyPatch(new Type[] { typeof(int) })]   // Указываем типы параметров (для перегруженных методов)
```

---

## Структура C#-мода

### Минимальная структура проекта

```
MyMod/
├── ModInfo.xml
├── Config/                    # XML конфиги (опционально)
└── Harmony/                   # Скомпилированные DLL
    └── MyMod.dll
```

### Структура исходников

```
MyModSource/
├── MyMod.csproj              # Файл проекта
├── src/
│   ├── ModInit.cs            # Точка входа мода
│   └── Patches/
│       ├── PlayerPatches.cs  # Патчи для игрока
│       └── WorldPatches.cs   # Патчи для мира
└── lib/                      # Референсы на DLL игры
    ├── Assembly-CSharp.dll
    ├── UnityEngine.dll
    └── 0Harmony.dll
```

### Пример ModInit.cs

```csharp
using HarmonyLib;
using System.Reflection;

namespace MyMod
{
    public class ModInit : IModApi
    {
        public static Harmony HarmonyInstance;
        
        public void InitMod(Mod _modInstance)
        {
            Log.Out("[MyMod] Initializing...");
            
            // Создаём экземпляр Harmony
            HarmonyInstance = new Harmony("com.yourname.mymod");
            
            // Применяем все патчи
            HarmonyInstance.PatchAll(Assembly.GetExecutingAssembly());
            
            Log.Out("[MyMod] Loaded successfully!");
        }
    }
}
```

### ModInfo.xml для C#-мода

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xml>
    <Name value="MyMod"/>
    <DisplayName value="My C# Mod"/>
    <Version value="1.0.0"/>
    <Description value="Мой первый C# мод с Harmony патчами"/>
    <Author value="YourName"/>
    <Website value="https://github.com/yourname/mymod"/>
</xml>
```

---

## Примеры патчей

### Пример 1: Увеличить получаемый опыт

**Патч для метода Progression.AddLevelExp**

```csharp
using HarmonyLib;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(Progression))]
    [HarmonyPatch("AddLevelExp")]
    public class ProgressionPatch
    {
        [HarmonyPrefix]
        public static void Prefix(ref int _exp)
        {
            // Удваиваем получаемый опыт
            _exp *= 2;
            
            Log.Out($"[MyMod] Experience multiplied: {_exp}");
        }
    }
}
```

### Пример 2: Бессмертие игрока

**Патч для метода EntityAlive.DamageEntity**

```csharp
using HarmonyLib;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(EntityAlive))]
    [HarmonyPatch("DamageEntity")]
    public class GodModePatch
    {
        [HarmonyPrefix]
        public static bool Prefix(EntityAlive __instance, DamageSource _damageSource)
        {
            // Если это игрок - отменяем урон
            if (__instance is EntityPlayer)
            {
                Log.Out("[MyMod] Player damage blocked!");
                return false; // Блокируем оригинальный метод
            }
            
            return true; // Для остальных сущностей - нормальный урон
        }
    }
}
```

### Пример 3: Изменить возвращаемое значение

**Патч для изменения максимального веса**

```csharp
using HarmonyLib;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(EntityPlayer))]
    [HarmonyPatch("get_MaxWeight")]  // Геттер свойства
    public class MaxWeightPatch
    {
        [HarmonyPostfix]
        public static void Postfix(ref float __result)
        {
            // Увеличиваем максимальный вес в 10 раз
            __result *= 10f;
        }
    }
}
```

### Пример 4: Добавить логирование

**Патч для отслеживания крафта**

```csharp
using HarmonyLib;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(XUiC_CraftingQueue))]
    [HarmonyPatch("AddRecipeToQueue")]
    public class CraftingLogPatch
    {
        [HarmonyPrefix]
        public static void Prefix(Recipe _recipe, EntityPlayer _player)
        {
            Log.Out($"[MyMod] Player {_player.EntityName} is crafting: {_recipe.GetName()}");
        }
    }
}
```

### Пример 5: Изменить поведение врагов

**Патч для увеличения скорости зомби**

```csharp
using HarmonyLib;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(EntityZombie))]
    [HarmonyPatch("GetMoveSpeed")]
    public class ZombieSpeedPatch
    {
        [HarmonyPostfix]
        public static void Postfix(EntityZombie __instance, ref float __result)
        {
            // Удваиваем скорость всех зомби
            __result *= 2f;
            
            Log.Out($"[MyMod] Zombie {__instance.EntityName} speed increased to {__result}");
        }
    }
}
```

### Пример 6: Патч с доступом к приватным полям

```csharp
using HarmonyLib;
using System.Reflection;

namespace MyMod.Patches
{
    [HarmonyPatch(typeof(EntityPlayer))]
    [HarmonyPatch("Update")]
    public class PlayerUpdatePatch
    {
        // AccessTools для доступа к приватным полям
        private static FieldInfo healthField = AccessTools.Field(typeof(EntityAlive), "health");
        
        [HarmonyPostfix]
        public static void Postfix(EntityPlayer __instance)
        {
            // Получаем приватное поле health
            int currentHealth = (int)healthField.GetValue(__instance);
            
            // Постоянная регенерация
            if (currentHealth < __instance.GetMaxHealth())
            {
                healthField.SetValue(__instance, currentHealth + 1);
            }
        }
    }
}
```

---

## Сборка и компиляция

### Создание .csproj файла

**MyMod.csproj:**

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net472</TargetFramework>
    <LangVersion>latest</LangVersion>
    <AssemblyName>MyMod</AssemblyName>
    <RootNamespace>MyMod</RootNamespace>
  </PropertyGroup>

  <ItemGroup>
    <!-- Путь к игре - измените на свой -->
    <GamePath Condition="'$(OS)' == 'Windows_NT'">C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die</GamePath>
    <GamePath Condition="'$(OS)' != 'Windows_NT'">$(HOME)/.steam/steam/steamapps/common/7 Days to Die</GamePath>
    <ManagedPath>$(GamePath)/7DaysToDie_Data/Managed</ManagedPath>
  </ItemGroup>

  <ItemGroup>
    <!-- Референсы на DLL игры -->
    <Reference Include="Assembly-CSharp">
      <HintPath>$(ManagedPath)/Assembly-CSharp.dll</HintPath>
      <Private>False</Private>
    </Reference>
    
    <Reference Include="UnityEngine">
      <HintPath>$(ManagedPath)/UnityEngine.dll</HintPath>
      <Private>False</Private>
    </Reference>
    
    <Reference Include="UnityEngine.CoreModule">
      <HintPath>$(ManagedPath)/UnityEngine.CoreModule.dll</HintPath>
      <Private>False</Private>
    </Reference>
    
    <Reference Include="0Harmony">
      <HintPath>$(ManagedPath)/0Harmony.dll</HintPath>
      <Private>False</Private>
    </Reference>
  </ItemGroup>

  <!-- Автоматическое копирование в папку модов после сборки -->
  <Target Name="CopyToMods" AfterTargets="Build">
    <ItemGroup>
      <ModFiles Include="$(OutputPath)$(AssemblyName).dll" />
    </ItemGroup>
    <Copy SourceFiles="@(ModFiles)" 
          DestinationFolder="$(GamePath)/Mods/$(AssemblyName)/Harmony" 
          SkipUnchangedFiles="true" />
    <Message Text="Copied to: $(GamePath)/Mods/$(AssemblyName)/Harmony" Importance="high" />
  </Target>
</Project>
```

### Компиляция через командную строку

**Windows:**
```bash
dotnet build MyMod.csproj -c Release
```

**Linux:**
```bash
dotnet build MyMod.csproj -c Release
```

### Компиляция в Visual Studio

1. Откройте `MyMod.csproj` в Visual Studio
2. Выберите конфигурацию: `Release`
3. Нажмите `Build` → `Build Solution` (Ctrl+Shift+B)
4. DLL будет создан в `bin/Release/net472/MyMod.dll`

### Скрипт автоматической сборки

**build.sh (Linux):**

```bash
#!/bin/bash

PROJECT="MyMod.csproj"
CONFIG="Release"
GAME_PATH="$HOME/.steam/steam/steamapps/common/7 Days to Die"
MOD_PATH="$GAME_PATH/Mods/MyMod"

echo "Building $PROJECT..."
dotnet build "$PROJECT" -c "$CONFIG"

echo "Copying to $MOD_PATH..."
mkdir -p "$MOD_PATH/Harmony"
cp "bin/$CONFIG/net472/MyMod.dll" "$MOD_PATH/Harmony/"
cp "ModInfo.xml" "$MOD_PATH/"

echo "Build complete!"
```

**build.bat (Windows):**

```batch
@echo off
SET PROJECT=MyMod.csproj
SET CONFIG=Release
SET GAME_PATH=C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die
SET MOD_PATH=%GAME_PATH%\Mods\MyMod

echo Building %PROJECT%...
dotnet build %PROJECT% -c %CONFIG%

echo Copying to %MOD_PATH%...
if not exist "%MOD_PATH%\Harmony" mkdir "%MOD_PATH%\Harmony"
copy "bin\%CONFIG%\net472\MyMod.dll" "%MOD_PATH%\Harmony\"
copy "ModInfo.xml" "%MOD_PATH%\"

echo Build complete!
pause
```

---

## Тестирование и отладка

### ⚠️ Отключение EasyAntiCheat (EAC)

C#-моды НЕ работают с EAC! Необходимо запускать игру с отключённым EAC.

**Метод 1: Steam Launch Options**
1. Steam → Библиотека → ПКМ на 7 Days to Die → Свойства
2. Параметры запуска: `-EACLauncher.LaunchWithoutEAC`

**Метод 2: Запуск исполняемого файла напрямую**
- Windows: `7DaysToDie.exe` (не `7DaysToDie_EAC.exe`)
- Linux: `7DaysToDie.x86_64`

### Просмотр логов

**Windows:**
```
%APPDATA%\7DaysToDie\output_log.txt
```

**Linux:**
```
~/.local/share/7DaysToDie/Player.log
```

Искать строки с `[MyMod]` или ошибки:

```
[MyMod] Initializing...
[MyMod] Loaded successfully!
ERR Exception in Harmony patch...
```

### Использование Log.Out()

```csharp
Log.Out("[MyMod] Debug message");
Log.Warning("[MyMod] Warning message");
Log.Error("[MyMod] Error message");
```

### Отладка в Visual Studio

1. Attach to Process: `7DaysToDie.exe`
2. Установите breakpoints в вашем коде
3. Запустите игру с отключённым EAC
4. Дебаггер остановится на breakpoints

⚠️ **Важно:** Для отладки DLL должна быть скомпилирована в Debug режиме с символами отладки (.pdb файл).

### Типичные ошибки

| Ошибка | Причина | Решение |
|--------|---------|---------|
| `Could not load file or assembly` | Отсутствует Harmony или неправильная версия | Проверьте наличие 0Harmony.dll |
| `MissingMethodException` | Метод не найден | Проверьте имя метода и параметры |
| `TypeLoadException` | Несовместимые типы | Обновите референсы на DLL игры |
| Мод не загружается | EAC активен | Отключите EAC |
| Патчи не применяются | Неправильный аттрибут Harmony | Проверьте [HarmonyPatch] |

---

## Best Practices

### ✅ Рекомендации

1. **Используйте уникальный Harmony ID:**
```csharp
new Harmony("com.yourusername.yourmod");
```

2. **Логируйте важные события:**
```csharp
Log.Out($"[MyMod] Important action: {variable}");
```

3. **Проверяйте типы перед кастингом:**
```csharp
if (__instance is EntityPlayer player)
{
    // безопасный каст
}
```

4. **Используйте try-catch для критичных секций:**
```csharp
[HarmonyPrefix]
public static bool Prefix()
{
    try
    {
        // ваш код
    }
    catch (Exception ex)
    {
        Log.Error($"[MyMod] Error: {ex}");
    }
    return true;
}
```

5. **Документируйте патчи:**
```csharp
/// <summary>
/// Патч для удвоения опыта игрока
/// </summary>
[HarmonyPatch(typeof(Progression))]
public class ProgressionPatch { }
```

### ❌ Чего избегать

- ❌ Не модифицируйте оригинальные DLL игры
- ❌ Не создавайте бесконечные циклы в патчах
- ❌ Не используйте статические переменные без необходимости (проблемы с мультиплеером)
- ❌ Не забывайте про null-проверки
- ❌ Не патчите методы, которые вызываются тысячи раз в секунду (производительность)

### Производительность

- Минимизируйте код в часто вызываемых методах (Update, FixedUpdate)
- Кешируйте результаты рефлексии (FieldInfo, MethodInfo)
- Используйте профилировщик Unity для поиска узких мест

---

## Полезные ссылки

- [Harmony Documentation](https://harmony.pardeike.net/)
- [ILSpy GitHub](https://github.com/icsharpcode/ILSpy)
- [Unity Scripting API](https://docs.unity3d.com/ScriptReference/)
- [7D2D Modding Discord](https://discord.gg/7daystodie)
- [OCB Mods Examples](https://github.com/OCB7D2D)

---

**Версия документа**: 1.0  
**Дата обновления**: 2025-10-18  
**Совместимость**: Alpha 21 (v2.4 b6)  
**Harmony версия**: 2.x

