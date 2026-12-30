# Character production acceptance / キャラクター制作の合格基準

The proposed workflow is not executed by this kit. Establish a baseline on a disposable project. Keep the source, imported model, Blender version and asset provenance fixed; every transformation is a new copy. Reviewers define tolerances before the test (do not report zero mm error from an uncalibrated illustration).

| Phase | Record baseline and outcome | Stop if |
|---|---|---|
| Mesh repair | Connected component count, intentional holes, nonmanifold edges, intersections, geometry units, triangle count, orthographic front/side/back silhouette IoU | Intentional holes close, separate or thin parts disappear, unintended shape/scale shift |
| Retopology | Quad ratio, vertices and faces, sampled point-to-surface deviation against original, contour and curvature, UV correspondence, material slots, rig weights | Identity, contour or landmarks change; normals flip, skin weights/UVs lost |
| Material maps | Original image rights, output hash, channel/color space, tangent-space normal convention, seams, resolutions, roughness/metallic range | AI normal/height treated as physical truth; visually implausible seams, color/roughness mismatch |
| Painting | Saved editable layers and separate baked maps, color-managed Beauty/Clay comparisons | Source overwritten, flattened editable master, texture path missing |
| Motion | Rest pose, rig IDs, primary-vs-secondary motion, pinned roots and rigid accessories, collision checks, viewport/baked rendered pose and timing | Bone rest drift, clipping or uncontrolled oscillation; unbaked rig claimed portable |
| Lighting | Locked camera/geometry, fixed output resolution/color settings, approved HDRIs and illumination, comparative renders | Lighting hides geometry mismatch; missing licenses; external network use without approval |
| GLB | Hash, validation, separate reimport, units/orientation, materials, animation clip names and timing, front/side/back view and actual browser playback | Validation errors, missing materials/animation, different silhouette or orientation |

## 最小反復

1. **形状から先に。** 参照画の縦横比・輪郭・曲率を記録。上流ソフトで修復が必要な欠陥そのものを明確にする。意図した開口を欠陥と混同しない。
2. **別コピーで1工程だけ。** before/afterのメッシュ・同一カメラ画像・数値・ログを保存。geometryだけの改善と、見た目だけの改善を区別。形状IoUが高くても目・鼻・顎等の局所差は別検査する。
3. **揺れを分離。** 柔らかいボーンを個別にテスト。容器や硬い帽子まで潰さない。Jiggleはボーン二次動作のみ。液体や体積変形は別の方式で比較する。ベイク後、編集データと再生用を書き出す。
4. **照明で誤差を隠さない。** BeautyとClay・輪郭・ワイヤーフレームをセットで提出。元画の寸法が不明ならpx / 正規化比率で表現。
5. **最後に再取り込み。** GLB検証とブラウザ表示を別に実測。入力と出力のSHA、ツール版、条件、未検証項目を添付。正式な合格・公開は人間が選ぶ。

A plan reports pending gates only. It does not attest geometry or successful Blender/GLB execution.
