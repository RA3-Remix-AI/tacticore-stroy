# 180秒32镜CG：资产拆解 v2.1
故事基线v0.9；绑定storyboard SHA256 `5f766ec89825a10fc3547c2d94322e3fa7aa1dd26f16b65ffd252b14f0d9ab52`。本轮未上传、未提交视频。
共48项资产，实际存在48项，缺0项。原新场景计划18项（17个关键场景＋1个按需物件），另新增4张镜头起态图。文件存在不代表徽记/画面/动作已审核。
## 场景与身份分工
- 普通多图用第一张/第二张明确场景与身份分工，默认omni2Video；不使用未经CLI确认的@图片别名。
- 每个非档案镜优先第一张完整场景，后接最关键主体身份，通常2–4张，最多5张；同身份多图不能挤掉空间场景。
- 人物只用单人source.png/必要时portrait，禁止三视图和多人面板。
- firstframe2Video仅适用于一张已合成完整空间与全部主体的准确首帧，不能把单人/机甲海报等同复杂战场首帧。
- 缺场景即blocked_missing_scene，不用单位海报假充战场。
- 已有图是视觉草案，不等于canon或视频动作验证。

P_FINALE复用P_MASTER；新增苏联、盟军各自军港离港完整场景，单位海报不能替代。
## 资产状态
| ID | 用途 | 状态 | 真实／计划路径 |
|---|---|---|---|
| U_IRON_LAND | 苏联钢铁堡垒陆形身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/iron-fortress-land-v1.png |
| U_IRON_SEA | 苏联钢铁堡垒海形身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/iron-fortress-sea-v1.png |
| U_GIGA_AIR | 升阳超级要塞空形身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/giga-air-v2.png |
| U_GIGA_SEA | 升阳超级要塞海形身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/giga-sea-v1.png |
| U_ZEUS | 盟军宙斯空舰身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/zeus-air-v1.png |
| U_CAST | 原创铸锚回收车身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/cast-anchor-v1.png |
| U_COLD | 原创寒棱护航艇身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/cold-prism-v1.png |
| U_CRIMSON | 原创赤鳍突击艇身份 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/units/crimson-fin-v1.png |
| S_REEF | 浮礁露钢壁场景；只作为具体揭露镜参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/scenes/reef-reveal-v1.png |
| S_LAB | 地下实验基地发现；入口/走廊空间参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v1/assets/scenes/lab-discovery-v1.png |
| C_HAMMER | hammer单人身份、面貌、制服 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/assets/commanders/hammer/source.png |
| C_BASTION | bastion单人身份、面貌、制服 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/source.png |
| C_GHOST | ghost单人身份、面貌、制服 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png |
| BG_ORBIT | 苏联轨道计算设施。近处单颗卫星与远处有序星群；地球弧线为背景。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/bg-orbit-v2.png |
| BG_DEEPSEA | 盟军深海计算设施。前景维护ROV，中景密封计算舱与实体电缆，远景供能和热交换。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/bg-deepsea-v2.png |
| BG_NANOFAB | 升阳芯片制程突破。近景晶圆与机械手，中景白红制程设备，远景洁净厂房。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/bg-nanofab-v2.png |
| P_MASTER | 浮岛2.0海陆空总览。海上实体浮岛、舰阵、甲板行军、上方空中要塞，纵深清楚。 阅兵仅为即将奔赴前线的升阳部队，舰列朝外海集结。 | generated_requires_revision | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-master-v2.png |
| P_LAND | 升阳甲板重装方阵。履带海啸、拳臂鬼王、持刀浪人及铳鬼分不同队列。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-land-v2.png |
| P_INFANTRY | 升阳甲板步兵方阵。弓箭少女的弓和背旗近景，普通步兵队列延伸，远方重机甲作尺度。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-infantry-v2.png |
| P_AIR | 升阳空军阅兵高层。超级要塞空形为主，原CG可见未命名旋翼小机作远景陪衬，海岛在下方。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-air-v2.png |
| P_NAVAL | 升阳海军阅兵低层。超级要塞海形和旧版剃刀舰队，海翼潜航剪影与分列尾流。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-naval-v2.png |
| B_APPROACH | 苏盟联合舰队接近伏击区。苏联重装与盟军水面舰队接近同一海域，海雾中的阵线逐渐显出。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-approach-v2.png |
| B_AMBUSH | 升阳远距离伏击与苏军受创。升阳要塞位于远景威胁源，近景苏军舰队受击，海上尺度明确。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-ambush-v2.png |
| B_RETREAT | 盟军奉命避战。盟军舰艇偏离交战轴线，苏军受击区留在背景，隐藏设施不立即全露。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-retreat-v2.png |
| B_BREAK | 苏军向盟军开火、表面合作破裂。可见苏联炮火转向盟军方向，双方舰体与之前航向连续。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-break-v2.png |
| B_LANDING | 苏升分据岛礁登陆。一方登陆队进入同一具体岛礁入口，另一方远处不同岛礁，场面空间清楚。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-landing-v2.png |
| E_MACHINE_RETREAT | 机器AI回避战争。可见机械载具偏离交战路线，远方有限局部战斗，试验观察环境是后景。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-machine-retreat-v2.png |
| E_HUMAN_CONSTRAINT | 人体寄宿演进与意志约束。普通成年士兵受试的封闭设备/失败痕迹，稳定阶段指挥界面由人控制。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-human-constraint-v2.png |
| E_PROFIT | 军工财政与社会代价。宏大军工生产、封闭拨款/订单交易空间与远方普通工人形成利益对比。 | generated_requires_revision | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-profit-v2.png |
| R_KING | 鬼王原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/king-oni-2018.jpg |
| R_RONIN | 钢铁浪人原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/steel-ronin-2018.jpg |
| R_CENTURION | 铳鬼原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/centurion-2019.jpg |
| R_TSUNAMI | 海啸坦克原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/tsunami-2018.jpg |
| R_ARCHER | 弓箭少女原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/archer-maiden-mesh037.png |
| R_WARRIOR | 帝国武士原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/imperial-warrior-2018.jpg |
| R_TANKBUSTER | 坦克杀手原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/tank-buster-2018.jpg |
| R_RAZOR | 剃刀巡洋舰（旧文原称）原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/razor-cruiser-2018.jpg |
| R_SEAWING | 海翼潜艇（水中态）原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/sea-wing-submerged-2018.jpg |
| R_ROTOR | 原RA3阅兵旋翼flyer（暂不命名）原始造型参考 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/references/units/empire/ra3-parade-air-37s.jpg |
| O_SOVIET_EMBER_BARGE | 砧火模块火箭驳船：沿岸/舰队纵深火力支援，便于船坞批量制造、替换整组火箭弹箱。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/ember-barge-v2.png |
| O_ALLIED_PRISM_FALCON | 棱隼垂直起降无人截击机：舰队/基地近程制空拦截与护航；短距起降和有限拦截弹药。 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/prism-falcon-v2.png |
| O_EMPIRE_TIDE_SPINE | 潮脊四足两栖导弹支援机：岛链/登陆岸线的移动导弹支援，随海军机动在浅岸与码头建立有限火力窗口。 | generated_pending_visual_review | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/tide-spine-v2.png |
| B_SOVIET_DEPART | 苏联舰队整备离港 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-soviet-depart-v2.png |
| B_ALLIED_DEPART | 盟军舰队整备离港 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-allied-depart-v2.png |
| B_EVAC_CARGO_START | 同舰舱内视角、箱体尚在门槛外的装载起态 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-evac-cargo-start-v1.png |
| LAB_DOOR_START | 实验室隔离门半闭起态 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/lab-door-start-v1.png |
| LAB_BURNT_DOCUMENT_START | 烧损无字研究资料、半卷纸页和成年调查者手套起态 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/lab-burnt-document-start-v1.jpg |
| REEF_INTACT_START | 完整岩层、命中前同机位起态 | existing_visual_reference | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/reef-intact-start-v1.png |

## 逐镜引用与缺口
| 镜头 | 场景/身份引用 | 缺失文件 | 剪辑/生成秒数 |
|---|---|---|---|
| V2S01 | ARCHIVE_SOVIET_ARMOR | 无 | 5/0 |
| V2S02 | ARCHIVE_EMPIRE_ARMADA | 无 | 5/0 |
| V2S03 | BG_ORBIT | 无 | 6/6 |
| V2S04 | BG_DEEPSEA | 无 | 6/6 |
| V2S05 | BG_NANOFAB | 无 | 5/5 |
| V2S06 | ARCHIVE_EMPIRE_ARMOR | 无 | 5/0 |
| V2S07 | P_MASTER, U_GIGA_SEA, U_GIGA_AIR, R_KING, R_ARCHER | 无 | 7/7 |
| V2S08 | P_LAND, R_KING, R_RONIN, R_CENTURION, R_TSUNAMI | 无 | 6/6 |
| V2S09 | P_INFANTRY, R_ARCHER, R_WARRIOR, R_TANKBUSTER | 无 | 6/6 |
| V2S10 | P_NAVAL, U_GIGA_SEA, U_CRIMSON, R_RAZOR, R_SEAWING | 无 | 7/7 |
| V2S11 | P_AIR, U_GIGA_AIR, R_ROTOR | 无 | 6/6 |
| V2S12 | P_NAVAL, U_CRIMSON | 无 | 6/6 |
| V2S13 | B_SOVIET_DEPART, U_IRON_SEA | 无 | 3/4 |
| V2S14 | B_ALLIED_DEPART, U_COLD, U_ZEUS | 无 | 3/4 |
| V2S15 | P_MASTER, U_GIGA_AIR, R_ROTOR | 无 | 8/8 |
| V2S16 | B_APPROACH, U_IRON_SEA, U_ZEUS | 无 | 6/6 |
| V2S17 | B_AMBUSH, U_GIGA_AIR, U_IRON_SEA | 无 | 6/6 |
| V2S18 | B_RETREAT, B_APPROACH | 无 | 5/5 |
| V2S19 | B_BREAK, B_APPROACH | 无 | 5/5 |
| V2S20 | REEF_INTACT_START, S_REEF | REEF_INTACT_START | 5/5 |
| V2S21 | B_BREAK, B_AMBUSH, B_RETREAT, S_REEF | 无 | 6/6 |
| V2S22 | B_EVAC_CARGO_START, B_RETREAT, S_LAB | 无 | 7/7 |
| V2S23 | B_LANDING, S_REEF | 无 | 6/6 |
| V2S24 | LAB_DOOR_START, S_LAB | 无 | 5/5 |
| V2S25 | LAB_BURNT_DOCUMENT_START, S_LAB | 无 | 5/5 |
| V2S26 | E_MACHINE_RETREAT | 无 | 5/5 |
| V2S27 | E_HUMAN_CONSTRAINT | 无 | 5/5 |
| V2S28 | E_PROFIT | 无 | 3/4 |
| V2S29 | C_HAMMER | 无 | 8/8 |
| V2S30 | C_BASTION | 无 | 8/8 |
| V2S31 | C_GHOST | 无 | 8/8 |
| V2S32 | TITLE | 无 | 3/0 |

## 历史图片生产记录（已被下方最新记录覆盖）
本批新增 BG_NANOFAB（升阳纳米产线）、B_SOVIET_DEPART（苏联舰队离港）两张；复用并复核 BG_DEEPSEA（盟军深海集群）与 BG_ORBIT（苏联轨道计算设施）。已存在图仅通过静帧主体/工程构型/实体阵营标识复核，视频动作尚未验证。

B_ALLIED_DEPART（盟军舰队离港）使用内置 image_gen 生成及单独重试均失败：HTTP 429 Too Many Requests，未返回图片，状态为 blocked_native_imagegen_http_429。当前实际27项存在、17项缺失。下次先重试盟军离港，再补其余16项素材。

本批提示词与输出路径见 image-generation-priority-v2.1.json；执行方式为内置 image_gen。完整实际进度见 production-progress.md。本轮未上传、未提交或生成视频；原版CG剪影剪辑尚未输出。

## 2026-10-29 镜头起态补图（回退前历史记录）

本轮使用内置 image_gen 生成3张起态图并通过独立静帧审核：

| 镜头 | 新资产 | 状态 |
|---|---|---|
| V2S20 | [完整礁石起态](../assets/scenes/reef-intact-start-v1.png) | 静帧通过；原露钢图保留作终态参考 |
| V2S22 | [撤离舰舱装载起态](../assets/scenes/b-evac-cargo-start-v1.png) | 静帧通过；箱体在门外，绞索与入舱路径可见 |
| V2S24 | [实验室隔离门起态](../assets/scenes/lab-door-start-v1.png) | 静帧通过；门叶约80%遮挡，窄缝空设备 |
| V2S25 | LAB_BURNT_DOCUMENT_START, S_LAB | 无 | 5/5 |

当前清单48项，47项文件存在、1项缺失。这是文件存在数，不是全项目验收通过数。P_MASTER/E_PROFIT仍保留原v2审核失败结论，未自动采用v3。新增3图只通过静帧审阅，未验证视频动作；32镜/180秒与视频生成165秒保持不变，全部ready/upload/submitted标记仍为false。

完整提示词、原始生成文件来源与审核记录见 [镜头起态补图提示词](image-prompts-shot-starts-v2.1.json)。旧历史缺图列表由本段覆盖，但旧图构图/身份审核问题仍保留。

## 2026-10-29 Sunburst回退补图（最新）

用户明确授权限流时使用oiioii-cli，并指定GPT-Image2.5 Sunburst（ID59）。烧损研究资料已生成并保存为原始JPEG：[V2S25烧损资料起态](../assets/scenes/lab-burnt-document-start-v1.jpg)，完整提示词沿用原补图提示词集。图片任务成功，实际扣费7积分；实验室参考图确已上传至图片生成服务，视频没有上传或提交。

本批4张补图全部落盘且通过独立静帧审核；Sunburst烧损资料的空白焦边半卷纸、成年手套待压平及实验桌材质均符合起态要求，无文字、图表或UI。仅静帧通过，动作待视频验证。当前清单48/48项文件存在；文件数不等于全项目验收数，P_MASTER/E_PROFIT原v2失败结论未改动。32镜/180秒、计划生成165秒不变，视频ready/upload/submitted仍为false。

来源、任务、参考上传和费用记录见 [补图提示词与来源](image-prompts-shot-starts-v2.1.json)、[任务结果](sunburst-burnt-document-result.json)、[实扣记录](sunburst-burnt-document-cost.json)。本段覆盖上方烧损图缺失状态；三次内置HTTP429作为历史保留。
