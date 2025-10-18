#!/usr/bin/env python3
"""
7 Days to Die Game Installation Scanner
========================================

Scans a 7 Days to Die installation to find:
- Assembly-CSharp.dll location
- Game data XML files
- Mods directory
- Version information
- Installed mods

Usage:
    python3 scan_project.py /path/to/7DaysToDie/
    python3 scan_project.py  # Auto-detect Steam installation
"""

import os
import sys
import json
import platform
from pathlib import Path
from typing import Dict, List, Optional


class GameScanner:
    def __init__(self):
        self.game_path: Optional[Path] = None
        self.results = {
            'game_path': None,
            'version': 'Unknown',
            'assembly_csharp': None,
            'managed_dir': None,
            'data_config_dir': None,
            'mods_dir': None,
            'installed_mods': [],
            'important_dlls': {},
            'errors': []
        }
    
    def find_steam_installation(self) -> Optional[Path]:
        """Try to auto-detect Steam installation of 7 Days to Die"""
        system = platform.system()
        
        possible_paths = []
        
        if system == 'Windows':
            possible_paths = [
                Path("C:/Program Files (x86)/Steam/steamapps/common/7 Days To Die"),
                Path("C:/Program Files/Steam/steamapps/common/7 Days To Die"),
                Path("D:/Steam/steamapps/common/7 Days To Die"),
                Path("E:/Steam/steamapps/common/7 Days To Die"),
            ]
        elif system == 'Linux':
            home = Path.home()
            possible_paths = [
                home / ".steam/steam/steamapps/common/7 Days to Die",
                home / ".local/share/Steam/steamapps/common/7 Days to Die",
            ]
        elif system == 'Darwin':  # macOS
            home = Path.home()
            possible_paths = [
                home / "Library/Application Support/Steam/steamapps/common/7 Days To Die",
            ]
        
        for path in possible_paths:
            if path.exists() and path.is_dir():
                # Verify it's actually the game
                if self._verify_game_directory(path):
                    return path
        
        return None
    
    def _verify_game_directory(self, path: Path) -> bool:
        """Verify that a directory is actually a 7D2D installation"""
        # Check for characteristic files
        if platform.system() == 'Windows':
            exe_file = path / "7DaysToDie.exe"
        else:
            exe_file = path / "7DaysToDie.x86_64"
        
        data_dir = path / "7DaysToDie_Data"
        
        return exe_file.exists() or data_dir.exists()
    
    def scan(self, game_path: Path) -> Dict:
        """Scan the game installation"""
        self.game_path = game_path
        self.results['game_path'] = str(game_path.absolute())
        
        print(f"Scanning: {game_path}")
        
        if not game_path.exists():
            self.results['errors'].append(f"Path does not exist: {game_path}")
            return self.results
        
        if not self._verify_game_directory(game_path):
            self.results['errors'].append(f"Path does not appear to be a 7D2D installation: {game_path}")
        
        # Find important directories
        self._find_managed_dir()
        self._find_data_config_dir()
        self._find_mods_dir()
        self._scan_mods()
        self._find_important_dlls()
        self._detect_version()
        
        return self.results
    
    def _find_managed_dir(self):
        """Find the Managed directory containing DLLs"""
        managed_dir = self.game_path / "7DaysToDie_Data" / "Managed"
        
        if managed_dir.exists():
            self.results['managed_dir'] = str(managed_dir.absolute())
            
            # Look for Assembly-CSharp.dll
            assembly_csharp = managed_dir / "Assembly-CSharp.dll"
            if assembly_csharp.exists():
                self.results['assembly_csharp'] = str(assembly_csharp.absolute())
                print(f"✓ Found Assembly-CSharp.dll: {assembly_csharp}")
            else:
                self.results['errors'].append("Assembly-CSharp.dll not found in Managed directory")
        else:
            self.results['errors'].append("Managed directory not found")
    
    def _find_data_config_dir(self):
        """Find the Data/Config directory with game XMLs"""
        data_config = self.game_path / "Data" / "Config"
        
        if data_config.exists():
            self.results['data_config_dir'] = str(data_config.absolute())
            
            # Count XML files
            xml_files = list(data_config.glob('*.xml'))
            print(f"✓ Found Data/Config directory with {len(xml_files)} XML files")
        else:
            self.results['errors'].append("Data/Config directory not found")
    
    def _find_mods_dir(self):
        """Find the Mods directory"""
        mods_dir = self.game_path / "Mods"
        
        if mods_dir.exists():
            self.results['mods_dir'] = str(mods_dir.absolute())
            print(f"✓ Found Mods directory: {mods_dir}")
        else:
            print("ℹ Mods directory does not exist (will be created when first mod is installed)")
    
    def _scan_mods(self):
        """Scan installed mods"""
        if not self.results['mods_dir']:
            return
        
        mods_dir = Path(self.results['mods_dir'])
        
        for mod_dir in mods_dir.iterdir():
            if not mod_dir.is_dir():
                continue
            
            # Look for ModInfo.xml
            modinfo_path = mod_dir / "ModInfo.xml"
            
            mod_data = {
                'name': mod_dir.name,
                'path': str(mod_dir.absolute()),
                'has_modinfo': modinfo_path.exists(),
                'has_config': (mod_dir / "Config").exists(),
                'has_harmony': (mod_dir / "Harmony").exists(),
                'type': 'unknown'
            }
            
            # Determine mod type
            if mod_data['has_harmony']:
                mod_data['type'] = 'C# (Harmony)'
            elif mod_data['has_config']:
                mod_data['type'] = 'XML (Modlet)'
            
            # Try to read ModInfo.xml
            if mod_data['has_modinfo']:
                try:
                    import xml.etree.ElementTree as ET
                    tree = ET.parse(modinfo_path)
                    root = tree.getroot()
                    
                    name_elem = root.find(".//Name")
                    version_elem = root.find(".//Version")
                    author_elem = root.find(".//Author")
                    
                    if name_elem is not None:
                        mod_data['mod_name'] = name_elem.get('value', mod_dir.name)
                    if version_elem is not None:
                        mod_data['version'] = version_elem.get('value', 'unknown')
                    if author_elem is not None:
                        mod_data['author'] = author_elem.get('value', 'unknown')
                except Exception as e:
                    mod_data['errors'] = [str(e)]
            
            self.results['installed_mods'].append(mod_data)
        
        print(f"✓ Found {len(self.results['installed_mods'])} installed mod(s)")
    
    def _find_important_dlls(self):
        """Find important DLL files for modding"""
        if not self.results['managed_dir']:
            return
        
        managed_dir = Path(self.results['managed_dir'])
        
        important_dlls = [
            '0Harmony.dll',
            'Assembly-CSharp.dll',
            'UnityEngine.dll',
            'UnityEngine.CoreModule.dll',
            'UnityEngine.UI.dll',
            'mscorlib.dll',
        ]
        
        for dll_name in important_dlls:
            dll_path = managed_dir / dll_name
            if dll_path.exists():
                self.results['important_dlls'][dll_name] = str(dll_path.absolute())
        
        print(f"✓ Found {len(self.results['important_dlls'])} important DLL(s)")
    
    def _detect_version(self):
        """Try to detect game version"""
        # Try to read version from various sources
        
        # Method 1: version.txt
        version_file = self.game_path / "version.txt"
        if version_file.exists():
            try:
                version = version_file.read_text().strip()
                self.results['version'] = version
                print(f"✓ Game version: {version}")
                return
            except:
                pass
        
        # Method 2: Check executable properties (Windows only)
        # This would require additional libraries, skip for now
        
        print("ℹ Could not detect game version")
    
    def print_report(self):
        """Print a human-readable report"""
        print("\n" + "="*60)
        print("7 DAYS TO DIE INSTALLATION SCAN REPORT")
        print("="*60)
        
        print(f"\nGame Path: {self.results['game_path']}")
        print(f"Version: {self.results['version']}")
        
        print(f"\n--- Important Directories ---")
        print(f"Managed DLLs: {self.results['managed_dir'] or 'NOT FOUND'}")
        print(f"Data/Config: {self.results['data_config_dir'] or 'NOT FOUND'}")
        print(f"Mods: {self.results['mods_dir'] or 'NOT FOUND'}")
        
        print(f"\n--- Assembly-CSharp.dll ---")
        if self.results['assembly_csharp']:
            print(f"✓ Found: {self.results['assembly_csharp']}")
        else:
            print("✗ NOT FOUND")
        
        print(f"\n--- Important DLLs ---")
        for dll_name, dll_path in self.results['important_dlls'].items():
            print(f"✓ {dll_name}: {dll_path}")
        
        if self.results['installed_mods']:
            print(f"\n--- Installed Mods ({len(self.results['installed_mods'])}) ---")
            for mod in self.results['installed_mods']:
                print(f"\n{mod['name']}:")
                print(f"  Type: {mod['type']}")
                if 'mod_name' in mod:
                    print(f"  Name: {mod['mod_name']}")
                if 'version' in mod:
                    print(f"  Version: {mod['version']}")
                if 'author' in mod:
                    print(f"  Author: {mod['author']}")
        
        if self.results['errors']:
            print(f"\n--- Errors/Warnings ---")
            for error in self.results['errors']:
                print(f"⚠ {error}")
        
        print("\n" + "="*60 + "\n")


def main():
    scanner = GameScanner()
    
    if len(sys.argv) >= 2:
        # User provided path
        game_path = Path(sys.argv[1])
    else:
        # Try to auto-detect
        print("No path provided, attempting auto-detection...")
        game_path = scanner.find_steam_installation()
        
        if not game_path:
            print("\nCould not auto-detect 7 Days to Die installation.")
            print("\nUsage: python3 scan_project.py /path/to/7DaysToDie/")
            print("\nCommon locations:")
            print("  Windows: C:\\Program Files (x86)\\Steam\\steamapps\\common\\7 Days To Die")
            print("  Linux: ~/.steam/steam/steamapps/common/7 Days to Die")
            sys.exit(1)
        
        print(f"✓ Auto-detected installation at: {game_path}\n")
    
    # Perform scan
    results = scanner.scan(game_path)
    
    # Print report
    scanner.print_report()
    
    # Save to JSON
    output_file = "game_scan_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    
    print(f"✓ Detailed results saved to: {output_file}\n")


if __name__ == "__main__":
    main()

