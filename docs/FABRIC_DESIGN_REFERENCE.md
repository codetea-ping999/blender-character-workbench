# Fabric Simulator — garment design and cloth-motion reference / 衣装設計・布の動きの参考

Reviewed 2027-01-01 JST. **Reference only; no runtime qualification or upstream code/assets imported.**

- Upstream: [gmmsys/Fabric-Simulator](https://github.com/gmmsys/Fabric-Simulator)
- Pinned revision: [f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6](https://github.com/gmmsys/Fabric-Simulator/tree/f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6)
- Scope: browser-based interactive cloth and fastening mechanics, not a general pattern-making or garment CAD tool.
- [License](https://github.com/gmmsys/Fabric-Simulator/blob/f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6/LICENSE): MIT for project originals. [Third-party notices](https://github.com/gmmsys/Fabric-Simulator/blob/f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6/THIRD_PARTY_NOTICES.md) identify adapted CC0 mannequin, bundled Three.js r188, evolved-bra and NatuPy 0.1.0 under MIT; retain relevant notices if any implementation is adopted. This is a documentation reference, not a blanket asset clearance.

## Evidence and limitations / 確認済み・未確認

- README describes 120 Hz local solver, WebGL 2 and DecompressionStream, bundled assets, optional WASM SIMD with JS fallback, no install or API key. Main is real-time; deployment branch uses baked final falls where available. No device benchmark was run.
- [cloth.js](https://github.com/gmmsys/Fabric-Simulator/blob/f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6/src/cloth.js) initial static inspection: estimated textile parameters include surface mass, drag, openness, bending, stretch and friction; current values are specific to the demonstrated tricot. Several mesh/index and contact assumptions are hard-coded. Not a calibrated textile database or generic collision solver.
- [knots.js](https://github.com/gmmsys/Fabric-Simulator/blob/f4ab3f1eb24933d1b155cc1c67f55dcffbf3dec6/src/knots.js) static inspection: garment-specific node names, vertex ranges and fastening anchors. Direct replacement by an arbitrary garment or VRM is unverified.
- README describes local processing and no analytics/upload; static review only, not an independent network/privacy audit. Hosting can log IP addresses. Embedded WASM, compressed assets, JS loaders and dependency notices require full inspection before running.

## Proposed garment design workflow / 服のデザインへの応用

Use the underlying interaction and textile controls as a research reference for ordinary garments, e.g. an original jacket with ribbon, pleated skirt, scarf or cape. Separate pattern/form, garment mesh, physical properties, bindings and materials. Start with a non-character generic mannequin, no existing upstream character assets. Keep original garment artwork and model immutable.

1. Sketch front/side/back, silhouette, hem and seam design; build separate editable garment mesh.
2. Compare three clearly labelled **illustrative** fabric presets (soft cotton-like, stiff denim-like, flowing chiffon-like). No claim of real measured textile constants without physical measurements.
3. Change ribbon fastening positions, stiffness, damping and collision clearance; keep attachments and fit independent from skin/shader appearance.
4. Evaluate identical poses (rest, step, turn, arm raise) across fabrics. Separate rendering effects (weave/normal/roughness) from cloth solver.
5. Measure max/percentile stretch, body/cloth penetration at sampled frames, seam/anchor drift, finite vertices, stable rest, and p50/p95 frame time on desktop and mobile. Compare fixed-step replay at different display rates; verify reset, no unexpected external requests, no main product edits.
6. Decide whether to implement a bounded garment prototype in Blender or a separate WebGL fitting preview. Reimport and validate export if an actual export format is implemented; never advertise an untested exporter.

**Gate:** no automatic adoption; review source, licenses and embedded binaries before execution. Actual 2D pattern drafting, sewing seam constraints, body-size fitting, cloth self-collision robustness, Blender/VRM export, iOS compatibility, and measured fabric accuracy have NOT been established. Keep reference documentation independent of project runtime.

## 日本語まとめ
服のシルエットと素材感を比較し、袖・裾・リボン・マントの動きを観察するための候補。現時点では作例専用の制約があるため、汎用の衣服CADや自動着せ替えエンジンと見なさない。まず普通の衣装の試着・布揺れの小規模検証に限定し、同じ形状とポーズで素材パラメータを比較する。実機・汎用性・生地の物理精度は未検証。ソース・素体・バイナリは同梱しない。
