# 《守坝人 / BASTION: THE DAM》叙事电影预告片 — 前期资产圣经与定妆锁控规范（Asset Bible v1.0）

- **项目代号**：`bastion-cut-v1`（盟军指挥官「堡垒 / BASTION · 伊芙琳·卡特（Evelyn Carter）」电影感叙事预告片）
- **世界观基线**：[story-bible.md](file:///Users/kelovp/Work/tacticore-stroy/docs/story-bible.md) v0.9（严守所有既定 Canon 硬边界）
- **视觉美学基线**：35mm/65mm 实拍电影质感（《安多 / Andor》粗砺政治现实主义工业肌理 × 《边境杀手 / Sicario》冷峻压迫构图与自然暗部光比 × 《沙丘 / Dune》巨构建筑尺度的庄严压迫感）。
- **全片色彩体系**：「冷青蓝工业混凝土 × 冰冻青白 × 唯一暖金锚点（黄铜机械测时计 & 山谷烛光/万家灯火）」。**严禁二次元、动漫渲染、赛博朋克霓虹、魔法能量护盾或任何 AI 乱码文字/字母/数字/水印/UI 字符。**
- **配音与字幕规范**：英语/中文实拍电影对白与后期排版双语字幕。**全片前期资产与关键帧生图阶段严禁生成任何可读文字、铭牌字母、表盘数字、街道标语、屏幕乱码或水印。**

---

## 一、全片视觉母题与 Canon 不可逾越红线

### 1. 世界观 Canon 硬边界（来自 Story Bible v0.9）
1. **伊芙琳·卡特人物红线**：
   - 卡特（2023 年 28 岁青年军官 / 2035 年 42 岁舰桥指挥官 / 2036 年 43 岁便服母亲 / 2038 年 45 岁现役融合体 / 2050s 68 岁晚年资深态）是非裔人类职业女军官，水电工与混凝土大坝工人家庭出身。
   - 在昂贵稳定的 AI 芯片普遍只供给名门望族一线指挥官的体制下，卡特凭借硬战功与稳健纵深指挥能力破例入选融合体；她以坚定的人类意志约束自主 AI、由 AI 辅助判断（资源经营、纵深防线、保留预备）。
   - **严禁**把卡特写成“实验儿童长大”；**严禁**任何超能力、魔法蓝光能量护盾或脱离现实军工物理的科幻特效。
2. **2023–2035 盟军科技与浮岛之战红线**：
   - 2023 年初代强化推理 AI 源头在盟军，依托冰冻科技、深海低温算力集群与未来科技“伽马质子”供能实现算力突破；2035 年建成宙斯战舰。
   - 距浮岛 120 km 的深海基地是**未来科技旗下生物科技子公司**的地下实验设施（**严禁编造子公司独立名称**），仅盟军部分高级将领知情。
   - 2035 年浮岛混战中，盟军因保护该基地奉“不能打”指令刻意避战（**严禁编造下令者姓名，严禁写成盟军预谋将苏军送入伏击圈**）；苏军因不信任且遭受超级要塞超远打击与钢铁堡垒海上无防空缺陷重创而向盟军开火；升阳火箭炮击中浮礁露出钢铁外壁，苏升默契局部围攻盟军，盟军仓皇败退仅带走部分实验品与数据。
   - 负责曳取技术的总科学家死于冲突爆炸（**严禁编造总科学家姓名或既定爆炸阴谋**）。
3. **暴力、暗杀与改造的克制留白红线**：
   - 2035 地下撤离坞（`PRP_CRYO_POD_CHILD_HAND`）：仅以银白拉丝低温转运舱观察窗滑落的霜雾与玻璃内壁贴着的一只年幼儿童小手掌制造震颤人心的电影悬疑留白，**零血腥、零畸形器官、零恐怖片式惊吓**。
   - 2036 参议院/市政石阶暗杀留白（`ENV_SENATE_STEPS_RAIN`）：展现军工复合体暗杀主和派与知情者的冰冷体制压迫，仅用暴雨石阶、积水、黄色警戒带、远雾中两辆无牌黑色公务车与散落的电网负荷图表完成叙事，**零尸体、零血泊、零枪战**。
   - 2037 盟军融合中心（`ENV_FUSION_LAB_ALLIED`）：冷白临床极简无影灯光 + 冰蓝光纤神经接入椅，体现昂贵精密的制度化改造，**零血腥穿刺、零绿色营养槽、零赛博朋克义体暴露**。

### 2. 全片三色视觉情感谱系（Color Script Lock）
| 色彩通道 | 色温 / HEX 锚点 | 叙事语义 | 核心对应资产与场次 |
| :--- | :--- | :--- | :--- |
| **冷青蓝工业混凝土 / 暴雨墨灰** | `6000K–7200K` (`#1A2733` / `#4A5D6E`) | 大坝巨构、盟军战时机器、停电山谷、冷酷官僚与漫长消耗战 | `ENV_VALLEY_DAM_2038`, `ENV_VALLEY_TOWN_BLACKOUT`, `ENV_ALLIED_BRIDGE_2035`, `ENV_SENATE_STEPS_RAIN`, `ENV_HOMEFRONT_PLAZA_2035`, `VEH_ALLIED_RESERVE_ARMOR` |
| **冰冻青白 / 临床冷白（配警示暗红）** | `5600K–6500K` (`#CBE8F2` / `#E9F1F5`；警示红 `#8C2323`) | 深海低温算力、盟军冰冻科技、融合中心临床秩序、战区红区威胁与警报 | `ENV_DEEPSEA_CLUSTER`, `ENV_FUSION_LAB_ALLIED`, `PRP_CRYO_POD_CHILD_HAND`, `PRP_ALLIED_HOLO_TABLE`, `VEH_ALLIED_CRYOCOPTER`, `VEH_COLD_PRISM`, `ENV_REEF_SUB_DOCK_2035` |
| **唯一暖金锚点（黄铜 / 烛光 / 万家灯火）** | `2300K–2900K` (`#C9963B` / `#F2C166`) | **全片灵魂母题**：大坝守护的普通人生活、家庭温度、时间与承诺、人的意志底线 | `PRP_CHRONO_INTACT` → `PRP_CHRONO_CRACKED` → `PRP_CHRONO_STOPPED`, `ENV_VALLEY_DAM_2023_DUSK`, `ENV_CARTER_KITCHEN_CANDLE`, `CHR_MARCUS_ENGINEER`（暖棕帆布质感） |

### 3. 画幅与摄影机统一基准
- **场景、道具、载具设定图**：统一 `16:9` 电影宽画幅（按 2.39:1 变形宽银幕安全区构图，上下留足字幕与裁切安全边）。**所有环境设定图严格为空镜（零人物）**，确保后续关键帧合成阶段人物位置、光照与透视完全可控。
- **人物定妆三视图 / 设定图**：统一 `3:2` 横版三联正交图（从左到右：精确正面 / 精确左侧面鼻尖朝左 / 精确背面），中性浅灰摄影棚无缝背景，均匀柔白棚光，零文字标签、零边框。
- **焦段倾向**：大坝巨构、停电山谷与广场用 `24mm–35mm` 宽银幕建立工业压迫感；人物情感戏与舰桥对峙用 `50mm–85mm` 浅景深定焦；三态黄铜测时计、电网曲线图与低温舱儿童小手用 `100mm Macro` 极浅景深微距实拍质感。

---

## 二、完整资产总览表（Shared Asset ID Contract · 共 36 项）

本项目严格锁定 **36 项单源真理资产**：
- **直接复用现有资产 (`REUSE_EXISTING`)**：**14 组**（磁盘绝对路径已 100% 核实存在）
- **新生成资产（全部落盘于 `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/`，禁止任何子目录）**：**22 项**
  - 其中基于既有参考衍生 (`DERIVED_FROM_EXISTING`)：**8 项**
  - 全新生成 (`NEW_ASSET_REQUIRED`)：**14 项**（含 3 项链式参考前序生成物）
- **前期生图总任务数**：**22 张**（完整定义于 [asset-generation-prompts.json](file:///Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/project/asset-generation-prompts.json)）

| # | Asset ID | 类别 | 中文名称 | 资产状态 | 优先级 | 关联场次 | 复用路径 / 精确落盘输出路径 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `CHR_CARTER_YOUNG` | 人物 | 伊芙琳·卡特（28岁·2023青年军官态） | `REUSE_EXISTING` | P0 | S02 | `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/young.png` |
| 2 | `CHR_CARTER_ACTIVE` | 人物 | 伊芙琳·卡特（45岁·2038现役融合体） | `REUSE_EXISTING` | P0 | S01, S10, S11, S12 | `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png` 等 4 项 |
| 3 | `CHR_CARTER_VETERAN` | 人物 | 伊芙琳·卡特（68岁·2050s晚年资深态） | `REUSE_EXISTING` | P0 | S13 | `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/veteran-r2.png` |
| 4 | `CHR_MARCUS_ENGINEER` | 人物 | 马库斯（42岁·市政电网/水利工程师） | `NEW_ASSET_REQUIRED` | P0 | S02, S03, S08 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_marcus_engineer_turnaround.png` |
| 5 | `CHR_MAYA_CHILD` | 人物 | 玛雅（9岁·卡特与马库斯之女） | `NEW_ASSET_REQUIRED` | P0 | S09 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_maya_child_turnaround.png` |
| 6 | `CHR_CARTER_2035_BRIDGE` | 人物 | 伊芙琳·卡特（42岁·2035植入前舰桥常服态） | `DERIVED_FROM_EXISTING` | P0 | S04, S05, S06, S10 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_carter_2035_bridge_turnaround.png` |
| 7 | `CHR_CARTER_HOME_UNIFORM` | 人物 | 伊芙琳·卡特（43岁·2036居家便服态） | `DERIVED_FROM_EXISTING` | P0 | S08, S09 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_carter_home_uniform_turnaround.png` |
| 8 | `CHR_COMMS_OFFICER_2035` | 人物 | 2035 盟军舰桥通讯中尉（26岁） | `NEW_ASSET_REQUIRED` | P0 | S05 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_comms_officer_2035_concept.png` |
| 9 | `PRP_CHRONO_INTACT` | 道具 | 黄铜机械测时计·状态1（2023完好态） | `NEW_ASSET_REQUIRED` | P0 | S02 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_intact_macro.png` |
| 10 | `PRP_CHRONO_CRACKED` | 道具 | 黄铜机械测时计·状态2（2036–2038裂纹运转态） | `NEW_ASSET_REQUIRED` | P0 | S01, S07, S08, S09, S12 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_cracked_macro.png` |
| 11 | `PRP_CHRONO_STOPPED` | 道具 | 黄铜机械测时计·状态3（2050s氧化停走态） | `NEW_ASSET_REQUIRED` | P0 | S13 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_stopped_macro.png` |
| 12 | `PRP_GRID_LEDGERS` | 道具 | 马库斯旧皮公文包与电网负荷曲线图表 | `NEW_ASSET_REQUIRED` | P0 | S03, S07, S08 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_grid_ledgers_macro.png` |
| 13 | `PRP_CRYO_POD_CHILD_HAND` | 道具 | 低温转运舱霜窗与幼童小手掌微距 | `NEW_ASSET_REQUIRED` | P0 | S06 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_cryo_pod_child_hand_macro.png` |
| 14 | `PRP_ALLIED_HOLO_TABLE` | 道具 | 2038 大坝露台全息战术沙盘 | `NEW_ASSET_REQUIRED` | P0 | S01, S11 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_allied_holo_table_concept.png` |
| 15 | `PRP_NEURAL_CHIP_IMPLANT` | 道具 | AI 算力神经芯片接入特写基准 | `REUSE_EXISTING` | P0 | S10 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_CHIP_INSERT-x-chip-insert.jpg` |
| 16 | `PRP_LAB_DATA_CASE` | 道具 | 2035 盟军撤离实验加密数据箱 | `REUSE_EXISTING` | P1 | S06 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DATA_CASE-d23-data-case.jpg` |
| 17 | `ENV_VALLEY_DAM_2038` | 环境 | 2038 黎明大雾巨型峡谷混凝土水坝要塞 | `DERIVED_FROM_EXISTING` | P1 | S01, S11, S12, S13 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_dam_2038.png` |
| 18 | `ENV_VALLEY_DAM_2023_DUSK` | 环境 | 2023 暖金黄昏大坝观景廊道与山谷万家灯火 | `NEW_ASSET_REQUIRED` | P1 | S02, S13 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_dam_2023_dusk.png` |
| 19 | `ENV_VALLEY_TOWN_BLACKOUT` | 环境 | 2034 停电山谷民宅与远山常亮冷蓝军工塔 | `NEW_ASSET_REQUIRED` | P1 | S03 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_town_blackout.png` |
| 20 | `ENV_CARTER_KITCHEN_CANDLE` | 环境 | 2036 停电夜卡特家烛光木质厨房餐厅 | `NEW_ASSET_REQUIRED` | P1 | S08, S09 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_carter_kitchen_candle.png` |
| 21 | `ENV_ALLIED_BRIDGE_2035` | 环境 | 2035 暴雨夜盟军巡洋舰舰桥内部 | `DERIVED_FROM_EXISTING` | P1 | S05 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_allied_bridge_2035.png` |
| 22 | `ENV_REEF_SUB_DOCK_2035` | 环境 | 2035 岛礁地下秘密撤离坞洞库 | `DERIVED_FROM_EXISTING` | P1 | S06 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_reef_sub_dock_2035.png` |
| 23 | `ENV_SENATE_STEPS_RAIN` | 环境 | 2036 暴雨清晨市政/参议院大楼花岗岩石阶 | `NEW_ASSET_REQUIRED` | P1 | S07 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_senate_steps_rain.png` |
| 24 | `ENV_FUSION_LAB_ALLIED` | 环境 | 2037 盟军机密融合中心 | `DERIVED_FROM_EXISTING` | P1 | S10 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_fusion_lab_allied.png` |
| 25 | `ENV_DEEPSEA_CLUSTER` | 环境 | 盟军深海低温算力集群与伽马质子供能缆网 | `REUSE_EXISTING` | P1 | S03 | `BG_DEEPSEA-bg-deepsea-v2.png` 等 2 项 |
| 26 | `ENV_FLOATING_REEF_2035` | 环境 | 2035 浮岛外海 120km 混战海域与钢铁外壁浮礁 | `REUSE_EXISTING` | P1 | S05, S06 | `d23-ambush-start.png` 等 5 项 |
| 27 | `ENV_HOMEFRONT_PLAZA_2035` | 环境 | 2035 战后灰雨都市广场与暖光无字宣传巨屏 | `NEW_ASSET_REQUIRED` | P2 | S07 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_homefront_plaza_2035.png` |
| 28 | `VEH_ALLIED_CRYOCOPTER` | 载具 | 盟军冰冻直升机（重工业写实概念图） | `DERIVED_FROM_EXISTING` | P2 | S04, S11 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/veh_allied_cryocopter_concept.png` |
| 29 | `VEH_ALLIED_RESERVE_ARMOR` | 载具 | 盟军预备装甲连（守护者/防空步战）与倾斜翼运输机 | `DERIVED_FROM_EXISTING` | P2 | S12 | `/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/veh_allied_reserve_armor_concept.png` |
| 30 | `VEH_ZEUS_AIRSHIP` | 载具 | 盟军·宙斯战舰 | `REUSE_EXISTING` | P2 | S04 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_ZEUS-zeus-air-v1.png` |
| 31 | `VEH_ALLIED_DESTROYER` | 载具 | 盟军·突击驱逐舰 | `REUSE_EXISTING` | P2 | S04, S05 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_ASSAULT_DESTROYER_R2-d23-assault-destroyer-r2.jpg` |
| 32 | `VEH_COLD_PRISM` | 载具 | 盟军·冷棱坦克 | `REUSE_EXISTING` | P2 | S11 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_COLD-cold-prism-v1.png` |
| 33 | `VEH_FUTURE_TANK` | 载具 | 盟军·未来坦克 | `REUSE_EXISTING` | P2 | S11 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_FUTURE_TANK-d23-future-tank.jpg` |
| 34 | `VEH_GIGA_AIR` | 载具 | 升阳·超级要塞（空中形态） | `REUSE_EXISTING` | P2 | S05 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_AIR-giga-air-v2.png` |
| 35 | `VEH_IRON_SEA` | 载具 | 苏联·钢铁堡垒（海面形态） | `REUSE_EXISTING` | P2 | S05 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_IRON_SEA-iron-fortress-sea-v1.png` |
| 36 | `VEH_SOVIET_DREADNOUGHT` | 载具 | 苏联·无畏级战舰 | `REUSE_EXISTING` | P2 | S05 | `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DREADNOUGHT-d23-dreadnought.jpg` |

---

## 三、分资产详细视觉规格与防漂移守则

### A. 人物资产 (`CHR_*`)

#### 1. `CHR_CARTER_YOUNG` — 伊芙琳·卡特（28岁·2023 青年军官态）
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/young.png`
- **视觉锁定**：28 岁非裔女性青年军官，继承 `source.png` 骨相但面容更紧致年轻，自然深黑短卷发、**无银丝、无岁月细纹**；身着早期简洁盟军深蓝野战/工程军官服，护甲极简，无高阶重型护肩甲、无任何神经植入蓝光。
- **关联场次**：S02（2023 大坝黄昏与马库斯并肩远眺下游万家灯火）。

#### 2. `CHR_CARTER_ACTIVE` — 伊芙琳·卡特（45岁·2038 现役融合体指挥官）
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/motion.mp4`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_BASTION_COMMAND_START-x-bastion-command-start.jpg`
- **视觉锁定**：45 岁沉稳端庄的非裔女性指挥官，暖棕肤色，夹杂明显银丝的短紧卷发，目光沉静锐利；穿着海军深蓝结构化长款防弹指挥大衣、石板蓝模块化护肩甲、腰侧战术终端与黑色战术手套。仅在大衣硬件接口与耳后/终端存在极克制的冷蓝技术指示灯，**绝不出现科幻魔法护盾或夸张面部发光线路**。
- **关联场次**：S01（开场大坝雾中定调）, S10（改造后首次睁眼特写）, S11（纵深防线推演）, S12（释放预备队保后方）。

#### 3. `CHR_CARTER_VETERAN` — 伊芙琳·卡特（68岁·2050s 晚年资深态）
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/veteran-r2.png`
- **视觉锁定**：严格沿用 `veteran-r2.png`，68 岁自然苍老但身姿挺拔如坝体，短卷发大部分化为银白，眼角与法令纹承载数十年战争风霜；身着边缘磨出自然包浆与微修补缝线的资深盟军指挥服，无外露恐怖义体或新增伤疤。
- **关联场次**：S13（2050s 重回大坝观景石栏，静置停走的黄铜测时计）。

#### 4. `CHR_MARCUS_ENGINEER` — 马库斯（42岁·市政电网/水利工程师）
- **状态**：`NEW_ASSET_REQUIRED`（P0 优先生成，3:2 纯净三视图）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_marcus_engineer_turnaround.png`
- **视觉规格**：
  - **人脸与体型锁**：42 岁非裔或深棕肤色成熟男性，约 181cm，常年巡检水电站与配电网练就的敦实肩背与粗糙有力双手；温和而极度坚毅的深棕眼眸，短平自然黑发带少量灰丝，修剪整齐、夹杂几缕银丝的短胡茬。
  - **服装锁**：纯民间实用工装——经年穿着磨出自然肘部折痕与暖棕包浆的**重磅深褐色哑光帆布工装夹克**（金属按扣与多口袋，敞开穿着），内搭水洗冷灰色厚棉法兰绒格子/素面工装衬衣，深炭灰色耐磨斜纹工装长裤（配棕色旧皮带），以及沾染淡淡混凝土灰尘的磨旧深棕系带牛皮工装靴。
  - **防漂移红线**：**绝对无武器、无军衔徽章、无任何科幻装甲或高科技护目镜**；他代表卡特所守护的普通劳动者与真实民生秩序。
- **关联场次**：S02（2023 大坝黄昏）, S03（2034 停电夜巡查记录负荷）, S08（2036 厨房烛光对照记忆）。

#### 5. `CHR_MAYA_CHILD` — 玛雅（9岁·卡特与马库斯之女）
- **状态**：`NEW_ASSET_REQUIRED`（P0 优先生成，3:2 纯净三视图）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_maya_child_turnaround.png`
- **视觉规格**：
  - **人脸与体型锁**：9 岁非裔小女孩，暖深棕色健康皮肤，自然圆润而略带倔强神态的童年五官（与卡特、马库斯自然血缘呼应），一头利落真实的**自然编发/短卷辫（natural braided hair / short twists）**，用极朴素的深蓝布绳收尾，没有任何花哨饰品。
  - **服装锁**：接地气的工薪家庭日常童装——略显宽大、针脚扎实的**深海军蓝粗针织圆领毛衣**（袖口微卷），耐磨深灰丹宁牛仔裤/实用棉裤，以及磨损自然的深色系带运动帆布鞋。
  - **防漂移红线**：**严禁卡通化大眼萌娃、严禁商业童装广告感、严禁任何军装或科幻配件**；整体如《安多》/《边境杀手》纪实电影中真实的平民孩童。
- **关联场次**：S09（2036 停电夜卧室门外母女守护剪影）。

#### 6. `CHR_CARTER_2035_BRIDGE` — 伊芙琳·卡特（42岁·2035 植入前舰桥常服态）
- **状态**：`DERIVED_FROM_EXISTING`（P0 优先生成，3:2 纯净三视图）
- **锁定参考路径（2 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_carter_2035_bridge_turnaround.png`
- **视觉规格**：
  - **人脸与年龄锁**：严格继承 `source.png` 与 `active.png` 的同一非裔女性五官骨相与深棕肤色，视觉年龄回调至 **42 岁**——短紧卷发中仅开始出现少量克制银丝（少于 45 岁现役态），神情沉稳干练，略显战时连轴转的隐忍疲惫。
  - **服装锁**：2035 浮岛战役时期植入前的盟军海军/陆战队联合舰桥实用作战常服——剪裁精炼的深海军蓝高领耐磨阻燃作战夹克与长裤，外穿一件贴合利落的**哑光深石板蓝轻便模块化战术背心**（仅含无线电袋与弹匣/图袋，实用系带），黑色哑光皮质舰艇防滑短靴与黑色露指/全指薄皮手套。
  - **防漂移红线**：**严格去除 2038 现役版厚重护肩甲、长款大衣下摆与任何神经植入蓝光/太阳穴模块**，在视觉上清晰划出“2035 植入前”与“2038 融合体”的时代界线。
- **关联场次**：S04（登舰出征）, S05（浮岛外海舰桥受命避战）, S06（地下撤离坞目睹低温舱）, S10（步入融合中心前）。

#### 7. `CHR_CARTER_HOME_UNIFORM` — 伊芙琳·卡特（43岁·2036 居家便服态）
- **状态**：`DERIVED_FROM_EXISTING`（P0 优先生成，3:2 纯净三视图）
- **锁定参考路径（2 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_carter_home_uniform_turnaround.png`
- **视觉规格**：
  - **人脸与年龄锁**：100% 继承 `source.png` 脸部结构，43 岁、少量银丝短紧卷发，素颜自然肌理，褪去战场盔甲后的克制疲惫与母亲般的沉重温柔。
  - **服装锁**：脱下指挥大衣与一切护甲后的日常军便内搭——一件质感厚实、微显穿着柔软褶皱的**深海军蓝高领细针织美利奴羊毛毛衣** + 简洁利落的**深炭灰色无装甲直筒军便长裤**（黑布战术腰带）+ 居家实用深色软底皮鞋或低调军便短靴。双手裸露无手套，左腕/颈侧零科技装置。
  - **防漂移红线**：**零护甲、零徽章、零神经植入蓝光**，专用于 S08 停电夜厨房烛光与 S09 卧室门外情感戏。
- **关联场次**：S08（停电夜厨房烛光）, S09（卧室门外驻足凝望玛雅）。

#### 8. `CHR_COMMS_OFFICER_2035` — 2035 盟军舰桥通讯中尉（26岁）
- **状态**：`NEW_ASSET_REQUIRED`（P0 批次，3:2 人物三视图/设定图）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/chr_comms_officer_2035_concept.png`
- **视觉规格**：
  - **人脸与体型锁**：26 岁年轻白人男性盟军海军通讯中尉，清瘦紧绷的年轻面庞、整齐偏分浅褐短发、因收到违背军人直觉的“不能打”密令而略带紧张焦虑的眼神。与成熟沉稳的非裔女军官卡特形成一眼可辨的肤色、年龄与体态剪影区分。
  - **服装锁**：2035 盟军海军深蓝立领值更作战常服（无重型护甲）、佩戴结构真实的**单耳哑光黑军用战术通讯耳麦（带细长收音话筒杆）**、暗灰肩袢与腰带（无任何可读姓名牌或军衔字母）、黑色制式皮靴。
  - **防漂移红线**：**严禁科幻全息头盔、严禁文字姓名条、严禁浮夸表情**。
- **关联场次**：S05（2035 暴雨夜巡洋舰舰桥传达“不能打”撤离命令）。

---

### B. 核心道具资产 (`PRP_*`)

> **三态黄铜机械测时计链式锁控规范（全片最重要时间与情感信物）**
> `PRP_CHRONO_INTACT`（2023 状态1）→ `PRP_CHRONO_CRACKED`（2036–2038 状态2）→ `PRP_CHRONO_STOPPED`（2050s 状态3）必须是**同一枚家族传承水电工/大坝工程用黄铜机械怀表式测时计**跨越近三十年的物理演进：
> - **统一几何结构**：直径约 `52mm` 的厚重拉丝实心黄铜圆形表壳，顶部为经典带防滑滚花的圆柱形按压上链/启停表冠（12点位）与粗实黄铜半圆挂环，右侧 2 点位有一枚小巧机械复位按钮；略微泛黄的哑光象牙白陶瓷表盘上**仅有精准的纯黑色几何放射刻度线（长短分度线）与一枚修长黑钢主秒针、一枚纤细副指针（上方内圈为纯刻度子表盘）**。
> - **零文字铁律**：表盘上**绝对不出现任何阿拉伯数字、罗马数字、英文品牌词或假字母**，仅靠纯几何分度线呈现极致工业精密感。

#### 9. `PRP_CHRONO_INTACT` — 黄铜机械测时计·状态1（2023 完好态）
- **状态**：`NEW_ASSET_REQUIRED`（P0 优先生成，16:9 微距设定）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_intact_macro.png`
- **视觉规格**：2023 年黄昏暖金光照下的这枚磨旧黄铜机械测时计。黄铜外壳已带有父辈水电工多年握持的温润光泽与细小划痕，但**弧面矿物玻璃表镜完好无损、零裂纹**，指针清晰运转。置于温润的浅灰风化混凝土大坝护栏石面上，沐浴在 2600K 暖金余晖中。
- **关联场次**：S02（2023 大坝黄昏家族信物定调）。

#### 10. `PRP_CHRONO_CRACKED` — 黄铜机械测时计·状态2（2036–2038 裂纹运转态）
- **状态**：`NEW_ASSET_REQUIRED`（P0，链式继承 `PRP_CHRONO_INTACT`，16:9 微距设定）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_cracked_macro.png`
- **视觉规格**：100% 锁定 `PRP_CHRONO_INTACT` 的同一枚黄铜测时计几何、表冠、挂环与纯几何无字刻度盘；但在 2035–2036 动荡中，**弧面表镜右上象限多出一道极其清晰、细长锐利的对角线裂纹**（呈轻微折光白线，未碎落），铜壳边角多出几处冷硬磕痕。内部机械指针依然坚定运转，在冷青蓝阴暗环境与一缕微弱暖金烛光/侧光交界处熠熠生辉。
- **关联场次**：S01（开场特写）, S07（石阶雨幕衔接）, S08（厨房烛光桌面）, S09（母女托付）, S12（卡特按表确认预备队抵达窗口）。

#### 11. `PRP_CHRONO_STOPPED` — 黄铜机械测时计·状态3（2050s 氧化停走态）
- **状态**：`NEW_ASSET_REQUIRED`（P0，链式继承 `PRP_CHRONO_CRACKED`，16:9 微距设定）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_chrono_stopped_macro.png`
- **视觉规格**：100% 锁定 `PRP_CHRONO_CRACKED` 的同一枚测时计与右上角那道细长对角裂纹，但历经二十余年岁月沧桑：黄铜表壳已氧化出深沉暗古铜与微弱青铜包浆（表冠与边缘被反复摩挲露出暗淡金铜底色），表镜略带岁月雾气，**黑钢指针彻底静止停驻**。它孤寂而平静地平放在粗粝风化、略带潮湿青苔痕迹的大坝灰色混凝土观景石栏上，背景是极浅景深虚化的暮色山谷与几缕温暖柔和的远方灯光光斑。
- **关联场次**：S13（2050s 晚年卡特将测时计留在坝顶石栏的压轴定格）。

#### 12. `PRP_GRID_LEDGERS` — 马库斯旧皮公文包与纸质电网负荷曲线图表
- **状态**：`NEW_ASSET_REQUIRED`（P0，16:9 道具微距设定）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_grid_ledgers_macro.png`
- **视觉规格**：一只饱经风霜、带有黄铜搭扣与深度折痕的**深棕色磨旧牛皮工程师公文包**半敞于深色木桌/潮湿石面一侧，从中抽出并摊开数张泛黄的工程坐标方格记录纸。纸张带有折痕与轻微雨渍，上面以蓝黑墨水与暗红铅笔手工绘出**纯几何坐标网格、剧烈陡升的军工耗电折线与断崖式跌落的民用供电红线**，配以铅笔圈注。**绝对零可读英文/中文文字、零数字编号、零印章字符**。
- **关联场次**：S03（记录 2034 电网向军工倾斜）, S07（2036 石阶风波遗留物）, S08（停电夜厨房餐桌摊开在烛光下）。

#### 13. `PRP_CRYO_POD_CHILD_HAND` — 低温转运舱霜窗与幼童小手掌微距
- **状态**：`NEW_ASSET_REQUIRED`（P0，16:9 高张力电影微距设定）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_cryo_pod_child_hand_macro.png`
- **视觉规格**：2035 岛礁地下撤离坞中一只冰冷重型的军工低温转运舱局部特写。机身由**冷冽拉丝银白铝合金与深灰密封橡胶压条**构成，表面凝满细腻的霜晶与低温冷凝水珠；厚重圆角矩形双层强化玻璃观察窗内侧被浓白霜雾覆盖，但**霜雾正缓缓融化滑落半寸**，透过那道微弱透光的冰蓝雾化玻璃缝隙，**一只稚嫩、纤细的年幼儿童小手掌轻轻贴在冰冷玻璃内壁上**，轮廓朦胧却无比真实。外部警报红光在金属斜面上擦出一丝极克制的冷红反射。**严禁露出儿童全脸惊恐特写、严禁血迹、严禁管线穿刺或恐怖片猎奇感**，一切冲击力源于极度克制的静默寒意。
- **关联场次**：S06（卡特在撤离坞目睹子公司人体/儿童实验真相的瞬间）。

#### 14. `PRP_ALLIED_HOLO_TABLE` — 2038 大坝露台全息战术沙盘
- **状态**：`NEW_ASSET_REQUIRED`（P0，16:9 战术道具概念图）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/prp_allied_holo_table_concept.png`
- **视觉规格**：架设于大坝混凝土防风战术露台上的厚重哑光深灰/海军蓝军用全息战术沙盘桌（防水加固边角、物理旋钮，**无人物**）。台面向上投射出半透明、极度克制写实的光学立体线框地形：**纯冷青蓝色三维等高线勾勒出峡谷大坝主体、深切河谷、蜿蜒公路与两座关键跨河桥梁**，而**画面左侧河谷通道覆盖着脉动紧绷的暗红色高危敌军推进扇区与密集箭头几何线**，后方纵深则以沉稳青蓝几何块标注梯次防线与预备集结点。**严禁任何文字标签、数字坐标、科幻花哨圆环或乱码 UI**。
- **关联场次**：S01（开场大坝防御推演）, S11（纵深布防与预备队决策）。

#### 15. `PRP_NEURAL_CHIP_IMPLANT` — AI 算力神经芯片接入特写基准
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_CHIP_INSERT-x-chip-insert.jpg`
- **视觉锁定**：沿用全系列统一的精密冷工业神经算力芯片机械对接视觉，用于 S10 盟军融合中心芯片锁入瞬间的光学与材质锚定。
- **关联场次**：S10。

#### 16. `PRP_LAB_DATA_CASE` — 2035 盟军撤离实验加密数据箱
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DATA_CASE-d23-data-case.jpg`
- **视觉锁定**：盟军从 120km 岛礁地下基地仓皇抢运带走的重型密封加密数据箱，呼应 Canon 中“盟军败退仅带走部分实验品与数据”的既定事实。
- **关联场次**：S06。

---

### C. 核心环境与场景资产 (`ENV_*` · 全部新生成项严格为无人空镜)

#### 17. `ENV_VALLEY_DAM_2038` — 2038 黎明大雾巨型峡谷混凝土水坝要塞
- **状态**：`DERIVED_FROM_EXISTING`（P1，16:9 无人空镜）
- **锁定参考路径（2 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_BASTION_COMMAND_START-x-bastion-command-start.jpg`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_dam_2038.png`
- **视觉规格**：横跨深邃冷峻岩石峡谷的巨型粗野主义盟军军民两用混凝土重力拱坝要塞（《沙丘》级建筑体量 × 《安多》实体混凝土肌理），严格继承 `source.png` 背景中暗灰/橄榄石板色防爆塔楼、几何斜角混凝土闸墩与隐约冷蓝战术灯带、极微弱暖白工作灯的建筑语言。2038 年破晓时分，浓厚冰冷的灰蓝晨雾贴着巨型泄洪道与坝底深渊翻涌，宽阔的混凝土坝顶战术观景廊道空无一人，远方下游河谷隐没于战前阴霾之中。**无人空镜，零文字。**
- **关联场次**：S01, S11, S12, S13。

#### 18. `ENV_VALLEY_DAM_2023_DUSK` — 2023 暖金黄昏大坝观景廊道与山谷万家灯火
- **状态**：`NEW_ASSET_REQUIRED`（P1，链式继承 `ENV_VALLEY_DAM_2038` 建筑结构，16:9 无人空镜）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_dam_2023_dusk.png`
- **视觉规格**：与 `ENV_VALLEY_DAM_2038` **完全同一座巨型峡谷水坝**，但时间倒回十五年前的 2023 年晴朗暮色：前景为宽阔平稳、尚未加装战时防爆工事的混凝土石栏观景廊道（石栏表面可安放黄铜测时计）；坝体与峡谷沐浴在极度珍贵的**暖金色晚霞余晖（2700K）与深蓝暮天交界光**中；极目俯瞰下游蜿蜒河谷，一座平和兴旺的山谷平民城镇刚刚点亮成片温暖柔黄的万家灯火。**无人空镜，零战争炮火，零文字。**
- **关联场次**：S02（2023 守护初心确立）, S13（2050s 尾声构图回望）。

#### 19. `ENV_VALLEY_TOWN_BLACKOUT` — 2034 停电山谷民宅与远山常亮冷蓝军工塔
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 无人空镜）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_valley_town_blackout.png`
- **视觉规格**：从半山腰俯瞰 2034 年冬夜的山谷平民镇全景。画面中下部密布着朴素的低层居民屋舍、路灯与空旷街道，但**九成以上民宅已彻底陷入漆黑停电**，仅零星两三户窗口透出极其微弱的橘红烛火；形成残酷构图反差的是**画面右上方远处的冷峻山脊线**：数座宏大的盟军军工冷却塔、变电站与钢铁高压输电铁塔依然灯火通明，散发着冰冷刺眼、源源不断抽干山谷电力的**冷青蓝与冰白工业强光**，将低垂夜云映成诡异青灰。**无人空镜，零文字。**
- **关联场次**：S03（AI 算力军备扩张挤压平民民生的视觉宣言）。

#### 20. `ENV_CARTER_KITCHEN_CANDLE` — 2036 停电夜卡特家烛光木质厨房餐厅
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 无人空镜）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_carter_kitchen_candle.png`
- **视觉规格**：真实朴素、略带岁月磨损感的工薪军官家庭木质厨房兼餐厅（停电夜，全屋电灯熄灭）。**画面中央**是一张温润旧木餐桌，桌上立着两根正在滴蜡的普通白色粗蜡烛，投下整间屋子唯一温暖摇曳的 **2300K 暖金烛光**（桌旁留白便于合成摊开的电网曲线与黄铜测时计）；**背景偏左**是半隐在暖暗阴影里的旧布艺沙发，椅背上随意搭着一条朴素深灰针织薄毯；**画面右侧**是一扇带冷雨珠的深色窗框窗户，透过夜幕隐约可见远方山脊上常亮的盟军冷蓝军工冷却塔微光。室内暖金与窗外冷蓝构成无声对峙。**无人空镜，零文字。**
- **关联场次**：S08（停电夜厨房烛光独坐/对峙）, S09（通往卧室走廊氛围衔接）。

#### 21. `ENV_ALLIED_BRIDGE_2035` — 2035 暴雨夜盟军巡洋舰舰桥内部
- **状态**：`DERIVED_FROM_EXISTING`（P1，16:9 无人空镜）
- **锁定参考路径（1 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-crossfire-start-r2.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_allied_bridge_2035.png`
- **视觉规格**：2035 浮岛外海 120km 混战之夜的盟军巡洋舰装甲舰桥内部。**画面左侧**为大面积向内微倾的厚重防弹观察舷窗，暴雨疯狂抽打玻璃并留下水流痕迹，窗外是漆黑狂暴的海面与远处三方混战中燃烧的橘红炮火反光；**舰桥内部**采用冷硬深蓝灰钢板与工业管线架构，中右侧排布着厚重的物理按键控制台与哑光屏幕，散发出冷青蓝色仪表环境光与几枚克制闪烁的**暗红色火控锁定/停火警示指示灯**。**严禁任何可读屏幕字符或字母，无人空镜。**
- **关联场次**：S05（舰桥奉“不能打”密令避战与苏军开火冲击）。

#### 22. `ENV_REEF_SUB_DOCK_2035` — 2035 岛礁地下秘密撤离坞洞库
- **状态**：`DERIVED_FROM_EXISTING`（P1，16:9 无人空镜）
- **锁定参考路径（1 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-evac-start.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_reef_sub_dock_2035.png`
- **视觉规格**：藏匿于伪装浮礁钢铁外壁之下的未来科技生物科技子公司地下海湾撤离坞洞库。潮湿滴水的巨型深灰钢筋混凝土弧形洞壁与承重钢桁架，顶部与侧壁的**红白防爆应急警报灯高频闪烁**，穿透翻滚弥漫的战损灰白浓烟与低温管道泄出的白雾；**画面右侧**漆黑波动的室内海水泊位旁，紧靠着一艘造型利落冷峻的**银灰涂装未来科技高速撤离快艇**，湿滑的混凝土码头边缘散落着几只待装运的密封低温金属箱。**严禁任何公司名称标牌或字母编号，无人空镜。**
- **关联场次**：S06（盟军仓皇撤离部分实验品与数据）。

#### 23. `ENV_SENATE_STEPS_RAIN` — 2036 暴雨清晨市政/参议院大楼花岗岩石阶
- **状态**：`NEW_ASSET_REQUIRED`（P1，16:9 无人空镜）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_senate_steps_rain.png`
- **视觉规格**：《边境杀手》×《安多》政治冷峻美学。2036 年暴雨倾盆的铅灰色清晨，一座庄严、冷酷的新古典主义粗粝灰花岗岩市政/参议院大楼门前宽阔石阶。急雨在深湿花岗岩台阶与底部广场积起冷冽水洼，数道被风吹得绷紧微颤的**素色无字黄色警戒带**横向拦在石阶中下段不锈钢临时隔离桩之间；**画面右侧**浓重冷灰雨雾之中，静静停泊着**两辆毫无牌照、深黑哑光漆面的行政公务轿车模糊剪影**（车灯微亮）。整幅画面肃杀、死寂、窒息，**零血迹、零尸体、零警戒带文字、无人空镜**。
- **关联场次**：S07（军工复合体抹除国内主和/追责声音的冷峻留白）。

#### 24. `ENV_FUSION_LAB_ALLIED` — 2037 盟军机密融合中心
- **状态**：`DERIVED_FROM_EXISTING`（P1，16:9 无人空镜）
- **锁定参考路径（1 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_CHIP_INSERT-x-chip-insert.jpg`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_fusion_lab_allied.png`
- **视觉规格**：高度机构化、冷酷精密的盟军最高机密 AI 指挥官融合实验室。极简哑光冷白复合材料与深石板灰金属嵌缝构筑的对称手术/实验大厅，顶部柔和均匀的 `5800K` 临床无影光带；**大厅正中央**矗立着一张精密人体工学钛灰与深蓝皮垫**神经接入椅**，椅背上方精准垂落多束细密、泛着微弱**冰青蓝光传导微芒的光纤接入线束与机械定位微臂**；**画面右侧**是一整面高大的半透明磨砂防弹隔离观察窗（模糊透出外部观察席冷暗轮廓）；**纵深后景**是一面暗淡哑光深灰金属档案记录墙（纯几何模块格栅，**严禁文字或编号**）。**零血腥、零绿色液槽、无人空镜。**
- **关联场次**：S10（卡特接受 AI 算力芯片改造成为融合体）。

#### 25. `ENV_DEEPSEA_CLUSTER` — 盟军深海低温算力集群与伽马质子供能缆网
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/BG_DEEPSEA-bg-deepsea-v2.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/X_DEEPSEA_FLOW-x-deepsea-flow.jpg`
- **视觉锁定**：深海海底依托低温海水散热与未来科技“伽马质子”供能的巨型盟军算力阵列，构成 2023–2034 盟军初代推理 AI 爆发与高能耗军工扩张的视觉证据。
- **关联场次**：S03。

#### 26. `ENV_FLOATING_REEF_2035` — 2035 浮岛外海 120km 混战海域与钢铁外壁浮礁
- **状态**：`REUSE_EXISTING`
- **核实复用路径**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-ambush-start.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-crossfire-start-r2.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/REEF_INTACT_START-reef-intact-start-v1.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/S_REEF-reef-reveal-v1.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/images/d23-evac-start.png`
- **视觉锁定**：严格复用既定主 CG 战区影像锚点，涵盖伏击起火、苏盟交火破裂、完好伪装岛礁、火箭炮轰开露出钢铁外壁与盟军败退撤离全流程。
- **关联场次**：S05, S06。

#### 27. `ENV_HOMEFRONT_PLAZA_2035` — 2035 战后灰雨都市广场与暖光无字宣传巨屏
- **状态**：`NEW_ASSET_REQUIRED`（P2，16:9 无人空镜）
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/env_homefront_plaza_2035.png`
- **视觉规格**：2035 浮岛战役后表面粉饰太平、实则冰冷疲惫的盟军大都市灰雨广场。低沉铅灰阴雨笼罩粗犷深灰石材与混凝土高楼立面，**画面左上方**一座威严的政府/商业大厦外墙上镶嵌着巨大的建筑级 LED 宣传巨屏——屏幕正播放着刻意营造“我们没有输”虚假盛世感的**暖金与暖白礼花绽放及抽象威严的几何光影剪影**（**严格零文字、零字母标语、零旗帜徽标，所有新闻或宣传字幕留待后期排版**）；**画面下方**是空荡湿漉漉、泛着冷灰积水并倒映着一丝虚伪暖金光斑的开阔石板广场。**无人空镜。**
- **关联场次**：S07（虚假胜利内宣与参议院石阶暗杀蒙太奇对比）。

---

### D. 载具与军备资产 (`VEH_*`)

#### 28. `VEH_ALLIED_CRYOCOPTER` — 盟军冰冻直升机（重工业写实概念图）
- **状态**：`DERIVED_FROM_EXISTING`（P2，16:9 载具概念设定）
- **锁定参考路径（2 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_COLD-cold-prism-v1.png`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_ZEUS-zeus-air-v1.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/veh_allied_cryocopter_concept.png`
- **视觉规格**：严格去卡通化的写实重工业 RA3 盟军冰冻直升机（Cryocopter），16:9 低角度侧前方三四分之三悬停视角。采用与 `U_COLD` 及 `U_ZEUS` 同源的**深海军蓝哑光复合材料、拉丝冷银铝合金蒙皮与深炭结构骨架**；机身顶部/两侧装配厚重的**双倾转/共轴重型多叶旋翼系统**与强力涡轴进气道；机首下方悬挂一套精密硬核的**多棱镜低温冰冻射线发射器与液氮/冷却管路**，低温散热排气口正丝丝冒出真实的**淡青白色凝结霜雾**。背景为阴云大雾中的高空冷灰大气，无浮夸激光束、无机身编号字母。
- **关联场次**：S04（2035 盟军军备展示）, S11（2038 大坝立体纵深防空与减速控场）。

#### 29. `VEH_ALLIED_RESERVE_ARMOR` — 盟军预备装甲连与重型倾斜翼运输机
- **状态**：`DERIVED_FROM_EXISTING`（P2，16:9 工业编队设定）
- **锁定参考路径（2 张）**：
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_FUTURE_TANK-d23-future-tank.jpg`
  - `/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_COLD-cold-prism-v1.png`
- **落盘路径**：`/Users/kelovp/Work/tacticore-stroy/production/bastion-cut-v1/assets/veh_allied_reserve_armor_concept.png`
- **视觉规格**：服务于卡特“保留预备、稳住后方”核心战术身份的写实重工业盟军预备编队设定图。在湿润冷灰混凝土战术集结坪与晨雾山谷背景下，前景至中景依次排列：低矮厚重、棱角分明的**藏青与冷银灰涂装守护者主战坦克（Guardian Tank）**（倾斜复合装甲、单管长身管主炮、泥水履带）、敏捷紧凑的**轮式多管防空多功能步兵车（Multigunner IFV）**，以及后景坪面上展开双翼巨型引擎舱、随时起飞执行后方增援与平民撤离任务的**重型倾斜翼盟军运输机**。所有载具均具备真实焊缝、泥点雨水渍与实用拉环，**严禁任何机身编号文字、标志字母或科幻能量护盾**。
- **关联场次**：S12（2038 预备队准时切入接应后方撤离通道）。

#### 30–36. 已核实直接复用的 7 项阵营核心载具 (`REUSE_EXISTING`)
- **`VEH_ZEUS_AIRSHIP`**（盟军·宙斯战舰 · S04）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_ZEUS-zeus-air-v1.png`
- **`VEH_ALLIED_DESTROYER`**（盟军·突击驱逐舰 · S04, S05）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_ASSAULT_DESTROYER_R2-d23-assault-destroyer-r2.jpg`
- **`VEH_COLD_PRISM`**（盟军·冷棱坦克 · S11）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_COLD-cold-prism-v1.png`
- **`VEH_FUTURE_TANK`**（盟军·未来坦克 · S11）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_FUTURE_TANK-d23-future-tank.jpg`
- **`VEH_GIGA_AIR`**（升阳·超级要塞空中形态 · S05）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_GIGA_AIR-giga-air-v2.png`
- **`VEH_IRON_SEA`**（苏联·钢铁堡垒海面形态 · S05）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/U_IRON_SEA-iron-fortress-sea-v1.png`
- **`VEH_SOVIET_DREADNOUGHT`**（苏联·无畏级战舰 · S05）：`/Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/delivery/local-v2.3.2/package/references/D23_DREADNOUGHT-d23-dreadnought.jpg`

---

## 四、分批次生产执行排期（Production Batch Plan）

遵循「先定家庭/舰桥人物与核心三态信物 → 再建核心空镜舞台（先 2038 大坝后 2023 黄昏链式对齐） → 最后补全广场与盟军载具」的严格依赖顺序：

### Batch P0 — 人物定妆与核心道具（11 张，必须优先锁版）
- **P0-A（无前序依赖，可并行生成，9 张）**：
  1. `CHR_MARCUS_ENGINEER`（3:2 三视图）
  2. `CHR_MAYA_CHILD`（3:2 三视图）
  3. `CHR_CARTER_2035_BRIDGE`（3:2 三视图，引用 `source.png` + `active.png`）
  4. `CHR_CARTER_HOME_UNIFORM`（3:2 三视图，引用 `source.png` + `active.png`）
  5. `CHR_COMMS_OFFICER_2035`（3:2 设定三视图）
  6. `PRP_CHRONO_INTACT`（16:9 测时计状态1，建立表壳与无字表盘锚点）
  7. `PRP_GRID_LEDGERS`（16:9 旧皮包与纯几何电网负荷图表）
  8. `PRP_CRYO_POD_CHILD_HAND`（16:9 低温转运舱霜窗幼童小手微距）
  9. `PRP_ALLIED_HOLO_TABLE`（16:9 大坝露台无字全息战术沙盘）
- **P0-B（链式依赖，严格顺序执行，2 张）**：
  10. `PRP_CHRONO_CRACKED`（链式引用 `prp_chrono_intact_macro.png`，新增右上对角裂纹）
  11. `PRP_CHRONO_STOPPED`（链式引用 `prp_chrono_cracked_macro.png`，深化二十年氧化包浆并静置于大坝石栏）

### Batch P1 — 核心环境空镜（8 张，全部严格无人空镜）
- **P1-A（无前序生成依赖，可并行，7 张）**：
  12. `ENV_VALLEY_DAM_2038`（引用 `source.png` + `X_BASTION_COMMAND_START`，建立大坝建筑基准）
  13. `ENV_VALLEY_TOWN_BLACKOUT`（2034 停电山谷与远山冷蓝军工塔）
  14. `ENV_CARTER_KITCHEN_CANDLE`（2036 停电夜烛光厨房餐厅）
  15. `ENV_ALLIED_BRIDGE_2035`（引用 `d23-crossfire-start-r2.png`，2035 巡洋舰舰桥内部）
  16. `ENV_REEF_SUB_DOCK_2035`（引用 `d23-evac-start.png`，2035 岛礁地下秘密撤离坞）
  17. `ENV_SENATE_STEPS_RAIN`（2036 暴雨清晨市政/参议院花岗岩石阶）
  18. `ENV_FUSION_LAB_ALLIED`（引用 `X_CHIP_INSERT-x-chip-insert.jpg`，2037 盟军机密融合中心）
- **P1-B（链式依赖，待 `ENV_VALLEY_DAM_2038` 锁版后执行，1 张）**：
  19. `ENV_VALLEY_DAM_2023_DUSK`（链式引用 `env_valley_dam_2038.png`，同一大坝建筑转 2023 晴朗暖金黄昏 + 下游万家灯火）

### Batch P2 — 广场空镜与盟军载具概念（3 张，可并行）
20. `ENV_HOMEFRONT_PLAZA_2035`（2035 战后灰雨都市广场与暖光无字宣传巨屏）
21. `VEH_ALLIED_CRYOCOPTER`（引用 `U_COLD` + `U_ZEUS`，盟军冰冻直升机）
22. `VEH_ALLIED_RESERVE_ARMOR`（引用 `D23_FUTURE_TANK` + `U_COLD`，盟军预备装甲连与倾斜翼运输机）

---

## 五、前期资产质检与交接门禁（QA Gate）
- [ ] **零文字与零乱码门禁**：逐张核查全部 22 张新图，重点核查 `PRP_CHRONO_*` 三态表盘（严禁任何数字与品牌字）、`PRP_GRID_LEDGERS`（纯几何折线无字）、`PRP_ALLIED_HOLO_TABLE`（零 UI 字符）、`ENV_HOMEFRONT_PLAZA_2035`（宣传屏零标语）、`ENV_SENATE_STEPS_RAIN`（警戒带零英文字母、黑车无牌照）、`VEH_*`（机身无字母编号）。
- [ ] **卡特多时期身份门禁**：`CHR_CARTER_2035_BRIDGE`（42岁）与 `CHR_CARTER_HOME_UNIFORM`（43岁）必须与 `source.png` / `active.png` 骨相一致，且严格保持“植入前无神经蓝光、无重型护肩甲”的清晰时间区分。
- [ ] **三态测时计物理连续门禁**：`PRP_CHRONO_INTACT` → `PRP_CHRONO_CRACKED` → `PRP_CHRONO_STOPPED` 必须一眼可辨为同一枚黄铜机械测时计，裂纹位置（表镜右上对角）在状态2与状态3之间保持严格一致。
- [ ] **空镜洁净度门禁**：全部 9 张环境新图（8 张 P1 + 1 张 P2 `ENV_HOMEFRONT_PLAZA_2035`）及 `PRP_ALLIED_HOLO_TABLE` 必须 **0 人物入画**，确保后续分镜首帧合成不发生多余路人穿帮。
- [ ] **Canon 与美学门禁**：无二次元、无赛博霓虹、无魔法能量护盾、无血腥画面、无虚构子公司/总科学家/下令者姓名文字，严格保持《安多》×《边境杀手》×《沙丘》冷峻实拍电影胶片质感。
