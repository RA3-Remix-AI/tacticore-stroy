# Seedance 2.0 本机 CLI 核验

核验日期：2026-10-29。只执行 help、inspect、auth status、balance、quote、dry-run；未上传、未创建资产、未提交生成，未花费积分。原 Remotion Studio 3119 已停止，自己新建的 scaffold 已移除，剧本与素材资料保留。

## 入口和可用性

- CLI：`/Users/kelovp/.local/bin/oiioii`，版本 `0.1.12`；同目录 `oiioii-cli` 是同一实现的入口。当前 shell PATH 未包含此目录，因此直接用绝对路径。
- 官方随包文档：`/Users/kelovp/.local/share/oiioii-cli/npm/lib/node_modules/@oiioii/cli/README.md`。
- `auth status` 返回已认证，后端模型目录及积分查询均成功。没有打开或复制凭证文件内容。
- Plus 会员，核验时余额 6771 积分，无禁用模型。余额不是预算承诺。
- 当前未设置全局 active workspace。已存在的项目 `Remix 官网指挥官动画 2026-10-28` ID 为 `ca58b3cd-929c-45ee-8e02-f4edbb2dfcf8`。使用全局 `--workspace` 临时指定即可；此指南没有执行 workspace set/create。

## 实时目录（优先于 README 的旧示例）

| 模型 | 精确 ID | 分辨率 | 时长 | 参考图 |
|---|---:|---|---|---|
| Seedance2.0 pro | 17 | 480p / 720p / 1080p / 4k | 4–15秒 | 0–20张 |
| Seedance2.0 fast | 18 | 480p / 720p | 4–15秒 | 0–20张 |
| Seedance2.0 mini | 35 | 480p / 720p | 4–15秒 | 0–20张 |

三者 key 均为 `seedance20`，支持 16:9、9:16、4:3、3:4、1:1、21:9。精确 ID 比仅写 key 更可靠。README 里的某些示例 ID 已与本次实时目录不同，不可照抄。

实时 `generation_input_contract` 支持 text/image/video/audio 混合输入。顶层 `input_capabilities:["text"]` 不能解释为只可文生视频；CLI 的实际 contract 和已验证 dry-run 支持图片输入。

## 当前制作规格

用户指定统一 **720p / 16:9**，Seedance2.0 Pro（模型17），优先每镜8秒。当前8张目标图已通过独立静态概念审阅；用户当前要求先完成资产图与提示词，本轮不上传或提交视频。8镜46秒是素材镜头包，若8镜均生成，按当前报价合计预计644积分，详见`../project/seedance-shot-prompts-v1.md`。

## Pro 17 会员估价

| 参数 | 估计积分 |
|---|---:|
| 5秒 / 720p（当前规格） | 70 |
| 8秒 / 720p（当前规格） | 112 |
| 5秒 / 1080p（历史查询） | 175 |
| 8秒 / 1080p（历史查询） | 280 |
| 8秒 / 4k（历史查询） | 576 |

当前720p 为14积分/秒；历史查询1080p 为35积分/秒、4k 为72积分/秒，本次无折扣。`points quote` 是客户端依实时目录计算的估价；实际媒体时长、后端开关与折扣可能改变最终扣费，完成后应以 `points cost` 的已结算金额为准。传入视频参考还可能按参考时长计费，可通过 `--reference-video-duration` 估价。完整原始响应见同目录 `seedance-cli.json`。

```bash
CLI=/Users/kelovp/.local/bin/oiioii
"$CLI" --json auth status
"$CLI" --json inspect models --domain video
"$CLI" --json points quote --model-id 17 --duration 8 --resolution 720p
"$CLI" --json points quote --model-id 17 --duration 5 --resolution 720p
```

## 后续制作命令（此轮未执行上传或生成）

下面的 IMAGE_URI、TASK_ID、OUTPUT_URI 均须替换为实际响应值。imagegen 生成的本地 PNG 要先上传，再将返回的 `hogi://image/...` 给 video。不得把本地文件路径直接当作 Hogi URI。

```bash
CLI=/Users/kelovp/.local/bin/oiioii
WORKSPACE=ca58b3cd-929c-45ee-8e02-f4edbb2dfcf8

# 独立资源上传；不创建新工作区。返回 Hogi 图片 URI。
"$CLI" --json upload resource /absolute/path/to/unit.png --type png --name unit.png

# 首帧驱动：初次先保留 --dry-run，核对参数；正式提交时才移除该标记。
"$CLI" --workspace "$WORKSPACE" --json video generate \
  --model-id 17 --mode firstframe2Video \
  --image 'hogi://image/IMAGE_URI.png' \
  --prompt '基于参考图保持单位外形一致。低机位海面追踪，巨舰破浪，远方舰队交火，电影级真实光照。只保留引擎、海浪与爆炸声。无对白，无字幕，无文字，无水印。' \
  --duration 8 --resolution 720p --aspect-ratio 16:9 --dry-run

# 多图参考：同一单位不同视角或分工明确的不同单位。
"$CLI" --workspace "$WORKSPACE" --json video generate \
  --model-id 17 --mode omni2Video \
  --image 'hogi://image/FIRST.png' 'hogi://image/SECOND.png' \
  --prompt '第一张参考图为主舰外形，第二张为敌军战舰。主舰从前景掠过，远方敌舰开火。严格保留各自设计。无字幕，无屏幕文字，无对白，仅战场环境音。' \
  --duration 8 --resolution 720p --aspect-ratio 16:9 --dry-run

# 正式提交成功后，取真实 task ID 查询；wait 的超时参数单位为秒。
"$CLI" --json task status 'TASK_ID'
"$CLI" --json task wait 'TASK_ID' --timeout 300
"$CLI" --json preview bundle 'TASK_ID'
"$CLI" --json points cost 'hogi://video/OUTPUT_URI.mp4'
```

上述 `omni2Video` 结构已经用工程现有两张指挥官图片 URI 做过纯 dry-run：`valid:true`，`model_id:17`、`variant:pro`、8秒1080p、16:9、两条 structured image references，预估280积分，无 warnings。dry-run 不生成；它证明请求结构通过本地 contract 校验，不证明模型输出质量。

`task wait` 只查询异步任务完成，不等于本地下载。可用 `workspace assets download` 或资源读取下载命令，具体按返回 URI 和 CLI help 选择；本轮没有下载新生成物。

## 多角色的显式身份语法

CLI 支持 **资产库的** `role/scene/item` 引用与名称绑定，而非凭空给普通图片命名：

```bash
# 需先有真实、可访问的 role_asset / scene_asset。此处只展示语法。
"$CLI" --workspace "$WORKSPACE" --json video generate \
  --model-id 17 --mode omni2Video \
  --bind '神崎凛=hogi://role_asset/ROLE_ID' \
  --asset 'hogi://scene_asset/SCENE_ID' \
  --prompt '@神崎凛 站在舰桥，保持人物面貌和军服一致，缓缓转头望向窗外舰队。无字幕，无对白。' \
  --duration 8 --resolution 720p --aspect-ratio 16:9 --dry-run
```

官方 README 说明：`--bind` 将 prompt 中精确的 `@名字` 改写为 `[Role:id]`、`[Scene:id]`、`[Item:id]`。`--asset` 只添加视觉参考；role 在后台可使用 head-combo。资产可用 `library create role --main-image ... --face-id-image ... --three-view-image ...` 建立，但本轮未创建。

普通 `--image` 多图可以按顺序在 prompt 里明确“第一张/第二张”；没有在本机 CLI 官方文档找到 `@Image1`/`@图片1` 的专属别名或保证，不能将其当作已验证参数。

## 原生音效、音轨与禁字幕的边界

CLI 0.1.12 的 `video generate --help` 和命令源码中，没有 `--generate-audio`、`--audio-output`、`--no-audio`、`--negative-prompt` 或禁字幕专用参数。`--audio` 是**输入参考音频**，可与图/视频一起传入；不能把它解释为输出音轨开关。`--subtitle` 仅出现在音频生成命令中，用于请求 Seed Audio 字幕元数据，与视频画面禁字幕无关。

因此当前可写入 prompt 的是“无字幕、无文字、无对白；只有环境音/武器音/引擎声”等导演要求。没有实际生成与 ffprobe 检查之前，不能保证模型返回原生音轨，也不能保证字幕完全不出现。制作首条样片时，应检查音频流及画面文字；需要独立音效或后期移除音轨时再按实测处理。

本指南没有安装新模型或改变凭证配置。

## 两条首批样片的动作准备

- **钢铁堡垒（陆行）**：从已通过QA的陆地单位图启动，必须出现多组承重机械腿依次抬起、摆动、落脚、蹬地的完整步态；足底压碎岩土、尘浪随重量扩散，机体随步伐有惯性起伏，炮塔稳定跟踪远处目标。机位只用于呈现动作，不能用静态图片推拉代替行走。
- **宙斯（空中）**：从已通过QA的空中单位图启动，必须有相对地面/海面的真实前向飞行位移、推进器持续工作、舰体小幅修正姿态；穿越低云后云层被机体与尾流撕开，远近景产生明确视差，伴随编队/海面尺度参照。机位跟随不能替代舰体本身飞行。

两镜均保持720p、8秒、16:9、模型17，不以超分辨率改变规格。本段两镜只是早期动作准备记录；以当前8镜提示词的原图首帧连续性约束为准。本轮不上传或提交视频；后续实际样片再检查实体动作、单位结构一致性、音轨及画面文字。
