# persona-builder

**日本語** · [English](README.en.md) · [Deutsch](README.de.md)

利用者調査（インタビュー・観察・アンケート・ログ）から、少数の深い「設計用の人物像（ペルソナ）」を作るスキルです。出来上がった人物像を点検し、要求と結び付けたうえで、[persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) と [persona-tech](https://github.com/satosugarforwork44x-lang/persona-tech) にそのまま渡せる形で書き出します。生い立ちから性格がどう出来上がったかをたどれる、架空の登場人物も作れます。

## 4つのスキルの分担

| スキル | 作るもの | 数 | 答える問い |
|---|---|---|---|
| **persona-builder**（これ） | 調査にもとづく設計用の人物像、架空の登場人物 | 3〜7人（仮定） | 誰のために、何ができるように作るのか |
| persona-validation | 役割のまわりに大量に生成したテスト用の人 | 100人以上 | 一般向けの製品で、一人ひとりが目的に届くか |
| persona-tech | 技術ツール向けの作業者（188種類の原型から） | 50人以上 | どの使いにくさが、どの技術者を、どれだけ困らせるか |
| [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz) | 事業の案件を審査する事業の原型（事業ごとに選出） | 10〜20人 | 誰が決め・買い・反対し、事業は成り立つか |

builder が「役割」を書き、validation と tech がそのまわりに大量の人を生成して製品を試します。biz は製品ではなく事業の案件を、事業ごとに選んだ原型で審査します（builder からの書き出しは使いません）。

## できること

| やること | 中身 |
|---|---|
| 目的を先に決める | 人物像で何を決めるのか、誰が読むのか、製品の型（validation と同じ形式） |
| 調査を出典として記録する | 種類・人数（n）・時期。出典のないものは「仮定」 |
| 目的と行動でまとめる | 属性ではなく、何を達成したいか・どう動くかで分ける |
| 配役を決める | 主（1人）・副・対象外（理由付き）・端の人 |
| 書く | 目的（出典と確認用のマーカー付き）、場面（状況→行動→結果）、判断基準、困りごと、環境、性格（出典があるときだけ Big Five の z 値）、動機、発言（出典付き）、要求との対応 |
| 点検する | 「抽象的・非人間的・誤解を招く・気が散る」の4欠陥、出典切れ、MBTI、世代の決めつけ、実在の人の情報、古さ、確かめられない目的（L01〜L20） |
| 書き出す | validation と tech の spec と端の人物像。目的ごとのマーカーは期待（expect）に合流 |
| 登場人物を作る | 元の気質 → 出来事 → 受け止め方 → スキーマと愛着 → 対処 → それを続けさせる循環 → 行動ときっかけ → 今の性格 → 変わる条件（C01〜C08） |

## 登場人物モードの考え方

性格を固定するのは、多くの場合、出来事そのものではありません。「その結論が試されないまま続く循環」が固定します（避ける、結論を裏付ける場所を選ぶ、代償を隠す語り方をする）。逆境の後もいちばん多いのは崩れずに機能し続ける経過で、出来事による性格の変化は小さいけれど長く残ります。また、性格のほうも次に起きる出来事を左右します。こうした知見を使い、運命ではなく理由のある人物にします。本人の語り（self_story）と事実（truth）を分けて書くので、台詞の裏の意味にも、自己判定ツールの試験にも使えます。

例：`examples/character.example.json`
- 子どもの頃から長く大人の役割を背負い、人に頼れなくなった人物
- 大人になってから単発の事故に遭い、回復した人物（対比用）

## 使い方

スキルとして使う場合は、このリポジトリのフォルダを Claude のスキルとして追加します（入口は `SKILL.md`）。

スクリプトだけを使う場合（Python 標準ライブラリのみ）：

```bash
python3 scripts/lint_personas.py examples/personas.example.json -o AUDIT.md
python3 scripts/export_spec.py examples/personas.example.json --target both --out-dir out/
python3 scripts/check_docs.py      # README・SKILL と実物（パス・件数）の一致を確認
cd examples && ./selftest.sh   # 兄弟リポジトリが隣にあれば、その生成スクリプトまで実行
```

## 構成

| パス | 内容 |
|---|---|
| `SKILL.md` | 手順と規則 |
| `references/method.md` | 調査から配役までの流れ |
| `references/research.md` | 調査の種類、最低限の目安（仮定）、聞き方 |
| `references/schema.md` | 項目の定義（設計用・登場人物） |
| `references/audit.md` | 点検の観点とコード |
| `references/llm.md` | LLM で下書きするときの型と手順 |
| `references/handoff.md` | validation と tech への書き出しの対応表、マーカーとアダプタ |
| `references/character.md` | 登場人物モード：性格が固定される仕組み、スキーマ、愛着、語り、守るべき線 |
| `references/bibliography.md` | 文献一覧（PDF は著作権のため含めない） |
| `scripts/` | 点検と書き出し |
| `examples/` | 設計用の例（persona-tech のデモ計算機向け）、登場人物の例、自己テスト |

## Claude にスキルとして登録する

```bash
python3 scripts/build_skill.py          # SKILL.md を点検し dist/persona-builder.skill を作る
python3 scripts/build_skill.py --check  # 点検だけ
```

- **Claude（アプリ）**：`dist/persona-builder.skill` をスキルとして追加します（組織でアップロードが許可されている場合）。同じ名前のスキルは丸ごと置き換わります。
- **Claude Code**：zip を展開し、`persona-builder/` フォルダを `~/.claude/skills/`（自分用）またはプロジェクトの `.claude/skills/` に置きます。
- 点検する項目：`name` は英小文字・数字・ハイフンで 64 字以内、`description` は 1,024 字以内で山かっこを含まない。`.git`・`dist`・キャッシュは同梱しません。

## 限界

- 人物像は実際の利用者の代わりにはなりません。データにもとづく人物像のほうが、思い込みにもとづく人物像より信頼できます。
- 機械的な点検は、人物像が「正しいか」までは判断できません。利用者を知っている人に読んでもらってください。
- 登場人物モードの知見は集団の傾向です。特定の人の診断や分析には使いません。

## ライセンス

MIT（`LICENSE` を参照）。`references/bibliography.md` に挙げた文献は含みません。
