# 《幽灵 GHOST｜神崎凛》叙事电影预告片逐镜导演分镜总案（v1.0 Cinematic）

> **项目代号**：`ghost-cut-v1`
> **主角与阵营**：神崎凛 / Kanzaki Rin（代号：幽灵 / GHOST）｜升阳帝国（Empire of the Rising Sun）
> **世界观基线**：`docs/story-bible.md` v0.9（严格遵守 2035 浮岛战役与神崎家全部叙事红线）
> **目标成片规格**：`16:9`（`2.39:1` 电影级变形宽银幕构图，输出 1080p/2K 后期成片，Flow `Omni 1.2 Flash` `720p` 单镜生成），**32 镜（`G01`–`G32`）**，成片总时长 **`02:47`（167.0 秒）**
> **视觉母语**：35mm 变形宽银幕胶片实拍质感（Denis Villeneuve《银翼杀手 2049》建筑冷峻空间 + 枝裕和/滨口龙介式克制日语室内对白调度 +《敦刻尔克》实拍湿冷海战压迫感）

---

## 一、导演阐述与三大核心母题

本片不是“超能力女忍者爽片”，而是一部关于**“当家族与国家把人碾成精密零件时，一个人如何用仅剩的意志把机器拉偏半寸”**的现实主义科幻战争人物志。

1. **视觉母题：冷蓝钢雨 ↔ 589nm 钠灯琥珀光（唯一的人性色温）**
   - 升阳的“精密”在全片中呈现出冰冷的**蓝灰 / 钢青（5600K–6500K）**：神崎宅邸雨檐、冷白无尘室夹爪、2035 浮岛炼狱暴雨、融合舱冷白无影灯。
   - 唯有**琥珀色（2800K–3200K / 589nm 光刻黄光）**代表“人的温度与记忆”：黄光无尘室里悠举起的那块废晶圆、雨后滨海长堤的晚霞、磨圆穿细黑绳的琥珀护符、以及 2038 年凛太阳穴上那一抹亮起并强行折断“冷红强攻线”的琥珀色传感器微光。
   - **视觉闭环**：芯片变小了、算力暴涨了、战场冷酷了，但凛把悠留下的那点琥珀暖光，变成战术图上为士兵保留的“退路”。
2. **物理信物连续性（Three-Stage Wafer Continuity）**
   - **阶段一 `PRP_WAFER_RAW`**：S01 冰冷夹爪落下的标准纳米芯片 → S04 黄光室里悠举起的带微裂纹彩虹琥珀废晶圆片（工业体系眼里的“不良品”，人眼里的“透光之美”）。
   - **阶段二 `PRP_WAFER_CHARM`**：S05 悠亲手打磨圆润、穿细黑绳递进凛掌心的琥珀挂坠 → S09 湿透军服的凛隔着玻璃攥紧在掌心。
   - **阶段三 `PRP_WAFER_WORN`**：S15 十年后（~2048）边缘已被十年海风与手套摩挲出细微划痕与温润包浆的旧琥珀晶圆，被 48 岁银发凛轻轻收入领口。
3. **世界观 v0.9 铁律自检（零越线）**
   - **2035 浮岛战役红线**：`G15`–`G17`（S07）明确将青年凛限定为侦察艇甲板上的**一线目击军官**，绝不将伏击下令权、超级要塞打击权或火箭炮击裂浮礁暴露钢铁外壁归给凛。
   - **神崎家红线**：全片仅体现神崎家在纳米芯片制程突破与军工机器中的冰冷运转（`G02`–`G04`、`G22`），绝不将神崎家写成儿童实验主谋（曳取 1.0 与儿童实验主体严格归属未来科技生物科技子公司；升阳在 2035 仅取得西区残缺数据 `PRP_WEST_DATA_TERMINAL`）。
   - **零超能力与克制暴力红线**：凛的“幽灵”称号源于**侧翼侦察、局部优势、进退有路**，绝无隐身魔法或幽灵特效；S08 悠被抹除（`G18`–`G20`）全片零血腥、零特写凶手、零车内惨状，仅用远景坠崖远光灯 + 雨水碎眼镜框 + 冷漠新闻事故广播完成冰冷留白。

---

## 二、《带对白 AI 电影镜头硬控总则》（业界顶格生产规范）

针对 Google Flow `Omni 1.2 Flash` 在带对白长片预告中常见的**“旁白镜头人物乱张嘴”“口型漂移”“多人抢话”“画面内乱码文字”“BGM 污染干声”**五大痛点，本片执行**六维硬控协议**：

### 1. 四轨严格隔离机制（`audio_control_mode`）
全片 32 镜严格划分为四类，绝不混用：

| 控制模式 | 适用镜数 | 镜号清单 | AI 视频生成硬约束 | 后期混音策略 |
| --- | --- | --- | --- | --- |
| **`NATIVE_SYNC_DIALOGUE`** | **4 镜** | `G07`, `G12`, `G13`, `G27` | 4–6 秒单人发声；明确前后气口（0.5–0.8s）与精确时间窗；Prompt 直接写日语原句+低抑声线表演；**严禁 BGM**；附带双保险构图防翻车设计 | 保留或微调原生同步对白干声，必要时以专业配音按精确气口无缝 ADR 替换 |
| **`VO_SILENT_FACE`** | **9 镜**（含 `G30` 复用） | `G04`, `G06`, `G08`, `G11`, `G16`, `G21`, `G23`, `G30`, `G32` | 凡画内出现可见人脸且该段铺设画外旁白，Prompt **强制锁定** `closed mouth, zero lip movement, silent contemplative expression, no speaking, no dialogue, ambient SFX only, no music` | 画面 100% 闭口零嘴动，画外日语独白全走独立专业配音轨压入 |
| **`DIEGETIC_RADIO_SFX`** | **1 镜** | `G20` | 画面零人脸（积水碎裂眼镜框），声音限定为远端失真收音机事故新闻底噪+雨声，零口型风险 | 可选用原生广播环境声或后期高保真无线电带通滤波播音叠入 |
| **`PURE_ACTION_SFX`** | **18 镜** | `G01`–`G03`, `G05`, `G09`, `G10`, `G14`, `G15`, `G17`–`G19`, `G22`, `G24`–`G26`, `G28`, `G29`, `G31` | 强制 `no dialogue, no speech, no music`，仅生成高密度实拍物理环境音（雨滴、机械臂、水翼破浪、炮火、鱼雷、芯片锁扣） | 作为高质量实拍 Foley/SFX 底轨，叠加独立配乐与画外旁白 |

### 2. 四镜 `NATIVE_SYNC_DIALOGUE` 双保险防翻车矩阵（Lip-Sync Safety Fallback）

| 镜号 | 场景/说话人 | 日语原句与精确时间窗 | 构图与光影双保险设计（即使需后期微调/ADR 也绝不穿帮） |
| --- | --- | --- | --- |
| **`G07`** (6s) | S04a 黄光室隔离窗 · 悠 | `0.6–4.6s`: `また不良品だ。――でも、光を通すと綺麗だろ。` | **防曝光琥珀玻璃柔光反射 + 15° 微斜角 + 举起的晶圆边缘轻掠下颌前景**：眼神与嘴角笑意完全清晰，但玻璃表层漫反射天然柔化唇缘锯齿，极端情况下可做极微幅口型替换而不显假。 |
| **`G12`** (6s) | S06a 雨廊摊牌 · 悠 | `0.6–4.9s`: `チップを小さくしたのは、戦争を十倍に膨らませるためじゃない。` | **180° 轴线锁定画左过肩（OTS）+ 和室暖逆光 + 前景细雨丝**：凛仅露右前景虚化暗色肩背（零面部），全画面只有画左的悠单一唇动；暖侧逆光勾勒侧唇轮廓，情绪张力与口型容错率双高。 |
| **`G13`** (6s) | S06b 雨廊摊牌 · 青年凛 | `0.5–5.0s`: `機械はもう止まらない。――ならせめて、刃の落とし先だけは私が決める。` | **180° 轴线锁定画右四分之三侧背影（不回头）+ 室外冷蓝雨幕逆光**：既精准呈现“决绝不回头”的戏剧悲剧感，又以高质感下颌线/侧唇微动替代正面大嘴特写，天然免疫 AI 正面大口型崩坏。 |
| **`G27`** (5s) | S13a 观察哨军令 · 现役凛 | `0.8–3.6s`: `側面を開け。退路を確保しろ。` | **紧凑冷月/琥珀明暗交界线 MCU + 紧凑军用耳麦短麦杆贴近颊侧 + 短促 14 拍低声军令**：字数极短、气口充裕（前后各留 0.8s/1.4s）、无线电带通滤波声学特征让语音同步容错极高。 |

### 3. 单镜运动、物理时长与“零画面内文字”铁律
- **单镜时长**：全部严格锁定 **4–6 秒整数**（绝不超过 6 秒），保证 `Omni 1.2 Flash` 物理惯性与人物面部稳定性；每镜严格仅安排 **1 个清晰主动作 + 1 个受控单轴运镜**（禁止同镜内复合大幅变焦+剧烈晃动）。
- **绝对禁止画面内可读文字**：所有首帧与视频 Prompt 强制写入 `strictly no readable text, no letters, no numbers, no subtitles, no UI typography, no watermark`。战术海图（`G26`）仅用发光几何航线与色彩对比；本土巨幕（`G18`）仅用冷白与氧化暗红抽象几何圆盘及攀升军工折线（零霓虹、零文字）；西区终端（`G23`）仅用残缺几何波形与网格；封条（`G21`）仅用哑光白色纸质保密封条（极细暗红双边线与中央模糊不可读圆形暗红印记，零黄黑胶带）；联名书（`G12`）仅用受潮折皱公文纸与模糊印鉴色块。所有双语字幕、片名与官网落版 100% 由后期无损矢量合成。

---

## 三、全片色温弧线、声音结构与 S06 轴线调度图解

### 1. 四幕色温与声音动态曲线

```text
情绪/声压级
  高 |                                    [S07浮岛炮火]            [S13鱼雷侧击]
     |                                      /\  /\                    /\
  中 |     [S03闪切]    [S06雨廊摊牌]       /  \/  \                  /  \
     |       /\           /------\        /        \               /    \
  低 |  [S01-02]   [S04-05]       \      /    [S08-09] [S10芯片锁] /      [S14回望]  [S15十年后]
     |___/    \____/      \________\____/______/    \___/  |  \___/________/      \____/______
     0:00    0:32        0:57      1:14       1:27   1:49 1:57 1:58      2:27    2:34       2:47
                                                        (1s全黑静音+心跳)

色温 | 冷青钢蓝 ──> 589nm暖琥珀/晚霞 ──> 暖左/冷右撕裂 ──> 炼狱冷青+火光/死灰雨夜/冷白手术 ──> 暗夜冷蓝+琥珀折线 ──> 阴雨铅灰+一点旧琥珀
配乐 | 极简冷弦+雨滴 -> 单钢琴+温暖大提琴 -> 琴弦滞涩停顿 -> 低音铜管+工业脉冲骤停 -> 沉稳节拍+冷冽尺八/大提琴 -> 留白风海+单音余韵
```

### 2. S06（`G12`–`G14`）雨廊摊牌 180° 轴线与 J/L-Cut 调度图

```text
                    [ 室外：2035 暴雨暗蓝庭院（冷 6200K） ]
      ==================================================================
                            雨廊木沿（冷暖分界线）
      ------------------------------------------------------------------
         [ 悠 CHR_YU_ENGINEER ]               [ 青年凛 CHR_RIN_YOUNG ]
         站位：画左（和室暖光侧）              站位：画右（面向雨幕侧）
         视线：向右（看凛背影）                视线：向右前方（拒不回头）
         手持：PRP_PETITION_DOC               状态：暗色军服，侧背 3/4 轮廓
      ------------------------------------------------------------------
                    [ 室内：神崎家和室障子（暖 2900K） ]

      ▲ 摄像机严格限定在木廊走廊内侧 180° 半球：
        - Cam A (G12): 过凛右肩拍画左的悠（OTS MCU），只见悠口型
        - Cam B (G13): 反打画右的凛 3/4 侧背影（MCU），暖光留在左后景，冷雨在右前景
        - Cam C (G14): 沿走廊中全景固定机位（MS/WS），轴线完全一致：凛从左中迈向右前雨幕离去

      ▶ 剪辑气口（J-Cut / L-Cut）：
        - G11(0:57) 晚霞海风声提前 0.5s 化作瓢泼暴雨声（J-Cut 切入 G12）
        - G12(1:01.9) 悠说完台词后保留 1.1s 压抑喘息，在雨声加重处硬切 G13
        - G13(1:08.0) 凛说完“私が決める。”后保留 1.0s 斩断停顿，雨声与气场 L-Cut 带入 G14 迈入雨幕的脚步声
```

---

## 四、Shared Asset ID Contract 与精确绝对路径绑定清单

> **路径规范说明**：全链路 6 份工程文件 100% 统一使用**精确绝对路径**，以 `asset-generation-prompts.json` 中 11 组仓库既有实存资产（`reused_assets_verified`）与 25 项新建资产输出路径（`output_file`）作为唯一真相源，确保批跑脚本零报错直接执行。

### 1. 仓库既有实存资产（11 组直接复用，已磁盘核验 100% 存在）
- `CHR_RIN_YOUNG`（2035 青年侦察军服态，S06/S07/S09/S10）：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/young.png`
- `CHR_RIN_ACTIVE`（2038 现役幽灵融合体）：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`、`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/active.png`、`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_GHOST_COMMAND_START-x-ghost-command-start.jpg`
- `CHR_RIN_VETERAN`（2048 银发资深态）：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/veteran-r2.png`
- `PRP_NANO_CHIP_IMPLANT`（芯片落位基准）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_CHIP_INSERT-x-chip-insert.jpg`（+ S10 衍生微距图）
- `VEH_CRIMSON_FIN`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_CRIMSON-crimson-fin-v1.png`、`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-crimson-start.png`
- `VEH_GIGA_AIR`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_AIR-giga-air-v2.png`
- `VEH_GIGA_SEA`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_SEA-giga-sea-v1.png`
- `VEH_SOVIET_FLEET`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DREADNOUGHT-d23-dreadnought.jpg`、`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_IRON_SEA-iron-fortress-sea-v1.png`
- `VEH_ALLIED_DESTROYER`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_ASSAULT_DESTROYER_R2-d23-assault-destroyer-r2.jpg`
- `ENV_NANOFAB_COLD`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/BG_NANOFAB-bg-nanofab-v2.png`
- `ENV_FLOATING_SEA_2035`：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-ambush-start.png`、`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/REEF_INTACT_START-reef-intact-start-v1.png`、`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/S_REEF-reef-reveal-v1.png`
- **`G30` 成品视频复用**：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/motion.mp4`（原长 `6.58s`，剪辑取前 `5.5s` + `0.5s` 淡黑，**0 Flow 积分**）

### 2. 新增/衍生定妆资产精确输出路径（25 张，目录 `/Users/kelovp/Work/tacticore-stroy/production/ghost-cut-v1/assets/`）
- **人物（4 张）**：`chr_rin_young_civilian_turnaround.png`（`CHR_RIN_YOUNG_CIVILIAN`，S02/S04/S05/S12 常服态）、`chr_yu_engineer_cleanroom_turnaround.png`（`CHR_YU_ENGINEER:cleanroom`，S04 洁净服态）、`chr_yu_engineer_civilian_turnaround.png`（`CHR_YU_ENGINEER:civilian`，S05/S06 常服态）、`chr_kanzaki_elders_concept.png`（`CHR_KANZAKI_ELDERS`）
- **道具（8 张）**：`prp_wafer_raw_macro.png`（`PRP_WAFER_RAW`）、`prp_wafer_charm_macro.png`（`PRP_WAFER_CHARM`）、`prp_wafer_worn_macro.png`（`PRP_WAFER_WORN`）、`prp_glasses_broken_macro.png`（`PRP_GLASSES_BROKEN`）、`prp_nano_chip_implant_macro.png`（`PRP_NANO_CHIP_IMPLANT`）、`prp_west_data_terminal_concept.png`（`PRP_WEST_DATA_TERMINAL`）、`prp_petition_doc_prop.png`（`PRP_PETITION_DOC`）、`prp_lab_seal_prop.png`（`PRP_LAB_SEAL`）
- **载具（2 张）**：`veh_empire_recon_boat_deck.png`（`VEH_EMPIRE_RECON_BOAT`）、`veh_civilian_sedan_concept.png`（`VEH_CIVILIAN_SEDAN`）
- **环境（11 张）**：`env_kanzaki_manor_eaves.png`（`ENV_KANZAKI_MANOR_EAVES`）、`env_kanzaki_corridor.png`（`ENV_KANZAKI_CORRIDOR`）、`env_nanofab_amber.png`（`ENV_NANOFAB_AMBER`）、`env_coastal_seawall.png`（`ENV_COASTAL_SEAWALL`）、`env_manor_rain_veranda.png`（`ENV_MANOR_RAIN_VERANDA`）、`env_coastal_highway_night.png`（`ENV_COASTAL_HIGHWAY_NIGHT`）、`env_fusion_chamber.png`（`ENV_FUSION_CHAMBER`）、`env_obs_post_2038_empty.png`（`ENV_OBS_POST_2038`）、`env_veteran_gallery_2048.png`（`ENV_VETERAN_GALLERY_2048`）、`env_homefront_street.png`（`ENV_HOMEFRONT_STREET`）、`env_storm_sea_2038.png`（`ENV_STORM_SEA_2038`）

---

## 五、全片 32 镜逐镜详表（`G01`–`G32`｜总成片 `02:47` / 167s）

### 第一幕｜精密的温室（`0:00–0:32`，32s，6 镜：`G01`–`G06`）

| 镜号 | 场次 | 时段 / 时长 | 音频硬控模式 | 景别 / 焦段 / 运镜 / 轴线 | 起始态 → 单一主动作 → 结束态 | 剪辑衔接与资产绑定 |
| --- | --- | --- | --- | --- | --- | --- |
| **`G01`** | S01a | `0:00–0:05` (5s) | `PURE_ACTION_SFX`（后期叠加 `L01`） | ECU / 100mm Macro Anamorphic / 极微速下跟追焦 / 垂直居中轴 | 黑瓦深杉木雨檐悬垂一颗饱满雨滴 → 雨滴在慢动作下脱离檐角垂直下坠，拖出晶亮水尾 → 雨滴落至画幅正中下方将触未触 | **Match Cut 匹配剪辑**至 `G02` 芯片垂直下落轨迹。资产：`ENV_KANZAKI_MANOR_EAVES` |
| **`G02`** | S01b | `0:05–0:10` (5s) | `PURE_ACTION_SFX`（后期叠加 `L01`） | ECU / 100mm Macro Anamorphic / 固定微推 / 垂直居中轴延续 | 冷蓝无尘室内真空机械夹爪悬于画幅正中 → 夹爪精准垂直下落，将一枚瓷白/石墨封装纳米芯片无震动嵌入微米级载台并收爪 → 蓝色激光校准扫描线轻掠芯片表面 | Hard Cut + 金属冷声桥接至 `G03`。资产：`ENV_NANOFAB_COLD`, `PRP_NANO_CHIP_IMPLANT` |
| **`G03`** | S02a | `0:10–0:16` (6s) | `PURE_ACTION_SFX`（后期叠加 `L02`） | WS / 35mm Anamorphic / 匀速横向滑轨左→右 / 走廊纵轴 | 镜头沿神崎家半玻璃长廊平稳横移：左侧半透障子门内映出端坐议事的长辈剪影 → 镜头掠过立柱，右侧通高湿冷玻璃外现出雾港船坞、巨型吊车与灰暗舰影 → 构成“家宅传统 ↔ 军工港口”对称冷峻构图 | L-Cut 雾港汽笛带入 `G04`。资产：`ENV_KANZAKI_CORRIDOR`, `CHR_KANZAKI_ELDERS` |
| **`G04`** | S02b | `0:16–0:22` (6s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L02`） | MCU / 50mm Anamorphic / 侧面匀速跟拍 / 人物向右行进 | 22 岁青年凛身着极简深石墨灰建筑感常服长风衣与炭黑高领（无军徽、无太阳穴传感器）独行长廊 → 她抬手轻触结满雨珠的冰冷玻璃，目光平静望向雾港船坞，全程闭口零说话 → 脚步微缓，玻璃倒影与侧脸重合 | **硬切闪切钩子（Sudden Shock Cut）**至 `G05` 2038 夜海。资产：`CHR_RIN_YOUNG_CIVILIAN`, `ENV_KANZAKI_CORRIDOR` |
| **`G05`** | S03a | `0:22–0:27` (5s) | `PURE_ACTION_SFX`（后期叠 `L03`） | WS / 35mm Anamorphic / 贴海高速侧跟 / 载具由左向右斜切 | 2038 暴雨午夜太平洋黑浪翻涌 → 两艘瓷白装甲壳、暗红纵脊的赤鳍水翼突击艇抬升白色水翼高速切浪疾驰，劈开白色浪墙直插前景 → 飞溅冷雨与水雾掠过镜头 | Hard Cut + 雷鸣转入极静室内 `G06`。资产：`VEH_CRIMSON_FIN`, `ENV_STORM_SEA_2038` |
| **`G06`** | S03b | `0:27–0:32` (5s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L03`） | CU / 85mm Anamorphic / 极缓慢前推 5% / 面朝画左 3/4 侧脸 | 32 岁现役凛立于幽暗观察哨窗前，雨痕在后景玻璃滑落 → 太阳穴精致光学传感器骤然亮起一束克制而锐利的 589nm 琥珀微光，映入她冷静的黑瞳，全程闭口零嘴动 → 视线沉稳定格 | **色温匹配切（Color-Match Cut）**：由一点琥珀光切入整间 589nm 暖黄光室 `G07`。资产：`CHR_RIN_ACTIVE`, `ENV_OBS_POST_2038` |

---

### 第二幕｜唯一的暖色与背离（`0:32–1:14`，42s，8 镜：`G07`–`G14`）

| 镜号 | 场次 | 时段 / 时长 | 音频硬控模式 | 景别 / 焦段 / 运镜 / 轴线 | 起始态 → 单一主动作 → 结束态 | 剪辑衔接与资产绑定 |
| --- | --- | --- | --- | --- | --- | --- |
| **`G07`** | S04a | `0:32–0:38` (6s) | **`NATIVE_SYNC_DIALOGUE` #1**（`L04`，单人发声，禁用 BGM） | MCU / 50mm Anamorphic / 三脚架极稳微呼吸 / 隔玻璃微斜 15° | 黄光无尘室隔离窗内，身着浅冷灰防静电连体洁净服、佩戴极细钛灰金属框眼镜的悠用浅灰无尘丁腈手套举起带微裂纹的废晶圆朝向琥珀顶灯 → `0.6–4.6s` 他转向窗外微微笑着低声说日语 `「また不良品だ。――でも、光を通すと綺麗だろ。」` → `4.6–6.0s` 闭口温和微笑，彩虹琥珀光斑落在镜片上 | 正反打硬切至窗外凛 `G08`。资产：`CHR_YU_ENGINEER`（cleanroom）, `PRP_WAFER_RAW`, `ENV_NANOFAB_AMBER` |
| **`G08`** | S04b | `0:38–0:42` (4s) | `VO_SILENT_FACE`（严格闭口零唇动，情绪留白） | MCU / 50mm Anamorphic / 固定微推 / 窗外反打，凛在画右微朝左 | 走廊侧 22 岁青年凛（极简深石墨灰名门常服风衣与炭黑高领，无太阳穴传感器）隔着琥珀玻璃凝望悠（玻璃映出悠抬手的模糊暖影） → 她轻抬右手掌贴上温暖玻璃与悠隔窗相印，防备松开，浮现全片唯一一次温柔的闭口微笑 → 暖光柔和笼罩眼角 | J-Cut 海浪与雨后海风提前 0.5s 带入 `G09`。资产：`CHR_RIN_YOUNG_CIVILIAN`, `ENV_NANOFAB_AMBER` |
| **`G09`** | S05a | `0:42–0:47` (5s) | `PURE_ACTION_SFX`（后期叠加 `L05`） | WS / 35mm Anamorphic / 极缓慢向右横摇 / 人物位于画右前景 | 雨后黄昏滨海长堤湿漉泛金，厚重紫灰云层撕开一道晚霞金缝 → 远方雾海上升阳舰队与侦察艇黑影无声巡航驶过海平线 → 身着深石墨灰常服风衣的青年凛与深炭灰风衣的悠并肩立于堤岸栏杆旁，背影安静渺小 | Hard Cut 切入掌心特写 `G10`。资产：`ENV_COASTAL_SEAWALL`, `CHR_RIN_YOUNG_CIVILIAN`, `CHR_YU_ENGINEER`（civilian）, `VEH_EMPIRE_RECON_BOAT` |
| **`G10`** | S05b | `0:47–0:52` (5s) | `PURE_ACTION_SFX`（后期叠加 `L05`） | ECU / 85mm Anamorphic / 固定机位 / 俯拍 30° | 晚霞金光洒在凛摊开的掌心（深石墨灰常服羊毛袖口） → 悠的手从画左轻缓将一块边缘手工磨圆、穿细黑绳的琥珀废晶圆挂坠放入她掌中 → 凛的手指轻柔合拢握住，晶圆棱边透出一线夕阳琥珀光 | Soft Cut 接二人近景 `G11`。资产：`PRP_WAFER_CHARM`, `ENV_COASTAL_SEAWALL`, `CHR_RIN_YOUNG_CIVILIAN`, `CHR_YU_ENGINEER`（civilian） |
| **`G11`** | S05c | `0:52–0:57` (5s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L06`） | MCU / 85mm Anamorphic / 极微轻手持呼吸 / 悠在画左，凛在画右 | 晚风吹乱凛耳际几缕黑色不对称短发（深石墨灰常服长风衣、无太阳穴传感器） → 悠从画左自然抬手，极轻地将她耳边短发拢到耳后；凛微微抬眸凝视他，全程闭口零嘴动，眼底尚留最后一点未冷的柔软 → 海风轻拂二人衣领 | **J-Cut 雷雨骤起**：最后 0.6s 海风声骤化暴雨击瓦声，切入 2035 雨廊摊牌 `G12`。资产：`CHR_RIN_YOUNG_CIVILIAN`, `CHR_YU_ENGINEER`（civilian）, `ENV_COASTAL_SEAWALL` |
| **`G12`** | S06a | `0:57–1:03` (6s) | **`NATIVE_SYNC_DIALOGUE` #2**（`L07`，单人发声，禁用 BGM） | OTS MCU / 50mm Anamorphic / 严格锁定稳定 / **180°轴线：悠画左暖灯侧，凛虚化肩背画右** | 2035 出征前夜神崎家雨廊（**凛首次身着青年侦察军服登场**），悠紧握受潮折皱的联名卷宗立于暖灯障子前 → `0.6–4.9s` 他克制而痛心地望向右方低声说出 `「チップを小さくしたのは、戦争を十倍に膨らませるためじゃない。」` → `4.9–6.0s` 闭口微喘，眼中满是焦灼，前景凛的暗色侦察军服肩背一动不动 | 正反打硬切至凛 `G13`（严守 180° 轴线）。资产：`CHR_YU_ENGINEER`（civilian）, `CHR_RIN_YOUNG`, `PRP_PETITION_DOC`, `ENV_MANOR_RAIN_VERANDA` |
| **`G13`** | S06b | `1:03–1:09` (6s) | **`NATIVE_SYNC_DIALOGUE` #3**（`L08`，单人发声，禁用 BGM） | MCU 3/4 Back-Profile / 50mm Anamorphic / 极稳固定 / **180°轴线：凛画右面向冷雨，不回头** | 身着 2035 青年侦察军服（无太阳穴传感器）的凛立于雨廊木沿，呈四分之三侧背影面向画右瓢泼蓝灰暴雨，左后景是和室暖光与失焦的悠 → `0.5–5.0s` 她始终不回头，冷雨细雾打湿颊畔，极冷静低声道出 `「機械はもう止まらない。――ならせめて、刃の落とし先だけは私が決める。」` → `5.0–6.0s` 下颌微收闭口，彻底斩断犹豫 | L-Cut 尾音与雨声切出全景背离 `G14`。资产：`CHR_RIN_YOUNG`, `ENV_MANOR_RAIN_VERANDA` |
| **`G14`** | S06c | `1:09–1:14` (5s) | `PURE_ACTION_SFX` | MS-to-WS / 35mm Anamorphic / 固定机位沿走廊纵深 / 保持暖左冷右轴线 | 雨廊左右被光影一分为二：左暖木廊、右冷黑雨院 → 身着青年侦察军服的凛毫不迟疑跨下木沿步入倾盆暗蓝暴雨，背影渐行渐远没入雨雾 → 画左檐下穿深炭灰常服风衣的悠攥着被雨打湿的卷宗独自定格在暖光门槛里 | **音画爆裂硬切（Sound Impact Cut）**至 2035 浮岛炮火 `G15`。资产：`CHR_RIN_YOUNG`, `CHR_YU_ENGINEER`（civilian）, `PRP_PETITION_DOC`, `ENV_MANOR_RAIN_VERANDA` |

---

### 第三幕｜浮岛炼狱与雨夜抹除（`1:14–1:58`，44s，10 镜：`G15`–`G24` + 1s 全黑心跳）

| 镜号 | 场次 | 时段 / 时长 | 音频硬控模式 | 景别 / 焦段 / 运镜 / 轴线 | 起始态 → 单一主动作 → 结束态 | 剪辑衔接与资产绑定 |
| --- | --- | --- | --- | --- | --- | --- |
| **`G15`** | S07a | `1:14–1:19` (5s) | `PURE_ACTION_SFX`（后期叠加 `L09`） | EWS / 28mm Anamorphic / 缓慢海面低空前推 / 战场大纵深 | 2035 浮岛外海 120 km 暴雨混战：乌云深处升阳巨型超级要塞剪影释放超远距离重炮与导弹齐射 → 远方苏联舰队（含海上无防空的钢铁堡垒）在巨浪中爆燃倾覆，画左雾海中盟军驱逐舰编队刻意避战转向后撤 → 浓烟、暴雨与水柱吞噬天海 | Hard Cut 切至侦察艇甲板青年凛 `G16`。资产：`ENV_FLOATING_SEA_2035`, `VEH_GIGA_AIR`, `VEH_GIGA_SEA`, `VEH_SOVIET_FLEET`, `VEH_ALLIED_DESTROYER` |
| **`G16`** | S07b | `1:19–1:23` (4s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L09`） | MCU / 50mm Anamorphic / 随甲板轻微颠簸手持 / 面向画左火光 | 颠簸的升阳侦察艇湿滑甲板上，全身湿透的 22 岁青年凛（侦察军服，无太阳穴传感器）死死抓紧钢栏杆 → 远方三方混战的橙红炮火闪光不断映亮她苍白紧绷的脸，她沉默目睹炼狱（**无任何指挥/下令动作，严格闭口**） → 浪花泼过前景 | Hard Cut 至浮礁被击裂 `G17`。资产：`CHR_RIN_YOUNG`, `VEH_EMPIRE_RECON_BOAT`, `ENV_FLOATING_SEA_2035` |
| **`G17`** | S07c | `1:23–1:27` (4s) | `PURE_ACTION_SFX`（后期叠 `L09` 尾段） | WS / 35mm Anamorphic / 海面低位快速侧追 / 视线由右向左 | 密集的升阳火箭炮尾焰掠过雨幕齐射命中远处嶙峋黑色浮礁 → 爆炸轰然崩碎表层玄武岩石壁，露出隐藏在岩石内部的冰冷铆接钢铁巨壁；海面大片燃油起火在黑浪上熊熊蔓延 → 烈焰倒映在雨夜海面 | **反讽冷切（Ironic Hard Cut）**：海面火光直接切入本土雨夜巨幕红光 `G18`。资产：`ENV_FLOATING_SEA_2035` |
| **`G18`** | S08a | `1:27–1:31` (4s) | `PURE_ACTION_SFX`（后期叠加 `L10`） | WS / 35mm Anamorphic / 缓慢仰拍前推 / 街道纵深 | 战后升阳本土雨夜繁华街区：高耸的冷白与氧化暗红 LED 建筑巨幕循环播放极简暗红几何圆盘与陡峭向上攀升的暗红军工工业曲线（**绝对无文字、无赛博霓虹**），渲染“我们没有输”的宏大宣发氛围 → 湿滑沥青街头，密密麻麻打着黑伞的行人沉默匆匆走过 → 冷白与暗红光倒映在冰冷雨洼 | Hard Cut 切至极远盘山公路 `G19`。资产：`ENV_HOMEFRONT_STREET` |
| **`G19`** | S08b | `1:31–1:35` (4s) | `PURE_ACTION_SFX` | EWS High-Angle / 50mm Anamorphic / 远距离高空俯拍固定 / 绝对克制留白 | 暴雨深夜滨海盘山公路，湿滑发卡弯一片死寂 → 一辆孤独的深色民用轿车在弯道猛然失控打滑，刺白双远光灯扫过雨雾撞断护栏，无声翻转坠入漆黑浓雾的悬崖深渊（**零车内特写、零血腥**） → 悬崖护栏缺口只余雨雾与渐灭的暗红尾灯微光 | Sound Bridge 轮胎尖啸骤停，切入雨洼近距静默 `G20`。资产：`VEH_CIVILIAN_SEDAN`, `ENV_COASTAL_HIGHWAY_NIGHT` |
| **`G20`** | S08c | `1:35–1:40` (5s) | **`DIEGETIC_RADIO_SFX`**（`L11`，零人脸，广播环境底噪） | ECU Ground-Level / 85mm Anamorphic / 极微固定 / 俯贴路面 | 倾盆暴雨敲打漆黑公路积水，一副镜片碎裂的极细钛灰金属框眼镜半浸在水洼中 → 剧烈泛涟漪的水面倒映着画外渐近渐远的冰冷红尾灯与蓝红警戒微光，伴随冷漠失真的日语新闻事故广播底噪 → 一滴重雨砸落镜片裂纹中心 | L-Cut 广播尾音消融进无尘室空调低鸣，切入 `G21`。资产：`PRP_GLASSES_BROKEN`, `ENV_COASTAL_HIGHWAY_NIGHT` |
| **`G21`** | S09a | `1:40–1:45` (5s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L12`） | MCU-MS / 50mm Anamorphic / 极缓慢前推 / 隔冷玻璃向内凝望 | 军服湿透滴水的青年凛（无太阳穴传感器）僵立在冰冷无尘室观察玻璃外，凝望室内已彻底清空并斜贴哑光纸质保密白封条（极细暗红双边线与中央模糊红印，零文字、零黄黑胶带）的悠的工位 → 前景下方，她泛白湿冷的右手死死攥紧挂着细黑绳的琥珀废晶圆护符；面部苍白静止、全程闭口零说话 → 玻璃上的雨滴像无声泪痕滑落 | Hard Cut 切入隔壁产线冷酷运转 `G22`。资产：`CHR_RIN_YOUNG`, `PRP_LAB_SEAL`, `PRP_WAFER_CHARM`, `ENV_NANOFAB_COLD` |
| **`G22`** | S09b | `1:45–1:49` (4s) | `PURE_ACTION_SFX`（后期叠加 `L12` 后半句） | MS / 35mm Anamorphic / 精准匀速机械横移 / 水平流水线轴 | 紧邻被封工位的神崎家冷白无尘室核心产线：一排排高精度机械臂以毫厘不差的节拍持续抓取、落位封装纳米芯片 → 蓝白冷光冰冷反射在金属导轨上，整条战争工业产线连一毫秒都未曾停歇 → 冰冷机械节律推进至极点 | Hard Cut 切入西区数据与融合舱 `G23`。资产：`ENV_NANOFAB_COLD`, `PRP_NANO_CHIP_IMPLANT` |
| **`G23`** | S10a | `1:49–1:53` (4s) | `VO_SILENT_FACE`（严格闭口零唇动，后期叠 `L13`） | High-Angle CU / 50mm Anamorphic / 垂直俯拍匀速缓慢下压 / 对称居中 | 冷白无菌融合舱内，凛静静平躺于深灰钛合金固定椅上（**尚未植入芯片，无发光传感器**），身旁曲面玻璃终端浮现残缺断裂的西区发光拓扑与神经波形数据流（**无任何可读文字，严守升阳仅得西区残缺数据红线**） → 光流掠过她睁大而毫无退缩的双眼，她闭口沉静迎向冷白手术环灯 → 镜头下压逼近太阳穴接口 | Hard Cut 切至极微距芯片植入 `G24`。资产：`CHR_RIN_YOUNG`, `CHR_RIN_ACTIVE`, `PRP_WEST_DATA_TERMINAL`, `ENV_FUSION_CHAMBER` |
| **`G24`** | S10b | `1:53–1:58` (4s 视频 + **1s 后期全黑静音心跳**) | `PURE_ACTION_SFX` | ECU Macro / 100mm Macro Anamorphic / 固定极稳 | 精密微创机械钢针夹持一枚流转 589nm 金琥珀微光的瓷白/石墨封装纳米 AI 算力芯片逼近凛右侧太阳穴微接口 → `0.0–3.0s` 芯片精准垂直下压，在 `3.0s` 发出清脆刺骨的金属微锁扣声，发丝般细的琥珀光脉瞬间亮起 → `3.0–4.0s` 画面稳定定格，于 `4.0s` 硬切入 **`1.0s` 全黑绝对静音（仅一声沉重低频心跳）** | 全片最剧烈的静动落差：1s 黑场心跳后瞬间炸出 2038 夜海轰鸣 `G25`。资产：`PRP_NANO_CHIP_IMPLANT`, `ENV_FUSION_CHAMBER`, `CHR_RIN_ACTIVE` |

---

### 第四幕｜2038 幽灵：人的意志压住机器（`1:58–2:27`，29s，5 镜：`G25`–`G29`）

| 镜号 | 场次 | 时段 / 时长 | 音频硬控模式 | 景别 / 焦段 / 运镜 / 轴线 | 起始态 → 单一主动作 → 结束态 | 剪辑衔接与资产绑定 |
| --- | --- | --- | --- | --- | --- | --- |
| **`G25`** | S11 | `1:58–2:04` (6s) | `PURE_ACTION_SFX`（后期叠加 `L14`） | MS-to-WS / 35mm Anamorphic / 贴海高速低位前跟 / 载具由左向右斜切 | 2038 暴雨午夜太平洋（与 S03 首尾呼应）：三艘瓷白分段装甲、暗红纵脊的升阳赤鳍水翼突击艇在电闪雷鸣中高速切浪，白色水翼高抬劈开黑浪墙，在夜幕掩护下直插远方敌舰编队暗黑侧翼 → 巨浪白沫掠过镜头，压迫感拉满 | Hard Cut 切至观察哨战术海图 `G26`。资产：`VEH_CRIMSON_FIN`, `ENV_STORM_SEA_2038`, `VEH_ALLIED_DESTROYER` |
| **`G26`** | S12 | `2:04–2:10` (6s，含 `0.4s` 后期暖色闪回嵌帧) | `PURE_ACTION_SFX`（后期叠 `L15`） | High-Angle MCU / 50mm Anamorphic / 缓慢前推俯视战术桌 / 对称构图 | 幽暗观察哨战术玻璃海图上，一条冰冷刺目的**猩红正面强攻矢量线**正机械地刺向密集敌阵（**纯粹几何航线，零文字**） → `2.0–2.4s` **后期插入 0.4s 极速暖色记忆闪回**（复用 `G08` 琥珀贴手 + `G10` 废晶圆 + `G11` 悠眼神各 3–4 帧） → `2.4–6.0s` 凛戴手套的手指冷静按上玻璃台面，太阳穴 589nm 琥珀光映在桌面，猩红强攻线应声折断瓦解，重绘为一道优雅发光的**暖琥珀色侧翼迂回与安全撤退航线** | Hard Cut 紧接现役凛下达无线电军令 `G27`。资产：`PRP_WEST_DATA_TERMINAL`, `ENV_OBS_POST_2038`, `CHR_RIN_ACTIVE` |
| **`G27`** | S13a | `2:10–2:15` (5s) | **`NATIVE_SYNC_DIALOGUE` #4**（`L16`，单人发声，禁用 BGM） | Tight MCU / 85mm Anamorphic / 极稳缓慢微推 3% / 凛在画右微朝画左 | 2038 观察哨内，32 岁现役凛身着石墨灰轻型侦察甲与暗色斗篷，冷月光映左颊、太阳穴 589nm 琥珀光与暖边光映右颊，戴手套指尖轻触耳麦 → `0.8–3.6s` 她目光沉静锁向画左远方，以毫不激昂却绝对笃定的嗓音下达原生日语无线电军令 `「側面を開け。退路を確保しろ。」` → `3.6–5.0s` 闭口微呼气，绝对掌控全场 | Sound Cut 无线电静电尾音瞬间切入鱼雷急转齐射 `G28`。资产：`CHR_RIN_ACTIVE`, `ENV_OBS_POST_2038` |
| **`G28`** | S13b | `2:15–2:21` (6s) | `PURE_ACTION_SFX` | WS / 35mm Anamorphic / 低位高速海面跟拍 / 突击艇向右急压弯 | 暴雨夜海中，领航赤鳍突击艇猛然大倾角压弯贴浪漂移，左右发射管连续射出两枚带白色气蚀航迹的实体重型鱼雷 → 鱼雷破浪疾驰，精准轰中远方敌方驱逐舰毫无防备的侧翼水线，橘白火柱冲天而起 → 冲击波与水花横扫黑海 | Hard Cut 切至高空俯拍全员抽身 `G29`。资产：`VEH_CRIMSON_FIN`, `VEH_ALLIED_DESTROYER`, `ENV_STORM_SEA_2038` |
| **`G29`** | S13c | `2:21–2:27` (6s) | `PURE_ACTION_SFX`（后期叠加 `L17`） | Elevated WS / 35mm Anamorphic / 高空缓慢拉远俯视 / 舰队由左向右撤入海雾 | 画左后景，被击燃的敌舰侧翼冒起滚滚橘光黑烟；画幅中央，三艘毫发无损的赤鳍突击艇划出三道优雅平行的白色弧形航迹 → 整支编队借着翻涌的银蓝太平洋夜雾全员抽身，无声没入迷雾深处，一舰未损 | 交响渐退留风海余韵，慢叠化/温柔硬切至 `G30` 观察哨沉静回望。资产：`VEH_CRIMSON_FIN`, `VEH_ALLIED_DESTROYER`, `ENV_STORM_SEA_2038` |

---

### 尾声与十年彩蛋（`2:27–2:47`，20s，3 镜：`G30`–`G32` + 1s 黑场 + 3s 落版）

| 镜号 | 场次 | 时段 / 时长 | 音频硬控模式 | 景别 / 焦段 / 运镜 / 轴线 | 起始态 → 单一主动作 → 结束态 | 剪辑衔接与资产绑定 |
| --- | --- | --- | --- | --- | --- | --- |
| **`G30`** | S14 | `2:27–2:33` (6s，**复用仓库成品视频**) | `VO_SILENT_FACE`（成品静默人像，后期叠加 `L18` + 主标题） | MCU Waist-Up / Locked Tripod / 人物位于右偏中 x=63%，左侧 38% 负空间 | **直接复用 `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/motion.mp4`**（截取 `0.0–5.5s` + `0.5s` 淡黑）：冷月光与暖琥珀边光下，32 岁现役凛在观察哨微转 3–5° 望向侧翼后沉静回正，发梢与披风轻拂 → 左侧 38% 暗色负空间后期无损浮现主标题：**`幽灵 GHOST`** / **`神崎凛 KANZAKI RIN`** | 淡黑入 **`1.0s` 全黑留白停顿（`2:33–2:34`）**，暴雨声化作十年后平缓细雨。资产：`CHR_RIN_ACTIVE`, `ENV_OBS_POST_2038` |
| **`G31`** | S15a | `2:34–2:39` (5s) | `PURE_ACTION_SFX` | ECU-to-MCU / 85mm Anamorphic / 极缓微微上摇 / 阴雨柔和自然光 | **十年后（~2048）阴雨海边长廊**：48 岁资深凛戴着磨损战术手套的双手轻缓摩挲那块已被十年磨得温润起划痕的圆润琥珀废晶圆挂坠 → 她极轻柔地将挂坠与磨损细黑绳收进深灰高领衣襟之内 → 掌心轻轻拍抚衣领 | 温柔硬切至侧脸望海全景 `G32`。资产：`CHR_RIN_VETERAN`, `PRP_WAFER_WORN`, `ENV_VETERAN_GALLERY_2048` |
| **`G32`** | S15b | `2:39–2:44` (5s) | `VO_SILENT_FACE`（严格闭口零唇动，全片最后呼吸） | MCU-to-MS Profile / 50mm Anamorphic / 极缓缓慢拉远 8% / 面向画右无尽雾海 | 阴雨铅灰海边长廊，鬓角与短发已染霜银的 48 岁资深凛静静凭栏，海风吹起她银黑交织的发梢与旧披风 → 她安详沉静地望向无尽苍茫的太平洋雾海，全程闭口零嘴动，眼底既有沧桑也有不可动摇的平静 → 画面于 `2:44` 温柔淡黑，接入 **`3.0s` 后期片尾落版（`2:44–2:47`）**：`弈核 AI / REMIX-AI · https://ra3-remix.com/` | 全片终，大提琴单音余韵与海潮雨声自然淡出。资产：`CHR_RIN_VETERAN`, `ENV_VETERAN_GALLERY_2048` |

---

## 六、Flow `Omni 1.2 Flash` 积分预算与工时评估

依据本项目前作 `production/hammer-cut-v1/project/v3-video-prompts.json` 已验证的 `Omni 1.2 Flash`（`720p`, `16:9`）计费基线（实测基础消耗 **`3 积分 / 秒`**，单镜安全上限 `max_credits = duration × 3 + 3`）：

| 幕次 | 镜号范围 | 总镜数 | Flow 新生成镜数 | Flow 新生成秒数 | 基础估算积分（3 cr/s） | 上限封顶积分（`max_credits` 和） |
| --- | --- | :---: | :---: | :---: | :---: | :---: |
| 第一幕：精密的温室 | `G01`–`G06` | 6 | 6 | 32s | 96 | 114 |
| 第二幕：唯一的暖色与背离 | `G07`–`G14` | 8 | 8 | 42s | 126 | 150 |
| 第三幕：浮岛炼狱与雨夜抹除 | `G15`–`G24` | 10 | 10 | 43s（+1s 后期黑场） | 129 | 159 |
| 第四幕：2038 幽灵 | `G25`–`G29` | 5 | 5 | 29s | 87 | 102 |
| 尾声与十年彩蛋 | `G30`–`G32` | 3 | 2（`G30` 复用 0 积分） | 10s（+6s 复用 +1s 黑 +3s 落版） | 30 | 36 |
| **合计** | **`G01`–`G32`** | **32 镜** | **31 镜** | **156s 生成 / 167s（02:47）成片** | **468 积分** | **561 积分** |

- **建议实际预留总积分**：**`680–760 积分`**（在 468 基础积分上，为 4 镜 `NATIVE_SYNC_DIALOGUE` 口型精选预留 2–3 次抽卡余量，为 `G15`/`G25`/`G28` 三镜大场面海战预留 1–2 次物理抽卡余量）。
- **Nano Banana 首帧关键帧**：共需生成 **31 张** `16:9` 电影首帧（`G30` 直接复用 `motion.mp4` 无需生图），建议全部开启对应 `CHR_*`/`PRP_*`/`VEH_*`/`ENV_*` 定妆锚点参考图输入以确保跨年龄与信物 100% 连续。
