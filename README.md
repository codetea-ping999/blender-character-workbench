# Blender Character Workbench

**Seven independent upstream tools, one evidence-led character workflow.**

[日本語](README.ja.md) · [Source catalog](docs/CATALOG.en.md) · [Review gates](docs/QA.md) · [Security and licensing](docs/SECURITY.md)

A curated, read-only adoption kit for character mesh repair, quad retopology, material maps, layered painting, secondary bone motion and lighting. Intended for AI-assisted Blender workflows, not a Blender plug-in bundle. The seven upstream repositories are referenced at reviewed commits; source and binaries are not included. All runtime and interoperability claims remain untested.

```mermaid
flowchart LR
    A[Preserve source] --> B[Repair / retopology]
    B --> C[Material maps]
    C --> D[Editable paint layers]
    D --> E[Baked secondary motion]
    E --> F[Beauty / Clay lighting review]
    F --> G[GLB validation + reimport]
    G --> H[Human acceptance]
```

| Stage | Candidates |
|---|---|
| Mesh | PyMeshFix / QRemeshify |
| Materials | Materialize / DeepBump / Ucupaint |
| Motion | Blender Jiggle Physics |
| Lighting | Gaffer |

**Not interchangeable:** Materialize is a legacy standalone Unity project, not a Blender add-on. PyMeshFix has unresolved upstream licensing signals. QRemeshify's package declarations do not establish Mac runtime compatibility. Jiggle Physics must be baked for rendering and is not fluid/soft-body physics. Gaffer has separate trial/paid distribution and requires network/update review.

## Offline reviewer

Python 3.11+, standard library only. No Blender execution, dependency installation, asset generation, external requests or user setting/history access.

```sh
python3 workbench.py validate
python3 workbench.py list
python3 workbench.py show qremeshify
python3 workbench.py plan --profile shape-review
python3 workbench.py plan --profile full-review
python3 workbench.py plan --profile material-review --add materialize
python3 -m unittest discover -s tests -v
```

Plans are **review only**; pending evidence never means success. The target is a single character that survives independent visual, dimensional and animation checks, not a mass install of seven packages.

## License and scope

MIT applies only to the original workbench code and documentation. Each upstream has its own licensing and distribution terms. No upstream code, model, texture, asset, binaries or README copies are redistributed. No affiliation or endorsement is implied.

## Supplemental research

[Lightweight soft-body and secondary motion](docs/SOFT_BODY_REFERENCE.md) — pinned, reference-only; no runtime or upstream assets added.
