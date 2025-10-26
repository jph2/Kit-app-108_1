# OpenPBR Base Material Creator Extension

This Omniverse Kit extension adds a "MaterialX OpenPBR Base Material" option to the right-click context menu that creates new MaterialX materials in the Looks folder using your master template.

## Features

- **Right-click Context Menu**: Adds "Create > Material > MaterialX > OpenPBR Base Material" to the stage context menu
- **Hardcoded Template**: Creates materials using a built-in MaterialX OpenPBR template (no external dependencies)
- **Automatic Naming**: Creates unique material names (OpenPBR_Base_Material, OpenPBR_Base_Material_001, etc.)
- **Looks Folder Management**: Automatically creates the `/Looks` folder if it doesn't exist
- **Complete MaterialX Structure**: Includes all shader nodes, connections, and attributes from the master template, based on the Github Repo: -> https://github.com/NVIDIA-Omniverse/PhysicalAI-SimReady-Materials (Release v0.1.0)

## Installation

### For Standard Omniverse Kit Installation

1. **Copy the extension folder** to your Omniverse Kit extensions directory:
   ```
   C:\Users\[YourName]\AppData\Local\ov\pkg\exts\
   ```

2. **Enable the extension**:
   - Open Omniverse Kit
   - Go to Window > Extensions
   - Search for "OpenPBR Base Material Creator"
   - Enable the extension

### For Kit App Template (Recommended - No Installer Required)

Since NVIDIA no longer provides a standard Omniverse Kit installer, most users now build their own Kit applications using the [Kit App Template](https://github.com/NVIDIA-Omniverse/kit-app-template). This is the modern approach for running Omniverse Kit.

1. **Clone and build your Kit app** (if you haven't already):
   ```bash
   git clone https://github.com/NVIDIA-Omniverse/kit-app-template.git
   cd kit-app-template
   ./repo.sh template new  # or .\repo.bat template new on Windows
   ./repo.sh build        # or .\repo.bat build on Windows
   ```

2. **Install the extension** to your Kit app's extensions directory:
   ```bash
   # Run the installer and point to your Kit app's extensions folder
   python install_extension.py
   # When prompted, enter: /path/to/your/kit-app/source/extensions
   ```

3. **Enable the extension**:
   - Launch your Kit app
   - Go to Window > Extensions
   - Search for "OpenPBR Base Material Creator"
   - Enable the extension

### No External Dependencies Required

- The extension contains a hardcoded MaterialX OpenPBR template
- No need to manage external template files
- Works with both standard Kit installations and Kit App Template builds

## Modern Omniverse Kit Development

**Important Note**: NVIDIA no longer provides a standard Omniverse Kit installer. The modern approach is to use the [Kit App Template](https://github.com/NVIDIA-Omniverse/kit-app-template) to build your own Kit applications. This approach offers:

- **Full Control**: Customize your Kit application exactly as needed
- **No Dependencies**: No need for external installers or system modifications
- **Version Control**: Track your Kit app configuration in git
- **Reproducible Builds**: Consistent environment across different machines
- **Extension Development**: Easy to add and test custom extensions

### Why Kit App Template?

The Kit App Template approach is now the standard because:
1. **No Installer Required**: Clone, build, and run - no system-wide installation
2. **Isolated Environment**: Each project has its own Kit instance
3. **Easy Extension Management**: Extensions are part of your project structure
4. **Better Development Workflow**: Integrated with modern development practices
5. **Cloud Ready**: Easy to package and deploy to cloud environments

For more information, see the [NVIDIA Omniverse Kit App Template](https://github.com/NVIDIA-Omniverse/kit-app-template) repository.

## Usage

1. **Right-click on the stage** in the viewport
2. **Navigate to**: Create > Material > MaterialX > OpenPBR Base Material
3. **Click** to create a new material
4. **Find the new material** in the `/Looks` folder in the stage hierarchy

## Environment Analysis

**Not sure which installation method to use?** Run the environment analysis script:

```bash
python analyze_environment.py
```

This script will:
- Detect your Omniverse Kit installation type
- Find Kit App Template projects
- Provide specific installation instructions for your setup
- Check for required dependencies

## File Structure

```
openPBRbase_material_Creator/
├── extension.toml                    # Extension configuration
├── README.md                         # This file
├── analyze_environment.py            # Environment analysis script
├── install_extension.py              # Installation script
├── LICENSE                           # MIT License
└── openPBRbase_material_Creator/
    └── __init__.py                   # Main extension code with hardcoded template
```

## Dependencies

- `omni.kit.menu` - For context menu integration
- `omni.usd` - For USD stage operations
- `omni.kit.commands` - For command registration

## Customization

### Changing the Master Template Path

Edit the `on_startup` method in `__init__.py`:

```python
template_path = os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "MatX", "MatX_OpenPBR_Master.usda")
```

### Modifying Material Names

Edit the `_get_unique_material_name` method to change the naming pattern:

```python
def _get_unique_material_name(self, stage, base_name):
    counter = 1
    material_name = base_name
    
    while stage.GetPrimAtPath(f"/Looks/{material_name}"):
        material_name = f"{base_name}_{counter:03d}"
        counter += 1
        
    return material_name
```

## Troubleshooting

### Extension Not Appearing in Menu
- Check that the extension is enabled in Window > Extensions
- Verify the extension.toml file is valid
- Check the console for error messages

### Template Issues
- The extension uses a hardcoded template, so no external files are needed
- If materials aren't creating properly, check the console for error messages

### Materials Not Creating
- Check that you have a USD stage open
- Verify the stage is writable
- Check the console for error messages

## Development

To modify the extension:

1. **Edit the source files** in the `openPBRbase_material_Creator` folder
2. **Reload the extension** in Omniverse Kit (Window > Extensions > Reload)
3. **Test your changes** by creating a new material

## License

This extension is licensed under the MIT License. See [LICENSE](LICENSE) file for details.

### Attribution

This extension is based on the MaterialX OpenPBR material structure from:
- **NVIDIA PhysicalAI-SimReady-Materials** - [GitHub Repository](https://github.com/NVIDIA-Omniverse/PhysicalAI-SimReady-Materials)
- Original NVIDIA repository is licensed under MIT License
- MaterialX OpenPBR specification and shader implementations

### Third-Party Licenses

- **MaterialX** - Open source material standard
- **OpenPBR** - Open source physically based rendering specification
- **NVIDIA Omniverse Kit** - Extension framework and USD support