# 7 source records / 上流7件

Reviewed 2026-12-30T15:21:17+00:00 · metadata only

## pyvista/pymeshfix

単一の閉じたソリッドを想定した三角形メッシュの欠陥修復。

- Source snapshot: [e8b67cb4485b](https://github.com/pyvista/pymeshfix/tree/e8b67cb4485bab55d1c80e518b62c556c636d40e)
- README: [README.rst](https://github.com/pyvista/pymeshfix/blob/e8b67cb4485bab55d1c80e518b62c556c636d40e/README.rst)
- Supplementary sources: [pyproject.toml](https://github.com/pyvista/pymeshfix/blob/e8b67cb4485bab55d1c80e518b62c556c636d40e/pyproject.toml)
- Stable release: [v0.18.1](https://github.com/pyvista/pymeshfix/releases/tag/v0.18.1), `b3996d324ba321325e46ebffbd40ac0ed7c70352`
- Runtime: 現行開発pyprojectはPython 3.10以上3.15未満、NumPy、任意PyVista。v0.18.1配布wheelにApple Silicon等あり。
- License: GitHub GPL-3.0、開発pyprojectのAGPL分類、READMEのGPL3+・商用別契約の記述が一致しない。組込は権利確認後。
- Review: 意図的な開口や薄い別部品を消す可能性。別コピーで部品数・輪郭・寸法・開口を比較。

## ksami/QRemeshify

QuadWild系の四角形リトポロジー拡張。

- Source snapshot: [e5e567958b34](https://github.com/ksami/QRemeshify/tree/e5e567958b34cfaed373a102bb7aa56454d642aa)
- README: [README.md](https://github.com/ksami/QRemeshify/blob/e5e567958b34cfaed373a102bb7aa56454d642aa/README.md)
- Supplementary sources: [QRemeshify/blender_manifest.toml](https://github.com/ksami/QRemeshify/blob/e5e567958b34cfaed373a102bb7aa56454d642aa/QRemeshify/blender_manifest.toml)
- Stable release: [1.1.0](https://github.com/ksami/QRemeshify/releases/tag/1.1.0), `e5e567958b34cfaed373a102bb7aa56454d642aa`
- Runtime: Blender 4.2以上。READMEではWindows、Mac/Linuxは試験中。manifestにWindows x64、Mac arm64、Linux x64。
- License: manifestはGPL-3.0-or-later。バンドルソルバーの出所も確認。
- Review: 前処理・平滑化で形状が変わる。ファイル操作・バイナリ未検証。元形状・UV・特徴線・ウェイト・部品境界保持。

## BoundingBoxSoftware/Materialize

画像からマテリアルマップを作る独立Unity製ツール。Blenderアドオンではない。

- Source snapshot: [366579fb3bee](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c)
- README: unavailable at pinned commit / 固定SHAにREADMEなし
- Supplementary sources: [ProjectSettings/ProjectVersion.txt](https://github.com/BoundingBoxSoftware/Materialize/blob/366579fb3bee53bee95b659f0506a415a3ac5c7c/ProjectSettings/ProjectVersion.txt), [LICENSE](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/LICENSE), [Assets/Scripts](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/Assets/Scripts), [Assets/Plugins](https://github.com/BoundingBoxSoftware/Materialize/tree/366579fb3bee53bee95b659f0506a415a3ac5c7c/Assets/Plugins)
- Stable release: not found via GitHub latest-release endpoint
- Runtime: README・GitHub安定リリースなし。ProjectVersionはUnity 2017.4.8f1、PluginsにDLL。OS/実行環境は未確認。
- License: リポLICENSEはGPL-3.0。第三者DLLとテクスチャ権利を別確認。
- Review: 旧UnityとDLLあり。未審査実行禁止。高さ・法線・AO・メタリック・滑らかさ等のコードは確認、精度未検証。

## HugoTini/DeepBump

画像から法線・高さ・曲率マップを推定。拡大機能もあり。

- Source snapshot: [fad19ba87dae](https://github.com/HugoTini/DeepBump/tree/fad19ba87daed12b1d0410a57e74f3d79e82f78d)
- README: [readme.md](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/readme.md)
- Supplementary sources: [__init__.py](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/__init__.py), [cli.md](https://github.com/HugoTini/DeepBump/blob/fad19ba87daed12b1d0410a57e74f3d79e82f78d/cli.md)
- Stable release: [v8](https://github.com/HugoTini/DeepBump/releases/tag/v8), `fa4b7e6a2894ab886579625e87ed89f4cef474a4`
- Runtime: bl_info Blender 4.3.2。依存導入機能とCLIあり。onnxruntime==1.15.1、NumPy（CLIはimageioも）。
- License: GPL-3.0表示。READMEでは学習コード非公開。モデル・素材の権利確認。
- Review: 依存導入が通信する。旧ランタイム互換性とテレメトリ確認。推定法線を実測と扱わない。

## ucupumar/ucupaint

Eevee/Cycles用のレイヤー塗装・材質管理。

- Source snapshot: [71fa2389cf28](https://github.com/ucupumar/ucupaint/tree/71fa2389cf280fb2295381315ef196cb5da4eb7a)
- README: [README.md](https://github.com/ucupumar/ucupaint/blob/71fa2389cf280fb2295381315ef196cb5da4eb7a/README.md)
- Supplementary sources: [blender_manifest.toml](https://github.com/ucupumar/ucupaint/blob/71fa2389cf280fb2295381315ef196cb5da4eb7a/blender_manifest.toml)
- Stable release: [3.0.2](https://github.com/ucupumar/ucupaint/releases/tag/3.0.2), `0ef234196a770e39235f8cafc9da54de68f3832d`
- Runtime: READMEは2.76以上（機能差あり）、現行拡張manifestは4.2以上。legacy/no-auto-update ZIP別あり。
- License: manifestはGPL-3.0-or-later。素材画像の権利も確認。
- Review: 画像入出力と更新・切替にファイル/ネット権限。審査済オフライン設定、元レイヤー保持、別ベイク。

## naelstrof/blender-jiggle-physics

Verlet系ボーン二次動作。レンダー前ベイク必須。

- Source snapshot: [1d28d7c6927f](https://github.com/naelstrof/blender-jiggle-physics/tree/1d28d7c6927fada17c48cef9f67dc1678e98298c)
- README: [README.md](https://github.com/naelstrof/blender-jiggle-physics/blob/1d28d7c6927fada17c48cef9f67dc1678e98298c/README.md)
- Supplementary sources: [blender_manifest.toml](https://github.com/naelstrof/blender-jiggle-physics/blob/1d28d7c6927fada17c48cef9f67dc1678e98298c/blender_manifest.toml)
- Stable release: [v4.6.4](https://github.com/naelstrof/blender-jiggle-physics/releases/tag/v4.6.4), `1d28d7c6927fada17c48cef9f67dc1678e98298c`
- Runtime: README/manifest Blender4.2以上。v4.6.4 ZIP。
- License: manifest GPL-3.0-or-later。モデル/アニメ権利は別確認。
- Review: ボーン揺れであり体積軟体/流体解析ではない。rest transforms・action保全、貫通とベイク後再生検証。

## gregzaal/Gaffer

照明とHDRIを管理する専用UI。

- Source snapshot: [f6633b80e926](https://github.com/gregzaal/Gaffer/tree/f6633b80e9263607c358a11ae0531c02cc073c6f)
- README: [README.md](https://github.com/gregzaal/Gaffer/blob/f6633b80e9263607c358a11ae0531c02cc073c6f/README.md)
- Supplementary sources: [__init__.py](https://github.com/gregzaal/Gaffer/blob/f6633b80e9263607c358a11ae0531c02cc073c6f/__init__.py)
- Stable release: [v3.2.10](https://github.com/gregzaal/Gaffer/releases/tag/v3.2.10), `f6633b80e9263607c358a11ae0531c02cc073c6f`
- Runtime: bl_info Blender 3.4.0、最新3.2.10。READMEに試用/有償配布、GitHubリリースにバイナリなし。
- License: GitHub SPDXなし。__init__.py GPL-2.0-or-later記述。他ファイル・試用/有償・HDRI条件確認。
- Review: 自動更新ON、offline_mode既定false。隔離して外部照会停止を確認。同一形状で照明比較。
