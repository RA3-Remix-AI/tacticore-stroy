# 《2035 浮岛海战：钢礁之下》v3.1 融合制作总纲（实机造型 × 锁定选角 × v3.0 巨物与空间规范）

> 本手册融合用户 `v3.0` 工业级导演手册的视觉语法、物理尺度、双轴空间与声音寂静点规范，以及实测锁定资产：**保留红警 3 / Remix 0.37 实机载具造型**、**沿用已锁定的第一幕原班角色**、**采用内置浏览器 4 并发 + 程序化 3D 白模管线**。

---

## 1. 三项总原则（用户已拍板）

1. **载具与兵种**：保留 `assets/refs_16x9_1920x1080/` 中的红警 3 / Remix 0.37 实机造型轮廓，按 v3.0 真实尺度阶梯（如 280m 盟军航母、195m 宙斯、155m 钢铁堡垒、240m 海形要塞、65m 隐身驱逐舰、16m 飓风战机、1.8m 士兵标尺）生成高质量电影资产图与战损态，**不丢失红警标志性辨识度**。
2. **角色沿用（锁定原班）**：
   - `CH01` **莫罗佐夫「铁锤」**：沿用现有 `REF_CHR_morozov_2035.png` / `L03A`（黑发深色大衣舰长，手持老式黑话筒，不戴大檐帽）。
   - `CH02` **卡特「堡垒」**：沿用现有 `REF_CHR_carter_2035.png` / `L03B` / `L06_v2`（42 岁黑人女舰长，深蓝舰桥制服）。
   - `CH07` **盟军女通讯官**：沿用现有 `REF_CHR_comms_allied_2035.png` / `L06_v2`。
   - `CH03–CH06`（神崎凛、谭雅、娜塔莎、百合子）：沿用现有 `assets/refs_16x9_1920x1080/REF_*` 原班定妆。
3. **推进顺序**：先按新逻辑完成并锁定**第一幕《天眼落雾》v3.1**（含全新 `L02a+L02b` 宙斯破云与盟北苏南双列舰队、280m 航母弹射 `L04`、座舱压迫感 `L05`、补镜 `X1` 水兵迎白光、水线巨物吐息 `L07` + 光先于声 12 帧寂静剪辑），再依次推进第二至第六幕。

---

## 2. 风格锁与 2.39:1 安全区规范（继承自 v3.0 §3.5）

- **`[STYLE-SPACE]`**: `Photoreal live-action film still, large-format digital cinema camera, composed for 2.39:1 inside a 16:9 frame. Hard unfiltered sunlight in vacuum, pure black shadows, no atmospheric haze, razor-sharp detail, real spacecraft engineering: gold thermal foil, radiator panels, truss structures. No text, no logos, no flags, no watermark, no lens flare stars, no game-render look.`
- **`[STYLE-SEA]`**: `Photoreal live-action film still, large-format digital cinema camera with anamorphic lenses, composed for 2.39:1 inside a 16:9 frame with all key action kept inside the central 75% of the frame height. Grounded heavy-industrial military science fiction with real naval engineering detail: weld seams, rivets, rust streaks, salt stains, wet steel reflections. Volumetric rain, sea spray and haze create strong atmospheric depth. Restrained desaturated steel-teal palette, fire is the only warm colour. Natural film grain. No text, no captions, no logos, no flags, no HUD graphics, no watermark, no illustration, no game-render look.`
- **`[STYLE-INT]`**: `Photoreal live-action film still, large-format digital cinema camera, 35mm anamorphic lens, shallow depth of field, composed for 2.39:1 inside a 16:9 frame. Confined military steel interior with real engineering detail: riveted bulkheads, cable runs, worn paint, condensation, drifting haze. Practical light sources only, deep blacks, faces partly in shadow. Natural film grain. No text, no captions, no logos, no insignia, no HUD graphics, no watermark, no glowing magic effects, no game-render look.`
- **`[VNEG]`**: `In a single continuous shot, no cuts. No music. No subtitles, no on-screen text. Real-time speed unless stated otherwise. Keep every object at the size and position established in the provided frame(s).`

---

## 3. 战场空间站位（严格执行 v3.0 §4.2）

- **状态 T0（第一幕）**：摄影机恒在主轴南侧朝北拍。
  - **盟军北纵队（远列/画面上方）**：`280m 盟军航母` + `3×65m 隐身驱逐舰`，舰艏朝右；`195m 宙斯空中战舰` 悬停于舰队后上方 400m 云底。
  - **苏军南纵队（近列/画面下方）**：`2×115m 无畏级战列舰` + `155m 六足钢铁堡垒`（领航），舰艏与炮口全部朝右。
  - **前方 4km**：`600m 孤礁` 剪影 → 礁后 1.5km 是高达 `1500m` 的纯白浓雾墙（内藏 `240m 海形超级要塞` + `80m 薙刀巡洋舰`）。
- **状态 T1（第二幕末 → 第三幕）**：主轴 X（左右横飞 = 对外打升阳），背叛轴 Z（前景射向画面左后纵深 = 苏军打向西北脱离的盟军）。

---

## 4. 第一幕《天眼落雾》v3.1 分镜执行表（9 镜｜约 76s，精剪 70s）

| 镜号 | 时长 | 状态 | 白模/模式 | 核心画面、尺度与声音设计 |
| :--- | :---: | :---: | :---: | :--- |
| **L01** | 10s | 沿用锁定 | FLF | 轨道苏联算力卫星激光锁死太平洋气旋眼 → 持续垂直加速俯冲云眼。 |
| **L02a** | 6s | **全新升级** | W2 R2V | 破云瞬间头顶是 **195m 实机造型宙斯双艏舰腹**（三边出画、蓝白升力引擎、雨水成帘倒灌）→ 下降左→右横移揭示下方 **盟北（航母+3驱逐舰）/ 苏南（无畏+钢铁堡垒）双列宏大舰队** → 掠过钢铁堡垒高耸舷侧直至浓雨幕糊镜。 |
| **L02b** | 5s | **全新升级** | W1 FLF | 冲出雨幕，30m 高度贴 **155m 钢铁堡垒左舷**（顶出画、栏杆微缩水兵）前掠 → 平滑降至 **2m 水线** 停于领头 **65m 盟军驱逐舰** 舰艏右前方，船艏浪打湿镜头，右侧露出 **600m 黑色孤礁 + 1500m 纯白雾墙**。 |
| **L03A** | 6s | 沿用锁定 | W0 I2V | **锁定黑发大衣莫罗佐夫**（画左朝右、听筒贴耳半遮口、红警灯/闪电雾）俄语催促：*"Картер, мы теряем время. Вперёд, через туман!"* |
| **L03B** | 10s | 沿用锁定 | W0 FLF | **锁定女舰长卡特**（画左过肩雪花雷达 → 绕拍侧面朝右看雾墙、冷青光）英语否决并下令放飞侦察机（Whisper 逐词已验）。 |
| **L04** | 9s | **全新升级** | W2 FLF | **280m 真实比例盟军航母** 1.5m 甲板低机位暴雨弹射：微缩跪姿弹射官与蹲伏甲板兵（1.8m 标尺）+ 紧凑 16m 实机造型飓风战机左→右蒸汽弹射 → 镜头右摇跟随战机缩小为 **1500m 巨型雾墙前的一颗蓝白火星**并于第 8 秒被浓雾吞没。 |
| **L05** | 10s | **全新升级** | W1 FLF | 飓风座舱 18mm 主观：白盲平飞 → 仪表电磁干扰 → 雾墙撕开，**240m 实机造型海形超级要塞塞满整个风挡**（上层出画、冷白核心如独眼、舷边 **80m 薙刀巡洋舰像小船**），*"Wait, what the hell is—"* 断在半个音节 + 6 帧静电噪点。 |
| **L06** | 9.5s | 沿用 V3 | W0 FLF | **锁定女通讯官 → 推进焦点切女舰长卡特**：*"Falcon One, respond!"* → *"It's too quiet... All hands, battle stat—"* **话音未落窗外骤然白金爆闪震颤玻璃**，随后硬抽空 12–16 帧静音。 |
| **X1** | 2.5s | **全新补镜** | W1 I2V | **反应先于奇观**：155m 钢铁堡垒湿滑前甲板，一名微缩苏军年轻水兵站在巨型六角主炮炮根旁（1.8m vs 巨炮），朝画右凝望浓雾内部亮起冷白光，2 秒内从微光暴涨至刺眼全白，他抬手遮眼、雨滴在强光中变白。 |
| **L07** | 8s | **全新升级** | W1 FLF | 固定 3m 水线机位（钢铁堡垒左后舷，占画左 60% 且顶部出画，3 门六角主炮朝右，甲板微缩水兵）→ 雾墙右→左劈出驱逐舰宽度的白金吐息，蒸干雨幕形成透明隧道、海面犁出沸腾蒸汽沟 → **命中后 12 帧绝对静音（光先于声）** → 100m 蒸汽火柱冲天，冲击波第 5 秒掀浪打中镜头伴撕裂巨响！ |

---

## 5. 已锁定保留素材（跨幕沿用）
- **Plan B 锁定母版**：`clips/planB_locked/S38_OilSpill_Ignite_Locked.mp4`、`clips/planB_locked/S23_24_MiG_Vaporize_Locked.mp4`
- **第一幕锁定镜**：`L01_space_to_cyclone_10s.mp4`、`L03A_morozov_russian_6s.mp4`、`L03B_carter_english_10s.mp4`、`L06_v2_bridge_ambush_flash_10s.mp4`
