"""
OpenPBR Base Material Creator Extension

This extension adds a "MaterialX OpenPBR Base Material" option to the right-click context menu
that creates a new MaterialX material in the Looks folder using the master template.
"""

import omni.ext
import omni.kit.commands
import omni.usd
from pxr import Usd, UsdShade, Sdf, Gf
import os

EMBEDDED_TEMPLATE_REL = os.path.join("data", "MatX_OpenPBR_Master.usda")
TEMPLATE_ROOT_PRIM = "/MatX_OpenPBR_Master"


class OpenPBRBaseMaterialCreatorExtension(omni.ext.IExt):
    """Extension for creating MaterialX OpenPBR base materials."""

    def on_startup(self, ext_id):
        """Called when the extension is started."""
        print("[openPBRbase_material_Creator] Extension started")
        print(f"[openPBRbase_material_Creator] Extension ID: {ext_id}")

        try:
            # Add menu item directly (no omni.kit.actions dependency for 108 builds)
            self._add_menu_item()
            print("[openPBRbase_material_Creator] Menu item added successfully")

        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error during startup: {e}")
            import traceback
            traceback.print_exc()

    def on_shutdown(self):
        import omni.kit.menu.utils as mu
        # Remove menu item(s) from Stage Context Menu
        if getattr(self, "_menu_items", None):
            mu.remove_menu_items(self._menu_items, "Stage Context Menu")

        # Remove menu item (compat block)
        try:
            import omni.kit.menu.utils
            from omni.kit.menu.utils import remove_menu_items
            if getattr(self, "_menu_items", None):
                remove_menu_items(self._menu_items, "Stage Context Menu")
        except Exception:
            pass

    def _add_menu_item(self):
        """Add the menu item to the right-click context menu."""
        try:
            import omni.kit.menu.utils as mu
            from omni.kit.menu.utils import MenuItemDescription

            # Put directly under Create -> Material
            menu_items = [
                MenuItemDescription(
                    name="Create",
                    sub_menu=[
                        MenuItemDescription(
                            name="Material",
                            sub_menu=[
                                MenuItemDescription(
                                    name="OpenPBR Base Material",
                                    onclick_fn=self._create_material,
                                )
                            ],
                        )
                    ],
                )
            ]

            mu.add_menu_items(menu_items, "Stage Context Menu")
            self._menu_items = menu_items

        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error adding menu item: {e}")

    def _create_material(self):
        """Create a new MaterialX OpenPBR base material."""
        try:
            # Get the current stage
            stage = omni.usd.get_context().get_stage()
            if not stage:
                print("[openPBRbase_material_Creator] No stage available")
                return

            # Get the Looks folder or create it
            looks_folder = self._get_or_create_looks_folder(stage)

            # Create a unique material name
            material_name = self._get_unique_material_name(stage, "OpenPBR_Base_Material")

            # Create the material path
            material_path = f"{looks_folder.GetPath()}/{material_name}"

            # Create the material with embedded template
            material = self._create_material_from_hardcoded_template(stage, material_name, material_path)

            if material:
                print(f"[openPBRbase_material_Creator] Created material: {material_path}")
            else:
                print("[openPBRbase_material_Creator] Failed to create material")

        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error creating material: {e}")

    def _get_or_create_looks_folder(self, stage):
        """Get or create the Looks folder as a Scope under the default prim."""
        default_prim = stage.GetDefaultPrim()
        if not default_prim:
            # Create /World and set as default prim if missing
            default_prim = stage.DefinePrim("/World", "Xform")
            stage.SetDefaultPrim(default_prim)
        looks_path = f"{default_prim.GetPath()}/Looks"
        looks_folder = stage.GetPrimAtPath(looks_path)
        if not looks_folder:
            looks_folder = stage.DefinePrim(looks_path, "Scope")
            print(f"[openPBRbase_material_Creator] Created Looks folder at {looks_path}")
        return looks_folder

    def _get_unique_material_name(self, stage, base_name):
        """Get a unique material name."""
        counter = 1
        material_name = base_name

        while stage.GetPrimAtPath(f"/Looks/{material_name}"):
            material_name = f"{base_name}_{counter:03d}"
            counter += 1

        return material_name

    def _setup_material(self, material, material_name):
        """Set up the MaterialX OpenPBR material structure."""
        # Set up API schemas
        material.GetPrim().SetTypeName("Material")

        # Add the basic structure from your master template
        # This is a simplified version - you can expand this with the full template

        # Base inputs
        material.CreateInput("base_weight", Sdf.ValueTypeNames.Float).Set(1.0)
        material.CreateInput("base_color", Sdf.ValueTypeNames.Color3f).Set((0.8, 0.8, 0.8))
        material.CreateInput("base_metalness", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("base_diffuse_roughness", Sdf.ValueTypeNames.Float).Set(0.0)

        # Specular inputs
        material.CreateInput("specular_weight", Sdf.ValueTypeNames.Float).Set(1.0)
        material.CreateInput("specular_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
        material.CreateInput("specular_roughness", Sdf.ValueTypeNames.Float).Set(0.3)
        material.CreateInput("specular_ior", Sdf.ValueTypeNames.Float).Set(1.5)
        material.CreateInput("specular_roughness_anisotropy", Sdf.ValueTypeNames.Float).Set(0.0)

        # Geometry inputs
        material.CreateInput("geometry_opacity", Sdf.ValueTypeNames.Float).Set(1.0)
        material.CreateInput("geometry_thin_walled", Sdf.ValueTypeNames.Bool).Set(False)
        material.CreateInput("geometry_normal_scale", Sdf.ValueTypeNames.Float).Set(1.0)

        # UV inputs
        material.CreateInput("uvoffset", Sdf.ValueTypeNames.Float2).Set((0.0, 0.0))
        material.CreateInput("uvtiling", Sdf.ValueTypeNames.Float2).Set((1.0, 1.0))

        # Transmission inputs
        material.CreateInput("transmission_weight", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("transmission_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
        material.CreateInput("transmission_depth", Sdf.ValueTypeNames.Float).Set(0.0)

        # Subsurface inputs
        material.CreateInput("subsurface_weight", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("subsurface_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
        material.CreateInput("subsurface_radius", Sdf.ValueTypeNames.Float).Set(1.0)
        material.CreateInput("subsurface_radius_scale", Sdf.ValueTypeNames.Color3f).Set((1.0, 0.5, 0.25))
        material.CreateInput("subsurface_scatter_anisotropy", Sdf.ValueTypeNames.Float).Set(0.0)

        # Coat inputs
        material.CreateInput("coat_weight", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("coat_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
        material.CreateInput("coat_roughness", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("coat_ior", Sdf.ValueTypeNames.Float).Set(1.6)
        material.CreateInput("coat_darkening", Sdf.ValueTypeNames.Float).Set(1.0)
        material.CreateInput("coat_normal_scale", Sdf.ValueTypeNames.Float).Set(1.0)

        # Fuzz inputs
        material.CreateInput("fuzz_weight", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("fuzz_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
        material.CreateInput("fuzz_roughness", Sdf.ValueTypeNames.Float).Set(0.5)

        # Thin Film inputs
        material.CreateInput("thin_film_weight", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("thin_film_ior", Sdf.ValueTypeNames.Float).Set(1.5)
        material.CreateInput("thin_film_thickness", Sdf.ValueTypeNames.Float).Set(0.0)

        # Emission inputs
        material.CreateInput("emission_luminance", Sdf.ValueTypeNames.Float).Set(0.0)
        material.CreateInput("emission_color", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))

        # Add custom attributes for MaterialX
        material.GetPrim().SetCustomDataByKey("omni:rtx:enableCutoutOpacity", False)
        material.GetPrim().SetCustomDataByKey("omni:simready:nonvisual:attributes", "none")
        material.GetPrim().SetCustomDataByKey("omni:simready:nonvisual:base", "base")
        material.GetPrim().SetCustomDataByKey("omni:simready:nonvisual:coating", "")

        # Add semantics
        material.GetPrim().SetCustomDataByKey("semantics:labels:material", "base,template")
        material.GetPrim().SetCustomDataByKey("semantics:labels:OpenPBR_Ver", "1.1")
        material.GetPrim().SetCustomDataByKey("semantics:labels:PhysicalAI_SimReady_Materials_Ver", "0.1.0")
        material.GetPrim().SetCustomDataByKey("semantics:labels:vMaterial_Ver", "2.2")

        print(f"[openPBRbase_material_Creator] Material '{material_name}' setup complete")

    def _create_material_from_hardcoded_template(self, stage, material_name, material_path):
        """Create a MaterialX OpenPBR material by copying the embedded template spec (no references)."""
        try:
            from pxr import Sdf
            # Resolve embedded template path from this module location
            ext_root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir, os.pardir))
            embedded_path = os.path.join(ext_root, EMBEDDED_TEMPLATE_REL)

            # Ensure destination parent exists
            dest_parent = Sdf.Path(material_path).GetParentPath()
            if not stage.GetPrimAtPath(dest_parent):
                stage.DefinePrim(dest_parent, "Scope")

            if os.path.exists(embedded_path):
                src_layer = Sdf.Layer.FindOrOpen(embedded_path)
                dst_layer = stage.GetEditTarget().GetLayer()
                src_root = Sdf.Path(TEMPLATE_ROOT_PRIM)
                tmp_root = Sdf.Path("/__TMP_MatX_OpenPBR_Master")
                # Copy authored spec from embedded file into current layer
                Sdf.CopySpec(src_layer, src_root, dst_layer, tmp_root)
                # Move to final path using namespace edit (updates internal targets)
                final_path = Sdf.Path(material_path)
                final_parent = final_path.GetParentPath()
                final_name = final_path.name
                tmp_name = tmp_root.name
                edits = Sdf.BatchNamespaceEdit()
                # Move under final parent keeping temporary name
                edits.Add(Sdf.NamespaceEdit.Reparent(tmp_root, final_parent, 0))
                # Then rename to the final name
                edits.Add(Sdf.NamespaceEdit.Rename(final_parent.AppendChild(tmp_name), final_name))
                if not dst_layer.Apply(edits):
                    raise RuntimeError("Failed to apply namespace edit for material move")
                # Ensure any explicit connections/targets are retargeted from tmp to final
                self._retarget_subtree_connections(stage, Sdf.Path("/__TMP_MatX_OpenPBR_Master"), final_path)
                return UsdShade.Material.Get(stage, final_path)

            # Fallback: build minimal material if embedded missing
            material = UsdShade.Material.Define(stage, material_path)
            self._setup_material(material, material_name)
            self._create_shader_nodes(material, stage, material_path)
            self._setup_surface_connections(material, material_path)
            return material
        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error creating copied template material: {e}")
            import traceback; traceback.print_exc()
            return None

    def _create_shader_nodes(self, material, stage, material_path):
        """Create all the shader nodes from the master template."""
        try:
            # Create tiledimage_base_color shader
            base_color_shader = UsdShade.Shader.Define(stage, f"{material_path}/tiledimage_base_color")
            base_color_shader.CreateIdAttr("ND_tiledimage_color3")
            base_color_shader.CreateInput("default", Sdf.ValueTypeNames.Color3f).Set((0.8, 0.8, 0.8))
            base_color_shader.CreateInput("default", Sdf.ValueTypeNames.Color3f).ConnectToSource(f"{material_path}.inputs:base_color")
            base_color_shader.CreateInput("file", Sdf.ValueTypeNames.Asset).ConnectToSource(f"{material_path}.inputs:base_color_texture_file")
            base_color_shader.CreateInput("texcoord", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}/texcoord.outputs:out")
            base_color_shader.CreateInput("uvoffset", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvoffset")
            base_color_shader.CreateInput("uvtiling", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvtiling")

            # Create tiledimage_specular_weight shader
            spec_weight_shader = UsdShade.Shader.Define(stage, f"{material_path}/tiledimage_specular_weight")
            spec_weight_shader.CreateIdAttr("ND_tiledimage_float")
            spec_weight_shader.CreateInput("default", Sdf.ValueTypeNames.Float).Set(1.0)
            spec_weight_shader.CreateInput("default", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}.inputs:specular_weight")
            spec_weight_shader.CreateInput("file", Sdf.ValueTypeNames.Asset).ConnectToSource(f"{material_path}.inputs:specular_weight_texture_file")
            spec_weight_shader.CreateInput("texcoord", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}/texcoord.outputs:out")
            spec_weight_shader.CreateInput("uvoffset", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvoffset")
            spec_weight_shader.CreateInput("uvtiling", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvtiling")

            # Create tiledimage_specular_color shader
            spec_color_shader = UsdShade.Shader.Define(stage, f"{material_path}/tiledimage_specular_color")
            spec_color_shader.CreateIdAttr("ND_tiledimage_color3")
            spec_color_shader.CreateInput("default", Sdf.ValueTypeNames.Color3f).Set((1.0, 1.0, 1.0))
            spec_color_shader.CreateInput("default", Sdf.ValueTypeNames.Color3f).ConnectToSource(f"{material_path}.inputs:specular_color")
            spec_color_shader.CreateInput("file", Sdf.ValueTypeNames.Asset).ConnectToSource(f"{material_path}.inputs:specular_color_texture_file")
            spec_color_shader.CreateInput("texcoord", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}/texcoord.outputs:out")
            spec_color_shader.CreateInput("uvoffset", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvoffset")
            spec_color_shader.CreateInput("uvtiling", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvtiling")

            # Create tiledimage_specular_roughness shader
            spec_rough_shader = UsdShade.Shader.Define(stage, f"{material_path}/tiledimage_specular_roughness")
            spec_rough_shader.CreateIdAttr("ND_tiledimage_float")
            spec_rough_shader.CreateInput("default", Sdf.ValueTypeNames.Float).Set(0.3)
            spec_rough_shader.CreateInput("default", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}.inputs:specular_roughness")
            spec_rough_shader.CreateInput("file", Sdf.ValueTypeNames.Asset).ConnectToSource(f"{material_path}.inputs:specular_roughness_texture_file")
            spec_rough_shader.CreateInput("texcoord", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}/texcoord.outputs:out")
            spec_rough_shader.CreateInput("uvoffset", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvoffset")
            spec_rough_shader.CreateInput("uvtiling", Sdf.ValueTypeNames.Float2).ConnectToSource(f"{material_path}.inputs:uvtiling")

            # Create texcoord shader
            texcoord_shader = UsdShade.Shader.Define(stage, f"{material_path}/texcoord")
            texcoord_shader.CreateIdAttr("ND_texcoord_vector2")
            texcoord_shader.CreateInput("index", Sdf.ValueTypeNames.Int).Set(0)

            # Create open_pbr_surface_surfaceshader
            surface_shader = UsdShade.Shader.Define(stage, f"{material_path}/open_pbr_surface_surfaceshader")
            surface_shader.CreateIdAttr("ND_open_pbr_surface_surfaceshader")

            # Connect surface shader inputs
            surface_shader.CreateInput("base_weight", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}.inputs:base_weight")
            surface_shader.CreateInput("base_color", Sdf.ValueTypeNames.Color3f).ConnectToSource(f"{material_path}/tiledimage_base_color.outputs:out")
            surface_shader.CreateInput("specular_weight", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}/tiledimage_specular_weight.outputs:out")
            surface_shader.CreateInput("specular_color", Sdf.ValueTypeNames.Color3f).ConnectToSource(f"{material_path}/tiledimage_specular_color.outputs:out")
            surface_shader.CreateInput("specular_roughness", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}/tiledimage_specular_roughness.outputs:out")
            surface_shader.CreateInput("specular_ior", Sdf.ValueTypeNames.Float).ConnectToSource(f"{material_path}.inputs:specular_ior")

            # Add more shader nodes as needed...
            print(f"[openPBRbase_material_Creator] Shader nodes created for {material_path}")

        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error creating shader nodes: {e}")

    def _setup_surface_connections(self, material, material_path):
        """Set up the main surface shader connections."""
        try:
            # Connect the surface shader to the material output
            material.CreateOutput("mtlx:surface", Sdf.ValueTypeNames.Token).ConnectToSource(f"{material_path}/open_pbr_surface_surfaceshader.outputs:out")
            material.CreateOutput("surface", Sdf.ValueTypeNames.Token)

        except Exception as e:
            print(f"[openPBRbase_material_Creator] Error setting up surface connections: {e}")

    def _retarget_subtree_connections(self, stage, old_prefix: Sdf.Path, new_prefix: Sdf.Path):
        """Retarget any attribute connections and relationship targets from old_prefix to new_prefix within the stage."""
        for prim in stage.Traverse():
            for attr in prim.GetAttributes():
                conns = attr.GetConnections()
                if conns:
                    updated = []
                    changed = False
                    for p in conns:
                        if p.HasPrefix(old_prefix):
                            p = p.ReplacePrefix(old_prefix, new_prefix)
                            changed = True
                        updated.append(p)
                    if changed:
                        attr.ClearConnections()
                        for p in updated:
                            attr.AddConnection(p)
            for rel in prim.GetRelationships():
                targets = rel.GetTargets()
                if targets:
                    updated = []
                    changed = False
                    for p in targets:
                        if p.HasPrefix(old_prefix):
                            p = p.ReplacePrefix(old_prefix, new_prefix)
                            changed = True
                        updated.append(p)
                    if changed:
                        rel.ClearTargets(True)
                        rel.SetTargets(updated)