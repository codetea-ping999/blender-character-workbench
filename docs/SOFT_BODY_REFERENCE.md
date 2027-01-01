# 軽量軟体・二次動作研究 / Lightweight soft-body and secondary motion

分類: Motion → soft-body research (reference only) / Blender・Web 3D キャラクター制作の比較研究。既存の7候補、CLI、依存関係は変更しない。

## 固定出典 / Pinned reference

- [Cartelet0423/Tawawa_Engine](https://github.com/Cartelet0423/Tawawa_Engine/tree/788e77c25d7047dfaae516f9e6a952267f063b2d) — 788e77c25d7047dfaae516f9e6a952267f063b2d
- [README](https://github.com/Cartelet0423/Tawawa_Engine/blob/788e77c25d7047dfaae516f9e6a952267f063b2d/README.md), [LICENSE](https://github.com/Cartelet0423/Tawawa_Engine/blob/788e77c25d7047dfaae516f9e6a952267f063b2d/LICENSE), [asset provenance](https://github.com/Cartelet0423/Tawawa_Engine/blob/788e77c25d7047dfaae516f9e6a952267f063b2d/docs/LICENSING.md).
- 公開デモ: https://cartelet0423.github.io/Tawawa_Engine/ — 未実行・動作確認未実施。
- 2027-01-01 JST: 固定コミットの公開README・ライセンス文書を静的確認。OpenOPPAIに着想を得た独立のWeb向け解剖学的軟体シミュレーション研究。

## 技術的な着目点 / Design insights

低密度の表面・内部質点と制約を用いる近似計算を、描画用の高密度メッシュから分離している。接触や減衰、概略的な体積補正を含むが、体積FEMや臨床検証済みの人体モデルではない。数msという紹介文の値は実測していない。臨床・安全上の精度や他環境での同等速度を保証しない。

汎用キャラクター表現では、低密度の制御点で髪、衣装、小物などの自然な二次動作を制御し、高密度の外見を保つ設計の比較対象になる。既存のボーン揺れを直ちに置換するのではなく、用途に応じて比較し、原画同一性を最優先する。

The upstream describes a coarse dynamic representation separate from the finer render surface, with approximate contact, constraints and damping rather than volumetric FEM. This is a research reference for general secondary motion of hair, clothing and accessories. Runtime, quality and medical accuracy are not established by this catalog.

## 権利・安全性 / Licensing and safety

- 固定コミットのルートLICENSEはMIT、Copyright (c) 2026 Cartelet0423。
- READMEでは改変人体メッシュの出典をHyeonE・CC BY 4.0と明記する一方、別のライセンス文書には公開前の未確定記述と素材候補が残る。コードと素材のライセンスを別々に扱い、素材の由来・表示義務を確認するまでは転載しない。
- Three.js r128を外部CDNから取得する構成。完全オフラインとは言えない。端末センサー権限や外部通信は利用前に検査する。
- 本資料は出典のみの登録。上流のコード、人体メッシュ、画像、生成済みHTML、実行ファイルは同梱しない。インストール・実行・本体接続は未実施。
- Root code license: MIT. Mesh: separately attributed under CC BY 4.0 in README; older provenance documentation still contains unresolved wording. No third-party code or assets are redistributed here.

## 採用ゲート / Adoption gate

1. 元データを固定し、独立コピーで実装する。初期姿勢と原画比較を維持する。
2. 既存の骨格アニメーションと改良版を同じカメラ、光源、動作、フレーム条件で比較。
3. 衣装・髪の貫通、極端な伸長、揺れの残留、フレーム時間を測定する。未検査箇所は明示する。
4. 実際のGLB再読込とアニメーション再生で確認。オフライン動作、権利、依存関係の証拠を揃えてから採否を判断する。

Status: **reference / untested**. No medical claims, automatic adoption, runtime changes, or upstream dependency added.
