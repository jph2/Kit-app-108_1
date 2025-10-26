#!/usr/bin/env python3
"""
Test Script for OpenPBR Base Material Creator Extension

This script helps test the extension before deployment.
"""

import sys
from pathlib import Path

def test_extension_structure():
    """Test the extension file structure."""
    print("\n[TEST] Extension File Structure")
    print("-" * 40)
    
    extension_dir = Path(__file__).parent
    
    required_files = [
        "extension.toml",
        "README.md",
        "LICENSE",
        "install_extension.py",
        "analyze_environment.py",
        "openPBRbase_material_Creator/__init__.py"
    ]
    
    all_good = True
    for file_path in required_files:
        full_path = extension_dir / file_path
        if full_path.exists():
            print(f"[OK] {file_path}")
        else:
            print(f"[FAIL] Missing: {file_path}")
            all_good = False
    
    return all_good

def test_extension_toml():
    """Test the extension.toml file."""
    print("\n[TEST] Extension Configuration (extension.toml)")
    print("-" * 40)
    
    try:
        import toml
        extension_dir = Path(__file__).parent
        toml_path = extension_dir / "extension.toml"
        
        config = toml.load(toml_path)
        
        # Check required fields
        required_fields = ["package", "dependencies", "python"]
        for field in required_fields:
            if field in config:
                print(f"[OK] {field} section present")
            else:
                print(f"[FAIL] Missing {field} section")
                return False
        
        # Check package details
        package = config.get("package", {})
        if "title" in package:
            print(f"[OK] Title: {package['title']}")
        if "version" in package:
            print(f"[OK] Version: {package['version']}")
        if "license" in package:
            print(f"[OK] License: {package['license']}")
        
        return True
        
    except ImportError:
        print("[SKIP] toml module not available, install with: pip install toml")
        return True
    except Exception as e:
        print(f"[FAIL] Error reading extension.toml: {e}")
        return False

def test_python_syntax():
    """Test Python syntax in extension code."""
    print("\n[TEST] Python Syntax Check")
    print("-" * 40)
    
    extension_dir = Path(__file__).parent
    init_file = extension_dir / "openPBRbase_material_Creator" / "__init__.py"
    
    try:
        with open(init_file, 'r') as f:
            code = f.read()
        
        compile(code, str(init_file), 'exec')
        print("[OK] No syntax errors found")
        return True
        
    except SyntaxError as e:
        print(f"[FAIL] Syntax error: {e}")
        return False
    except Exception as e:
        print(f"[FAIL] Error checking syntax: {e}")
        return False

def test_imports():
    """Test that required modules can be imported."""
    print("\n[TEST] Required Module Imports")
    print("-" * 40)
    
    required_modules = [
        "pathlib",
        "shutil",
        "os",
        "sys",
        "subprocess",
        "platform"
    ]
    
    all_good = True
    for module in required_modules:
        try:
            __import__(module)
            print(f"[OK] {module}")
        except ImportError:
            print(f"[FAIL] {module} not available")
            all_good = False
    
    # Check for Omniverse modules (will fail outside Omniverse)
    print("\n[INFO] Omniverse Module Check (will fail outside Omniverse)")
    omni_modules = ["omni.ext", "omni.kit.commands", "omni.usd"]
    for module in omni_modules:
        try:
            __import__(module)
            print(f"[OK] {module}")
        except ImportError:
            print(f"[SKIP] {module} (only available in Omniverse)")
    
    return all_good

def test_usd_imports():
    """Test USD imports."""
    print("\n[TEST] USD Library Imports")
    print("-" * 40)
    
    try:
        from pxr import Usd, UsdShade, Sdf, Gf
        print("[OK] All USD modules imported successfully")
        print(f"[INFO] USD version: {Usd.GetVersion()}")
        return True
    except ImportError as e:
        print(f"[SKIP] USD not available (only in Omniverse): {e}")
        return True  # Not a failure outside Omniverse

def test_extension_logic():
    """Test extension logic (basic checks)."""
    print("\n[TEST] Extension Logic Check")
    print("-" * 40)
    
    extension_dir = Path(__file__).parent
    init_file = extension_dir / "openPBRbase_material_Creator" / "__init__.py"
    
    try:
        with open(init_file, 'r') as f:
            code = f.read()
        
        # Check for critical methods
        required_methods = [
            "on_startup",
            "on_shutdown",
            "_create_material",
            "_create_material_from_hardcoded_template",
            "_create_shader_nodes",
            "_setup_surface_connections"
        ]
        
        all_good = True
        for method in required_methods:
            if f"def {method}" in code:
                print(f"[OK] Method exists: {method}")
            else:
                print(f"[FAIL] Missing method: {method}")
                all_good = False
        
        return all_good
        
    except Exception as e:
        print(f"[FAIL] Error checking extension logic: {e}")
        return False

def test_installation_script():
    """Test the installation script."""
    print("\n[TEST] Installation Script Check")
    print("-" * 40)
    
    extension_dir = Path(__file__).parent
    install_script = extension_dir / "install_extension.py"
    
    try:
        with open(install_script, 'r') as f:
            code = f.read()
        
        compile(code, str(install_script), 'exec')
        print("[OK] install_extension.py has no syntax errors")
        
        # Check for required functions
        if "def install_extension" in code:
            print("[OK] install_extension() function exists")
        if "def find_kit_extensions_dir" in code:
            print("[OK] find_kit_extensions_dir() function exists")
        if "def get_kit_path_from_user" in code:
            print("[OK] get_kit_path_from_user() function exists")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] Error checking installation script: {e}")
        return False

def run_all_tests():
    """Run all tests."""
    print("=" * 60)
    print("[TEST SUITE] OpenPBR Base Material Creator Extension")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_extension_structure),
        ("Extension Configuration", test_extension_toml),
        ("Python Syntax", test_python_syntax),
        ("Module Imports", test_imports),
        ("USD Imports", test_usd_imports),
        ("Extension Logic", test_extension_logic),
        ("Installation Script", test_installation_script)
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n[FAIL] {test_name} crashed: {e}")
            results[test_name] = False
    
    # Summary
    print("\n" + "=" * 60)
    print("[SUMMARY] Test Results")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[SUCCESS] All tests passed! Extension is ready for deployment.")
        return True
    else:
        print(f"\n[WARNING] {total - passed} test(s) failed. Please review the issues above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)

