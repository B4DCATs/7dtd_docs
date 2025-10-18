using HarmonyLib;
using System;
using System.Reflection;

namespace SimpleCSharpMod
{
    /// <summary>
    /// Main initialization class for the mod
    /// Implements IModApi interface required by 7 Days to Die
    /// </summary>
    public class ModInit : IModApi
    {
        public static Harmony HarmonyInstance;
        
        /// <summary>
        /// Called by the game when the mod is loaded
        /// </summary>
        /// <param name="_modInstance">Mod instance provided by the game</param>
        public void InitMod(Mod _modInstance)
        {
            Log.Out("[SimpleCSharpMod] ================================================");
            Log.Out("[SimpleCSharpMod] Initializing...");
            Log.Out("[SimpleCSharpMod] ================================================");
            
            try
            {
                // Create Harmony instance with unique ID
                // Format: com.author.modname
                HarmonyInstance = new Harmony("com.yourname.simplecsharpm od");
                
                // Apply all patches in this assembly
                HarmonyInstance.PatchAll(Assembly.GetExecutingAssembly());
                
                Log.Out("[SimpleCSharpMod] Successfully applied Harmony patches!");
                Log.Out($"[SimpleCSharpMod] Version: {_modInstance.Version}");
            }
            catch (Exception ex)
            {
                Log.Error($"[SimpleCSharpMod] Failed to initialize: {ex}");
            }
            
            Log.Out("[SimpleCSharpMod] ================================================");
            Log.Out("[SimpleCSharpMod] Loaded successfully!");
            Log.Out("[SimpleCSharpMod] ================================================");
        }
    }
}

