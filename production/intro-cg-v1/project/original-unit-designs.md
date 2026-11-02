# Remix-AI 2038：三阵营原创单位视觉草案

版本：0.1；日期：2026-10-29；依据：故事蓝本 v0.9 与已核对的 Remix 原单位图像。

状态：供概念图与 CG 造型评审的未定稿视觉草案，不属于已确认剧情、Mod 单位名册或实现功能。本稿不改蓝本，不定义造价、射程、伤害或平衡数值。下述新名称、用途、结构与局限均为本轮提案。

整体方向：让画面出现有分工、受物料与通信限制的机械军团。AI 表现为更好的规划、协同和本地执行；观众应先认出沉重的苏联工业、盟军精密护航、升阳高速海军，再从调度动作理解智能化。轨道／深海集群提供训练和规划支持，前线单位保留本地执行；通信受干扰时不能表现为全军无限实时联网。

| 阵营 | 建议中文名 | 战场职责 | 首先被看见的轮廓 |
| --- | --- | --- | --- |
| 苏联 | 铸锚重装回收车 | 在装甲推进后方回收受损载具、运输替换部件，支撑持续作战 | 四组宽履带、低矮重装车体、后部折叠回收门架 |
| 盟军 | 寒棱护航艇 | 以有限弹药提供近程防空、拦截与舰队护航协同 | 连续宽楔船艏、低矮银蓝甲板、两侧成对折板近防塔 |
| 升阳 | 赤鳍突击艇 | 高速迂回接近侧翼，以实体鱼雷突袭后脱离 | 单尖艏纺锤艇身、靠后的一对下折水翼、红色纵脊与低矮鱼雷舱 |

## 苏联：铸锚重装回收车

### 用途与技术联系

装甲推进可以赢下一次交火，回收、补件和重新集结决定它能否继续推进。铸锚位于重装部队后方，拖离受损载具、分发有限的标准化替换件，并用机械工具参与战地修复。它适合以成排量产车辆进入大场面，表现苏联自动化重型军工的吞吐能力。

轨道算力体系可为回收路线和部件配给提供规划，本地控制系统执行牵引与装卸。它不远程接管整支装甲军团；断联时仍可执行已缓存的回收任务，但不能获得新的完整战场图景。

### 可视几何

- 宽而低的矩形装甲车体，前端为一块粗厚的梯形推障板；左前方有偏置的小型观察舱，车顶不设主炮塔。
- 四组独立的宽履带短车架，左右各两组。履带外侧包大块可替换装甲，形成重复、朴实的量产结构。
- 后部是一座粗壮的 U 形回收门架，门架内有钢缆绞盘；运输状态向车体内折叠，作业状态升起。门架是机械吊具，不是武器发射架。
- 两侧外露的标准化备件箱与后部牵引销，让“回收和补件”从形体上成立；钢缆、销轴和液压缸承担实际动作，不用光束把废车瞬间修好。
- 石墨、暗橄榄底色配氧化暗红装甲块；关键连接点用少量暖白作业灯照亮。表面可见粗焊缝、履带泥沙与被反复更换的板件。

### 与既有单位的区分

钢铁堡垒依靠节肢多足底盘与三联巨大炮管建立攻坚轮廓；铸锚采用低矮履带和后部回收门架，没有多足、三联主炮或复眼式炮塔。它也不是以双炮和正面火力识别的重坦：回收吊具、卷扬钢缆和备件箱必须比任何自卫装置更醒目。

### 局限

回收作业需要减速、停稳或接近目标；钢缆与吊具需要暴露，长时间留在火力覆盖区会受损。可带备件和牵引能力有限，大型结构破坏仍需后送。量产与重装不消除机动、维护、桥梁承载和护卫需求。

### 大场面演出

先用贴地长镜头掠过四组履带，在远景中看见多辆铸锚沿装甲纵队后方推进；接着切到两车分别牵引残损车辆让出通路。宏观画面靠道路、物资、回收动作形成工业规模，不靠复制一排无用途的炮口。

### ImageGen prompt（英文）

```text
16:9 landscape cinematic unit concept for an original Soviet industrial support vehicle in a Red Alert 3-inspired military science-fiction world, year 2038. This is the proposed CAST-ANCHOR ARMORED RECOVERY TRACTOR, not an existing franchise unit. Show one complete vehicle in a low front-left three-quarter view, with enough ground visible to read its four separate very wide tracked bogies, two per side. A broad low rectangular armored hull, one thick trapezoidal front clearing blade, a small offset observation cabin on the front-left roof, no main gun turret. At the rear, a massive practical U-shaped recovery gantry folded partly upright around a visible steel cable winch; show convincing pulleys, towing pins and hydraulic cylinders. The gantry is lifting equipment, not a missile launcher. Standardized rectangular spare-part crates are secured along the hull sides. Dark graphite and desaturated olive steel, restrained oxidized dark-red armor panels, coarse weld seams, muddy tracks, small warm-white work lamps. A damaged anonymous armored hull is being pulled along the ground by a real taut cable behind it; a distant column of similar recovery vehicles and armored logistics silhouettes establishes mass production. Overcast battlefield morning, suspended dust, low industrial scale, tactile cinematic CG materials, readable silhouette, believable heavy weight. Preserve an original tracked support-machine design: no arthropod legs, no triple cannon barrels, no humanoid body, no repair beams, no floating holographic data lines. No readable text, logos, numerical labels, UI, watermark or recognizable faces. Leave a clean dark lower edge for later editorial titling. The image is a visual proposal, not a gameplay screenshot.
```

## 盟军：寒棱护航艇

### 用途与技术联系

寒棱为高价值舰艇与运输航线提供近程防空和来袭弹药拦截。它以精密传感器、局部通信和有限的实体拦截弹药协同工作，形成“多艇分担威胁”的舰队秩序；单艇无法覆盖所有方向与所有来袭目标。

深海集群支持训练、航路规划和护航方案更新。舰载本地系统承担近程识别与执行，甲板上的冷却结构延续盟军的低温工程语言。它不需要把深海基地的具体位置暴露在外形或画面里，也不把深海冷却误画成能隔空冻结整片海域的武器。

### 可视几何

- 一体化的宽楔形连续船艏，左右甲板由实体横桥连接；采用低矮双体支撑，但上层轮廓是完整、稳重的护航平台，不做宙斯式双叉舰首。
- 舰体重心低，中央是一道压低的装甲指挥脊。上方只有短折线传感器桅杆，没有巨大的飞行舰桥或圆形能量核心。
- 甲板左右各一组折板形近防塔，塔体有清晰的实体炮口与折入式小型拦截弹盒。每侧火控组件朝向不同扇区，让有限覆盖可以直接从转动动作看懂。
- 蓝黑色封闭冷却匣嵌在银色装甲板之间，侧面有薄层冷凝水与检修接缝；冷却液管道用实体管线固定在装甲内凹槽中。
- 银白、冷灰为主，钴蓝装甲边和很少量青蓝工作灯。船体边缘保持整齐、连续的精密加工感。

### 与既有单位的区分

宙斯是扁长的空中重舰，双叉前端、圆形青蓝核心和向下推进喷流具有鲜明身份。寒棱是贴近海面的低矮护航艇，拥有连续宽船艏、实体水线与船体尾流，没有悬浮推进器和中央发光圆盘。它的两侧折板近防塔也应区别于常规水翼艇的一座醒目主炮：观众看到的是两侧分区护航结构，而非另一艘放大的单炮快艇。

### 局限

拦截弹药有限，近防需要视线、传感器与局部协同；高饱和攻击、不同方向的连续来袭会压垮覆盖。冷却组件、桅杆和甲板塔暴露，维护时间会影响持续护航。海况与舰队距离限制阵位，不能提供一张永不失效的全舰队护盾。

### 大场面演出

用高位斜俯拍先建立数艘护航艇分守船队两侧，镜头落近海面时，一侧炮塔追踪一批来袭弹药，另一侧仍对准自己的扇区。远景的精密秩序与近景的弹药、热量和塔体转动形成反差；不能只用银蓝光罩替代动作。

### ImageGen prompt（英文）

```text
16:9 landscape cinematic concept for an original Allied precision naval escort in a Red Alert 3-inspired military science-fiction world, year 2038. Proposed name COLD-PRISM ESCORT CUTTER. Show one entire low-profile warship at sea from a low front-right three-quarter angle, close enough to read the deck and its real waterline. The vessel has a single broad continuous wedge-shaped bow and an armored transverse foredeck bridging two low submerged support hulls; the visible bow must not split into two long prongs. A short low armored central command spine with one compact angular sensor mast. One faceted point-defense turret sits on each side of the deck, two turrets in total, with small physical gun apertures and compact fold-in interceptor boxes, clearly separate firing sectors. Satin silver-white and cold-grey armor, precise cobalt-blue edges, recessed blue-black coolant cassettes, fine sealed panel seams, subtle condensation and restrained cyan working lamps. All cooling lines are real recessed pipes, not glowing abstract networks. The main ship escorts a distant blurred transport formation; another small escort silhouette is far away in its own protective station. Heavy ocean, coherent wakes, cold side lighting, realistic wet metal, military-industrial cinematic CG, disciplined composition with one primary vessel. A naval escort, not an airborne battleship: no hovering, downward thruster flames, large circular energy core, split-prong Zeus silhouette, giant energy shield dome or single oversized hydrofoil gun. No UI, text, numbers, flags with invented emblems, logos, watermarks or identifiable people. This is a new visual design proposal, not a captured game asset.
```

## 升阳：赤鳍突击艇

### 用途与技术联系

赤鳍以高速侧翼接近、短暂发射实体鱼雷再脱离为主要任务。它服务于升阳海军优势与高速机动，在大规模海战里形成贴海突击的低层运动，与上空重型单位形成可辨的尺度差别。

纳米芯片制程突破表现为小体积、密封、可替换的本地计算组件，让紧凑艇体能够承担更复杂的航迹执行。短距离协同仍受通信环境约束；高算力不等于能隔着干扰与所有艇无限共享态势。纳米在这里是芯片与制造精度，不是自由变形的“纳米神迹”。

### 可视几何

- 一根短而狭窄的单尖艏纺锤艇体，黑色腹部压低，外覆几块明确分段的瓷白装甲壳；纵向红色脊线贯穿艇背。
- 一对向下折的实体水翼安装在艇身中后部，支臂为黑色机械结构，翼端的红色小型端板贴近水面。它靠水翼升举高速航行，不进行飞行或海空变形。
- 两侧各一个狭长、低矮的鱼雷发射舱，外盖与艇身平齐；作战时短暂开启，不加满身竖立导弹或巨大炮塔。
- 艇尾有清楚的水喷推进出口与薄而锐的白色尾部整流板。舱盖后方嵌一小块黑色密封芯片检修匣，仅以细接缝和实体接口表达，不做暴露大脑。
- 白、暗红、黑为主，动作靠薄翼、低艇身、浪线和高速喷雾显出锋利感；不采用人脸或鬼面。

### 与既有单位的区分

超级要塞的海空转换与巨大鬼面／机械头轮廓不被借用。赤鳍没有鬼脸、头冠、悬浮口炮或海空变形；单尖艇身与实心水翼也区别于宙斯的双叉空中舰首。它是一种有明确水动力部件的高速突击小艇，而不是缩小版超级要塞、海翼或通用无人机。

### 局限

轻装甲、有限鱼雷储量与短促攻击窗口要求它依靠队形、侧翼和撤离路线。高海况会限制水翼航行，支臂受损后不能保持原有速度。它没有大型单位的持续防空或正面承伤能力，不能凭芯片先进就正面拆解整支重型舰队。

### 大场面演出

镜头贴浪跟随一艘赤鳍，远景有多道相互错开的窄尾流；转向时水翼切水而不是凭空侧移。掠过敌方重舰侧面后，鱼雷离舱入水，突击艇立即拉出攻击线。用真实尺度差、实体弹药与撤离动作表现“局部优势”，不表现一群艇瞬移包围敌人。

### ImageGen prompt（英文）

```text
16:9 landscape cinematic unit concept for an original Empire of the Rising Sun high-speed torpedo assault craft in a Red Alert 3-inspired military science-fiction world, year 2038. Proposed name CRIMSON-FIN STRIKE CRAFT. One full compact vessel dominates the frame in a low side-front tracking view just above rough ocean waves. A short narrow spindle-shaped hull with one sharply pointed continuous bow, glossy ceramic-white segmented armor shells over a matte-black lower hull, one restrained dark-red dorsal spine. Exactly one pair of black mechanical down-folded hydrofoil struts is mounted aft of the hull center, with thin white foil blades and small red end plates contacting the sea. The body is lifted only slightly above the water by physical hydrofoils, not flying. One long flush torpedo-bay cover along each flank, two bays in total; one cover is partly open to reveal a single solid torpedo secured on its launch rail. Compact rear waterjet outlets, thin white stern fairings, one small sealed black processor service cassette behind the upper hatch, no exposed organic brain. A staggered distant formation of similar small craft creates separate narrow wakes, with a blurred much larger anonymous warship far behind for scale. Hard cold daylight, red-white-black Japanese industrial design language, wet precision surfaces, powerful spray and believable hydrodynamics, high-detail military cinematic CG. No oni face, samurai head, pagoda crown, flying transformation, giant mouth cannon, hover effect, giant wings, teleportation trails or abstract data ribbons. No readable letters, numerical markings, UI, logo, watermark or identifiable people. Preserve a physically clear naval machine rather than a generic robot or fantasy creature.
```

## 后续评审重点

先评轮廓与动作，再评材质和战场气氛：铸锚必须一眼看出回收吊具与履带，寒棱必须一眼看出贴海护航与分区近防，赤鳍必须一眼看出实体水翼与突击后撤。本轮可按这些方向直接生成概念图；后续入选镜头再补充多角度参考，保持炮口、吊具、水翼和艇体结构一致。

既有真实参考文件：

- 钢铁堡垒历史画面：`/Users/kelovp/Work/remix-website/public/materials/showcase/iron-fortress.jpg`；原模：`/Users/kelovp/Work/remix-website/public/materials/remix037/models/IronFortress.png`。
- 宙斯历史画面：`/Users/kelovp/Work/remix-website/public/materials/showcase/zeus.jpg`；原肖像：`/Users/kelovp/Work/remix-website/public/materials/remix037/Kodiak.png`。
- 超级要塞历史画面：`/Users/kelovp/Work/remix-website/public/materials/showcase/giga-fortress.jpg`；037原模：`/Users/kelovp/Work/remix-website/public/materials/remix037/models/GigaAir.png`。

参考只用于识别既有轮廓并避免照抄；本稿三个原创设计没有现成原模或已生成图像。
