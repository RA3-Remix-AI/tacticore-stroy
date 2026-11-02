# intro-cg-v2 实际生产进度

更新日期：2026-10-29。剧本保持32镜、180秒；本轮仅生产静帧素材，未上传、未提交或生成视频。

本批使用内置 `image_gen`；完整原始提示词、身份参考与目标路径见 [优先提示词集](image-generation-priority-v2.1.json)。

## 已落盘与复核

| 素材 | 本批结果 | 文件 |
|---|---|---|
| BG_NANOFAB | 新增；白红产线、机械夹爪/芯片、空插座及实体升阳标识静帧复核通过 | [纳米产线](../assets/scenes/bg-nanofab-v2.png) |
| B_SOVIET_DEPART | 新增；机械海形及苏军工业港口静帧复核通过 | [苏联离港](../assets/scenes/b-soviet-depart-v2.png) |
| BG_DEEPSEA | 复用；密封计算舱、管线、换热格栅、ROV及实体鹰徽复核通过 | [深海集群](../assets/scenes/bg-deepsea-v2.png) |
| BG_ORBIT | 复用；卫星、分离的散热翼/太阳能板及实体苏联徽记复核通过 | [轨道卫星](../assets/scenes/bg-orbit-v2.png) |

静帧复核不等于视频动作验证或最终设定批准，所有镜头保持 `ready_for_submission=false`、`uploaded=false`、`submitted=false`。

## 当前阻塞

`B_ALLIED_DEPART` 使用内置 image_gen 首轮未返回图片；单独重试失败：HTTP 429 Too Many Requests。未返回图片，目标文件不存在；资产状态为 `blocked_native_imagegen_http_429`，V2S14 仍缺少该完整场景参考。未切换到 CLI/API。

## 后续接续

实际44项资产中27项存在、17项缺失。先重试盟军离港，再补其余16项：

- `P_MASTER`：浮岛2.0海陆空总览。海上实体浮岛、舰阵、甲板行军、上方空中要塞，纵深清楚。 阅兵仅为即将奔赴前线的升阳部队，舰列朝外海集结。
- `P_LAND`：升阳甲板重装方阵。履带海啸、拳臂鬼王、持刀浪人及铳鬼分不同队列。
- `P_INFANTRY`：升阳甲板步兵方阵。弓箭少女的弓和背旗近景，普通步兵队列延伸，远方重机甲作尺度。
- `P_AIR`：升阳空军阅兵高层。超级要塞空形为主，原CG可见未命名旋翼小机作远景陪衬，海岛在下方。
- `P_NAVAL`：升阳海军阅兵低层。超级要塞海形和旧版剃刀舰队，海翼潜航剪影与分列尾流。
- `B_APPROACH`：苏盟联合舰队接近伏击区。苏联重装与盟军水面舰队接近同一海域，海雾中的阵线逐渐显出。
- `B_AMBUSH`：升阳远距离伏击与苏军受创。升阳要塞位于远景威胁源，近景苏军舰队受击，海上尺度明确。
- `B_RETREAT`：盟军奉命避战。盟军舰艇偏离交战轴线，苏军受击区留在背景，隐藏设施不立即全露。
- `B_BREAK`：苏军向盟军开火、表面合作破裂。可见苏联炮火转向盟军方向，双方舰体与之前航向连续。
- `B_LANDING`：苏升分据岛礁登陆。一方登陆队进入同一具体岛礁入口，另一方远处不同岛礁，场面空间清楚。
- `E_MACHINE_RETREAT`：机器AI回避战争。可见机械载具偏离交战路线，远方有限局部战斗，试验观察环境是后景。
- `E_HUMAN_CONSTRAINT`：人体寄宿演进与意志约束。普通成年士兵受试的封闭设备/失败痕迹，稳定阶段指挥界面由人控制。
- `E_PROFIT`：军工财政与社会代价。宏大军工生产、封闭拨款/订单交易空间与远方普通工人形成利益对比。
- `O_SOVIET_EMBER_BARGE`：砧火模块火箭驳船：沿岸/舰队纵深火力支援，便于船坞批量制造、替换整组火箭弹箱。
- `O_ALLIED_PRISM_FALCON`：棱隼垂直起降无人截击机：舰队/基地近程制空拦截与护航；短距起降和有限拦截弹药。
- `O_EMPIRE_TIDE_SPINE`：潮脊四足两栖导弹支援机：岛链/登陆岸线的移动导弹支援，随海军机动在浅岸与码头建立有限火力窗口。

分镜、动作提示词、剪辑时长、价格估算与既有用户改动保持原样。原版CG源文件已存在，剪影剪辑尚未输出。

## 2026-10-29 接续文件核对

上文27/44为上一批历史快照。接续核对确认 `P_LAND`、`O_SOVIET_EMBER_BARGE` 与 `E_PROFIT` 已落盘，清单与V2S08、V2S28引用已同步，均标记 `generated_pending_visual_review`，尚未独立视觉验收。当前44项中30项文件存在、14项缺失；文件存在不代表动作、构图或设定通过。

缺失项：P_MASTER、P_INFANTRY、P_AIR、P_NAVAL、B_APPROACH、B_AMBUSH、B_RETREAT、B_BREAK、B_LANDING、E_MACHINE_RETREAT、E_HUMAN_CONSTRAINT、O_ALLIED_PRISM_FALCON、O_EMPIRE_TIDE_SPINE、B_ALLIED_DEPART。

盟军出港由当前主会话重试，本次同步未将其标为完成。全部视频仍未上传、未提交。

### 同日盟军出港重试结果

`B_ALLIED_DEPART` 已重试成功并落盘，已解除上文历史429缺图阻塞，状态为 `generated_pending_visual_review`。当前31/44项文件存在、缺13项。`P_LAND`在接续核对期间出现，可能为上一任务后台完成落盘，来源仍按内置生图记录，视觉审核待完成。上述历史剩余列表已由本段覆盖：

P_MASTER、P_INFANTRY、P_AIR、P_NAVAL、B_APPROACH、B_AMBUSH、B_RETREAT、B_BREAK、B_LANDING、E_MACHINE_RETREAT、E_HUMAN_CONSTRAINT、O_ALLIED_PRISM_FALCON、O_EMPIRE_TIDE_SPINE。

## 2026-10-29 Independent static review (latest)

Actual files: 33/44 present, 11 missing. E_PROFIT exists but requires revision; file count is not accepted-asset count. B_ALLIED_DEPART, E_MACHINE_RETREAT, E_HUMAN_CONSTRAINT, P_LAND and O_SOVIET_EMBER_BARGE passed static visual review only. All video submission/upload/readiness flags remain false.

| Asset | Review | Evidence |
|---|---|---|
| B_ALLIED_DEPART | static_visual_review_passed | Escort departing, Zeus airborne with fork prow/core, physical quay eagle, no battle. |
| E_MACHINE_RETREAT | static_visual_review_passed | Test tracks beside cover with escape space left; sparse fighting far right; adult observers behind glass. Reverse movement requires video verification. |
| E_HUMAN_CONSTRAINT | static_visual_review_passed | Adult hand on manual grip, blank uniform, empty adjacent chair, distant technician; no faction insignia or wounds. |
| P_LAND | static_visual_review_passed | Compared four source references: fist Oni, sword Ronin, white/red Centurion with vertical Gatling, single-gun tracked Tsunami remain distinct. March direction requires video verification. |
| O_SOVIET_EMBER_BARGE | static_visual_review_passed | Low broad hull, two tandem 2x3 rocket cassettes, rear control house, smaller matching barges and physical red star; original proposal only. |
| E_PROFIT | static_visual_review_failed | FAIL: three faction insignia props are prominent in foreground and Soviet/Allied marks share one factory background; should be separate blurred color props without implying common facility or contract. |

Missing: P_MASTER, P_INFANTRY, P_AIR, P_NAVAL, B_APPROACH, B_AMBUSH, B_RETREAT, B_BREAK, B_LANDING, O_ALLIED_PRISM_FALCON, O_EMPIRE_TIDE_SPINE. Additional revision: E_PROFIT.

### Additional recovered outputs and independent review

35/44 files present, 9 missing. P_MASTER and O_ALLIED_PRISM_FALCON were recovered from native generated output and copied to project paths. Prism Falcon passed static review. P_MASTER requires revision: no recognizable sea-form Giga central-tower multi-directional hull, despite visible sea-supported island and airborne oni head. Both file-presence and failed-review states are reflected in shot references; V2S07/V2S15 remain blocked for revision. E_PROFIT also remains revision-required.

Missing: P_INFANTRY, P_AIR, P_NAVAL, B_APPROACH, B_AMBUSH, B_RETREAT, B_BREAK, B_LANDING, O_EMPIRE_TIDE_SPINE.

## 2026-10-29 镜头起态补图（回退前历史记录）

本轮使用内置 image_gen 生成3张起态图并通过独立静帧审核：

| 镜头 | 新资产 | 状态 |
|---|---|---|
| V2S20 | [完整礁石起态](../assets/scenes/reef-intact-start-v1.png) | 静帧通过；原露钢图保留作终态参考 |
| V2S22 | [撤离舰舱装载起态](../assets/scenes/b-evac-cargo-start-v1.png) | 静帧通过；箱体在门外，绞索与入舱路径可见 |
| V2S24 | [实验室隔离门起态](../assets/scenes/lab-door-start-v1.png) | 静帧通过；门叶约80%遮挡，窄缝空设备 |
| V2S25 | 烧损研究资料起态 | 3次HTTP 429均无图片，仍缺失；完整提示词保留 |

当前清单48项，47项文件存在、1项缺失。这是文件存在数，不是全项目验收通过数。P_MASTER/E_PROFIT仍保留原v2审核失败结论，未自动采用v3。新增3图只通过静帧审阅，未验证视频动作；32镜/180秒与视频生成165秒保持不变，全部ready/upload/submitted标记仍为false。

完整提示词、原始生成文件来源与审核记录见 [镜头起态补图提示词](image-prompts-shot-starts-v2.1.json)。旧历史缺图列表由本段覆盖，但旧图构图/身份审核问题仍保留。

## 2026-10-29 Sunburst回退补图（最新）

用户明确授权限流时使用oiioii-cli，并指定GPT-Image2.5 Sunburst（ID59）。烧损研究资料已生成并保存为原始JPEG：[V2S25烧损资料起态](../assets/scenes/lab-burnt-document-start-v1.jpg)，完整提示词沿用原补图提示词集。图片任务成功，实际扣费7积分；实验室参考图确已上传至图片生成服务，视频没有上传或提交。

本批4张补图全部落盘且通过独立静帧审核；Sunburst烧损资料的空白焦边半卷纸、成年手套待压平及实验桌材质均符合起态要求，无文字、图表或UI。仅静帧通过，动作待视频验证。当前清单48/48项文件存在；文件数不等于全项目验收数，P_MASTER/E_PROFIT原v2失败结论未改动。32镜/180秒、计划生成165秒不变，视频ready/upload/submitted仍为false。

来源、任务、参考上传和费用记录见 [补图提示词与来源](image-prompts-shot-starts-v2.1.json)、[任务结果](sunburst-burnt-document-result.json)、[实扣记录](sunburst-burnt-document-cost.json)。本段覆盖上方烧损图缺失状态；三次内置HTTP429作为历史保留。

项目生图偏好（本轮用户明确授权）：优先使用内置image_gen；遇到限流可回退oiioii-cli，当前选择GPT-Image2.5 Sunburst（ID59）。该模型不等同于Oii Image 2.5 Pro。


## 2026-10-30 v2.2 配角、场景与动作起态扩充（现行）

24项制作用途及修复版本均已生成；旧苏舰整舰用途、旧旋翼身份、旧交叉火力撤离方向与旧盟舰转向背景航向审核失败，保留追溯，数量与实扣详见production-progress-v2.2.json。被逐镜采用的新图均已通过独立静帧审核；旧苏舰仅V2S19炮塔局部获受限许可。另复用通过审核的E_PROFIT_V3悬印起态。

32镜、180秒剪辑与165秒计划生成保持不变；完整旁白按v2.1逐字保留。每镜最多5张参考，第1张为唯一主空间，其他参考只约束指定身份或道具；各图审核使用限制已进入视频提示词。视频ready_for_submission/uploaded/submitted全部为false，静帧通过不代表动作或跨镜连续性验收。

来源与审核见 `reference-expansion-v2.2.json`、`../delivery/oiioii-handoff/generations-v2.2.json`、`../delivery/oiioii-handoff/review-v2.2.json`。v2.1完整快照保存在 `versions/v2.1-before-reference-expansion-20261030/`；原Sunburst烧损图实际7积分记录原样保留。
