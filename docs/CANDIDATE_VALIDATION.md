# Blender Character Workbench: candidate validation
Date: 2027-01-01 JST. Windows, Blender 5.2.0 LTS. Synthetic geometry only.

## Summary
- VRM Add-on v4.10.8: limited functional roundtrip PASS. Real VRMC_vrm 1.0, 17,788-byte GLB container, 53 humanoid bone mappings. Reimport: 54 bones, 24 mesh vertices, 54 vertex groups, 1 material, Puff morph, Happy expression binding, synthetic title metadata. No full spec-validator, MToon, spring bone, production avatar or rendering tested.
- ShapeKeyWrap v0.5.4: functional transfer PASS; geometric fidelity HOLD. All 3 names, unchanged Basis coordinates, 49 vertices / 36 polygons, no drivers or remaining modifiers. Smile z range +0.0000000102..+0.0913385, Blink -0.0911646..+0.0908121, Puff -0.0673704..+0.2331429. A negative-only source Blink and positive-only source Puff acquired opposite-sign displacements. Sequential transfer and explicit resetting target key values gave same ranges. Cannot claim expression fidelity. Use isolated comparisons and quantitative acceptance before adoption.
- NPR Face Shader: original release-less source uses obsolete frame.strokes. Runtime Blender 5.2 RNA includes GreasePencilFrame.drawing but no strokes. Official API migration https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/ corroborates. HOLD incompatible; no upstream addon run or rendered shadow comparison.

## Provenance
ShapeKeyWrap https://github.com/MykytaPetrenko/ShapeKeyWrap/tree/7d3ac63806b95ddae2ca2ecaa4fc17e2c4455529 (GPL-3.0), release ZIP verified SHA256 1eb5768de42e82a7107cc986b1d2b6a212de34790840173526e7959b10e2edb6.
NPR https://github.com/EmuMan/npr-face-shader/tree/56ece6ebb15585a043ef9bc7a219edade52e037a (GPL-3.0), bl_info 0.1.6 / Blender 3.6.1, no GitHub stable release.
VRM https://github.com/saturday06/VRM-Addon-for-Blender/releases/tag/v4.10.8 tag commit ed3bea5710b0254b6cb5283f1776f92e160f5c63 (MIT OR GPL-3.0-or-later). Extension ZIP SHA256 46ed8b2aa6d1fadb7dc6e22b43959fef28561b97241cb822835558d8f4a93f3b.

## Scope and safety
Separate temp folders and isolated user Blender paths; factory startup, disable autoexec, offline mode, 2 CPU threads. Blender online access false asserted. Public upstream release archives verified, static AST on Mac; runtime on Windows after capacity gate. VRM importer may unpack, remove files and temporary directories: only synthetic data trial. No administrator changes, no existing app or original character changed. No additional remote assets, no GPU rendering, no installation in ordinary Blender user configuration. Isolation is not OS sandbox; no guarantee of all execution paths or addon security. Initial VRM harness failed due to missing preferences and incorrect argument; corrected harness used add-on enable and armature_object_name and passed. Blender exited.

## Smile-only repeat
A fresh source/target and selected Smile alone reproduced positive z from 1.02445e-8 to 0.0913385162; peak at (0,-0.33333334,0.015) within intended center neighborhood (0,-0.5). Checked no negative displacement beyond 1e-6, Basis unchanged, topology 49/36 unchanged, no drivers or leftover modifier. Limited geometric fixture passes; maximum is attenuated from source +0.12. This supports only one non-overlapping positive key on valid near-parallel meshes, not arbitrary facial transfer. Multikey fidelity remains HOLD.
