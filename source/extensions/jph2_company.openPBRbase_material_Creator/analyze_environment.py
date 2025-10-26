#!/usr/bin/env python3
"""
Environment Analysis Script for OpenPBR Base Material Creator Extension

This script analyzes the user's Omniverse Kit environment to determine the best
installation method and provides specific guidance for their setup.
"""

import os
import sys
import subprocess
from pathlib import Path
import platform

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"[ANALYSIS] {title}")
    print("=" * 60)

def print_section(title):
    """Print a formatted section header."""
    print(f"\n[CHECK] {title}")
    print("-" * 40)

def check_standard_kit_installation():
    """Check for standard Omniverse Kit installation."""
    print_section("Standard Omniverse Kit Installation Check")
    
    possible_paths = [
        Path.home() / "AppData" / "Local" / "ov" / "pkg" / "exts",
        Path.home() / ".local" / "share" / "ov" / "pkg" / "exts",
        Path.home() / "AppData" / "Roaming" / "ov" / "pkg" / "exts",
        Path("C:/Program Files/NVIDIA/Omniverse/exts"),
        Path("C:/Program Files (x86)/NVIDIA/Omniverse/exts"),
        Path("/opt/nvidia/ov/pkg/exts"),
    ]
    
    found_paths = []
    for path in possible_paths:
        if path.exists() and path.is_dir():
            found_paths.append(path)
            print(f"[OK] Found: {path}")
    
    if not found_paths:
        print("[FAIL] No standard Omniverse Kit installation found")
        return None
    
    return found_paths[0]

def check_kit_app_template():
    """Check for Kit App Template projects."""
    print_section("Kit App Template Projects Check")
    
    # Common locations where users might have Kit app projects
    search_locations = [
        Path.home() / "Documents",
        Path.home() / "Desktop",
        Path.home() / "Projects",
        Path.home() / "Development",
        Path("C:/Users") / os.getenv("USERNAME", "default") / "Documents",
        Path("C:/Users") / os.getenv("USERNAME", "default") / "Desktop",
    ]
    
    kit_apps = []
    
    for location in search_locations:
        if not location.exists():
            continue
            
        # Look for Kit app template projects
        for item in location.rglob("*"):
            if item.is_dir() and (item.name.endswith(".kit") or "kit" in item.name.lower()):
                # Check if it's a Kit app by looking for common files
                if (item / "premake5.lua").exists() and (item / "repo.toml").exists():
                    kit_apps.append(item)
                    print(f"[OK] Found Kit App: {item}")
    
    # Also check current directory and parent directories
    current_path = Path.cwd()
    for parent in [current_path] + list(current_path.parents):
        if (parent / "premake5.lua").exists() and (parent / "repo.toml").exists():
            if parent not in kit_apps:
                kit_apps.append(parent)
                print(f"[OK] Found Kit App: {parent}")
    
    if not kit_apps:
        print("[FAIL] No Kit App Template projects found")
        return None
    
    return kit_apps

def check_git_availability():
    """Check if git is available."""
    print_section("Git Availability Check")
    
    try:
        result = subprocess.run(["git", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"[OK] Git available: {result.stdout.strip()}")
            return True
        else:
            print("[FAIL] Git not available")
            return False
    except FileNotFoundError:
        print("[FAIL] Git not found in PATH")
        return False

def check_python_environment():
    """Check Python environment."""
    print_section("Python Environment Check")
    
    print(f"Python version: {sys.version}")
    print(f"Python executable: {sys.executable}")
    print(f"Platform: {platform.platform()}")
    
    # Check for required modules
    required_modules = ["pathlib", "shutil", "os", "sys"]
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"[OK] {module} available")
        except ImportError:
            missing_modules.append(module)
            print(f"[FAIL] {module} missing")
    
    return len(missing_modules) == 0

def analyze_environment():
    """Main environment analysis function."""
    print_header("Omniverse Kit Environment Analysis")
    print("This script analyzes your system to determine the best installation method")
    print("for the OpenPBR Base Material Creator extension.")
    
    # Check Python environment
    python_ok = check_python_environment()
    
    # Check git availability
    git_ok = check_git_availability()
    
    # Check for standard Kit installation
    standard_kit = check_standard_kit_installation()
    
    # Check for Kit App Template projects
    kit_apps = check_kit_app_template()
    
    # Provide recommendations
    print_header("Installation Recommendations")
    
    if standard_kit:
        print("[RECOMMENDED] Standard Omniverse Kit Installation Found")
        print(f"   Install to: {standard_kit}")
        print("   Method: Copy extension folder directly")
        print("   Command: python install_extension.py")
        print("   When prompted, enter the path above")
        
    elif kit_apps:
        print("[RECOMMENDED] Kit App Template Project Found")
        print("   This is the modern approach for Omniverse Kit development")
        print("   Available Kit apps:")
        for i, app in enumerate(kit_apps, 1):
            print(f"   {i}. {app}")
        
        if len(kit_apps) == 1:
            extensions_path = kit_apps[0] / "source" / "extensions"
            print(f"   Install to: {extensions_path}")
            print("   Command: python install_extension.py")
            print("   When prompted, enter the path above")
        else:
            print("   Choose one of the above Kit apps for installation")
            
    else:
        print("[FAIL] NO OMNIVERSE KIT ENVIRONMENT FOUND")
        print("\n[STEPS] Next Steps:")
        print("1. Install Omniverse Kit using one of these methods:")
        print("   a) Standard installation (if available)")
        print("   b) Kit App Template (recommended):")
        print("      - git clone https://github.com/NVIDIA-Omniverse/kit-app-template.git")
        print("      - cd kit-app-template")
        print("      - ./repo.sh template new  # or .\\repo.bat template new on Windows")
        print("      - ./repo.sh build        # or .\\repo.bat build on Windows")
        print("2. Then run this script again to get installation instructions")
    
    # Additional information
    print_header("Additional Information")
    print("[LINK] Kit App Template: https://github.com/NVIDIA-Omniverse/kit-app-template")
    print("[LINK] NVIDIA Omniverse: https://github.com/NVIDIA-Omniverse")
    print("[INFO] Extension README: See README.md for detailed installation instructions")
    
    if not python_ok:
        print("\n[WARNING] Some Python modules are missing. Please install them first.")
    
    if not git_ok:
        print("\n[WARNING] Git is not available. You'll need it to clone the Kit App Template.")

def main():
    """Main entry point."""
    try:
        analyze_environment()
    except KeyboardInterrupt:
        print("\n\n[FAIL] Analysis interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[FAIL] Error during analysis: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
