# 《幽灵 / GHOST：神崎凛》叙事电影预告片 — 前期资产圣经与定妆锁控规范（Asset Bible v1.0）

- **项目代号**：`ghost-cut-v1`（升阳指挥官「神崎凛 / 幽灵（GHOST）」2分47秒 / 167秒叙事电影预告片）
- **世界观基线**：[story-bible.md](file:///Users/kelovp/Work/tacticore-stroy/docs/story-bible.md) v0.9（严守所有既定红线）
- **视觉美学基线**：35mm/65mm 写实电影实拍胶片质感（《攻壳机动队》工业肌理 × 《新·哥斯拉》冷峻写实构图 × 《奥本海默》克制暗部光比与细腻胶片颗粒）；冷峻日式工业军武（白瓷 / 石墨 / 暗红 / 589nm 琥珀微光）。**严禁二次元、动漫渲染、赛博霓虹、夸张武士甲、血腥器官或超自然隐身特效。**
- **配音与后期规范**：全日语克制对白 + 中英双语字幕（后期合成）。**全片所有 AI 生图阶段严禁生成可读小字、假汉字/假名、UI 乱码、虚构徽标或水印。**

---

## 一、全片视觉母题与跨镜头锁控红线

### 1. 世界观不可逾越红线（来自 Story Bible v0.9）
1. **神崎家族定位红线**：神崎家族的核心贡献是「纳米芯片制程突破」与精密军工制造，推动升阳以更小体积、同等能耗获得几十倍算力跃升。**严禁**将神崎家族描绘成儿童实验或生物科技子公司人体实验的主谋；神崎老宅与纳米工厂体现的是「冰冷精密的资本与军工秩序机器」，而非邪恶生物实验室。
2. **神崎凛人物红线**：神崎凛（Kanzaki Rin）原本就是杰出的升阳人类职业军官，参加过 2035 年「2.0 浮岛之战」，在 2035–2038 年间完成 AI 算力芯片融合体改造，以坚定的人类意志约束自主 AI、由 AI 辅助侧翼侦察与进退判断。**严禁**将她表现为实验儿童长大、改造兵器或拥有隐身/瞬移/读心等超能力。
3. **升阳工业设计语言红线**：所有升阳军备、建筑与芯片装置遵循「瓷白分段外壳 + 哑光石墨结构件 + 克制暗红纵脊/边线 + 极克制琥珀工作灯」的现代日式精密工程语言。**严禁**鬼面装饰、巨型武士头盔、浮夸光束或纳米变形魔法。
4. **融合与暗杀克制留白红线**：
   - S08 暗杀蒙太奇严禁暴力枪战、血浆或追车爆炸大场面，仅以「本土巨幕军工曲线 ↔ 暴雨盘山公路车灯失控偏转坠崖 ↔ 柏油水洼碎裂细金属框眼镜倒映红尾灯」的极简蒙太奇留白完成叙事。
   - S10 融合舱严禁血腥脑部穿刺、裸露器官或绿色营养液槽，仅以「冷白临床级陶瓷融合舱 + 神崎家精密封装芯片滑入接口清脆锁死」表达冰冷的制度化改造。

### 2. 全片四色视觉情感谱系（Color Script Lock）
| 色彩通道 | 色温 / HEX 锚点 | 叙事语义 | 核心对应资产与场次 |
| :--- | :--- | :--- | :--- |
| **冷青灰 / 雨夜墨黑** | `5800K–7000K` (`#1C232B` / `#4D5B69`) | 温室秩序、暴雨海战、冷血机器、失去温度的世界 | `ENV_KANZAKI_MANOR_EAVES`, `ENV_NANOFAB_COLD`, `ENV_FLOATING_SEA_2035`, `ENV_STORM_SEA_2038`, `ENV_VETERAN_GALLERY_2048` |
| **精密瓷白 / 石墨** | `5200K` (`#E6E7E4` / `#2B2E33`) | 升阳工业美学、芯片制程、制度化的军事与临床精密 | `VEH_CRIMSON_FIN`, `VEH_EMPIRE_RECON_BOAT`, `ENV_FUSION_CHAMBER`, `PRP_NANO_CHIP_IMPLANT`, `PRP_LAB_SEAL` |
| **克制暗红** | 氧化暗红 (`#7A1E22` / `#9E252A`) | 军工利润、强攻死线、升阳武备脊线、雨夜尾灯与危险警示 | `VEH_CRIMSON_FIN`, `ENV_HOMEFRONT_STREET`, `PRP_GLASSES_BROKEN`, `PRP_WEST_DATA_TERMINAL`（强攻红线） |
| **589nm 琥珀微光（唯一暖色）** | `2400K–2800K` (`#D88A28` / `#F2B44B`) | **全片灵魂母题**：人的温度、悠的记忆、意志压住机器、留有退路的战术理性 | `ENV_NANOFAB_AMBER`, `PRP_WAFER_RAW` → `PRP_WAFER_CHARM` → `PRP_WAFER_WORN`, `ENV_COASTAL_SEAWALL`, `CHR_RIN_ACTIVE`（太阳穴传感器）, `PRP_WEST_DATA_TERMINAL`（琥珀迂回撤退线） |

### 3. 镜头与摄影机统一基准
- **画幅**：正片与场景/道具/载具设定图统一 `16:9`（2.39:1 构图安全区留白，上下预留中英文字幕与裁切安全边）；人物定妆三视图统一 `3:2` 横版三联正交图（正面 / 左侧面 / 背面）。
- **焦段倾向**：人物与情感戏多用 `50mm / 85mm` 浅景深定焦（压迫感与眼神细节）；工厂/长廊/海战多用 `28mm / 35mm` 变形宽银幕质感镜头；道具与芯片锁死采用 `100mm Macro` 极浅景深微距。

---

## 二、完整资产总览表（Shared Asset ID Contract）

共登记 **34 项规范资产**（完整覆盖 33 个合约主 ID + 1 个明确授权的衍生常服定妆 ID `CHR_RIN_YOUNG_CIVILIAN`）：
- **直接复用 (`REUSE_EXISTING`)**：**10 项**（磁盘真实路径已 100% 核验通过）
- **基于现有参考衍生 (`DERIVED_FROM_EXISTING`)**：**6 项**（对应 6 条生图任务）
- **全新制作 (`NEW_ASSET_REQUIRED`)**：**18 项**（其中 `CHR_YU_ENGINEER` 拆分为洁净服与常服 2 张三视图，对应 19 条生图任务）
- **前期资产生成总任务数**：**25 张**（记录于 [asset-generation-prompts.json](file:///Users/kelovp/Work/tacticore-stroy/production/ghost-cut-v1/project/asset-generation-prompts.json)）

| Asset ID | 类别 | 中文名称 | 资产状态 | 优先级 | 关联场次 | 复用参考路径 / 输出文件（均为仓库绝对路径锚定） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHR_RIN_YOUNG` | 人物 | 神崎凛（22岁·青年侦察军官态） | `REUSE_EXISTING` | P0 | S06, S07, S09, S10 | `assets/commanders/ghost/turnarounds/v1/young.png` |
| `CHR_RIN_YOUNG_CIVILIAN` | 人物 | 神崎凛（22岁·宅邸/长堤极简常服态） | `DERIVED_FROM_EXISTING` | P0 | S02, S04, S05, S12 | `production/ghost-cut-v1/assets/chr_rin_young_civilian_turnaround.png` |
| `CHR_RIN_ACTIVE` | 人物 | 神崎凛（32岁·2038现役幽灵融合体） | `REUSE_EXISTING` | P0 | S03, S10, S11, S12, S13, S14 | `assets/commanders/ghost/source.png` 等 4 项 |
| `CHR_RIN_VETERAN` | 人物 | 神崎凛（~48岁·2048银发资深态） | `REUSE_EXISTING` | P0 | S15 | `assets/commanders/ghost/turnarounds/v1/veteran-r2.png` |
| `CHR_YU_ENGINEER` | 人物 | 悠（24–26岁·青年制程工程师，双态定妆） | `NEW_ASSET_REQUIRED` | P0 | S04, S05, S06, S12 | `production/ghost-cut-v1/assets/chr_yu_engineer_cleanroom_turnaround.png` & `production/ghost-cut-v1/assets/chr_yu_engineer_civilian_turnaround.png` |
| `CHR_KANZAKI_ELDERS` | 人物 | 神崎家族长辈群像（背影/侧影） | `NEW_ASSET_REQUIRED` | P2 | S02 | `production/ghost-cut-v1/assets/chr_kanzaki_elders_concept.png` |
| `PRP_WAFER_RAW` | 道具 | 琥珀色废晶圆片（初代切割态） | `NEW_ASSET_REQUIRED` | P0 | S04 | `production/ghost-cut-v1/assets/prp_wafer_raw_macro.png` |
| `PRP_WAFER_CHARM` | 道具 | 琥珀色废晶圆挂坠（打磨穿细黑绳态） | `NEW_ASSET_REQUIRED` | P0 | S05, S09, S12 | `production/ghost-cut-v1/assets/prp_wafer_charm_macro.png` |
| `PRP_WAFER_WORN` | 道具 | 琥珀色废晶圆片（十年包浆磨损态） | `NEW_ASSET_REQUIRED` | P0 | S15 | `production/ghost-cut-v1/assets/prp_wafer_worn_macro.png` |
| `PRP_GLASSES_BROKEN` | 道具 | 悠的碎裂细金属框眼镜（雨夜水洼） | `NEW_ASSET_REQUIRED` | P0 | S08 | `production/ghost-cut-v1/assets/prp_glasses_broken_macro.png` |
| `PRP_PETITION_DOC` | 道具 | 受潮折皱技术/反战联名卷宗 | `NEW_ASSET_REQUIRED` | P2 | S06 | `production/ghost-cut-v1/assets/prp_petition_doc_prop.png` |
| `PRP_NANO_CHIP_IMPLANT` | 道具 | 神崎家封装纳米算力芯片（产线落片/融合锁死） | `DERIVED_FROM_EXISTING` | P0 | S01, S09, S10 | 复用 `X_CHIP_INSERT` + 衍生 `production/ghost-cut-v1/assets/prp_nano_chip_implant_macro.png` |
| `PRP_WEST_DATA_TERMINAL` | 道具 | 2038 战术海图与西区加密数据终端 | `NEW_ASSET_REQUIRED` | P1 | S10, S12 | `production/ghost-cut-v1/assets/prp_west_data_terminal_concept.png` |
| `PRP_LAB_SEAL` | 道具 | 清空无尘室工位与纸质保密白封条 | `NEW_ASSET_REQUIRED` | P2 | S09 | `production/ghost-cut-v1/assets/prp_lab_seal_prop.png` |
| `VEH_CRIMSON_FIN` | 载具 | 升阳·赤鳍突击艇 | `REUSE_EXISTING` | P1 | S03, S11, S13 | `U_CRIMSON-crimson-fin-v1.png`, `d23-crimson-start.png` |
| `VEH_GIGA_AIR` | 载具 | 升阳·超级要塞（空中形态） | `REUSE_EXISTING` | P1 | S07 | `U_GIGA_AIR-giga-air-v2.png`, `d23-ambush-start.png` |
| `VEH_GIGA_SEA` | 载具 | 升阳·超级要塞（海面形态） | `REUSE_EXISTING` | P2 | S06, S07 | `U_GIGA_SEA-giga-sea-v1.png` |
| `VEH_EMPIRE_RECON_BOAT` | 载具 | 2035 升阳侧翼高速侦察艇（甲板视点） | `DERIVED_FROM_EXISTING` | P2 | S05, S07 | `production/ghost-cut-v1/assets/veh_empire_recon_boat_deck.png` |
| `VEH_SOVIET_FLEET` | 载具 | 苏联远东舰队（无畏级与钢铁堡垒海形态） | `REUSE_EXISTING` | P2 | S07 | `D23_DREADNOUGHT-d23-dreadnought.jpg`, `U_IRON_SEA-iron-fortress-sea-v1.png` |
| `VEH_ALLIED_DESTROYER` | 载具 | 盟军突击驱逐舰 | `REUSE_EXISTING` | P2 | S07, S11, S13 | `D23_ASSAULT_DESTROYER_R2-d23-assault-destroyer-r2.jpg` |
| `VEH_CIVILIAN_SEDAN` | 载具 | 升阳本土冷峻深色民用轿车 | `NEW_ASSET_REQUIRED` | P2 | S08 | `production/ghost-cut-v1/assets/veh_civilian_sedan_concept.png` |
| `ENV_KANZAKI_MANOR_EAVES` | 场景 | 神崎老宅深色木檐与青石雨庭 | `NEW_ASSET_REQUIRED` | P1 | S01 | `production/ghost-cut-v1/assets/env_kanzaki_manor_eaves.png` |
| `ENV_KANZAKI_CORRIDOR` | 场景 | 神崎家玻璃长廊（和室长桌 ↔ 滨海工厂雾港） | `NEW_ASSET_REQUIRED` | P1 | S02 | `production/ghost-cut-v1/assets/env_kanzaki_corridor.png` |
| `ENV_NANOFAB_COLD` | 场景 | 神崎纳米无尘室冷白自动化产线 | `REUSE_EXISTING` | P1 | S01, S09 | `BG_NANOFAB-bg-nanofab-v2.png` |
| `ENV_NANOFAB_AMBER` | 场景 | 纳米实验室 589nm 黄光防曝光隔离窗区 | `NEW_ASSET_REQUIRED` | P1 | S04, S09, S12 | `production/ghost-cut-v1/assets/env_nanofab_amber.png` |
| `ENV_COASTAL_SEAWALL` | 场景 | 雨后黄昏滨海混凝土长堤与雾中舰队 | `NEW_ASSET_REQUIRED` | P1 | S05 | `production/ghost-cut-v1/assets/env_coastal_seawall.png` |
| `ENV_MANOR_RAIN_VERANDA` | 场景 | 2035 出征前夜老宅雨廊与远海浮岛探照灯 | `DERIVED_FROM_EXISTING` | P1 | S06 | `production/ghost-cut-v1/assets/env_manor_rain_veranda.png` |
| `ENV_FLOATING_SEA_2035` | 场景 | 2035 浮岛外海 120km 暴雨伏击与钢壁浮礁 | `REUSE_EXISTING` | P1 | S07 | `d23-ambush-start.png`, `REEF_INTACT_START`, `S_REEF` |
| `ENV_HOMEFRONT_STREET` | 场景 | 升阳本土雨夜宣传巨幕街头与雨伞人潮 | `DERIVED_FROM_EXISTING` | P2 | S08 | `production/ghost-cut-v1/assets/env_homefront_street.png` |
| `ENV_COASTAL_HIGHWAY_NIGHT` | 场景 | 暴雨深夜滨海盘山公路与黑海悬崖护栏 | `NEW_ASSET_REQUIRED` | P1 | S08 | `production/ghost-cut-v1/assets/env_coastal_highway_night.png` |
| `ENV_FUSION_CHAMBER` | 场景 | 2035–2038 升阳冷白秘密医疗/融合舱 | `NEW_ASSET_REQUIRED` | P1 | S10 | `production/ghost-cut-v1/assets/env_fusion_chamber.png` |
| `ENV_OBS_POST_2038` | 场景 | 2038 幽灵前沿观察哨（复用+空景建场参考） | `DERIVED_FROM_EXISTING` | P1 | S03, S11, S12, S14 | 复用 `source.png` & `X_GHOST_COMMAND_START` + 衍生 `production/ghost-cut-v1/assets/env_obs_post_2038_empty.png` |
| `ENV_STORM_SEA_2038` | 场景 | 2038 暴雨夜海侧翼怒涛与海雾战区 | `NEW_ASSET_REQUIRED` | P2 | S03, S11, S13 | `production/ghost-cut-v1/assets/env_storm_sea_2038.png` |
| `ENV_VETERAN_GALLERY_2048` | 场景 | 2048 十年后阴雨海边极简日式长廊与太平洋雾海 | `NEW_ASSET_REQUIRED` | P1 | S15 | `production/ghost-cut-v1/assets/env_veteran_gallery_2048.png` |

---

## 三、分资产详细视觉规格与防漂移守则

### A. 人物资产 (`CHR_*`)

#### 1. `CHR_RIN_YOUNG` — 神崎凛（22岁·青年侦察军官态）
- **状态**：`REUSE_EXISTING`（2035 青年军服态直接复用；常服态由 `CHR_RIN_YOUNG_CIVILIAN` 承载）
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/young.png`
- **视觉锁定与双态切换策略**：
  - **人脸与骨骼锁**：清瘦利落的东亚青年女性面庞（22岁），深邃冷静黑眸，纯黑无白发的不对称短波波头（耳侧一缕可被别在耳后，后脑有小段束发），无皱纹、无疤痕、无太阳穴光学传感器（**2035 植入前关键时间锚点**）。
  - **2035 军服态（本资产直用，S06 / S07 / S09）**：升阳早期轻量化侦察军官制式服，炭灰贴身功能内衬 + 较现役版更精简的象牙白/深漆黑护甲片与极克制暗红滚边，无厚重斗篷或高阶徽章，保留实战防水战术靴。
  - **常服态切换（见下方 `CHR_RIN_YOUNG_CIVILIAN`，S02 / S04 / S05）**：在 S06 之前凛尚未正式出征前线，须以深色极简名门常服凸显“温室里的继承人”与“穿军服踏入战争”的视觉断层。
- **防漂移红线**：S02–S09 所有青年凛镜头**绝不可出现**太阳穴琥珀传感器发光模块；S06 为她全片首次身着青年侦察军服出场，与悠的常服形成强烈视觉割裂。

#### 2. `CHR_RIN_YOUNG_CIVILIAN` — 神崎凛（22岁·宅邸/实验室极简常服态）
- **状态**：`DERIVED_FROM_EXISTING`（P0 批次优先生成，3:2 纯净三视图）
- **锁定参考路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/young.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`
- **视觉规格**：
  - 面部、身高比例、不对称深黑短发与 `CHR_RIN_YOUNG` 100% 锁定一致；神情疏离克制，但眼底尚存未经浮岛炼狱的清冽感。
  - **服装**：极简现代日式高端实穿风格——炭黑色细密针织高领修身内搭 + 深石墨灰直筒建筑感羊毛长风衣（立领或微翻领，单排哑光黑陶瓷暗扣，无任何金属繁饰或军徽）+ 剪裁利落的深炭灰长裤 + 低调黑色哑光皮质平底短靴。
  - **细节锚点**：右侧鬓角保留一缕自然垂落的碎短发（为 S05 滨海长堤“悠替她将短发别到耳后”的动作预留物理细节）；左腕可佩戴极简暗钢无字手表，全身零电子植入物。
- **关联场次**：S02（玻璃长廊疏离站立）、S04（黄光室隔窗相望）、S05（滨海长堤黄昏）、S12（0.5秒暖色记忆闪回）。

#### 3. `CHR_RIN_ACTIVE` — 神崎凛（32岁·2038现役幽灵融合体）
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - 主视觉肖像：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`
  - 现役三视图：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/active.png`
  - 动态微表情基准：`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/motion.mp4`
  - 战场指挥首帧参考：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_GHOST_COMMAND_START-x-ghost-command-start.jpg`
- **视觉锁定**：
  - 32岁成熟冷峻侦察指挥官，目光如刃，高领石墨模块化轻甲、象牙白与深漆黑分段装甲配极克制暗红镶边、橄榄炭灰风化不对称侦察斗篷、黑色战术手套。
  - **核心状态切换器**：右太阳穴上方夹扣式微型**琥珀光光学传感器**（绝不遮挡眼睛，不戴面罩/头盔）。S03 钩子与 S12 改绘航线时，该传感器发出克制、稳定、温暖而不刺眼的 589nm 琥珀微光，成为“人类意志压制机器冷红算力”的视觉图腾。
- **关联场次**：S03, S10（局部特写）, S11, S12, S13, S14。

#### 4. `CHR_RIN_VETERAN` — 神崎凛（~48岁·2048银发资深态）
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/veteran-r2.png`
- **视觉锁定**：
  - 严格继承 `veteran-r2.png` 的同一骨骼面容与不对称短发剪影，但自然步入 48 岁：鬓角与发梢明显掺入银白发丝，眼角与法令纹沉静刻画岁月风霜；身姿依然挺拔克制，无新增面部伤疤或外露义体。
  - 穿着历经长期服役、接缝有细微修补痕迹、装甲边缘磨出自然金属包浆的深炭灰/旧象牙白侦察常服与**磨损明显的深灰战术手套**（S15 特写掌心摩挲 `PRP_WAFER_WORN`）。
- **防漂移红线**：不得画成虚弱老人，也不得偏离 `veteran-r2.png` 的五官结构。

#### 5. `CHR_YU_ENGINEER` — 悠（Yu，24–26岁·寒门青年纳米制程工程师）
- **状态**：`NEW_ASSET_REQUIRED`（P0 批次优先生成，包含 `cleanroom` 洁净服态与 `civilian` 常服态 2 张 3:2 纯净三视图）
- **视觉规格**：
  - **核心面部与体型锁（双态必须 100% 同一人）**：24–26 岁东亚青年男性，身高约 177cm，体型清瘦但不孱弱，长年实验室工作带来的克制书卷气与工程技术人员特有的笃定眼神。略带自然蓬松的深黑短发（微遮额角，整洁不油腻），干净下颌线，极淡的熬夜眼影。
  - **核心跨镜道具锚点**：佩戴一副**极细钛灰色金属边框、圆角矩形轻薄眼镜**（镜框线条纤细精准，鼻托清晰）——该眼镜将直接对应 S08 柏油水洼里的 `PRP_GLASSES_BROKEN`。
  - **形态一：`cleanroom` 无尘室防静电服态（S04 / S12 闪回）**：哑光浅冷灰白一体式防静电连体洁净服（衣襟与袖口带极细石墨灰防静电导电格纹与密封魔术贴，右胸口仅有极简深灰插袋与工卡挂扣，**严禁印任何字或条码**），洁净软帽收束后发但露出前额与完整五官，防静电白色长筒鞋套，双手佩戴浅灰/乳白贴合无尘丁腈手套。面罩呈下拉挂在颈前或无遮挡状态，确保眼神与微笑完全清晰可读。
  - **形态二：`civilian` 滨海长堤/雨夜廊下常服态（S05 / S06）**：略显朴素但干净整洁的深炭灰防风棉质中长风衣（衣领自然立起，有轻微穿着褶皱，体现寒门工程师而非豪门贵公子的质感）+ 内搭水洗冷灰白棉质立领/翻领衬衫 + 深灰实用长裤 + 磨损感自然的深棕灰系带皮面短靴。
- **防漂移红线**：严禁画成浮夸帅哥偶像、日漫美少年或邋遢科学家；必须保持真实电影感东亚青年工程师肌理，细金属框眼镜在所有出场中不得更换款式。

#### 6. `CHR_KANZAKI_ELDERS` — 神崎家族长辈群像
- **状态**：`NEW_ASSET_REQUIRED`（P2 批次，16:9 气氛与造型设定图）
- **视觉规格**：3–4 位 60–75 岁神崎家族核心长辈。以中远景低机位或隔玻璃长廊透视呈现：居中年长者身着深靛黑/暗墨色极简传统和服（哑光丝麻质地，无华丽金绣），两侧长辈身着剪裁森严的炭黑三件套深色西装与银灰头发。姿态端坐或静立如雕像，仅露背影、四分之三背侧影与放在木桌上的苍老手掌。
- **防漂移红线**：**严禁特写正脸或脸谱化奸邪表情**，所有压迫感完全来自体态秩序、深暗色调与和室空间的几何冷峻感。

---

### B. 核心道具资产 (`PRP_*`)

> **琥珀废晶圆三阶段链式锁控规范（全片最重要信物）**
> `PRP_WAFER_RAW`（S04）→ `PRP_WAFER_CHARM`（S05/S09/S12）→ `PRP_WAFER_WORN`（S15）必须是**同一块物理实体历经十余年岁月演变的三个阶段**。
> - **统一尺寸与形状**：长约 `38 mm`、宽约 `26 mm`、厚约 `1.2 mm` 的不规则五边切角硅晶圆测试废片（一侧保留原晶圆弧边，其余四边为工业金刚石划片机切出的直线折角）。
> - **统一光学材质**：半透明高纯碳化硅/光刻涂胶基片，表面蚀刻有极精密的微米级正方形阵列电路光栅，在侧逆光下折射出独一无二的 **589nm 深琥珀金与细微虹彩光纹**。

#### 7. `PRP_WAFER_RAW` — 初代切割琥珀废晶圆片
- **状态**：`NEW_ASSET_REQUIRED`（P0 优先生成，16:9 微距设定图）
- **视觉规格**：刚从纳米光刻测试晶圆切割下来的报废试片，切割棱角锋利冷硬，边缘略带微小的硅晶崩口，表面极度洁净如镜，在 589nm 琥珀黄光下折射出锋利清晰的微米网格电路纹理。置于无尘丁腈手套指尖或深色防静电垫上拍摄微距。
- **关联场次**：S04（悠在黄光室里举起它，对窗外凛微笑）。

#### 8. `PRP_WAFER_CHARM` — 手工打磨穿黑绳琥珀废晶圆挂坠
- **状态**：`NEW_ASSET_REQUIRED`（P0，链式继承 `PRP_WAFER_RAW`，16:9 微距设定图）
- **视觉规格**：与 `PRP_WAFER_RAW` 完全同形状、同微米光栅图案，但**四处锋利切角已被手工砂纸仔细磨出柔和圆润的倒角**（边缘呈半透明磨砂质感），顶部靠边缘处钻有一个极小的精密圆孔（直径 ~2mm），穿过一根质地朴素、直径约 1.5mm 的**哑光黑色细编织蜡绳**（打着极简结实的平结）。
- **关联场次**：S05（悠递入凛掌心）、S09（凛在被清空的工位前死死攥紧）、S12（记忆闪回）。

#### 9. `PRP_WAFER_WORN` — 十年后包浆磨圆琥珀废晶圆片
- **状态**：`NEW_ASSET_REQUIRED`（P0，链式继承 `PRP_WAFER_CHARM`，16:9 微距设定图）
- **视觉规格**：历经 2035–2048 十余年贴身摩挲的同一枚挂坠。所有边缘与棱角已彻底磨圆呈温润卵石状包浆，表面微米电路纹略显朦胧并布满细密真实的使用微划痕，黑色编织绳明显泛灰起毛磨损。静卧于磨损的深炭灰战术手套掌心中，在阴雨灰白天光下依然从核心透出一抹微弱却不灭的琥珀暖光。
- **关联场次**：S15（十年后彩蛋压轴特写）。

#### 10. `PRP_GLASSES_BROKEN` — 碎裂细金属框眼镜（雨夜水洼）
- **状态**：`NEW_ASSET_REQUIRED`（P0，链式对齐 `CHR_YU_ENGINEER` 眼镜款式，16:9 低角度微距）
- **视觉规格**：悠佩戴的同款极细钛灰金属边框圆角矩形眼镜。半截坠落在粗粝湿黑的暴雨柏油路面浅水洼中：左镜片呈放射状蛛网碎裂但未完全脱落，右镜腿在铰链处折断扭曲，几滴急雨正砸在水洼表面激起细微涟漪。湿润柏油与碎裂镜片表面冷峻地倒映出远方失焦的暗红色汽车尾灯光晕。**绝对无任何血迹、碎肉或残肢。**
- **关联场次**：S08（暗杀蒙太奇情感重锤定格）。

#### 11. `PRP_PETITION_DOC` — 受潮折皱技术/反战联名卷宗
- **状态**：`NEW_ASSET_REQUIRED`（P2，16:9 道具特写设定）
- **视觉规格**：一叠约 10–15 页的厚实米灰色公文打印纸，左上角以哑光黑金属长尾夹或重型订书针固定；纸张因被紧紧攥在手心并沾染雨雾，边角明显起皱、浸湿发深、留下深重握痕。纸面仅呈现极淡、完全失焦不可辨的印刷灰度横行区块与底端一排模糊的暗色印记，**严禁生成任何可读文字、伪日文/英文乱码或具体徽章**。
- **关联场次**：S06（雨廊对峙时悠死死攥在手中）。

#### 12. `PRP_NANO_CHIP_IMPLANT` — 神崎家封装纳米算力芯片与融合接口
- **状态**：`DERIVED_FROM_EXISTING`（P0，复用基础芯片视觉并衍生 S10 接口锁死特写）
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_CHIP_INSERT-x-chip-insert.jpg`
- **衍生视觉规格（S10 锁死微距）**：尺度约 `18mm × 14mm × 2.5mm` 的极精密军工芯片模块——哑光瓷白氮化铝陶瓷封装外壳、石墨黑防电磁屏蔽微棱边、底端一排镜面琥珀金纳米级精密触点，由冷白机械微夹具平稳推入融合舱精密银灰插槽中，发出机械卡榫到位锁死的冷冽高光。与 S01 无尘室夹爪落芯片形成精准视觉匹配剪辑。**无任何编号字母、品牌标志或血腥神经线。**
- **关联场次**：S01（产线夹爪落片）, S09（产线冷酷运转）, S10（芯片滑入接口清脆锁死）。

#### 13. `PRP_WEST_DATA_TERMINAL` — 2038 战术海图与西区加密数据终端
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 屏幕与机身设定）
- **视觉规格**：军用级厚重石墨黑铝合金外壳嵌入式/便携式战术海图台（略带雨水渍与操作磨损），屏幕表面呈低反射哑光磨砂深墨蓝黑底色。画面仅由极简、锐利的纯几何等深线、岛礁轮廓线与航迹弧线构成：**一条冰冷刺眼的暗红色直线强攻箭头正从左侧中段被截断消散，取而代之的是一条沉稳克制的 589nm 琥珀色细实线，沿岛礁阴影外侧划出精准的侧翼包抄弧线并延伸出清晰的撤退脱离线**。
- **防漂移红线**：**严禁任何文字标签、经纬度数字、乱码按钮、科幻全息浮空投影或游戏式花哨 HUD**，画面纯靠几何航线与冷红/琥珀色彩对比叙事。
- **关联场次**：S10（西区残缺数据流）, S12（强攻红线抹断改绘琥珀撤退线）。

#### 14. `PRP_LAB_SEAL` — 清空工位与纸质保密白封条
- **状态**：`NEW_ASSET_REQUIRED`（P2，16:9 场景道具特写）
- **视觉规格**：无尘室不锈钢/防静电灰金属工作台面已被彻底清空，只留下原晶圆托盘曾经摆放的极淡灰尘/划痕印迹；一条宽约 5cm 的哑光厚质白色纸封条自台面斜向紧贴并跨过下方工具柜抽屉接缝。白封条上仅印有极简的细暗红双边线与中央一枚模糊不可读的圆形暗红印鉴轮廓，**严禁生成任何伪汉字、英文字母或编号**。冷青白顶光映照下显得冰冷刺骨。
- **关联场次**：S09（凛湿透军服归来，人去楼空）。

---

### C. 载具与单位资产 (`VEH_*`)

#### 15. `VEH_CRIMSON_FIN` — 升阳·赤鳍突击艇
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - 概念设定主参考：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_CRIMSON-crimson-fin-v1.png`
  - 海战实拍首帧参考：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-crimson-start.png`
- **视觉锁定**：单尖艏纺锤艇体、瓷白分段装甲壳、哑光黑艇腹、贯穿艇背的克制暗红纵脊、中后部一对下折黑色机械支臂与白色水翼刀片（带小型红色端板贴水切浪）、两侧平齐狭长鱼雷发射舱（发射实体鱼雷而非光束）。严禁飞行变形或鬼面造型。
- **关联场次**：S03, S11, S13。

#### 16. `VEH_GIGA_AIR` — 升阳·超级要塞（空中形态）
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_AIR-giga-air-v2.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-ambush-start.png`
- **关联场次**：S07（2035 浮岛外海暴雨云层下的超远距离压制剪影）。

#### 17. `VEH_GIGA_SEA` — 升阳·超级要塞（海面形态）
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_SEA-giga-sea-v1.png`
- **关联场次**：S06（远海阅兵剪影参考）, S07（浮岛混战海面重型压迫背景）。

#### 18. `VEH_EMPIRE_RECON_BOAT` — 2035 升阳侧翼高速侦察艇（甲板视点参考）
- **状态**：`DERIVED_FROM_EXISTING`（P2，16:9 载具甲板环境设定）
- **继承参考路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/R_RAZOR-razor-cruiser.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_CRIMSON-crimson-fin-v1.png`
- **视觉规格**：青年凛在 S07 浮岛外海 120km 战役中的立足甲板。沿用薙刀巡洋舰与赤鳍突击艇的白瓷/石墨/暗红精密工业设计语言：低矮向舰艏收窄的切角瓷白装甲防浪护舷、湿滑深石墨防滑金属格栅甲板、带暗红细线的低矮观测护栏与防水导航微灯、两侧被暴雨与巨浪打湿的雷达整流罩。镜头自半露天观察甲板向舰艏前下方望去，直面漆黑暴风海面与远方炮火。
- **关联场次**：S07。

#### 19. `VEH_SOVIET_FLEET` — 苏联远东舰队（无畏级与钢铁堡垒海形态）
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DREADNOUGHT-d23-dreadnought.jpg`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_IRON_SEA-iron-fortress-sea-v1.png`
- **关联场次**：S07（在 120km 伏击圈遭超远打击、海上缺乏防空而起火受损的苏军舰队中远景）。

#### 20. `VEH_ALLIED_DESTROYER` — 盟军突击驱逐舰
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_ASSAULT_DESTROYER_R2-d23-assault-destroyer-r2.jpg`
- **关联场次**：S07（避战转向的盟军舰影）, S11 / S13（2038 夜海被赤鳍突击艇侧翼鱼雷击燃的目标敌舰）。

#### 21. `VEH_CIVILIAN_SEDAN` — 升阳本土冷峻深色民用轿车
- **状态**：`NEW_ASSET_REQUIRED`（P2，16:9 载具设定图）
- **视觉规格**：2030s 近未来写实日式本土四门行政/民用轿车，灵感取自冷峻现代日系极简工业设计。哑光/半光深炭黑色（近似湿石板黑）利落低风阻车身、干净锐利的几何折线、无浮夸扰流板与赛博灯带。仅具备两盏冷白色窄条 LED 远光灯与一对克制深红色贯穿式窄尾灯。**无车牌文字、无厂商徽标**。
- **关联场次**：S08（暴雨盘山公路被逼停/失控偏转坠崖，远光灯切开雨雾）。

---

### D. 环境与场景资产 (`ENV_*`)

#### 22. `ENV_KANZAKI_MANOR_EAVES` — 神崎老宅深色木檐与青石雨庭
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 场景建场图）
- **视觉规格**：阴沉微冷的传统升阳豪门老宅庭院一角。深炭化雪松木宽大挑檐与整齐深灰陶瓷瓦片，一串细密而极具节奏感的雨水从瓦当末端垂直滴落（为 S01 匹配剪辑无尘室夹爪落芯片提供精准居中构图轴线）；下方是湿润泛着冷青微光的深色青石庭院铺装与一小片平静水洼，远景是修剪得近乎刻板的雨中枯山水与黑松剪影。整体低饱和冷青灰（`6200K`），极度安静压抑。
- **关联场次**：S01。

#### 23. `ENV_KANZAKI_CORRIDOR` — 神崎家玻璃长廊
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 核心建场图）
- **视觉规格**：全片最具阶层与时代隐喻的建筑空间——高耸极简的现代和风悬崖玻璃长廊。**画面左侧**为传统深色实木高格栅、低矮和室长桌与微弱暖暗内景（家族长辈静坐区）；**画面右侧**为整面无框落地防弹玻璃幕墙，俯瞰下方海岸线：阴雨浓雾中巍然矗立的巨型白瓷纳米芯片制造厂集群（冷白工业塔与管道），更远处海雾中隐约停泊着升阳灰色海军舰队。建筑内部光滑深石板地面倒映着窗外冷灰工厂与室内冷暗木格。
- **关联场次**：S02（22岁青年凛孤立于画面中轴玻璃幕墙前）。

#### 24. `ENV_NANOFAB_COLD` — 神崎纳米无尘室冷白产线
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/BG_NANOFAB-bg-nanofab-v2.png`
- **视觉锁定**：冰冷、精密、宏大且永不停止的半导体自动化无尘室；冷白顶灯、不锈钢与瓷白机械臂、高速洁净轨道。与 S09“悠消失后产线一秒未停”的冷酷隐喻深度绑定。
- **关联场次**：S01（机械夹爪落片）, S09（隔窗不停运转的产线背景）。

#### 25. `ENV_NANOFAB_AMBER` — 纳米实验室 589nm 黄光防曝光隔离窗区
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 核心建场图）
- **视觉规格**：真实半导体光刻/光敏工艺区的「黄光室（Yellow Room）」建筑结构。一道极厚、带有金属压条与微弱反光的防辐射透明观察隔离玻璃纵向切分空间：**玻璃内侧**（光刻测试区）完全笼罩在 589nm 温润纯粹的**琥珀黄光照明**中，内有精密不锈钢实验台、晶圆载具盒与微观光学仪器；**玻璃外侧**（凛站立的参观廊道）则处于 `6000K` 冷青白无影荧光下。这堵玻璃既是物理隔离，也是全片“冰冷世界里唯一暖色”的视觉原点。
- **关联场次**：S04（指尖隔玻璃对齐）, S09（黄光熄灭或空荡工位对比）, S12（0.5秒暖色记忆闪回）。

#### 26. `ENV_COASTAL_SEAWALL` — 雨后黄昏滨海混凝土长堤
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 场景建场图）
- **视觉规格**：绵延笔直的厚重工业风化深灰混凝土滨海防波堤长堤，雨刚停歇，堤面留有大片镜面般的浅积水；外侧堆叠着粗糙的四脚混凝土防浪块，拍打着灰暗平缓的太平洋涌浪。天际厚重铅灰色雨云下方撕开一道狭长的缝隙，透出**克制而苍凉的黄昏琥珀金余晖**，照亮积水与堤岸边缘；极远处的海雾之中，数艘升阳海军主力舰剪影沉默排列，提醒观众和平时刻极其短暂。
- **关联场次**：S05（递交琥珀废晶圆挂坠与轻别耳边短发）。

#### 27. `ENV_MANOR_RAIN_VERANDA` — 2035 出征前夜老宅雨廊
- **状态**：`DERIVED_FROM_EXISTING`（P1，16:9 场景建场图）
- **氛围参考路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-parade-master.png`（仅继承远海浮岛 2.0 庞大的军威剪影与穿云探照灯光束气质）
- **视觉规格**：暴雨倾盆的 2035 阅兵出征前夜。神崎老宅濒海高处的深木质外檐雨廊形成冷暖对峙的舞台：**雨廊内侧**屋檐下悬着几盏低矮的暖白/微琥珀和纸格栅廊灯，照湿暗沉木地板；**雨廊外侧**是瓢泼冷雨与深蓝黑夜海，海平面极远处矗立着升阳「浮岛 2.0」宏伟却压迫感十足的轮廓，数道冷白色巨型高射探照灯光柱斜刺破暴雨乌云。
- **关联场次**：S06（凛穿军服与悠持卷宗立场撕裂、背道而驰）。

#### 28. `ENV_FLOATING_SEA_2035` — 2035 浮岛外海 120km 暴雨战区与钢壁浮礁
- **状态**：`REUSE_EXISTING`
- **真实复用路径**：
  - 伏击战区全景：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-ambush-start.png`
  - 完好伪装浮礁：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/REEF_INTACT_START-reef-intact-start-v1.png`
  - 炮击剥落露出钢铁外壁：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/S_REEF-reef-reveal-v1.png`
- **关联场次**：S07（浮岛 2.0 混战高潮，火箭炮炸开浮礁露出冷硬钢铁外壁）。

#### 29. `ENV_HOMEFRONT_STREET` — 升阳本土雨夜宣传巨幕街头
- **状态**：`DERIVED_FROM_EXISTING`（P2，16:9 场景建场图）
- **氛围参考路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/E_PROFIT_V3-e-profit-v3.png`
- **视觉规格**：2035 战后冷酷压抑的升阳本土大都市雨夜街头。深炭灰现代混凝土摩天建筑立面被暴雨打湿，街头人行道上挤满沉默移动的深黑/透明雨伞剪影；高空巨大的建筑外墙冷白/暗红 LED 宣传屏幕正亮着极具政治动员压迫感的抽象几何构图——**一轮克制暗红几何圆盘与陡峭向上攀升的暗红折线光纹**（用以隐喻“我们没有输”内宣与飙升的军工曲线，**屏幕画面严禁生成任何可读汉字、假名、英文或数字，实际宣传标语由后期排版叠加**）。湿漉漉的柏油路面反射出冰冷白光与暗红倒影。
- **关联场次**：S08（本土宣传与雨夜抹除的交叉蒙太奇）。

#### 30. `ENV_COASTAL_HIGHWAY_NIGHT` — 暴雨深夜滨海盘山公路
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 场景建场图）
- **视觉规格**：深夜零点后的升阳僻静滨海悬崖盘山双车道公路。倾盆暴雨冲刷着漆黑发亮的急弯柏油路面，外侧是锈迹斑驳、冷灰色的波浪形钢制防撞护栏，护栏之外是深不见底的漆黑断崖与浓重翻涌的海雾；内侧是湿滑陡峭的暗色火山岩山壁。整条公路仅有远方一两盏昏暗稀疏的冷钠灯，孤立无援、死寂危险。
- **关联场次**：S08（轿车失控偏转冲破雨幕坠崖）。

#### 31. `ENV_FUSION_CHAMBER` — 2035–2038 升阳冷白秘密医疗/融合舱
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 场景建场图）
- **视觉规格**：高度去情感化、近乎手术室与航天洁净舱结合的升阳秘密改造室。弧形哑光瓷白墙板与精确对齐的石墨灰检修接缝，顶部柔光漫反射冷白无影照明（`5600K`），中央为一张倾斜约 30 度的极简人体工学医疗固定椅，椅背上方悬停着结构精密、收敛优雅的白色陶瓷与拉丝钛合金神经芯片微型对接机械臂。地面无杂物、无凌乱电线、无血迹、无绿色液槽，靠绝对的冷白洁净制造令人窒息的制度压迫感。
- **关联场次**：S10（凛接受纳米芯片植入与 AI 融合）。

#### 32. `ENV_OBS_POST_2038` — 2038 幽灵前沿观察哨
- **状态**：`DERIVED_FROM_EXISTING`（P1，复用人物背景基调 + 补充 1 张 16:9 无人空景建场参考）
- **真实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_GHOST_COMMAND_START-x-ghost-command-start.jpg`
- **衍生空景规格**：严格对齐 `source.png` 的暗炭灰与暗橄榄绿钢混军事观察哨架构——半开放式悬挑钢铁观察栈道、防风倾斜观察窗框、粗砺混凝土防爆立柱、一侧嵌入式战术海图台基座；窗外低垂着潮湿海雾、暴雨与层次分明的远海侧翼水道轮廓。光影严格锁定「冷清蓝灰月光漫反射补光 + 侧后方极克制的暖琥珀工作边光」。
- **关联场次**：S03, S11, S12, S14。

#### 33. `ENV_STORM_SEA_2038` — 2038 暴雨夜海侧翼怒涛
- **状态**：`NEW_ASSET_REQUIRED`（P2，16:9 海洋环境基准图）
- **视觉规格**：2038 太平洋夜战海域，贴近海面的低空广角透视。漆黑如墨的狂暴涌浪翻起惨白碎沫，密集斜飞的暴雨幕与贴海翻滚的厚重冷灰海雾将能见度压至极低；远海雾墙中隐约透出冷白探照灯束与大型战舰的深暗轮廓。为 S03/S11/S13 赤鳍突击艇编队贴海切浪、鱼雷突袭与借海雾脱身提供统一的水文与光照基准。
- **关联场次**：S03, S11, S13。

#### 34. `ENV_VETERAN_GALLERY_2048` — 2048 十年后阴雨海边极简日式长廊
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 尾声建场图）
- **视觉规格**：与 S01 `ENV_KANZAKI_MANOR_EAVES` 遥相呼应却更空阔沉静的十年后海边建筑。极简日式当代清水混凝土与风化深雪松木构筑的半开放海景长廊，低矮木檐静静垂落细雨滴水，廊内地面干净微潮；长廊尽头完全敞开，正对无边无际、灰白静谧的阴雨太平洋海雾与深铅色海面，海天交界完全融化在薄雾中。没有任何战舰或军工设施，只剩下时间、细雨与长久的沉默。
- **关联场次**：S15（48岁银发凛摩挲磨圆琥珀晶圆，望向太平洋海雾）。

---

## 四、分批次生产执行排期（Production Batch Plan）

严格遵循「先定人脸与核心信物 → 再定核心舞台 → 最后补足载具与过场氛围」的工业化锁控顺序：

### Batch P0 — 主角定妆与核心信物（共 8 张，**必须最先生成并通过肉眼质检锁版**）
1. `CHR_RIN_YOUNG_CIVILIAN`（复用 `young.png` + `source.png` 锁脸）
2. `CHR_YU_ENGINEER`（`cleanroom` 洁净服态三视图，先定悠的脸与细金属框眼镜）
3. `CHR_YU_ENGINEER`（`civilian` 常服态三视图，链式参考 `cleanroom` 锁脸与同款眼镜）
4. `PRP_WAFER_RAW`（定立废晶圆几何轮廓与微米电路纹）
5. `PRP_WAFER_CHARM`（链式参考 `PRP_WAFER_RAW`，磨圆倒角+穿细黑绳）
6. `PRP_WAFER_WORN`（链式参考 `PRP_WAFER_CHARM`，十年包浆磨损+磨损战术手套掌心）
7. `PRP_GLASSES_BROKEN`（链式对齐 `CHR_YU_ENGINEER` 细金属框眼镜）
8. `PRP_NANO_CHIP_IMPLANT`（复用 `X_CHIP_INSERT-x-chip-insert.jpg`，衍生 S10 接口锁死微距）

### Batch P1 — 核心叙事主场景与关键终端（共 10 张）
1. `ENV_KANZAKI_MANOR_EAVES`（S01 开场定调）
2. `ENV_KANZAKI_CORRIDOR`（S02 温室与军工隐喻主舞台）
3. `ENV_NANOFAB_AMBER`（S04 唯一暖色主舞台）
4. `ENV_COASTAL_SEAWALL`（S05 情感高光主舞台）
5. `ENV_MANOR_RAIN_VERANDA`（S06 立场决裂主舞台，参考 `d23-parade-master.png`）
6. `ENV_COASTAL_HIGHWAY_NIGHT`（S08 暗杀留白主舞台）
7. `ENV_FUSION_CHAMBER`（S10 冰冷改造主舞台）
8. `ENV_OBS_POST_2038`（S11/S12/S14 观察哨无人空景，参考 `source.png` & `X_GHOST_COMMAND_START`）
9. `PRP_WEST_DATA_TERMINAL`（S10/S12 战术航线改绘核心视觉载体）
10. `ENV_VETERAN_GALLERY_2048`（S15 首尾呼应十年彩蛋主舞台）

### Batch P2 — 群像、过场氛围与载具补充（共 7 张）
1. `CHR_KANZAKI_ELDERS`（S02 家族压迫感中远景背影）
2. `PRP_PETITION_DOC`（S06 受潮联名卷宗）
3. `PRP_LAB_SEAL`（S09 清空工位白封条）
4. `VEH_EMPIRE_RECON_BOAT`（S07 青年凛侦察艇视点甲板，参考 `R_RAZOR` & `U_CRIMSON`）
5. `VEH_CIVILIAN_SEDAN`（S08 本土深色民用轿车）
6. `ENV_HOMEFRONT_STREET`（S08 雨夜宣传巨幕街头，参考 `E_PROFIT_V3`）
7. `ENV_STORM_SEA_2038`（S03/S11/S13 2038 夜海风暴基准）

---

## 五、资产质检与后期交接核对清单（QA Gate）
- [ ] **零乱码核检**：检查所有 25 张新生成图，确认无任何 AI 伪文字、假汉字、乱码数字、水印或奇怪图标（尤其严查 `PRP_PETITION_DOC`、`PRP_LAB_SEAL`、`PRP_WEST_DATA_TERMINAL`、`ENV_HOMEFRONT_STREET`、`VEH_CIVILIAN_SEDAN`）。
- [ ] **人脸跨镜核检**：`CHR_RIN_YOUNG_CIVILIAN` 与 `young.png`、`source.png` 骨相一致；`CHR_YU_ENGINEER` 双态三视图的五官与细金属框眼镜 100% 统一；青年凛全身无任何太阳穴传感器。
- [ ] **信物连续性核检**：`PRP_WAFER_RAW` → `PRP_WAFER_CHARM` → `PRP_WAFER_WORN` 必须可被观众一眼认出是同一块琥珀色废晶圆片；`PRP_GLASSES_BROKEN` 与悠所戴眼镜同框型。
- [ ] **色温与胶片质感核检**：所有资产均呈现写实电影摄影质感，冷青灰主基调克制统一，589nm 琥珀光仅作为稀缺暖色锚点出现，严禁动漫感或廉价荧光赛博色。
