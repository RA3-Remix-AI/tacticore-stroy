# 铁锤（HAMMER）片头 Cut v1 — 分镜与资产总规划

> 状态：草案 v1（待对齐逐镜细节与俄文台词）
> 更新日期：2026-12-04
> 叙事基线：[Remix-AI 故事蓝本 v0.9](../../../docs/story-bible.md)

---

## 一、 核心制作口径

| 维度 | 确认口径 |
| :--- | :--- |
| **目标时长** | `60–90s`（当前按 **85s / 10 镜接力** 编排，可按最终俄文台词微调） |
| **视听参考** | 《导火线》片头压迫感与硬派节奏 × 《1917》伪一镜到底连续运镜 × 《流浪地球》重工业宏大尺度 |
| **BGM 母带** | `production/hammer-cut-v1/music/sources/h2ClGuQWaks.wav`（《导火线》陈光荣原声，原长 `171.14s`，剪辑段：`0:00–1:17` + 原曲 `2:42–2:51` 骤停收尾 ≈ `85s`） |
| **旁白与字幕** | **俄文配音**（沙哑老兵声线，克制/沧桑/铁血自述）+ 后期中俄双语字幕（画面内不烧录任何 AI 生成文字） |
| **AI 生成链路** | **Google Flow MCP**（已在线）：先用 `Nano Banana`（0 积分）生成每一镜首/尾锚点图并核验 RA3 单位外形，再报清积分预算后用 `Omni 1.2 Flash` 通过 `chain_previous: true` + `first_frame / last_frame` 无缝串联 |
| **叙事红线** | 苏联轨道算力采用太阳能+辐射散热翼（非对流散热）；钢铁堡垒为 Remix T4 原创单位；2038 铁锤为以人类意志约束 AI 的职业军人融合体，不新增赛博义体 |

---

## 二、 伪一镜到底长镜头分镜规划（10 镜 / 约 85 秒）

运镜总轴：**近地轨道 → 高空 → 低空 → 海面 → 水下 → 滩头交火 → 海岸战壕重装 → 战壕步兵与王牌 → 地下 AI 核心机房与指挥走廊 → 总控室铁锤定格**。

| 镜号 | 时间轴 | 时长 | BGM 节奏段 | 核心画面与运镜逻辑 | 衔接转场手法（1917 隐形接力） | 俄文老兵旁白情绪位（待填台词） |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| **H01** | `0:00–0:09` | 9s | 低伏点音起势 | **苏联轨道 AI 推理卫星**：贴近背光装甲与缓缓展开的深色辐射散热翼、蓝色太阳能翼阵，随后镜头急速转向地球并俯冲扎进厚重云层。 | 利用白/灰厚云层遮蔽全屏完成自然衔接 | 定调开场（1–2 短句：老兵冷静切入，算力已上天，战争从未结束） |
| **H02** | `0:09–0:17` | 8s | `0:10` 起拍跃迁 | **高空 · 米格战机（MiG）特写**：冲破云底瞬间，苏联米格战机编队贴镜呼啸掠过，机鼻、进气道与暗红星涂装特写，镜头顺势压低跟随俯冲。 | 沿战机尾流与低空云雾下压切入下方阴影 | 交代苏联空天压制与战场推进的压迫感 |
| **H03** | `0:17–0:25` | 8s | `0:18–0:23` 递进 | **低空 · 基洛夫空艇（Kirov）特写**：从云底压出巨型基洛夫空艇的鲨鱼嘴艇首与庞大装甲艇身（《流浪地球》巨物压迫感），镜头贴艇腹一路滑向下方怒海。 | 以巨大艇腹暗影掠过镜头顶部自然压到海面 | 交代钢铁巨兽阴影下的老兵视角与战线重量 |
| **H04** | `0:25–0:33` | 8s | 节奏持续推进 | **海面 · 无畏级战舰（Dreadnought）与舰队**：贴着冷灰浪尖掠过无畏舰标志性三座 V4 导弹发射架及护航重舰编队，侧前方一艘潜艇正压浪下潜。 | 跟随潜艇尾流顺势扎入海面浪花 | 点出海上推进与多军种协同的沉重代价 |
| **H05** | `0:33–0:42` | 9s | 推向爆发前夜 | **水下潜航 → 破水登岸**：镜头钻入冰冷暗绿海水，水下近距离掠过**阿库拉潜艇（Akula）**轮廓与鱼雷尾流，随即急速上浮破开浪幕冲向炮火滩头。 | 入水气泡墙 + 破水浪花作为两次天然隐形遮挡 | 短停呼吸位（水下闷响 + 低沉短句，拉满窒息与蓄力感） |
| **H06** | `0:42–0:51` | 9s | 战火全面拉开 | **滩头交火 · 钢铁堡垒 vs 升阳浮岛堡垒**：破水落岸，**Remix T4 钢铁堡垒（Iron Fortress）**在岸线重火齐射，与远方/海天交界处压来的**升阳浮岛堡垒（超级要塞）**激烈对轰，弹道与黑烟翻涌。 | 借近处炮火黑烟/滩头掩体边缘无缝甩入海岸线 | 点出 2035 以来最残酷的正面绞杀与钢铁意志 |
| **H07** | `0:51–1:00` | 9s | `0:55` 第一轮高能爆发 | **海岸线 → 战壕重装**：镜头压低切入海岸线防线与反坦克壕沟，贴着泥浆与履带依次高速掠过推进中的**天启坦克（Apocalypse Tank）**双管重炮与**铁锤坦克（Hammer Tank）**吸血光束/炮塔。 | 借坦克车体/弹坑烟雾侧移切入战壕内部 | 短促有力，把大片音频空间让给 BGM 重拍与履带炮火 SFX |
| **H08** | `1:00–1:09` | 9s | 高能段持续推压 | **战壕一线群像（1917 战壕跟拍）**：低机位沿泥泞战壕贴身滑行，依次掠过依托沙袋射击的**动员兵（Conscript）**、仰射高空的**防空步兵（Flak Trooper）**、以及狙击掩体中冷静瞄准的**娜塔莎（Natasha）**，随即冲进厚重防爆钢门。 | 穿入防爆钢门暗影，外景火光切换为地下红光 | 落回“人”的视角：再先进的 AI，填战壕、扛炮火的依然是血肉之躯 |
| **H09** | `1:09–1:17` | 8s | 高能后段收束 | **地下战略指挥部 · 集中式 AI 核心机房 → 内部走廊**：进入巨大地下工业穹顶，呈现苏联**集中式 AI 核心房间**（巨型暗红散热管阵、算力塔与指示灯，硬核工业风），镜头不停顿穿过核心室，沿内部战略指挥走廊一路向总控大门推进。 | 走廊纵深推进，直穿总控室厚重门扉 | 交代人机融合与算力真相：机器算得出胜率，但算不出谁该活下来 |
| **H10** | `1:17–1:25` | 8s | 尾声压迫 → `1:23` 骤停 | **总控指挥室 → 铁锤（维克托·莫罗佐夫）定格**：推入昏暗红橙侧光的总控室，越过战术地图台，稳稳锁定**铁锤**本人——戴手套的手按实桌面、眉骨旧伤、沉稳抬眼直视镜头；BGM 骤停切黑底硬字落版：**HAMMER / ВИКТОР МОРОЗОВ**。 | 最终落定，硬切黑场与标题卡 | 终句自述（1 句狠而克的收尾定调，留白给片名） |

---

## 三、 苏联单位与场景参考资产盘点（对标 RA3 实际造型 + Remix 资产）

生图原则：所有 RA3 原版单位必须先拿到**原版真实单位参考图**再通过 Flow `Nano Banana` 生成写实电影级定妆/首帧图，确保轮廓、炮管、涂装不走形。本批 7 类 RA3 单位（14 张高清图）已拉取并经 `ffprobe` 校验通过，溯源见 `production/hammer-cut-v1/references/soviet-ra3/source-manifest.json`。

| 镜号 | 涉及单位 / 场景 | 已入库参考资产 | 状态 |
| :--- | :--- | :--- | :--- |
| **H01** | 苏联轨道 AI 卫星 | `production/intro-cg-v2/assets/expansion-v2.2/x-orbit-folded.jpg`<br>`production/intro-cg-v2/assets/scenes/bg-orbit-v2.png`<br>`production/intro-cg-v2/video-v2.3.2/delivery/package/videos/V2S03.mp4` | 就绪 |
| **H02** | 米格战机（MiG Fighter） | `production/hammer-cut-v1/references/soviet-ra3/mig-fighter-concept.jpg`（1080×819）<br>`production/hammer-cut-v1/references/soviet-ra3/mig-fighter-game.png`（1630×872）<br>`production/intro-cg-v2/references/units/soviet/mig31-story-2020.jpg`（备选） | 就绪 |
| **H03** | 基洛夫空艇（Kirov Airship） | `production/hammer-cut-v1/references/soviet-ra3/kirov-airship-game.png`（1736×743）<br>`production/hammer-cut-v1/references/soviet-ra3/kirov-airship-main.png`（1284×739） | 就绪 |
| **H04** | 无畏级战舰（Dreadnought） | `production/intro-cg-v2/references/canon-v2.3/dreadnought-concept.png`<br>`production/intro-cg-v2/references/canon-v2.3/dreadnought-game.png`<br>`production/intro-cg-v2/assets/detail-v2.3/d23-dreadnought.jpg` | 就绪 |
| **H05** | 阿库拉潜艇（Akula Sub） | `production/hammer-cut-v1/references/soviet-ra3/akula-sub-concept.png`（1494×798）<br>`production/hammer-cut-v1/references/soviet-ra3/akula-sub-game.png`（861×501） | 就绪 |
| **H06** | Remix 钢铁堡垒 & 升阳浮岛堡垒 | `production/intro-cg-v1/assets/units/iron-fortress-land-v1.png` / `iron-fortress-sea-v1.png`<br>`production/intro-cg-v2/references/units/anchors/iron-fortress-gameplay.jpg`<br>`production/intro-cg-v1/assets/units/giga-sea-v1.png` / `giga-air-v2.png`<br>`production/intro-cg-v2/references/units/anchors/giga-air-gameplay.jpg` | 就绪 |
| **H07** | 天启坦克 & 铁锤坦克 | `production/hammer-cut-v1/references/soviet-ra3/apocalypse-tank-concept.png`（1024×625）<br>`production/hammer-cut-v1/references/soviet-ra3/apocalypse-tank-game.png`（1574×903）<br>`production/hammer-cut-v1/references/soviet-ra3/hammer-tank-concept.png`（1024×740）<br>`production/hammer-cut-v1/references/soviet-ra3/hammer-tank-game.png`（1490×929） | 就绪 |
| **H08** | 动员兵、防空步兵、娜塔莎 | `production/intro-cg-v2/references/canon-v2.3/conscript-concept-large.jpg` / `d23-conscript.jpg`<br>`production/hammer-cut-v1/references/soviet-ra3/flak-trooper-game.png`（1140×862） / `flak-trooper-main.png`（959×826）<br>`production/hammer-cut-v1/references/soviet-ra3/natasha-concept.png`（2467×3143） / `natasha-game.png`（1090×865） | 就绪 |
| **H09** | 集中式苏联 AI 核心机房 & 指挥走廊 | `production/hammer-cut-v1/assets/keyframes-v1/H09-ai-core-chamber.jpg`（1376×768） | 已出定妆首帧 |
| **H10** | 总控指挥室 & 铁锤本人 | `assets/commanders/hammer/source.png`<br>`assets/commanders/hammer/motion.mp4`<br>`assets/commanders/hammer/turnarounds/v1/active.png` | 就绪 |

---

## 四、 后续执行步骤（待确认后按序推进）

1. ~~**补齐 RA3 缺失单位参考图**~~（已完成：7 类 14 张高清图已归档至 `production/hammer-cut-v1/references/soviet-ra3/` 并通过 `ffprobe` 校验）
2. ~~**生成 H01–H10 电影级首帧锚点图**~~（已完成：10 张 `1376×768` 16:9 写实首帧已归档至 `production/hammer-cut-v1/assets/keyframes-v1/`，总览拼贴为 `contact-sheet-keyframes-v1.jpg`，待人工审核定稿或单镜微调）
3. **对齐俄文老兵旁白自述稿**：按 85 秒容量（俄文慢速沙哑老兵语速约 `110–130` 词）定中文意思 → 译地道俄文军语 → 逐镜卡秒分配。
4. **预算确认 + 视频接力生成**：汇总视频模型所需总积分，经确认后批量生成并拼接、混入《导火线》BGM、战地音效、俄文老兵配音与双语字幕。
