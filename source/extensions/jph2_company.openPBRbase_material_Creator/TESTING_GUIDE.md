# Testing Guide for OpenPBR Base Material Creator Extension

This guide helps you test the extension before deployment and in production.

## 📋 **Pre-Deployment Testing**

### **1. Automated Tests**

Run the automated test suite:

```bash
python test_extension.py
```

**What it tests:**
- ✅ File structure integrity
- ✅ Extension configuration
- ✅ Python syntax
- ✅ Module imports
- ✅ Extension logic structure
- ✅ Installation script validity

**Expected output:**
```
[SUCCESS] All tests passed! Extension is ready for deployment.
```

### **2. Environment Analysis**

Check your environment:

```bash
python analyze_environment.py
```

**What it does:**
- Detects your Kit installation type
- Finds Kit App Template projects
- Provides installation recommendations
- Checks dependencies

---

## 🚀 **Installation Testing**

### **Step 1: Install the Extension**

For **Kit App Template** (your setup):

```bash
python install_extension.py
```

When prompted, enter:
```
E:\SynologyDrive\9999_LocalRepo\Kit-app-108\source\extensions (or your according path....)
```

**Expected output:**
```
[SUCCESS] Extension installed successfully!
[INFO] Location: E:\SynologyDrive\9999_LocalRepo\Kit-app-108\source\extensions\openPBRbase_material_Creator
```

### **Step 2: Verify Installation**

Check that these files exist:
```
E:\SynologyDrive\9999_LocalRepo\Kit-app-108\source\extensions\openPBRbase_material_Creator\
├── extension.toml
├── openPBRbase_material_Creator\
│   └── __init__.py
└── ... (other files)
```

---

## 🎯 **In-Omniverse Testing**

### **Step 1: Launch Your Kit App**

```bash
cd E:\SynologyDrive\9999_LocalRepo\Kit-app-108
launch_usd_composer.bat
# Or: .\omni 108.exe
```

### **Step 2: Enable the Extension**

1. **Open Extension Manager**: `Window > Extensions`
2. **Search**: Type "OpenPBR" in the search box
3. **Find**: "OpenPBR Base Material Creator"
4. **Enable**: Toggle the extension ON

**Expected in console:**
```
[openPBRbase_material_Creator] Extension started
```

### **Step 3: Test Material Creation**

1. **Create or Open a Stage**: Create a new USD stage or open an existing one

2. **Right-Click on Stage**: In the viewport or stage hierarchy

3. **Navigate Menu**:
   - `Create > Material > MaterialX > OpenPBR Base Material`

4. **Click** to create the material

**Expected results:**
- ✅ Material appears in `/Looks/OpenPBR_Base_Material`
- ✅ Console shows: `[openPBRbase_material_Creator] Created material: /Looks/OpenPBR_Base_Material`
- ✅ Material is selectable in the stage hierarchy

### **Step 4: Inspect the Material**

1. **Select the material** in the stage hierarchy: `/Looks/OpenPBR_Base_Material`

2. **Check Property Panel**: Should show:
   - Material type: `Material`
   - Shader nodes:
     - `tiledimage_base_color`
     - `tiledimage_specular_weight`
     - `tiledimage_specular_color`
     - `tiledimage_specular_roughness`
     - `texcoord`
     - `open_pbr_surface_surfaceshader`

3. **Check Inputs**: Material should have inputs like:
   - `base_weight`
   - `base_color`
   - `specular_weight`
   - `specular_color`
   - `specular_roughness`
   - `uvoffset`
   - `uvtiling`

### **Step 5: Test Multiple Materials**

1. **Create another material** using the same menu
2. **Expected**: Material named `OpenPBR_Base_Material_001`
3. **Create a third**: Should be named `OpenPBR_Base_Material_002`

**Validates:** Unique naming system works correctly

### **Step 6: Test Material Application**

1. **Create a mesh** (e.g., sphere, cube)
2. **Assign the material** to the mesh
3. **Check rendering**: Material should render with default gray color

---

## 🐛 **Troubleshooting Tests**

### **Test 1: Extension Not Loading**

**Symptoms:**
- Extension doesn't appear in Extension Manager
- No console message about extension starting

**Checks:**
1. Verify `extension.toml` is valid
2. Check console for Python errors
3. Ensure extension is in correct directory
4. Restart Kit app

**Command:**
```bash
# Verify extension.toml exists
dir E:\SynologyDrive\9999_LocalRepo\Kit-app-108\source\extensions\openPBRbase_material_Creator\extension.toml
```

### **Test 2: Menu Item Not Appearing**

**Symptoms:**
- Extension is loaded but menu item is missing

**Checks:**
1. Extension is enabled (green in Extension Manager)
2. Console shows: `[openPBRbase_material_Creator] Extension started`
3. Try restarting the Kit app
4. Check for menu integration errors in console

### **Test 3: Material Creation Fails**

**Symptoms:**
- Menu item exists but clicking does nothing
- Console shows errors

**Checks:**
1. USD stage is open
2. Stage is writable (not read-only)
3. Check console for specific error messages
4. Try creating `/Looks` folder manually first

**Test command in Script Editor:**
```python
import omni.usd
stage = omni.usd.get_context().get_stage()
if stage:
    print("Stage is available")
    looks = stage.DefinePrim("/Looks", "Scope")
    print(f"Looks folder created: {looks.GetPath()}")
else:
    print("No stage available")
```

### **Test 4: Material Structure Issues**

**Symptoms:**
- Material is created but has wrong structure
- Shader nodes are missing

**Checks:**
1. Select the material in stage hierarchy
2. Export material to USDA:
   ```python
   from pxr import Usd
   stage = omni.usd.get_context().get_stage()
   material = stage.GetPrimAtPath("/Looks/OpenPBR_Base_Material")
   print(material.GetPrimStack())
   ```

3. Check that all shader nodes exist

---

## 📊 **Test Checklist**

Use this checklist for comprehensive testing:

### Pre-Deployment
- [ ] `test_extension.py` passes all tests
- [ ] `analyze_environment.py` detects environment correctly
- [ ] `install_extension.py` completes without errors
- [ ] All files are present in installation directory

### In-Omniverse
- [ ] Extension appears in Extension Manager
- [ ] Extension can be enabled
- [ ] Console shows startup message
- [ ] Menu item appears in correct location
- [ ] First material creates successfully
- [ ] Material appears in `/Looks` folder
- [ ] Material has correct name
- [ ] Second material has unique name (_001)
- [ ] Material structure is correct
- [ ] Shader nodes are present
- [ ] Material can be assigned to geometry
- [ ] Material renders correctly
- [ ] Extension can be disabled
- [ ] Extension can be re-enabled

### Edge Cases
- [ ] Works with empty stage
- [ ] Works with existing `/Looks` folder
- [ ] Handles naming conflicts gracefully
- [ ] Works after Kit app restart
- [ ] No memory leaks (create 100+ materials)
- [ ] No console errors during operation

---

## 🔬 **Advanced Testing**

### **Performance Test**

Create multiple materials and measure performance:

```python
import time
import omni.kit.commands

start = time.time()
for i in range(100):
    omni.kit.commands.execute("openPBRbase_material_Creator.create_material")
elapsed = time.time() - start

print(f"Created 100 materials in {elapsed:.2f} seconds")
print(f"Average: {elapsed/100:.4f} seconds per material")
```

**Expected:** < 0.1 seconds per material

### **Memory Test**

Check for memory leaks:

```python
import gc
import sys

# Get initial memory
gc.collect()
initial_objects = len(gc.get_objects())

# Create many materials
for i in range(1000):
    omni.kit.commands.execute("openPBRbase_material_Creator.create_material")

# Check final memory
gc.collect()
final_objects = len(gc.get_objects())

print(f"Objects before: {initial_objects}")
print(f"Objects after: {final_objects}")
print(f"Difference: {final_objects - initial_objects}")
```

### **Stress Test**

Test edge cases:

1. **Very long names** (already handled by automatic naming)
2. **Special characters** in existing prims
3. **Read-only stages**
4. **Corrupted USD files**
5. **Rapid creation** (spam-click the menu)

---

## 📝 **Reporting Issues**

When reporting issues, include:

1. **Environment**:
   - Kit version
   - OS version
   - Extension version

2. **Steps to reproduce**

3. **Expected vs actual behavior**

4. **Console output**

5. **Test results** from `test_extension.py`

---

## ✅ **Success Criteria**

The extension is ready for production when:

- ✅ All automated tests pass
- ✅ Extension loads without errors
- ✅ Menu item appears correctly
- ✅ Materials create successfully
- ✅ Material structure matches template
- ✅ No console errors during normal operation
- ✅ Performance is acceptable (< 0.1s per material)
- ✅ No memory leaks
- ✅ Works across Kit app restarts

---

## 🎓 **Next Steps After Testing**

1. **Document any issues** found during testing
2. **Fix critical bugs** before deployment
3. **Update README** with any new information
4. **Create release notes** with version information
5. **Share with team** for additional testing
6. **Deploy to production** environment

For questions or issues, refer to the main [README.md](README.md).

