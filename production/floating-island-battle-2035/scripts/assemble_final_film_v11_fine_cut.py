#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》V11 THEATRICAL FINE CUT (1080p, 24fps, 2.39:1, ORCHESTRAL SCORE + BILINGUAL CN/EN SUBS)
Upgrades over v10:
  1) Physics-Accurate Soviet Protocol "Orbital Drop" Unbroken 15s One-Take Opening (`V11_01_SovietOrbitalDrop_15s.mp4`):
     - Zero cuts! Retrograde cold-gas de-orbit unlatch -> ballistic decay -> aerodynamic plasma bow-shock re-entry
       -> supersonic Prandtl-Glauert cloud-break -> terminal ocean splash -> seamless pan-up to colossal fog wall.
  2) Bilibili `BV17P411W71h`-Faithful 3-Stage Pixel-Chained Giga-Fortress Mechanical Transformation:
     - `V11_GigaBili_1of3` (SeaFlat -> 85° vertical pitch-up, giant upper wing erect, underside thrusters blasting seawater)
     - `V11_GigaBili_2of3` (Upper wing hinges down like samurai kabuto helmet dome, side wings clamp inward as cheek plates)
     - `V11_GigaBili_3of3` (Helmet locks flush, pagoda crest unfolds, Sky Giga-Fortress ascends into storm clouds)
  3) Taut Theatrical Fine-Cut Pacing (~6m15s):
     - Trimmed sluggish tails & redundant beats across all 6 movements while preserving 100% of live native actor speech.
  4) Studio 4-Movement Orchestral Film Score (Scott Buckley, CC-BY 4.0) with Automatic Dialogue Ducking:
     - Mov I: `Signal to Noise` (dark suspense cello/sonar -> sharp cut on Falcon-1 static glitch)
     - Mov II-III: `Juggernaut` (epic war brass & pounding percussion across ambush, Giga transformation, naval war & Steel Reef)
     - Mov IV: `Goliath` (driving hybrid tactical action -> fades completely out for Chief Scientist's haunting live speech)
     - Mov IV-VI: `Echoes` (weeping solo cello on children's handprints -> tragic elegy through evacuation & sunlit graveyard -> complete silence on end card)
  5) Crisp Theatrical Bilingual Chinese + English Subtitles (`中英文字幕`) cleanly placed inside the bottom 2.39:1 matte.
"""
import concurrent.futures
import json
import os
import subprocess

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
FLOW = "/Users/kelovp/flow-mcp-out"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"
MUS  = f"{ROOT}/assets/music_v11"

OUT_DIR = f"{ROOT}/final_film_v11"
TMP     = f"{OUT_DIR}/_build_tmp"
QA      = f"{OUT_DIR}/qa"
os.makedirs(TMP, exist_ok=True)
os.makedirs(QA, exist_ok=True)

FPS = 24
FONT_CN = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_EN = "/System/Library/Fonts/Helvetica.ttc"

A2    = f"{FLOW}/V5_VID_Act2_16Shots"
A3    = f"{FLOW}/V5_VID_Act3_10Shots"
A4    = f"{FLOW}/V5_VID_Act4_12Shots"
A56   = f"{FLOW}/V5_VID_Act5_Act6_13Shots"

V6_P1 = f"{FLOW}/V6_VID_Part1_Fortress_Naval"
V6_P2 = f"{FLOW}/V6_VID_Part2_Act4_Action"
V6_P3 = f"{FLOW}/V6_VID_Part3_Dome_4Shots"

V8_P0 = f"{FLOW}/V8_VID_P0_Narrative4"
V8_P1 = f"{FLOW}/V8_VID_P1_Naval5"
V8_P2 = f"{FLOW}/V8_VID_P2_CQB3"

V9_P1 = f"{FLOW}/V9_VID_Part1_OpeningNaval"
V9_P2 = f"{FLOW}/V9_VID_Part2_IndoorEnding"

V10_A = f"{FLOW}/V10_VID_WaveA"
V10_B = f"{FLOW}/V10_VID_WaveB"
V10_C = f"{FLOW}/V10_VID_WaveC"

V11_U = f"{FLOW}/V11_VID_Upgrades"


def probe_dur(path: str) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True
    ).strip()
    return float(out)


def has_audio(path: str) -> bool:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a",
         "-show_entries", "stream=codec_type", "-of", "csv=p=0", path],
        text=True
    ).strip()
    return bool(out)


# Subtitle tuple format: (start_sec, end_sec, zh_text, en_text)
SEGMENTS = [
    # ==================== MOVEMENT I: SOVIET ORBITAL DROP ONE-TAKE & FOG AMBUSH ====================
    dict(id="A1-01", act="MOV I", title="【V11一镜到底】苏联最高机密协议：轨道降落（物理级再入大气层→穿云砸海→雾墙全景）", kind="video",
         src=f"{V11_U}/V11_01_SovietOrbitalDrop_15s.mp4", ss=0.0, dur=14.90, upscale_720=True,
         opening_title=("2035 · 太平洋无名气旋", "苏联「轨道降落」协议触发，盟苏临时联合舰队入雾侦查失联孤礁「钢礁」",
                        "2035 · UNNAMED PACIFIC CYCLONE  |  SOVIET ORBITAL DROP PROTOCOL"),
         fade_in=0.6),
    dict(id="A1-02", act="MOV I", title="盟军宙斯与六足钢铁堡垒同向进雾（左→右）", kind="video",
         src=f"{V9_P1}/V9_02_ZeusIronFortressUnified.mp4", ss=0.0, dur=4.80, upscale_720=True,
         corner_stamp=("Ⅰ  雾墙伏击", "I · AMBUSH IN THE FOG")),
    dict(id="A1-04", act="MOV I", title="苏军舰桥·莫罗佐夫（俄语原声）", kind="video",
         src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.0, dur=5.80, af_extra="volume=1.24",
         subs=[(0.55, 5.65,
                "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！",
                "Morozov: Carter, we're wasting time. Punch straight through the fog!")]),
    dict(id="A1-05", act="MOV I", title="盟军舰桥·卡特（英语原声）", kind="video",
         src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.0, dur=9.50, af_extra="volume=1.24",
         subs=[(2.80, 6.20,
                "卡特：不行，莫罗佐夫，雷达彻底失灵了。",
                "Carter: Negative, Morozov. Radar is completely blind."),
               (6.25, 9.45,
                "卡特：全舰压速，派一架侦察机进雾探路。",
                "Carter: All ships hold speed. Launch a recon bird into the fog.")]),
    dict(id="A1-06", act="MOV I", title="盟军航母暴雨弹射「猎鹰一号」", kind="video",
         src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=0.20, dur=6.80),
    dict(id="A1-07", act="MOV I", title="座舱冲雾→无线电干扰→原声 What the hell", kind="video",
         src=f"{V3}/L05_cockpit_giga_10s.mp4", ss=0.0, dur=9.75, cockpit_glitch=True, af_extra="volume=1.26",
         subs=[(0.15, 2.40,
                "猎鹰一号：已进入雾墙，能见度归零。",
                "Falcon 1: Inside the fog wall. Zero visibility."),
               (2.50, 4.60,
                "猎鹰一号：雷达屏幕一切正常……",
                "Falcon 1: Scope is clear..."),
               (7.80, 9.60,
                "猎鹰一号：等等——那究竟是什么鬼东西？！",
                "Falcon 1: Wait—what the hell is it?!")]),
    dict(id="A1-07S", act="MOV I", title="6帧无线电静电断切", kind="static6f", dur=0.25),
    dict(id="A1-08a", act="MOV I", title="盟军舰桥遭伏击剧烈震荡+火光闪袭（英语原声）", kind="video",
         src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=9.20, bridge_shake=True, af_extra="volume=1.26",
         subs=[(0.50, 4.10,
                "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！",
                "Comms: Falcon 1, come in! Falcon 1, do you copy?!"),
               (6.60, 7.75,
                "卡特：太安静了……",
                "Carter: It's too quiet..."),
               (8.15, 9.15,
                "卡特：全体一级战备——",
                "Carter: Battle stations—NOW!")]),
    dict(id="A1-08b", act="MOV I", title="右舷近失弹爆燃·甲板水兵紧急抱头俯身躲避", kind="video",
         src=f"{V10_A}/V10_02_DeckBlast.mp4", ss=0.0, dur=3.20, upscale_720=True),

    # ==================== MOVEMENT II: THE TRAP, BILIBILI GIGA-FORTRESS TRANSFORMATION & BETRAYAL ====================
    dict(id="A2-00", act="MOV II", title="升阳舰桥·神崎凛下令伏击齐射（日语原声）", kind="video",
         src=f"{V8_P0}/scene-01.mp4", ss=0.0, dur=3.95, upscale_720=True, af_extra="volume=1.26",
         corner_stamp=("Ⅱ  绝境与背叛", "II · THE TRAP & BETRAYAL"),
         subs=[(1.30, 3.90,
                "神崎凛：全舰，一齐射击！",
                "Kanzaki Rin: All ships—open fire!")]),
    dict(id="A2-01", act="MOV II", title="哑光做旧海形超级要塞齐射+盟军甲板炮手猛烈还击", kind="video",
         src=f"{V10_A}/V10_03_MatteGigaFire.mp4", ss=0.0, dur=4.60, upscale_720=True),
    # Bilibili BV17P411W71h Faithful 3-Stage Pixel-Chained Mechanical Transformation!
    dict(id="A2-01b1", act="MOV II", title="【V11 B站原著参考变形1/3】海形平台反重力点火85°垂直立起·主翼竖起侧翼内收", kind="video",
         src=f"{V11_U}/V11_GigaBili_1of3.mp4", ss=0.0, dur=4.60, upscale_720=True),
    dict(id="A2-01b2", act="MOV II", title="【V11 B站原著参考变形2/3】巨大上翼液压前翻如武士兜帽下压·双侧翼折合成颊甲", kind="video",
         src=f"{V11_U}/V11_GigaBili_2of3.mp4", ss=0.15, dur=4.40, upscale_720=True),
    dict(id="A2-01b3", act="MOV II", title="【V11 B站原著参考变形3/3】武士兜严丝合缝锁死·顶塔展开空形态巨首升入雷云", kind="video",
         src=f"{V11_U}/V11_GigaBili_3of3.mp4", ss=0.15, dur=4.90, upscale_720=True),
    # Joint Counterattack vs Sky Giga-Fortress
    dict(id="A2-02a", act="MOV II", title="苏联无畏舰满弦齐射反击", kind="video",
         src=f"{A2}/scene-03.mp4", ss=0.0, dur=3.40),
    dict(id="A2-02b", act="MOV II", title="写实物理V4导弹直击巡洋舰水线船体爆燃", kind="video",
         src=f"{V10_A}/V10_05_V4Waterline.mp4", ss=0.0, dur=4.50, upscale_720=True),
    dict(id="A2-03", act="MOV II", title="水下阿库拉潜艇与升阳海翼鱼雷对轰", kind="video",
         src=f"{A2}/scene-05.mp4", ss=0.0, dur=4.20),
    dict(id="A2-04", act="MOV II", title="80米鱼雷水柱顶断升阳白红巡洋舰艏", kind="video",
         src=f"{V8_P1}/scene-02.mp4", ss=0.0, dur=4.20, upscale_720=True),
    dict(id="A2-05a", act="MOV II", title="写实壮志凌云质感：苏军米格-31高速俯冲空战", kind="video",
         src=f"{V10_A}/V10_06_TopGunMiG.mp4", ss=0.0, dur=4.60, upscale_720=True),
    dict(id="A2-05b", act="MOV II", title="写实座舱第一视角·远处超级要塞死光击落僚机→急转规避", kind="video",
         src=f"{V10_A}/V10_07_DistantBeamKill.mp4", ss=0.0, dur=5.20, upscale_720=True),
    # Allied Zeus Unified Left->Right Support + Iron Fortress Sinking
    dict(id="A2-06a", act="MOV II", title="锁定深枪灰盟军宙斯战舰掠过甲板陆战队员头顶", kind="video",
         src=f"{V10_A}/V10_08_ZeusOverhead.mp4", ss=0.0, dur=3.60, upscale_720=True),
    dict(id="A2-06b", act="MOV II", title="盟军宙斯破云同向（左→右）齐射支援", kind="video",
         src=f"{V9_P1}/V9_03_ZeusCloudBreakRight.mp4", ss=0.0, dur=4.80, upscale_720=True),
    dict(id="A3-01", act="MOV II", title="盟军水翼艇激战·宙斯左引擎中弹起火（左→右一致）", kind="video",
         src=f"{A3}/scene-01.mp4", ss=0.0, dur=4.30),
    dict(id="A2-07a", act="MOV II", title="苏联六足钢铁堡垒三联主炮还击", kind="video",
         src=f"{V6_P1}/scene-03.mp4", ss=0.0, dur=3.40),
    dict(id="A2-07b", act="MOV II", title="升阳空形态武士头青白死光劈穿钢铁堡垒", kind="video",
         src=f"{V6_P1}/scene-04.mp4", ss=0.0, dur=3.50),
    dict(id="A2-08", act="MOV II", title="钢铁堡垒前腿坍折沉海", kind="video",
         src=f"{V6_P1}/scene-05.mp4", ss=0.0, dur=4.60),
    # The Betrayal
    dict(id="A2-09", act="MOV II", title="锁定短发卡特接到零号密令·实拍英语原声下令全舰脱战", kind="video",
         src=f"{V10_B}/V10_09_CarterOrder.mp4", ss=0.0, dur=5.95, upscale_720=True, af_extra="volume=1.30",
         subs=[(2.65, 3.62,
                "卡特：零号优先密令……",
                "Carter: Priority Zero..."),
               (3.64, 5.90,
                "卡特：全舰左满舵，立即脱离战斗。",
                "Carter: All ships, hard to port—disengage.")]),
    dict(id="A2-10", act="MOV II", title="盟军舰队甩尾脱战·宙斯退入云层", kind="video",
         src=f"{V6_P1}/scene-06.mp4", ss=0.0, dur=4.00),
    dict(id="A2-10b", act="MOV II", title="莫罗佐夫过肩目睹盟军脱战与半沉燃烧钢铁堡垒砸窗", kind="video",
         src=f"{V9_P1}/V9_04_MorozovOTSSunkFortress.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A2-11", act="MOV II", title="莫罗佐夫暴怒下令向盟军开火（俄语原声）", kind="video",
         src=f"{A2}/scene-14.mp4", ss=0.0, dur=4.70, af_extra="volume=1.22",
         subs=[(1.80, 4.55,
                "莫罗佐夫：叛徒——开火！",
                "Morozov: Traitors—open fire!")]),
    dict(id="A2-12", act="MOV II", title="苏军红星无畏舰甲板探照灯锁敌+V4直击盟舰舰尾", kind="video",
         src=f"{V8_P1}/scene-04.mp4", ss=0.0, dur=4.30, upscale_720=True),
    dict(id="A2-13", act="MOV II", title="真正三方舰队海面互射大混战（黑色孤礁偏置未被攻击）", kind="video",
         src=f"{V10_B}/V10_10_True3Way.mp4", ss=0.0, dur=4.80, upscale_720=True),

    # ==================== MOVEMENT III: BENEATH THE STEEL REEF ====================
    dict(id="A3-03", act="MOV III", title="苏军开拓者吊运天启坦克加入混战", kind="video",
         src=f"{A3}/scene-02.mp4", ss=0.0, dur=3.60),
    dict(id="A3-04", act="MOV III", title="天启坦克半空齐射轰穿升阳巡洋舰", kind="video",
         src=f"{A3}/scene-03.mp4", ss=0.0, dur=4.20),
    dict(id="A3-04b", act="MOV III", title="标志性机械质感：吊运天启坦克抛出滚烫125mm黄铜炮壳坠海嘶鸣", kind="video",
         src=f"{V10_B}/V10_11_ApocTankShell.mp4", ss=0.0, dur=5.20, upscale_720=True),
    dict(id="A3-06", act="MOV III", title="偏转流弹干净直线撞击黑色玄武岩礁壁爆裂", kind="video",
         src=f"{V10_B}/V10_12_StrayMissile.mp4", ss=0.0, dur=4.60, upscale_720=True),
    dict(id="A3-07", act="MOV III", title="岩壳剥落露出90m幽蓝地下钢门", kind="video",
         src=f"{A3}/scene-06.mp4", ss=0.0, dur=5.80,
         corner_stamp=("Ⅲ  钢礁现身", "III · BENEATH THE STEEL REEF")),
    dict(id="A3-08a", act="MOV III", title="升阳指挥官神崎凛下令突入（日语原声）", kind="video",
         src=f"{A3}/scene-07.mp4", ss=0.0, dur=3.85, af_extra="volume=1.24",
         subs=[(0.40, 3.70,
                "神崎凛：全员，立刻强行突入！",
                "Kanzaki Rin: All units—breach immediately!")]),
    dict(id="A3-08b", act="MOV III", title="莫罗佐夫冷笑示意抢先登岛", kind="video",
         src=f"{A3}/scene-08.mp4", ss=0.0, dur=2.10),
    dict(id="A3-08c", act="MOV III", title="盟军舰桥·卡特亲自下令谭雅破门（英语原声）", kind="video",
         src=f"{V8_P0}/scene-03.mp4", ss=0.0, dur=2.85, upscale_720=True, af_extra="volume=1.28",
         subs=[(0.95, 2.80,
                "卡特：谭雅，立刻破门！",
                "Carter: Tanya, breach that gate now!")]),
    dict(id="A3-09", act="MOV III", title="三路突击艇同步包抄幽蓝巨门", kind="video",
         src=f"{A3}/scene-09.mp4", ss=0.0, dur=4.20),
    dict(id="A3-10", act="MOV III", title="重型湿钢防爆巨门轰然砸落锁死", kind="video",
         src=f"{V10_B}/V10_13_BlastDoor.mp4", ss=0.0, dur=4.40, upscale_720=True),

    # ==================== MOVEMENT IV: SHADOW WAR & CORE DOME REVELATION ====================
    dict(id="A4-00", act="MOV IV", title="钢礁地下三通道汇聚中枢空间总览（左红/中琥珀/右蓝→核心穹顶）", kind="video",
         src=f"{V9_P2}/V9_05a_Act4_CentralHubMap.mp4", ss=0.0, dur=4.80, upscale_720=True,
         corner_stamp=("Ⅳ  钢礁暗战", "IV · SHADOW WAR")),
    dict(id="A4-01a", act="MOV IV", title="东区红警廊·盟军谭雅突击队", kind="video",
         src=f"{V6_P2}/scene-01.mp4", ss=0.0, dur=2.80,
         corner_stamp=("东区红警通道", "EAST RED CORRIDOR · ALLIES")),
    dict(id="A4-01b", act="MOV IV", title="南区蒸汽廊·苏军娜塔莎强攻组", kind="video",
         src=f"{V6_P2}/scene-02.mp4", ss=0.0, dur=2.80,
         corner_stamp=("南区蒸汽通道", "SOUTH STEAM TUNNEL · SOVIETS")),
    dict(id="A4-01c", act="MOV IV", title="西区机房廊·升阳百合子特遣队", kind="video",
         src=f"{V6_P2}/scene-03.mp4", ss=0.0, dur=2.80,
         corner_stamp=("西区主控机房", "WEST SERVER DECK · EMPIRE")),
    # Tactical Skirmishes
    dict(id="A4-02w", act="MOV IV", title="强力量感红警通道重盾顶弹强推·铁甲火星四溅", kind="video",
         src=f"{V10_C}/V10_14_KineticCQB.mp4", ss=0.0, dur=4.80, upscale_720=True),
    dict(id="A4-02a", act="MOV IV", title="红警廊·维和盾兵掷震爆弹", kind="video",
         src=f"{V6_P2}/scene-04.mp4", ss=0.0, dur=2.60),
    dict(id="A4-02b", act="MOV IV", title="震爆弹爆白·盾兵破烟冲锋", kind="video",
         src=f"{V6_P2}/scene-05.mp4", ss=0.0, dur=2.50),
    dict(id="A4-03a", act="MOV IV", title="苏军恐怖机器人从右扑上双锯切盾", kind="video",
         src=f"{V6_P2}/scene-06.mp4", ss=0.0, dur=2.60),
    dict(id="A4-03b", act="MOV IV", title="合乎战术逻辑：谭雅火力击毁恐怖机器人，军犬压制侧翼人类步兵", kind="video",
         src=f"{V10_C}/V10_15_TanyaK9Logic.mp4", ss=0.0, dur=4.80, upscale_720=True),
    dict(id="A4-04w", act="MOV IV", title="合乎战术逻辑：娜塔莎占领35米高层铁桥架枪掩护，装甲战熊地面冲阵", kind="video",
         src=f"{V10_C}/V10_16_NatashaHigh.mp4", ss=0.0, dur=4.80, upscale_720=True),
    dict(id="A4-04a", act="MOV IV", title="娜塔莎高台狙击拉栓抛壳", kind="video",
         src=f"{V6_P2}/scene-09.mp4", ss=0.0, dur=2.60),
    dict(id="A4-04b", act="MOV IV", title="装甲战熊破防弹玻璃狂扑两名白兜升阳武士", kind="video",
         src=f"{V8_P2}/scene-02.mp4", ss=0.0, dur=3.60, upscale_720=True),
    dict(id="A4-05a", act="MOV IV", title="百合子双瞳泛紫蓝光·念力将两名盟军盾兵与钢板悬空举起", kind="video",
         src=f"{V9_P2}/V9_07_YurikoPsionicLevitate.mp4", ss=0.0, dur=4.80, upscale_720=True),
    dict(id="A4-05b", act="MOV IV", title="百合子推掌释放折射念力冲击波·震碎玻璃掀飞三名盟军", kind="video",
         src=f"{V9_P2}/V9_08_YurikoPsionicBlast.mp4", ss=0.0, dur=4.80, upscale_720=True),
    # Human Cost -> Three-Faction Simultaneous Dome Breach -> Live Speech -> Handprints -> Auto Failsafe
    dict(id="A4-06", act="MOV IV", title="泥泞中垂头的年轻伤兵与疾奔战靴", kind="video",
         src=f"{A4}/scene-08.mp4", ss=0.0, dur=4.20),
    dict(id="A4-07e", act="MOV IV", title="三方残部从红/琥珀/蓝三道气密门同步突入核心实验室", kind="video",
         src=f"{V10_C}/V10_17_3WayEntry.mp4", ss=0.0, dur=4.60, upscale_720=True,
         corner_stamp=("核心穹顶", "CORE DOME · DEEPEST LEVEL")),
    dict(id="A4-08b", act="MOV IV", title="实拍原声·总科学家直面三方说出真相（音乐退隐突出回响原声）", kind="video",
         src=f"{V9_P2}/V9_09_ScientistLiveSpeech.mp4", ss=0.0, dur=8.04, upscale_720=True, af_extra="volume=1.34",
         subs=[(0.38, 1.86,
                "总科学家：放下武器。",
                "Chief Scientist: Put down your weapons."),
               (1.88, 3.25,
                "总科学家：看看玻璃后面是什么。",
                "Chief Scientist: Look behind the glass."),
               (3.40, 4.82,
                "总科学家：这里没有你们要的超级武器。",
                "Chief Scientist: There is no superweapon here."),
               (5.30, 6.44,
                "总科学家：只有孩子。",
                "Chief Scientist: Only children."),
               (6.46, 7.95,
                "总科学家：你们谁也别想带走他们。",
                "Chief Scientist: None of you will take them.")]),
    dict(id="A4-09", act="MOV IV", title="空神经接口椅与低温舱儿童手印（独奏大提琴悲歌起）", kind="video",
         src=f"{A4}/scene-10.mp4", ss=0.0, dur=5.80),
    dict(id="A4-10a", act="MOV IV", title="谭雅震惊特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=0.4, dur=1.60,
         vf_crop="crop=612:256:4:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10b", act="MOV IV", title="娜塔莎失色特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=1.9, dur=1.60,
         vf_crop="crop=612:256:654:235,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10c", act="MOV IV", title="百合子瞳孔微颤特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=3.1, dur=1.80,
         vf_crop="crop=612:256:1304:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-11", act="MOV IV", title="实验室兜底自毁程序自动触发过载（无人拉闸）", kind="video",
         src=f"{V10_C}/V10_18_AutoOverload.mp4", ss=0.0, dur=5.20, upscale_720=True),

    # ==================== MOVEMENT V: SWALLOWED BY THE DEEP ====================
    dict(id="A5-01", act="MOV V", title="核心爆白冲击波无差别掀翻三方士兵", kind="video",
         src=f"{V6_P3}/scene-03.mp4", ss=0.0, dur=4.40,
         corner_stamp=("Ⅴ  深海吞噬", "V · SWALLOWED BY THE DEEP")),
    dict(id="A5-02", act="MOV V", title="穹顶崩裂黑色深海倒灌", kind="video",
         src=f"{V6_P3}/scene-04.mp4", ss=0.0, dur=4.80),
    dict(id="A5-02b", act="MOV V", title="海水倾泻中三方拎起金属箱分三门突围撤出", kind="video",
         src=f"{V10_C}/V10_19_ScrambleExit.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A5-03a", act="MOV V", title="齐腰黑水撤离·娜塔莎（右）拎箱搀扶雷锋帽伤兵（左）", kind="video",
         src=f"{V9_P2}/V9_10_NatashaFloodNoSwap.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A5-03b", act="MOV V", title="谭雅抱低温箱（右中）与德牧军犬（左）同步冲入潜艇舱门", kind="video",
         src=f"{V9_P2}/V9_11_TanyaSubHatchNoSwap.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A5-03c", act="MOV V", title="百合子抱焦黑数据核心登上白甲升阳突击艇破浪逃生", kind="video",
         src=f"{V8_P0}/scene-04.mp4", ss=0.0, dur=4.40, upscale_720=True),
    dict(id="A5-04", act="MOV V", title="黎明前钢礁孤岛半塌·白色蒸汽冲天", kind="video",
         src=f"{V6_P1}/scene-08.mp4", ss=0.0, dur=4.20),
    dict(id="A5-05", act="MOV V", title="暴雨骤歇·金色阳光撕裂乌云", kind="video",
         src=f"{A56}/scene-06.mp4", ss=0.0, dur=4.20),

    # ==================== MOVEMENT VI: SUNLIT GRAVEYARD & ORBITAL BOOKEND ====================
    dict(id="A6-01", act="MOV VI", title="暴晴蔚蓝海面漂浮焦黑残骸与油膜", kind="video",
         src=f"{A56}/scene-07.mp4", ss=0.0, dur=4.40,
         corner_stamp=("Ⅵ  晴日坟场", "VI · SUNLIT GRAVEYARD")),
    dict(id="A6-02a", act="MOV VI", title="苏军退场·莫罗佐夫与娜塔莎回望空海", kind="video",
         src=f"{A56}/scene-08.mp4", ss=0.0, dur=4.60),
    dict(id="A6-02b", act="MOV VI", title="锁定短发卡特晴日舰桥凝视低温箱·谭雅抱狗静坐", kind="video",
         src=f"{V10_B}/V10_20_CarterSunlit.mp4", ss=0.0, dur=3.60, upscale_720=True),
    dict(id="A6-02c", act="MOV VI", title="升阳退场·神崎凛与百合子守着烧毁模块", kind="video",
         src=f"{A56}/scene-10.mp4", ss=0.0, dur=4.60),
    dict(id="A6-03", act="MOV VI", title="空钢盔沉浮·海鸥落在焦黑炮管", kind="video",
         src=f"{A56}/scene-11.mp4", ss=0.0, dur=4.80),
    dict(id="A6-04", act="MOV VI", title="3000m高空航拍·三支舰队背离浮岛残骸各自远去", kind="video",
         src=f"{V9_P2}/V9_12_ThreeFleetsLeavingOutward.mp4", ss=0.0, dur=6.80, upscale_720=True),
    dict(id="A6-05", act="MOV VI", title="无缝定帧接续三方背离航向→垂直拉升重返缺口红星卫星网闭环", kind="video",
         src=f"{V10_C}/V10_21_SatBookend.mp4", ss=0.15, dur=5.60, upscale_720=True, fade_out=0.8),
    dict(id="A6-06", act="MOV VI", title="彻底静音中英双语电影落版", kind="end_card", dur=5.20),
]


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def build_corner_stamp_vf(line1: str, line2: str, start_t: float = 0.40, hold: float = 2.6) -> str:
    t0 = start_t
    t1 = t0 + 0.35
    t2 = t1 + hold
    t3 = t2 + 0.45
    alpha_expr = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    e1 = esc_dt(line1)
    e2 = esc_dt(line2)
    return (
        f"drawbox=x=64:y=856:w=3:h=52:color=0xD8E2EC@0.75:t=fill:enable='between(t,{t0:.2f},{t3:.2f})',"
        f"drawtext=fontfile='{FONT_CN}':text='{e1}':fontcolor=0xF0F5FA:fontsize=24:"
        f"x=80:y=854:shadowcolor=0x000000@0.85:shadowx=2:shadowy=2:alpha='{alpha_expr}',"
        f"drawtext=fontfile='{FONT_EN}':text='{e2}':fontcolor=0xB2C0CE:fontsize=16:"
        f"x=80:y=888:shadowcolor=0x000000@0.85:shadowx=2:shadowy=2:alpha='{alpha_expr}'"
    )


def build_opening_title_vf(line1: str, line2: str, line3_en: str) -> str:
    t0, t1, t2, t3 = 0.80, 1.60, 5.40, 6.30
    alpha_expr = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    e1, e2, e3 = esc_dt(line1), esc_dt(line2), esc_dt(line3_en)
    return (
        f"drawtext=fontfile='{FONT_CN}':text='{e1}':fontcolor=0xF4F7FA:fontsize=34:"
        f"x=80:y=792:shadowcolor=0x000000@0.90:shadowx=2:shadowy=2:alpha='{alpha_expr}',"
        f"drawtext=fontfile='{FONT_CN}':text='{e2}':fontcolor=0xCBD6E2:fontsize=21:"
        f"x=80:y=842:shadowcolor=0x000000@0.90:shadowx=2:shadowy=2:alpha='{alpha_expr}',"
        f"drawtext=fontfile='{FONT_EN}':text='{e3}':fontcolor=0x94A3B8:fontsize=16:"
        f"x=80:y=876:shadowcolor=0x000000@0.90:shadowx=2:shadowy=2:alpha='{alpha_expr}'"
    )


def render_seg(idx_seg):
    idx, seg = idx_seg
    sid = seg["id"]
    kind = seg["kind"]
    out = f"{TMP}/{idx:02d}_{sid}.mp4"
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "end_card":
        dur = seg["dur"]
        t1 = esc_dt("2035 · 浮岛海战：钢礁之下")
        t2 = esc_dt("风停了，海晴了。没有赢家。")
        t3 = esc_dt("THE STORM IS GONE. NO ONE WON.")
        t4 = esc_dt("Score: Scott Buckley (CC-BY 4.0) — Signal to Noise / Juggernaut / Goliath / Echoes")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF5F7FA:fontsize=58:x=(w-text_w)/2:y=415,"
            f"drawtext=fontfile='{FONT_CN}':text='{t2}':fontcolor=0xD0DAE6:fontsize=34:x=(w-text_w)/2:y=505,"
            f"drawtext=fontfile='{FONT_EN}':text='{t3}':fontcolor=0x8FA0B5:fontsize=20:x=(w-text_w)/2:y=562,"
            f"drawtext=fontfile='{FONT_EN}':text='{t4}':fontcolor=0x586575:fontsize=15:x=(w-text_w)/2:y=985,"
            f"fade=t=in:st=0:d=0.9,fade=t=out:st={dur-0.9:.2f}:d=0.9"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x000000:s=1920x1080:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.3f}",
            "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)
        return idx, sid, out, dur

    if kind == "static6f":
        dur = seg["dur"]
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x161a1e:s=1920x1080:r={FPS}:d={dur:.3f},noise=alls=75:allf=t+u,{matte}",
            "-f", "lavfi", "-i", f"anoisesrc=color=white:r=48000:a=0.34:d={dur:.3f},bandpass=f=2200:w=1800,afade=t=out:st=0.18:d=0.07",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)
        return idx, sid, out, dur

    src = seg["src"]
    if not os.path.exists(src):
        raise FileNotFoundError(f"Missing clip for {sid}: {src}")
    ss = float(seg.get("ss", 0.0))
    raw_d = probe_dur(src)
    dur = float(seg.get("dur")) if seg.get("dur") is not None else max(0.5, raw_d - ss)
    dur = min(dur, max(0.5, raw_d - ss))

    if seg.get("vf_crop"):
        vf_parts = [f"{seg['vf_crop']},fps={FPS},setsar=1"]
    elif seg.get("bridge_shake"):
        vf_parts = [
            f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
            f"crop=1864:1048:'28+24*sin(t*58)*gte(t,6.80)*exp(-(t-6.80)*0.45)':'16+14*cos(t*47)*gte(t,6.80)*exp(-(t-6.80)*0.45)',"
            f"scale=1920:1080:flags=lanczos,"
            f"eq=brightness='0.14*between(t,8.30,8.65)+0.10*between(t,8.80,9.15)':eval=frame,"
            f"fps={FPS},setsar=1,{matte}"
        ]
    elif seg.get("upscale_720"):
        vf_parts = [
            f"scale=1920:1080:flags=lanczos:force_original_aspect_ratio=increase,"
            f"crop=1920:1080,unsharp=3:3:0.35,fps={FPS},setsar=1,{matte}"
        ]
    else:
        vf_parts = [f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},setsar=1,{matte}"]

    if seg.get("opening_title"):
        l1, l2, l3 = seg["opening_title"]
        vf_parts.append(build_opening_title_vf(l1, l2, l3))
    if seg.get("corner_stamp"):
        c1, c2 = seg["corner_stamp"]
        vf_parts.append(build_corner_stamp_vf(c1, c2, start_t=0.35, hold=min(2.6, max(1.4, dur - 1.3))))
    if seg.get("fade_in"):
        vf_parts.append(f"fade=t=in:st=0:d={seg['fade_in']:.2f}")
    if seg.get("fade_out"):
        fo = float(seg["fade_out"])
        vf_parts.append(f"fade=t=out:st={max(0.1, dur - fo):.2f}:d={fo:.2f}")
    vf = ",".join(vf_parts)

    if seg.get("cockpit_glitch"):
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.28,"
            f"afade=t=in:st=0:d=0.05,afade=t=out:st={max(0.05, dur-0.05):.3f}:d=0.05[a0];"
            f"anoisesrc=color=white:r=48000:a=0.22:d=1.40,"
            f"bandpass=f=2400:w=2200,tremolo=f=18:d=0.75,"
            f"afade=t=in:st=0:d=0.12,afade=t=out:st=1.05:d=0.35,"
            f"aformat=channel_layouts=stereo,adelay=5150|5150[static];"
            f"sine=frequency=1850:sample_rate=48000:duration=0.22,"
            f"volume=0.08,afade=t=out:st=0.14:d=0.08,"
            f"aformat=channel_layouts=stereo,adelay=5220|5220[beep];"
            f"[a0][static][beep]amix=inputs=3:duration=first:dropout_transition=0.05:normalize=0[aout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}", out
        ], check=True)
    elif seg.get("bridge_shake"):
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.26,"
            f"afade=t=in:st=0:d=0.06,afade=t=out:st={max(0.05, dur-0.06):.3f}:d=0.06[a0];"
            f"anoisesrc=color=brown:r=48000:a=0.55:d=1.60,lowpass=f=140,"
            f"afade=t=in:st=0:d=0.03,afade=t=out:st=0.25:d=1.35,"
            f"aformat=channel_layouts=stereo,adelay=6800|6800[boom1];"
            f"anoisesrc=color=brown:r=48000:a=0.65:d=1.10,lowpass=f=180,"
            f"afade=t=in:st=0:d=0.02,afade=t=out:st=0.20:d=0.90,"
            f"aformat=channel_layouts=stereo,adelay=8300|8300[boom2];"
            f"[a0][boom1][boom2]amix=inputs=3:duration=first:dropout_transition=0.05:normalize=0[aout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}", out
        ], check=True)
    elif has_audio(src):
        af_parts = [
            "aresample=48000",
            f"afade=t=in:st=0:d=0.05,afade=t=out:st={max(0.05, dur-0.05):.3f}:d=0.05"
        ]
        if seg.get("af_extra"):
            af_parts.append(seg["af_extra"])
        af = ",".join(af_parts)
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-vf", vf, "-af", af,
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)
    else:
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.3f}",
            "-map", "0:v:0", "-map", "1:a:0", "-vf", vf,
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)

    real_d = probe_dur(out)
    return idx, sid, out, real_d


def fmt_srt_time(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ass_time(sec: float) -> str:
    cs = int(round(sec * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_score_track(timeline, total_dur: float, dialogue_windows, out_wav: str):
    """
    Build a frame-accurate 4-movement orchestral film score using Scott Buckley's CC-BY 4.0 cues:
      Cue 1: Signal to Noise (Mov I Orbital Drop -> hard cut right at A1-07S static glitch!)
      Cue 2: Juggernaut      (Mov II Ambush & Bilibili Transformation -> Mov III Blast Door slam)
      Cue 3: Goliath         (Mov IV Shadow War -> fades out completely before Chief Scientist's live speech)
      Cue 4: Echoes          (Children's Handprints solo cello -> Flood Evacuation -> Sunlit Graveyard -> fades to complete silence on End Card)
    Automatically ducks smoothly (-8 dB) during every spoken dialogue window so live voices stay crystal clear!
    """
    by_id = {s["id"]: s for s in timeline}
    t_glitch  = by_id["A1-07S"]["start"]
    t_mov2    = by_id["A2-00"]["start"]
    t_mov4    = by_id["A4-00"]["start"]
    t_sci     = by_id["A4-08b"]["start"]
    t_hand    = by_id["A4-09"]["start"]
    t_endcard = by_id["A6-06"]["start"]

    # Cue durations & exact musical entry offsets
    d1 = max(2.0, t_glitch + 0.05)                       # 0 -> static glitch
    d2 = max(2.0, (t_mov4 + 1.8) - t_mov2)               # A2-00 -> smooth overlap into A4-00
    d3 = max(2.0, (t_sci + 0.6) - t_mov4)                # A4-00 -> fades out as scientist speaks
    d4 = max(2.0, (t_endcard + 0.6) - (t_hand - 0.5))    # Handprints -> fades to silence entering end card

    print(f"\nSpotting 4-Movement Orchestral Film Score:")
    print(f"  Cue 1 [Signal to Noise] : 0.00s -> {t_glitch:.2f}s (dur {d1:.2f}s, hard drop on static glitch)")
    print(f"  Cue 2 [Juggernaut]      : {t_mov2:.2f}s -> {t_mov4+1.8:.2f}s (dur {d2:.2f}s)")
    print(f"  Cue 3 [Goliath]         : {t_mov4:.2f}s -> {t_sci+0.6:.2f}s (dur {d3:.2f}s, drops to silence for Scientist)")
    print(f"  Cue 4 [Echoes]          : {t_hand-0.5:.2f}s -> {t_endcard+0.6:.2f}s (dur {d4:.2f}s, silence on End Card)")

    # Build smooth dialogue-ducking gain expression (0.44 normal, ducks smoothly to 0.19 during dialogue!)
    duck_terms = []
    for ds, de in dialogue_windows:
        s0 = max(0.0, ds - 0.45)
        e0 = de + 0.45
        # Smooth cosine-ish linear ramp: 0 outside, 1 inside dialogue
        duck_terms.append(
            f"(if(between(t,{s0:.2f},{ds:.2f}),(t-{s0:.2f})/0.45,"
            f"if(between(t,{ds:.2f},{de:.2f}),1,"
            f"if(between(t,{de:.2f},{e0:.2f}),({e0:.2f}-t)/0.45,0))))"
        )
    if duck_terms:
        duck_sum = "min(1," + "+".join(duck_terms) + ")"
        vol_expr = f"0.46 - 0.27*({duck_sum})"
    else:
        vol_expr = "0.46"

    fc = (
        f"[0:a]atrim=start=12.0:duration={d1:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,"
        f"afade=t=in:st=0:d=1.8,afade=t=out:st={max(0.1, d1-0.30):.3f}:d=0.30,volume=0.82[c1];"

        f"[1:a]atrim=start=24.0:duration={d2:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,"
        f"afade=t=in:st=0:d=0.6,afade=t=out:st={max(0.1, d2-2.4):.3f}:d=2.4,volume=0.92,"
        f"adelay={int(t_mov2*1000)}|{int(t_mov2*1000)}[c2];"

        f"[2:a]atrim=start=55.0:duration={d3:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,"
        f"afade=t=in:st=0:d=1.6,afade=t=out:st={max(0.1, d3-2.5):.3f}:d=2.5,volume=0.86,"
        f"adelay={int(t_mov4*1000)}|{int(t_mov4*1000)}[c3];"

        f"[3:a]atrim=start=68.0:duration={d4:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo,"
        f"afade=t=in:st=0:d=1.8,afade=t=out:st={max(0.1, d4-3.0):.3f}:d=3.0,volume=0.95,"
        f"adelay={int((t_hand-0.5)*1000)}|{int((t_hand-0.5)*1000)}[c4];"

        f"[c1][c2][c3][c4]amix=inputs=4:duration=longest:dropout_transition=0.2:normalize=0,"
        f"atrim=0:{total_dur:.3f},apad=whole_dur={total_dur:.3f},"
        f"highpass=f=32,lowpass=f=15500,"
        f"volume='{vol_expr}':eval=frame[score]"
    )

    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", f"{MUS}/01_SignalToNoise.mp3",
        "-i", f"{MUS}/02_Juggernaut.mp3",
        "-i", f"{MUS}/03_Goliath.mp3",
        "-i", f"{MUS}/04_Echoes.mp3",
        "-filter_complex", fc,
        "-map", "[score]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
    ], check=True)
    print(f"  Built ducked orchestral score stem -> {out_wav}")


def main():
    print(f"Rendering {len(SEGMENTS)} v11 Theatrical Fine Cut segments in parallel (6 workers)...")
    results = [None] * len(SEGMENTS)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for idx, sid, out, dur in ex.map(render_seg, enumerate(SEGMENTS)):
            results[idx] = (sid, out, dur)
            print(f"  [{idx:02d}/{len(SEGMENTS)-1:02d}] {sid:<8s} -> {dur:5.2f}s")

    concat_txt = f"{TMP}/concat_list.txt"
    with open(concat_txt, "w") as f:
        for _, out, _ in results:
            f.write(f"file '{out}'\n")

    timeline, srt_lines, ass_events, dialogue_windows = [], [], [], []
    cur, sub_idx = 0.0, 1
    for seg, (sid, out, dur) in zip(SEGMENTS, results):
        src_s = seg.get("src", seg["kind"])
        timeline.append({
            "id": sid, "act": seg["act"], "title": seg["title"],
            "start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3),
            "src": src_s,
            "v11_new": V11_U in src_s
        })
        for s0, s1, zh, en in seg.get("subs", []):
            a0 = cur + min(s0, dur - 0.1)
            a1 = cur + min(s1, dur - 0.03)
            if a1 > a0 + 0.1:
                dialogue_windows.append((a0, a1))
                srt_lines.append(f"{sub_idx}\n{fmt_srt_time(a0)} --> {fmt_srt_time(a1)}\n{zh}\n{en}\n")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},CN,,0,0,0,,{zh}")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},EN,,0,0,0,,{en}")
                sub_idx += 1
        cur += dur

    total_dur = cur
    with open(f"{OUT_DIR}/shot_manifest_v11.json", "w") as f:
        json.dump({"total_duration_sec": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)

    srt_path = f"{OUT_DIR}/FullFilm_v11_Bilingual_Subtitles.srt"
    with open(srt_path, "w") as f:
        f.write("\n".join(srt_lines))

    # Crisp 2-line bilingual theatrical subtitles cleanly seated inside bottom 138px cinemascope matte!
    ass_path = f"{OUT_DIR}/FullFilm_v11_Bilingual_Subtitles.ass"
    ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: CN,Hiragino Sans GB,34,&H00F6F9FC,&H000000FF,&H00080C10,&H64000000,0,0,0,0,100,100,1,0,1,2.0,1.0,2,80,80,62,1
Style: EN,Helvetica Neue,22,&H00CBD5E1,&H000000FF,&H00080C10,&H64000000,0,0,0,0,100,100,0.4,0,1,1.5,0.8,2,80,80,26,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(ass_path, "w") as f:
        f.write(ass_header + "\n".join(ass_events) + "\n")

    raw_concat = f"{TMP}/raw_concat.mp4"
    print(f"\nConcatenating {total_dur:.2f}s ({total_dur/60:.2f} min)...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", concat_txt,
        "-c", "copy", raw_concat
    ], check=True)

    # Build 4-Movement Orchestral Film Score Stem with smooth dialogue ducking
    score_wav = f"{TMP}/v11_orchestral_score.wav"
    build_score_track(timeline, total_dur, dialogue_windows, score_wav)

    # Mix native live voices + diegetic war SFX (0.98) + ducked orchestral score (0.85) -> broadcast -14 LUFS master!
    clean_scored = f"{OUT_DIR}/FullFilm_v11_1080p_FineCut_Scored_Clean.mp4"
    print(f"Mixing & Mastering v11 Scored Clean 1080p Master -> {clean_scored} ...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", raw_concat,
        "-i", score_wav,
        "-filter_complex",
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.00[sfx];"
        "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.78[mus];"
        "[sfx][mus]amix=inputs=2:duration=first:dropout_transition=0.1:normalize=0,"
        "loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
        "-map", "0:v:0", "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
        "-movflags", "+faststart", clean_scored
    ], check=True)

    # Burn crisp bilingual CN+EN subtitles -> final playable 1080p theatrical Fine Cut!
    sub_master = f"{OUT_DIR}/FullFilm_v11_1080p_FineCut_Scored_BilingualSub.mp4"
    print(f"Burning v11 Bilingual CN+EN Subtitles -> {sub_master} ...")
    esc_ass = ass_path.replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", clean_scored,
        "-vf", f"ass='{esc_ass}'",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", sub_master
    ], check=True)

    # 1) Full-film 16-frame overview board
    qa_out = f"{QA}/QA_FinalFilm_v11_16frames.jpg"
    ts_list = [total_dur * (i + 0.5) / 16.0 for i in range(16)]
    inp, fp = [], []
    for i, t in enumerate(ts_list):
        inp += ["-ss", f"{t:.2f}", "-i", sub_master]
        mm, ss_v = divmod(int(t), 60)
        fp.append(
            f"[{i}:v]scale=640:360,"
            f"drawbox=x=0:y=0:w=96:h=24:color=black@0.75:t=fill,"
            f"drawtext=text='{mm:02d}\\:{ss_v:02d}':fontcolor=yellow:fontsize=16:x=8:y=4[v{i}]"
        )
    layout_str = "|".join(f"{(i%4)*640}_{(i//4)*360}" for i in range(16))
    fp.append("".join(f"[v{i}]" for i in range(16)) + f"xstack=inputs=16:layout={layout_str}[out]")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inp,
        "-filter_complex", ";".join(fp), "-map", "[out]", "-frames:v", "1", "-q:v", "2", qa_out
    ], check=True)

    # 2) Dedicated 16-frame v11 Upgrade Showcase Board (Orbital Drop one-take + Bilibili 3-stage transform + Bilingual Subs + End Card!)
    by_id = {s["id"]: s for s in timeline}
    highlights = [
        ("A1-01", 0.08), ("A1-01", 0.42), ("A1-01", 0.68), ("A1-01", 0.92),
        ("A1-05", 0.72), ("A1-07", 0.88), ("A2-00", 0.55), ("A2-01b1", 0.65),
        ("A2-01b2", 0.45), ("A2-01b2", 0.88), ("A2-01b3", 0.45), ("A2-01b3", 0.85),
        ("A2-09", 0.72), ("A4-08b", 0.52), ("A6-04", 0.55), ("A6-06", 0.50),
    ]
    qa_hi = f"{QA}/QA_FinalFilm_v11_Upgrades_Bilingual.jpg"
    inp2, fp2 = [], []
    for i, (sid, frac) in enumerate(highlights):
        seg_info = by_id[sid]
        t = seg_info["start"] + seg_info["dur"] * frac
        inp2 += ["-ss", f"{t:.2f}", "-i", sub_master]
        mm, ss_v = divmod(int(t), 60)
        lbl = f"{sid} ({mm:02d}\\:{ss_v:02d})"
        fp2.append(
            f"[{i}:v]scale=640:360,"
            f"drawbox=x=0:y=0:w=200:h=26:color=black@0.80:t=fill,"
            f"drawtext=text='{lbl}':fontcolor=yellow:fontsize=16:x=8:y=5[v{i}]"
        )
    fp2.append("".join(f"[v{i}]" for i in range(16)) + f"xstack=inputs=16:layout={layout_str}[out]")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inp2,
        "-filter_complex", ";".join(fp2), "-map", "[out]", "-frames:v", "1", "-q:v", "2", qa_hi
    ], check=True)

    sz1 = os.path.getsize(clean_scored) / (1024 * 1024)
    sz2 = os.path.getsize(sub_master) / (1024 * 1024)
    print(f"\nDONE! v11 Clean Scored Master:    {clean_scored} ({total_dur:.2f}s / {sz1:.1f} MB)")
    print(f"DONE! v11 Bilingual Sub Fine Cut: {sub_master} ({total_dur:.2f}s / {sz2:.1f} MB)")
    print(f"QA Boards: {qa_out} , {qa_hi}")


if __name__ == "__main__":
    main()
