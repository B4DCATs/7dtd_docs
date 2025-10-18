using HarmonyLib;
using System;

namespace SimpleCSharpMod.Patches
{
    /// <summary>
    /// Example patches demonstrating Harmony patching techniques
    /// </summary>
    
    // ============================================================
    // PATCH 1: Double experience gain
    // ============================================================
    
    /// <summary>
    /// Doubles all experience gained by the player
    /// </summary>
    [HarmonyPatch(typeof(Progression))]
    [HarmonyPatch("AddLevelExp")]
    public class DoubleExperiencePatch
    {
        /// <summary>
        /// Prefix method runs BEFORE the original method
        /// Modifying ref parameters affects the original method
        /// </summary>
        [HarmonyPrefix]
        public static void Prefix(ref int _exp, Progression.XPTypes _xpType)
        {
            // Store original value
            int originalExp = _exp;
            
            // Double the experience
            _exp *= 2;
            
            // Log the change
            Log.Out($"[SimpleCSharpMod] Experience doubled: {originalExp} -> {_exp} (Type: {_xpType})");
        }
    }
    
    // ============================================================
    // PATCH 2: God mode (no damage to player)
    // ============================================================
    
    /// <summary>
    /// Prevents the player from taking damage
    /// </summary>
    [HarmonyPatch(typeof(EntityAlive))]
    [HarmonyPatch("DamageEntity")]
    public class GodModePatch
    {
        /// <summary>
        /// Prefix that returns false will skip the original method
        /// __instance is the object the method is called on
        /// </summary>
        [HarmonyPrefix]
        public static bool Prefix(EntityAlive __instance, DamageSource _damageSource)
        {
            // Check if the entity taking damage is a player
            if (__instance is EntityPlayer player)
            {
                // Log the blocked damage
                Log.Out($"[SimpleCSharpMod] Blocked damage to player: {player.EntityName} (Damage: {_damageSource.GetTotalDamage()})");
                
                // Return false to prevent the original method from running
                // This blocks all damage to the player
                return false;
            }
            
            // For non-player entities, allow normal damage
            return true;
        }
    }
    
    // ============================================================
    // PATCH 3: Increase player max weight
    // ============================================================
    
    /// <summary>
    /// Multiplies player carrying capacity by 10
    /// </summary>
    [HarmonyPatch(typeof(EntityPlayer))]
    [HarmonyPatch("get_MaxWeight")]  // Patching a property getter
    public class MaxWeightPatch
    {
        /// <summary>
        /// Postfix method runs AFTER the original method
        /// __result contains the return value, which we can modify
        /// </summary>
        [HarmonyPostfix]
        public static void Postfix(ref float __result, EntityPlayer __instance)
        {
            float originalWeight = __result;
            
            // Multiply max weight by 10
            __result *= 10f;
            
            // Log only on significant changes (avoid spam)
            if (Time.time % 10f < 0.1f) // Log approximately every 10 seconds
            {
                Log.Out($"[SimpleCSharpMod] Player max weight increased: {originalWeight} -> {__result}");
            }
        }
    }
    
    // ============================================================
    // PATCH 4: Log crafting activity
    // ============================================================
    
    /// <summary>
    /// Logs whenever a player adds a recipe to the crafting queue
    /// </summary>
    [HarmonyPatch(typeof(XUiC_CraftingQueue))]
    [HarmonyPatch("AddRecipeToQueue")]
    public class CraftingLogPatch
    {
        /// <summary>
        /// Simple logging patch that doesn't modify behavior
        /// </summary>
        [HarmonyPrefix]
        public static void Prefix(Recipe _recipe, EntityPlayer _player, int _count)
        {
            try
            {
                string recipeName = _recipe?.GetName() ?? "Unknown";
                string playerName = _player?.EntityName ?? "Unknown Player";
                
                Log.Out($"[SimpleCSharpMod] Player '{playerName}' is crafting: {recipeName} (Count: {_count})");
            }
            catch (Exception ex)
            {
                Log.Warning($"[SimpleCSharpMod] Error in CraftingLogPatch: {ex.Message}");
            }
        }
    }
    
    // ============================================================
    // PATCH 5: Increase zombie speed at night
    // ============================================================
    
    /// <summary>
    /// Makes zombies move faster during night time
    /// </summary>
    [HarmonyPatch(typeof(EntityZombie))]
    [HarmonyPatch("GetMoveSpeed")]
    public class NightZombieSpeedPatch
    {
        [HarmonyPostfix]
        public static void Postfix(EntityZombie __instance, ref float __result)
        {
            try
            {
                // Get current world and check if it's night
                World world = __instance.world;
                if (world != null && world.IsDark())
                {
                    // Double zombie speed at night
                    __result *= 2f;
                }
            }
            catch (Exception ex)
            {
                Log.Warning($"[SimpleCSharpMod] Error in NightZombieSpeedPatch: {ex.Message}");
            }
        }
    }
}

