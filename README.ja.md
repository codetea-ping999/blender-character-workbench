# Blender Character Workbench

**キャラクター制作を、7つの独立技術と品質ゲートで整理。**

[English](README.md) · [7件の詳細・固定コミット](docs/CATALOG.ja.md) · [検証手順](docs/QA.md) · [権限・ライセンス](docs/SECURITY.md)

AIによるBlender制作のためのリポジトリ集約・実機検証計画キットです。メッシュ修復、四角形化、高さ/法線マップ、レイヤー塗装、ボーン揺れ、照明を用途別に整理。7件の上流URL・レビュー対象コミットを固定しています。実機でのインストール・稼働・組合せは未検証です。

```mermaid
flowchart LR
    A[元形状保存] --> B[メッシュ修復・リトポロジー]
    B --> C[マップ作成]
    C --> D[レイヤー塗装]
    D --> E[揺れ物・ベイク]
    E --> F[Beauty/Clay・照明]
    F --> G[GLB再取り込み検査]
    G --> H[人が採否判断]
```

| 工程 | 参照ツール |
|---|---|
| メッシュ | PyMeshFix / QRemeshify |
| 材質 | Materialize / DeepBump / Ucupaint |
| 揺れ表現 | Blender Jiggle Physics |
| 照明 | Gaffer |

注意点：MaterializeはBlenderアドオンではなく旧Unity製独立アプリ。PyMeshFixのライセンス記述には相違があり、商用組込は保留。QRemeshifyのMac対応は宣言・配布物のみ確認、実機未検証。Jiggle Physicsはボーン揺れであり、液体・軟体の完全解析ではなく、レンダーにはベイクが必要。Gafferは試用/有償配布と外部更新・HDRI照会の確認が必要です。

## 読み取り専用CLI

Python 3.11以上、標準ライブラリだけ。インストール、Blender操作、画像・モデルの生成、外部通信、既存設定へのアクセスはしません。

```sh
python3 workbench.py validate
python3 workbench.py list
python3 workbench.py show pymeshfix
python3 workbench.py plan --profile shape-review
python3 workbench.py plan --profile full-review
python3 workbench.py plan --profile material-review --add materialize
python3 -m unittest discover -s tests -v
```

追加候補は全採用ではありません。最初は原画・三面図と元形状の照合から始め、各工程の前後比較で改善が確認されたものだけ採用します。上流のコードや素材は同梱しません。MITは本キット独自のコードと文書のみです。

## 補足研究資料

[軽量軟体・二次動作研究](docs/SOFT_BODY_REFERENCE.md) — 固定出典・参照のみ。上流の実行や素材の同梱はしていません。
