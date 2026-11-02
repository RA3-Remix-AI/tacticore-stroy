# 180秒32镜CG：资产拆解

故事基线v0.9；对应`storyboard.json`。本轮未上传、未提交视频。视频目标Seedance2.5／ID52／variant null／720p；实时核价22积分/秒，旧2.0价格不适用。

本稿共42项资产记录：16个新场景、v1复用单位与场景、单人角色身份、真实配角原图和3个新增原创计划。当前实际存在24项，缺18项；存在不代表动作审阅通过。

## 场景与身份分工

- 普通多图用第一张/第二张明确场景与身份分工，默认omni2Video；不使用未经CLI确认的@图片别名。
- 每个非档案镜优先第一张完整场景，后接最关键主体身份，通常2–4张，最多5张；同身份多图不能挤掉空间场景。
- 人物只用单人source.png/必要时portrait，禁止三视图和多人面板。
- firstframe2Video仅适用于一张已合成完整空间与全部主体的准确首帧，不能把单人/机甲海报等同复杂战场首帧。
- 缺场景即blocked_missing_scene，不用单位海报假充战场。
- 已有图是视觉草案，不等于canon或视频动作验证。

- P_FINALE映射P_MASTER、B_REEF映射已有S_REEF、LAB_EXISTING映射S_LAB；不要求重复生第17场景。
- S_REEF为揭露后终态，不能硬锁首帧再倒放岩层；LAB的闭门/物证近景同理只是同景重构，不把不存在动作称已有。

## 资产状态

| ID | 用途 | 状态 | 真实／计划路径 |
| --- | --- | --- | --- |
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
| BG_DEEPSEA | 盟军深海计算设施。前景维护ROV，中景密封计算舱与实体电缆，远景供能和热交换。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/bg-deepsea-v2.png |
| BG_NANOFAB | 升阳芯片制程突破。近景晶圆与机械手，中景白红制程设备，远景洁净厂房。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/bg-nanofab-v2.png |
| P_MASTER | 浮岛2.0海陆空总览。海上实体浮岛、舰阵、甲板行军、上方空中要塞，纵深清楚。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-master-v2.png |
| P_LAND | 升阳甲板重装方阵。履带海啸、拳臂鬼王、持刀浪人及铳鬼分不同队列。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-land-v2.png |
| P_INFANTRY | 升阳甲板步兵方阵。弓箭少女的弓和背旗近景，普通步兵队列延伸，远方重机甲作尺度。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-infantry-v2.png |
| P_AIR | 升阳空军阅兵高层。超级要塞空形为主，原CG可见未命名旋翼小机作远景陪衬，海岛在下方。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-air-v2.png |
| P_NAVAL | 升阳海军阅兵低层。超级要塞海形和旧版剃刀舰队，海翼潜航剪影与分列尾流。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/p-naval-v2.png |
| B_APPROACH | 苏盟联合舰队接近伏击区。苏联重装与盟军水面舰队接近同一海域，海雾中的阵线逐渐显出。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-approach-v2.png |
| B_AMBUSH | 升阳远距离伏击与苏军受创。升阳要塞位于远景威胁源，近景苏军舰队受击，海上尺度明确。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-ambush-v2.png |
| B_RETREAT | 盟军奉命避战。盟军舰艇偏离交战轴线，苏军受击区留在背景，隐藏设施不立即全露。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-retreat-v2.png |
| B_BREAK | 苏军向盟军开火、表面合作破裂。可见苏联炮火转向盟军方向，双方舰体与之前航向连续。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-break-v2.png |
| B_LANDING | 苏升分据岛礁登陆。一方登陆队进入同一具体岛礁入口，另一方远处不同岛礁，场面空间清楚。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/b-landing-v2.png |
| E_MACHINE_RETREAT | 机器AI回避战争。可见机械载具偏离交战路线，远方有限局部战斗，试验观察环境是后景。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-machine-retreat-v2.png |
| E_HUMAN_CONSTRAINT | 人体寄宿演进与意志约束。普通成年士兵受试的封闭设备/失败痕迹，稳定阶段指挥界面由人控制。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-human-constraint-v2.png |
| E_PROFIT | 军工财政与社会代价。宏大军工生产、封闭拨款/订单交易空间与远方普通工人形成利益对比。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/scenes/e-profit-v2.png |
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
| O_SOVIET_EMBER_BARGE | 砧火模块火箭驳船：沿岸/舰队纵深火力支援，便于船坞批量制造、替换整组火箭弹箱。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/ember-barge-v2.png |
| O_ALLIED_PRISM_FALCON | 棱隼垂直起降无人截击机：舰队/基地近程制空拦截与护航；短距起降和有限拦截弹药。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/prism-falcon-v2.png |
| O_EMPIRE_TIDE_SPINE | 潮脊四足两栖导弹支援机：岛链/登陆岸线的移动导弹支援，随海军机动在浅岸与码头建立有限火力窗口。 | planned_not_generated | /Users/kelovp/Work/tacticore-stroy/production/intro-cg-v2/assets/units/tide-spine-v2.png |

## 逐镜分配

| 镜头 | 剪辑/生成秒 | 有序参考（首项为场景） | 缺失 | 估价 |
| --- | --- | --- | --- | --- |
| V2S01 | 5 / 0 | ARCHIVE_SOVIET_ARMOR | 无缺文件；仍待审阅 | 0 |
| V2S02 | 5 / 0 | ARCHIVE_EMPIRE_ARMADA | 无缺文件；仍待审阅 | 0 |
| V2S03 | 6 / 6 | BG_ORBIT | 无缺文件；仍待审阅 | 132 |
| V2S04 | 6 / 6 | BG_DEEPSEA | BG_DEEPSEA | 132 |
| V2S05 | 5 / 5 | BG_NANOFAB | BG_NANOFAB | 110 |
| V2S06 | 5 / 0 | ARCHIVE_EMPIRE_ARMOR | 无缺文件；仍待审阅 | 0 |
| V2S07 | 7 / 7 | P_MASTER → U_GIGA_SEA → U_GIGA_AIR → R_KING → R_ARCHER | P_MASTER | 154 |
| V2S08 | 6 / 6 | P_LAND → R_KING → R_RONIN → R_CENTURION → R_TSUNAMI | P_LAND | 132 |
| V2S09 | 6 / 6 | P_INFANTRY → R_ARCHER → R_WARRIOR → R_TANKBUSTER | P_INFANTRY | 132 |
| V2S10 | 7 / 7 | P_NAVAL → U_GIGA_SEA → U_CRIMSON → R_RAZOR → R_SEAWING | P_NAVAL | 154 |
| V2S11 | 6 / 6 | P_AIR → U_GIGA_AIR → R_ROTOR | P_AIR | 132 |
| V2S12 | 6 / 6 | P_NAVAL → U_CRIMSON | P_NAVAL | 132 |
| V2S13 | 3 / 4 | U_IRON_LAND → U_CAST | 无缺文件；仍待审阅 | 88 |
| V2S14 | 3 / 4 | U_ZEUS → U_COLD | 无缺文件；仍待审阅 | 88 |
| V2S15 | 8 / 8 | P_MASTER → U_GIGA_AIR → R_ROTOR | P_MASTER | 176 |
| V2S16 | 6 / 6 | B_APPROACH → U_IRON_SEA → U_ZEUS | B_APPROACH | 132 |
| V2S17 | 6 / 6 | B_AMBUSH → U_GIGA_AIR → U_IRON_SEA | B_AMBUSH | 132 |
| V2S18 | 5 / 5 | B_RETREAT → B_APPROACH | B_RETREAT, B_APPROACH | 110 |
| V2S19 | 5 / 5 | B_BREAK → B_APPROACH | B_BREAK, B_APPROACH | 110 |
| V2S20 | 5 / 5 | S_REEF | 无缺文件；仍待审阅 | 110 |
| V2S21 | 6 / 6 | B_BREAK → B_AMBUSH → B_RETREAT → S_REEF | B_BREAK, B_AMBUSH, B_RETREAT | 132 |
| V2S22 | 7 / 7 | B_RETREAT → S_LAB | B_RETREAT | 154 |
| V2S23 | 6 / 6 | B_LANDING → S_REEF | B_LANDING | 132 |
| V2S24 | 5 / 5 | S_LAB | 无缺文件；仍待审阅 | 110 |
| V2S25 | 5 / 5 | S_LAB | 无缺文件；仍待审阅 | 110 |
| V2S26 | 5 / 5 | E_MACHINE_RETREAT | E_MACHINE_RETREAT | 110 |
| V2S27 | 5 / 5 | E_HUMAN_CONSTRAINT | E_HUMAN_CONSTRAINT | 110 |
| V2S28 | 3 / 4 | E_PROFIT | E_PROFIT | 88 |
| V2S29 | 8 / 8 | C_HAMMER | 无缺文件；仍待审阅 | 176 |
| V2S30 | 8 / 8 | C_BASTION | 无缺文件；仍待审阅 | 176 |
| V2S31 | 8 / 8 | C_GHOST | 无缺文件；仍待审阅 | 176 |
| V2S32 | 3 / 0 | TITLE | 无缺文件；仍待审阅 | 0 |

当前28个生成镜，剪辑162秒；其中3秒镜S13/S14/S28各生成4秒，因此生成总长165秒，按实时22积分/秒估计3630积分。原CG三段15秒和后期题名3秒不生视频。估价不含图片、重试或参考视频附加费用，也不是硬预算。

新增原创3种尚未自动塞入导演镜头；可用作2035早期平台/2038升级造型提案，但本包不悄改32镜导演稿。所有未落盘场景仍是缺口，不能说180秒视频已完成。
