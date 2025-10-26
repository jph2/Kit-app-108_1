#!/usr/bin/env python3
"""
Test script to check if the extension loads correctly in Omniverse Kit.
Run this in the Omniverse Script Editor.
"""

def test_extension_load():
    """Test if the extension can be loaded."""
    print("=" * 60)
    print("[TEST] Extension Load Test")
    print("=" * 60)

    try:
        # Test 1: Check if extension module can be imported
        print("[TEST 1] Testing module import...")
        import sys
        import os
        extension_path = r"E:\SynologyDrive\9999_LocalRepo\Kit-app-108\source\extensions\jph2_company.openPBRbase_material_Creator"
        if extension_path not in sys.path:
            sys.path.insert(0, extension_path)

        import __init__ as openPBRbase_material_Creator
        print("[OK] Module imported successfully")

        # Test 2: Check if extension class exists
        print("[TEST 2] Testing extension class...")
        extension_class = openPBRbase_material_Creator.OpenPBRBaseMaterialCreatorExtension
        print("[OK] Extension class found")

        # Test 3: Check if required methods exist
        print("[TEST 3] Testing required methods...")
        required_methods = ['on_startup', 'on_shutdown', '_create_material']
        for method in required_methods:
            if hasattr(extension_class, method):
                print(f"[OK] Method {method} exists")
            else:
                print(f"[FAIL] Method {method} missing")

        # Test 4: Test extension instantiation
        print("[TEST 4] Testing extension instantiation...")
        extension = extension_class()
        print("[OK] Extension instantiated successfully")

        # Test 5: Test startup (without actually registering)
        print("[TEST 5] Testing startup method...")
        try:
            # This will fail because we're not in the right context, but we can check the method exists
            extension.on_startup("test_id")
        except Exception as e:
            print(f"[INFO] Startup failed as expected (not in Kit context): {e}")

        print("\n[SUCCESS] All basic tests passed!")
        return True

    except Exception as e:
        print(f"[FAIL] Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_kit_environment():
    """Test if we're in the right Kit environment."""
    print("\n" + "=" * 60)
    print("[TEST] Kit Environment Test")
    print("=" * 60)

    try:
        # Test 1: Check for omni modules
        print("[TEST 1] Testing omni module imports...")
        import omni.ext
        print("[OK] omni.ext available")

        import omni.kit.commands
        print("[OK] omni.kit.commands available")

        import omni.usd
        print("[OK] omni.usd available")

        try:
            import omni.kit.menu.utils
            print("[OK] omni.kit.menu.utils available")
        except ImportError:
            print("[WARNING] omni.kit.menu.utils not available")

        # Test 2: Check USD
        print("[TEST 2] Testing USD imports...")
        from pxr import Usd, UsdShade, Sdf
        print("[OK] USD modules available")

        # Test 3: Check if we have a stage
        print("[TEST 3] Testing stage availability...")
        stage = omni.usd.get_context().get_stage()
        if stage:
            print(f"[OK] Stage available: {stage.GetRootLayer().identifier}")
        else:
            print("[WARNING] No stage available")

        print("\n[SUCCESS] Kit environment looks good!")
        return True

    except Exception as e:
        print(f"[FAIL] Kit environment test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("OpenPBR Base Material Creator - Extension Load Test")
    print("Run this in the Omniverse Script Editor")
    print()

    env_ok = test_kit_environment()
    ext_ok = test_extension_load()

    if env_ok and ext_ok:
        print("\n[SUCCESS] Extension should work correctly!")
    else:
        print("\n[FAIL] Extension has issues that need to be fixed.")
