# tacticore-stroy

弈核 / Remix-AI 的故事蓝本与 CG 资产项目，维护原创分歧时间线、三位指挥官设定、图片视频及制作记录，并为另一个 Mod 工程提供可追溯的叙事输入。Mod 的具体科技协议、单位、数值与平衡在另一工程讨论和实现。

从 [Remix-AI 故事蓝本 v0.9](docs/story-bible.md) 阅读已确认设定与待定问题；通过 [Mod 叙事交接模板](docs/mod-story-handoff.md) 提出玩法设计。蓝本记录 2023 年初代推理 AI、十二年后的 2035 年浮岛混战与曳取技术向三方扩散，以及 2035—2038 年的局部战争和机械到人体的试验演进。主线于 2038 年正式开始，三位曾参加2.0浮岛之战的指挥官以稳定改造后的身份登场。v0.9 补全原定多自由意识指挥中枢目标、昂贵成熟方案的阶级分配和军工裹挟政权的政治结构；设计提案与视觉草案仍单独标记。

| 指挥官 | 风格 | 原图 | 动作成片 |
| --- | --- | --- | --- |
| 铁锤 / HAMMER | 主动施压、集中突破 | [source.png](assets/commanders/hammer/source.png) | [motion.mp4](assets/commanders/hammer/motion.mp4) |
| 堡垒 / BASTION | 稳健经营、纵深防线 | [source.png](assets/commanders/bastion/source.png) | [motion.mp4](assets/commanders/bastion/motion.mp4) |
| 幽灵 / GHOST | 侧翼侦察、机动协同 | [source.png](assets/commanders/ghost/source.png) | [motion.mp4](assets/commanders/ghost/motion.mp4) |

最新三时期人物三视图见 [三视图 v1 审阅入口](docs/turnarounds-v1.md)。铁锤归属苏联，正式姓名为维克托·莫罗佐夫（Viktor Morozov）；堡垒归属盟军，正式姓名为伊芙琳·卡特（Evelyn Carter）；幽灵归属升阳，正式姓名为神崎凛（Kanzaki Rin）。两位均保留女性形象。三视图均为视觉草案，非剧情定稿。

## 目录

```text
assets/commanders/{hammer,bastion,ghost}/
  source.png          原始人物概念图，1672 × 941
  image.webp          网页横图
  portrait.webp       人物头像，384 × 480
  motion.mp4          无音轨成片，2560 × 1440 / 24 fps / 约 6.583 秒
  motion-source.mp4   带生成音轨的原始视频下载
  image-prompt.txt    原始图片生成提示词
  motion-prompt.txt   原始视频生成提示词
  turnarounds/v1/    青年、现役、资深时期三视图 PNG
catalog.json          人物文案与全部资源路径
generation-manifest.json  视频生成参数、任务记录、处理信息
checksums.sha256      assets 下全部文件的 SHA-256
scripts/verify_assets.py   资源路径与完整性检查
docs/story-bible.md  故事蓝本与确认状态
docs/mod-story-handoff.md  Mod 叙事输入模板与提案示例
docs/production.md   制作说明
docs/turnarounds-v1.md  九张三视图审阅入口
docs/turnaround-prompts-v1.json  三视图生成提示词记录
```

所有清单路径均相对于仓库根目录。消费方可以读取 [catalog.json](catalog.json) 按人物 ID 定位资产。网页展示优先使用 `image.webp`、`portrait.webp` 和无音轨 `motion.mp4`；剪辑需要原始音轨时使用 `motion-source.mp4`。

## 校验

仅需 Python 3，无需安装第三方依赖。在仓库根目录运行：

```sh
python3 scripts/verify_assets.py
```

主动新增或替换资产并核实来源后，更新校验清单：

```sh
python3 scripts/verify_assets.py --write-checksums
python3 scripts/verify_assets.py
```

人物基础资源继续由 Git 管理；`production/` 新增图片、视频和音频由 Git LFS 管理。首次克隆请安装 Git LFS 并运行 `git lfs pull`。制作版本和同步边界见 [2026-11-02 同步清单](docs/sync-20261102.md)。

## 来源

首批物料于 2026-10-28 从 `RA3-Remix-AI/remix-website` 整理而来，保留原始文件字节和提示词。人物文案来自该项目的 `src/content/commanders.ts`，其性格方向依据弈核桌面项目 `Tacticore/desktop-ui/src/state/settings.ts` 中的 `defaultSettings.commanders`。

图片由 Codex 内置 ImageGen 生成，动作视频由 MiniMax-H3 生成。它们是人物概念视觉，不代表游戏实机、真实人物或已验收的作战效果。早期概念图制作时未绑定固定阵营；本轮角色设定已确定铁锤属苏联、堡垒属盟军、幽灵属升阳。生成和导出细节见 [制作说明](docs/production.md)。
