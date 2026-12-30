# 7 source records / 上流7件

Reviewed 2026-12-30T15:21:17+00:00 · metadata only

## pyvista/pymeshfix

Repair triangular surface defects on a single closed solid.

- Source snapshot: [e8b67cb4485b](https://github.com/pyvista/pymeshfix/tree/e8b67cb4485bab55d1c80e518b62c556c636d40e)
- README: [README.rst](https://github.com/pyvista/pymeshfix/blob/e8b67cb4485bab55d1c80e518b62c556c636d40e/README.rst)
- Supplementary sources: [pyproject.toml](https://github.com/pyvista/pymeshfix/blob/e8b67cb4485bab55d1c80e518b62c556c636d40e/pyproject.toml)
- Stable release: [v0.18.1](https://github.com/pyvista/pymeshfix/releases/tag/v0.18.1), `b3996d324ba321325e46ebffbd40ac0ed7c70352`
- Runtime: Python >=3.10,<3.15 in reviewed dev pyproject; NumPy; optional PyVista. v0.18.1 wheel list includes Apple Silicon, x86-64 macOS/Windows and Linux aarch64/x86-64.
- License: GitHub GPL-3.0; dev pyproject AGPL classifier; README MeshFix GPL3+ or negotiated commercial agreement. Resolve legal ambiguity before product integration.
- Review: May close intended holes or erase thin/separate components. Compare topology, parts, front/side/back silhouette and dimensions on copy.

## ksami/QRemeshify

QuadWild-based quad retopology extension.

- Source snapshot: [e5e567958b34](https://github.com/ksami/QRemeshify/tree/e5e567958b34cfaed373a102bb7aa56454d642aa)
- README: [README.md](https://github.com/ksami/QRemeshify/blob/e5e567958b34cfaed373a102bb7aa56454d642aa/README.md)
- Supplementary sources: [QRemeshify/blender_manifest.toml](https://github.com/ksami/QRemeshify/blob/e5e567958b34cfaed373a102bb7aa56454d642aa/QRemeshify/blender_manifest.toml)
- Stable release: [1.1.0](https://github.com/ksami/QRemeshify/releases/tag/1.1.0), `e5e567958b34cfaed373a102bb7aa56454d642aa`
- Runtime: Blender 4.2+; README says Windows and testing macOS/Linux; manifests declare windows-x64, macos-arm64, linux-x64.
- License: GPL-3.0-or-later in extension manifest. Review bundled solver and binary provenance.
- Review: Preprocessing decimates/triangulates and smoothing changes shape. File IO; binaries untested. Preserve original, UVs, feature edges, weights, component boundaries.

## BoundingBoxSoftware/Materialize

Standalone Unity-based image-to-material map editor; not a Blender add-on.

- Source snapshot: [366579fb3bee](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c)
- README: unavailable at pinned commit / 固定SHAにREADMEなし
- Supplementary sources: [ProjectSettings/ProjectVersion.txt](https://github.com/BoundingBoxSoftware/Materialize/blob/366579fb3bee53bee95b659f0506a415a3ac5c7c/ProjectSettings/ProjectVersion.txt), [LICENSE](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/LICENSE), [Assets/Scripts](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/Assets/Scripts), [Assets/Plugins](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/Assets/Plugins)
- Stable release: not found via GitHub latest-release endpoint
- Runtime: No README or latest GitHub release at review. ProjectVersion declares Unity 2017.4.8f1; Windows DLLs in Plugins. OS/runtime compatibility unconfirmed.
- License: GPL-3.0 repository LICENSE; inspect third-party DLL terms and texture rights.
- Review: Legacy engine and bundled binaries; do not run until reviewed. Source lists height, normal, AO, metallic, smoothness, specular tools; map accuracy not verified.

## HugoTini/DeepBump

Infer normal, height and curvature maps; image upscaling also present.

- Source snapshot: [fad19ba87dae](https://github.com/HugoTini/DeepBump/tree/fad19ba87daed12b1d0410a57e74f3d79e82f78d)
- README: [readme.md](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/readme.md)
- Supplementary sources: [__init__.py](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/__init__.py), [cli.md](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/cli.md)
- Stable release: [v8](https://github.com/HugoTini/DeepBump/releases/tag/v8), `fa4b7e6a2894ab886579625e87ed89f4cef474a4`
- Runtime: Add-on bl_info Blender 4.3.2; README dependency installer and CLI docs; onnxruntime==1.15.1, numpy (CLI adds imageio).
- License: GPL-3.0 repository; training source unavailable per README. Review model/asset provenance.
- Review: Dependency installer invokes internet; old runtime/wheel compatibility and telemetry need review. Artificial normals are not physical measurements.

## ucupumar/ucupaint

Manage layered material painting for Eevee and Cycles.

- Source snapshot: [71fa2389cf28](https://github.com/ucupumar/ucupaint/tree/71fa2389cf280fb2295381315ef196cb5da4eb7a)
- README: [README.md](https://github.com/ucupumar/ucupaint/blob/71fa2389cf280fb2295381315ef196cb5da4eb7a/README.md)
- Supplementary sources: [blender_manifest.toml](https://github.com/ucupumar/ucupaint/blob/71fa2389cf280fb2295381315ef196cb5da4eb7a/blender_manifest.toml)
- Stable release: [3.0.2](https://github.com/ucupumar/ucupaint/releases/tag/3.0.2), `0ef234196a770e39235f8cafc9da54de68f3832d`
- Runtime: README Blender 2.76+ with varying features; current extension manifest 4.2+; release has legacy and no-auto-update ZIP variants.
- License: GPL-3.0-or-later in manifest. Review linked images and licenses.
- Review: Manifest requests file and network permissions for image IO/update and branch changes. Prefer reviewed offline variant; preserve layers, bake separate maps.

## naelstrof/blender-jiggle-physics

Verlet bone secondary motion in the viewport; bake for rendering.

- Source snapshot: [1d28d7c6927f](https://github.com/naelstrof/blender-jiggle-physics/tree/1d28d7c6927fada17c48cef9f67dc1678e98298c)
- README: [README.md](https://github.com/naelstrof/blender-jiggle-physics/blob/1d28d7c6927fada17c48cef9f67dc1678e98298c/README.md)
- Supplementary sources: [blender_manifest.toml](https://github.com/naelstrof/blender-jiggle-physics/blob/1d28d7c6927fada17c48cef9f67dc1678e98298c/blender_manifest.toml)
- Stable release: [v4.6.4](https://github.com/naelstrof/blender-jiggle-physics/releases/tag/v4.6.4), `1d28d7c6927fada17c48cef9f67dc1678e98298c`
- Runtime: Blender 4.2+ per README and manifest; v4.6.4 ZIP.
- License: GPL-3.0-or-later in manifest. Separate model/animation rights.
- Review: This is bone jiggle, not volumetric soft-body or fluid physics. Save rest transforms and actions; test clipping and baked playback/export.

## gregzaal/Gaffer

Manage scene lights and HDRIs from a dedicated panel.

- Source snapshot: [f6633b80e926](https://github.com/gregzaal/Gaffer/tree/f6633b80e9263607c358a11ae0531c02cc073c6f)
- README: [README.md](https://github.com/gregzaal/Gaffer/blob/f6633b80e9263607c358a11ae0531c02cc073c6f/README.md)
- Supplementary sources: [__init__.py](https://github.com/gregzaal/Gaffer/blob/f6633b80e9263607c358a11ae0531c02cc073c6f/__init__.py)
- Stable release: [v3.2.10](https://github.com/gregzaal/Gaffer/releases/tag/v3.2.10), `f6633b80e9263607c358a11ae0531c02cc073c6f`
- Runtime: bl_info Blender 3.4.0; latest 3.2.10. README describes trial and paid distribution; no GitHub release binary asset.
- License: GitHub has no detected SPDX; __init__.py GPL-2.0-or-later header. Verify other files, trial/paid terms and HDRI licenses.
- Review: Auto-update enabled and offline_mode false in source. Isolate and disable external calls before trial. Compare lighting with unchanged geometry.
