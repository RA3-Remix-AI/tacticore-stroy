#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》V16 VISUAL-LOCKED DIRECTOR CUT (1080p, 24fps, 2.39:1, PURE DIEGETIC SFX + DIALOGUE — NO MUSIC!)
Per user request: fixes all 12 visual points + clean realistic orbital satellite constellation, outputting a pure diegetic
no-music version (balanced studio SFX & upfront -16 LUFS dialogue, zero BGM) for pure visual/acting/continuity review!
"""
import concurrent.futures
import json
import os
import shutil
import subprocess

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
FLOW = "/Users/kelovp/flow-mcp-out"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"

OUT_DIR = f"{ROOT}/final_film_v16"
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
V13_O = f"{FLOW}/V13_VID_OpeningWide2"
V15_W1 = f"{FLOW}/V15_VID_Wave1"
V15_W2 = f"{FLOW}/V15_VID_Wave2"
V15_SF = f"{FLOW}/V15_VID_SatFix"
V15_CR = f"{FLOW}/V15_VID_CarterRetreat"
V15_BF = f"{FLOW}/V15_VID_BlockingFix3"
V16_F3 = f"{FLOW}/V16_VID_FinalFix3"


def probe_dur(path: str) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path], text=True
    ).strip())


def has_audio(path: str) -> bool:
    return bool(subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a",
         "-show_entries", "stream=codec_type", "-of", "csv=p=0", path], text=True
    ).strip())


SEGMENTS = [
    # ==================== MOVEMENT I: CLEAN ORBITAL SATELLITES, JOINT ARMADA & FOG AMBUSH ====================
    # [FIX 0] Clean widely-separated Soviet orbital satellite constellation (ZERO cloned chain!)
    dict(id="A1-01", act="MOV I", title="【V15修复0】近地轨道苏联红星卫星集群全景（真实分离编队·零穿帮）", kind="video",
         src=f"{V15_SF}/scene-01.mp4", ss=0.0, dur=6.00, v16_new=True,
         opening_title=("2035 · 太平洋无名气旋", "轨道侦察集群锁定失联孤礁「钢礁」，盟苏临时联合舰队奉命入雾侦查",
                        "2035 · UNNAMED PACIFIC CYCLONE  |  JOINT SOVIET-ALLIED RECON TASK FORCE"),
         fade_in=0.5),
    dict(id="A1-02", act="MOV I", title="苏联盟军联合舰队宏大全景（航母·宙斯·六足钢铁堡垒·无畏舰同向进雾）", kind="video",
         src=f"{V13_O}/scene-02.mp4", ss=0.0, dur=7.60,
         corner_stamp=("Ⅰ  雾墙伏击", "I · AMBUSH IN THE FOG")),
    dict(id="A1-04", act="MOV I", title="苏军舰桥·莫罗佐夫（俄语完整原声）", kind="video",
         src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.40, dur=5.40, speech=True,
         subs=[(1.05, 4.75,
                "莫罗佐夫：卡特，我们在浪费时间！直接冲过浓雾！",
                "Morozov: Carter, we're wasting time! Punch straight through the fog!")]),
    dict(id="A1-05", act="MOV I", title="盟军舰桥·卡特（英语完整原声）", kind="video",
         src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.60, dur=9.43, speech=True,
         subs=[(2.20, 5.80,
                "卡特：不行，莫罗佐夫，雷达彻底失灵了。",
                "Carter: Negative, Morozov. Radar is completely blind."),
               (5.82, 9.35,
                "卡特：全舰压速，派一架侦察机进雾探路。",
                "Carter: All ships hold speed—launch one recon jet into the fog.")]),
    dict(id="A1-06", act="MOV I", title="盟军航母暴雨蒸汽弹射「猎鹰一号」冲入雾墙", kind="video",
         src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=1.00, dur=5.60),
    dict(id="A1-07", act="MOV I", title="座舱冲雾→电磁干扰→原声遇袭断切", kind="video",
         src=f"{V3}/L05_cockpit_giga_10s.mp4", ss=0.0, dur=9.72, cockpit_glitch=True, speech=True,
         subs=[(0.10, 2.25,
                "猎鹰一号：已进入雾墙，能见度归零。",
                "Falcon 1: Inside the fog wall. Zero visibility."),
               (2.30, 4.60,
                "猎鹰一号：雷达屏幕一切正常……",
                "Falcon 1: Zero visibility, scope is clear..."),
               (7.80, 9.65,
                "猎鹰一号：等等——那究竟是什么鬼东西？！",
                "Falcon 1: Wait—what the hell is it?!")]),
    dict(id="A1-07S", act="MOV I", title="6帧无线电静电断切", kind="static6f", dur=0.25),
    # [FIX 1] Split old stiff L06_v2 at 7.65s (keep comms panic + "It's too quiet...") -> cut into NEW physical bridge roll & impact!
    dict(id="A1-08a1", act="MOV I", title="盟军舰桥失联呼救→卡特警觉「太安静了」", kind="video",
         src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=7.65, speech=True,
         subs=[(0.48, 4.15,
                "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！",
                "Comms: Falcon 1, do you copy? Falcon 1, respond!"),
               (6.60, 7.62,
                "卡特：太安静了……",
                "Carter: It's too quiet...")]),
    dict(id="A1-08a2", act="MOV I", title="【V15修复1】盟军舰桥遭真实物理冲击横摇爆火花·卡特扶栏疾呼一级战备", kind="video",
         src=f"{V15_W1}/scene-01.mp4", ss=0.60, dur=5.40, speech=True, v16_new=True,
         subs=[(3.70, 5.35,
                "卡特：全体人员，一级战备！",
                "Carter: All hands, battle stations!")]),
    dict(id="A1-08b", act="MOV I", title="右舷近失弹爆燃·甲板水兵抱头俯身躲避", kind="video",
         src=f"{V10_A}/V10_02_DeckBlast.mp4", ss=0.0, dur=2.60, upscale_720=True),

    # ==================== MOVEMENT II: USER-ASSET GIGA-FORTRESS SALVO/TRANSFORM, NAVAL WAR & CLEAR BETRAYAL ====================
    dict(id="A2-00", act="MOV II", title="升阳舰桥·神崎凛下令伏击齐射（日语完整原声）", kind="video",
         src=f"{V8_P0}/scene-01.mp4", ss=0.40, dur=3.63, upscale_720=True, speech=True,
         corner_stamp=("Ⅱ  绝境与背叛", "II · THE TRAP & BETRAYAL"),
         subs=[(0.95, 3.60,
                "神崎凛：全舰，一齐射击！",
                "Kanzaki Rin: All ships—open fire!")]),
    # [FIX 2a & 2b] Exact User Assets: emp_t4_giga_fortress_sea.png salvo -> seamless 8s FLF transformation into emp_t4_giga_fortress_air.png!
    dict(id="A2-01a", act="MOV II", title="【V15修复2a】升阳海形超级要塞全炮齐射（严格采用用户海形资产）", kind="video",
         src=f"{V15_W1}/scene-02.mp4", ss=0.40, dur=4.50, v16_new=True),
    dict(id="A2-01b", act="MOV II", title="【V15修复2b】升阳超级要塞8秒一镜首尾定帧机械变形（用户海形→空形态巨首）", kind="video",
         src=f"{V15_W1}/scene-03.mp4", ss=0.0, dur=7.93, v16_new=True),
    # Joint Counterattack
    dict(id="A2-02a", act="MOV II", title="苏联无畏舰满弦齐射反击", kind="video",
         src=f"{A2}/scene-03.mp4", ss=0.0, dur=2.60),
    dict(id="A2-02b", act="MOV II", title="V4导弹直击巡洋舰水线船体爆燃", kind="video",
         src=f"{V10_A}/V10_05_V4Waterline.mp4", ss=0.0, dur=3.50, upscale_720=True),
    dict(id="A2-03", act="MOV II", title="水下阿库拉潜艇与升阳海翼鱼雷对轰", kind="video",
         src=f"{A2}/scene-05.mp4", ss=0.20, dur=2.80),
    dict(id="A2-04", act="MOV II", title="80米鱼雷水柱顶断升阳巡洋舰艏", kind="video",
         src=f"{V8_P1}/scene-02.mp4", ss=0.0, dur=3.20, upscale_720=True),
    # [FIX 3] Matched Top-Gun MiG-31 dogfight firing toward exact user Air Giga-Fortress -> seamlessly into cockpit POV beam kill!
    dict(id="A2-05a", act="MOV II", title="【V15修复3】匹配空战：双架红星米格-31穿云齐射直扑空形态超级要塞", kind="video",
         src=f"{V15_W1}/scene-04.mp4", ss=0.0, dur=5.60, v16_new=True),
    dict(id="A2-05b", act="MOV II", title="座舱第一视角·远处超级要塞死光击落僚机→急转规避", kind="video",
         src=f"{V10_A}/V10_07_DistantBeamKill.mp4", ss=0.0, dur=3.90, upscale_720=True),
    dict(id="A2-06a", act="MOV II", title="深枪灰盟军宙斯战舰掠过甲板陆战队员头顶", kind="video",
         src=f"{V10_A}/V10_08_ZeusOverhead.mp4", ss=0.0, dur=2.50, upscale_720=True),
    dict(id="A2-06b", act="MOV II", title="盟军宙斯破云同向（左→右）齐射支援", kind="video",
         src=f"{V9_P1}/V9_03_ZeusCloudBreakRight.mp4", ss=0.20, dur=3.20, upscale_720=True),
    # [FIX 4] Locked flat-topped twin-prow gunmetal Zeus taking logical AA missile hit on left rear engine!
    dict(id="A3-01", act="MOV II", title="【V15修复4】锁定平顶双艏宙斯左→右巡航·左后引擎遭升阳导弹击中爆燃", kind="video",
         src=f"{V15_BF}/scene-01.mp4", ss=0.0, dur=4.90, v16_new=True),
    dict(id="A2-07a", act="MOV II", title="苏联六足钢铁堡垒三联主炮还击", kind="video",
         src=f"{V6_P1}/scene-03.mp4", ss=0.0, dur=2.60),
    # [FIX 5] True left-vs-right confrontation: straight-barrel Iron Fortress (lower-left) sliced by 3/4-profile Air Giga-Fortress (upper-right)!
    dict(id="A2-07b", act="MOV II", title="【V16修复】纯净站位·刚硬直炮管钢铁堡垒遭右上纯净空形态武士头死光劈击（零宙斯融合）", kind="video",
         src=f"{V16_F3}/scene-01.mp4", ss=0.10, dur=4.80, v16_new=True),
    dict(id="A2-08", act="MOV II", title="钢铁堡垒前腿坍折沉海", kind="video",
         src=f"{V6_P1}/scene-05.mp4", ss=1.60, dur=3.80),

    # [FIX 6] Clear High-Command Priority Zero tablet delivery + burning Soviet flank out window + crystal-clear spoken order!
    dict(id="A2-09", act="MOV II", title="【V15修复6】通讯官递交红色零号加密指令·卡特望向燃烧苏舰冷酷下令脱战", kind="video",
         src=f"{V15_CR}/scene-01.mp4", ss=0.0, dur=6.00, speech=True, v16_new=True,
         subs=[(2.90, 4.35,
                "卡特：最高司令部零号密令……",
                "Carter: High Command Priority Zero."),
               (4.36, 5.95,
                "卡特：放弃侧翼，立即脱离战斗。",
                "Carter: Abandon the flank. Disengage.")]),
    dict(id="A2-10", act="MOV II", title="盟军舰队甩尾脱战·宙斯退入云层", kind="video",
         src=f"{V6_P1}/scene-06.mp4", ss=0.20, dur=3.00),
    # [FIX 7] Merged single dramatic bridge shot replacing duplicate 2:01 + 2:05 Morozov shots!
    dict(id="A2-11", act="MOV II", title="【V15修复7】合并单镜无重复：莫罗佐夫目睹盟舰撤离砸台怒吼向盟军开火", kind="video",
         src=f"{V15_W2}/scene-02.mp4", ss=0.0, dur=6.00, speech=True, v16_new=True,
         subs=[(3.90, 5.88,
                "莫罗佐夫：向盟军——开火！",
                "Morozov: Target the Allies—open fire!")]),
    dict(id="A2-12", act="MOV II", title="苏军无畏舰探照灯锁敌·V4直击盟舰舰尾", kind="video",
         src=f"{V8_P1}/scene-04.mp4", ss=0.20, dur=3.40, upscale_720=True),
    dict(id="A2-13", act="MOV II", title="三方舰队暴雨海面互射大混战", kind="video",
         src=f"{V10_B}/V10_10_True3Way.mp4", ss=0.20, dur=3.60, upscale_720=True),

    # ==================== MOVEMENT III: BENEATH THE STEEL REEF ====================
    # [FIX 8] Diagonal true-blocking Apoc Tank airborne broadside with shockwave, chain recoil & Naginata detonation!
    dict(id="A3-04a", act="MOV III", title="【V16拆镜A】高空开拓者吊天启坦克双管下压齐射·气浪震雨强后坐力荡回钢索", kind="video",
         src=f"{V16_F3}/scene-02.mp4", ss=0.0, dur=2.85, v16_new=True),
    dict(id="A3-04c", act="MOV III", title="【V16拆镜B】低海面匹配接镜：双发重炮弹从左上高空斜砸轰爆升阳薙刀巡洋舰", kind="video",
         src=f"{V16_F3}/scene-03.mp4", ss=0.45, dur=2.55, v16_new=True),
    dict(id="A3-04b", act="MOV III", title="标志性机械慢镜：天启坦克抛出滚烫125mm黄铜炮壳坠海嘶鸣", kind="video",
         src=f"{V10_B}/V10_11_ApocTankShell.mp4", ss=0.20, dur=5.60, upscale_720=True),
    dict(id="A3-06", act="MOV III", title="偏转流弹直线撞击黑色玄武岩礁壁爆裂", kind="video",
         src=f"{V10_B}/V10_12_StrayMissile.mp4", ss=0.50, dur=4.90, upscale_720=True),
    dict(id="A3-07", act="MOV III", title="岩壳剥落露出90m幽蓝地下钢门", kind="video",
         src=f"{A3}/scene-06.mp4", ss=0.0, dur=5.20,
         corner_stamp=("Ⅲ  钢礁现身", "III · BENEATH THE STEEL REEF")),
    dict(id="A3-08a", act="MOV III", title="神崎凛下令全员强行突入（日语完整原声）", kind="video",
         src=f"{A3}/scene-07.mp4", ss=0.40, dur=3.52, speech=True,
         subs=[(0.62, 3.30,
                "神崎凛：全员，立刻强行突入！",
                "Kanzaki Rin: All units—breach immediately!")]),
    # [FIX 9] Morozov ("铁锤") speaks his Russian breach order cleanly!
    dict(id="A3-08b", act="MOV III", title="【V15修复9】铁锤莫罗佐夫冷笑下令娜塔莎强攻巨门（俄语完整原声）", kind="video",
         src=f"{V15_W2}/scene-04.mp4", ss=0.0, dur=3.95, speech=True, v16_new=True,
         subs=[(1.35, 3.80,
                "莫罗佐夫：娜塔莎，强攻巨门！",
                "Morozov: Natasha, storm the gate!")]),
    dict(id="A3-08c", act="MOV III", title="卡特下令谭雅破门（英语完整原声）", kind="video",
         src=f"{V8_P0}/scene-03.mp4", ss=0.55, dur=2.34, upscale_720=True, speech=True,
         subs=[(0.42, 2.30,
                "卡特：谭雅，立刻破门！",
                "Carter: Tanya, breach that gate!")]),
    dict(id="A3-09", act="MOV III", title="三路突击艇同步包抄幽蓝巨门", kind="video",
         src=f"{A3}/scene-09.mp4", ss=0.20, dur=3.40),
    dict(id="A3-10", act="MOV III", title="重型湿钢防爆巨门轰然砸落锁死", kind="video",
         src=f"{V10_B}/V10_13_BlastDoor.mp4", ss=0.40, dur=3.60, upscale_720=True),

    # ==================== MOVEMENT IV: SHADOW WAR IN THE STEEL REEF & CORE DOME REVELATION ====================
    dict(id="A4-00", act="MOV IV", title="钢礁地下三通道汇聚中枢空间总览", kind="video",
         src=f"{V9_P2}/V9_05a_Act4_CentralHubMap.mp4", ss=0.20, dur=4.00, upscale_720=True,
         corner_stamp=("Ⅳ  钢礁暗战", "IV · SHADOW WAR")),
    dict(id="A4-01a", act="MOV IV", title="东区红警廊·盟军谭雅突击队", kind="video",
         src=f"{V6_P2}/scene-01.mp4", ss=0.20, dur=1.95,
         corner_stamp=("东区红警通道", "EAST RED CORRIDOR · ALLIES")),
    dict(id="A4-01b", act="MOV IV", title="南区蒸汽廊·苏军娜塔莎强攻组", kind="video",
         src=f"{V6_P2}/scene-02.mp4", ss=0.20, dur=1.95,
         corner_stamp=("南区蒸汽通道", "SOUTH STEAM TUNNEL · SOVIETS")),
    dict(id="A4-01c", act="MOV IV", title="西区机房廊·升阳百合子特遣队", kind="video",
         src=f"{V6_P2}/scene-03.mp4", ss=0.20, dur=1.95,
         corner_stamp=("西区主控机房", "WEST SERVER DECK · EMPIRE")),
    # [FIX 10] Removed glitchy A4-02a grenade throw -> red corridor shield push cuts straight into red corridor flashbang breach!
    dict(id="A4-02w", act="MOV IV", title="红警通道重盾顶弹强推·铁甲火星四溅", kind="video",
         src=f"{V10_C}/V10_14_KineticCQB.mp4", ss=0.80, dur=3.60, upscale_720=True),
    dict(id="A4-02b", act="MOV IV", title="【V15修复10】去除手雷穿帮镜·红警廊震爆弹爆白盾兵破烟冲锋", kind="video",
         src=f"{V6_P2}/scene-05.mp4", ss=0.0, dur=2.20),
    dict(id="A4-03a", act="MOV IV", title="苏军恐怖机器人扑上双锯切盾", kind="video",
         src=f"{V6_P2}/scene-06.mp4", ss=0.15, dur=2.05),
    dict(id="A4-03b", act="MOV IV", title="谭雅重火力击毁恐怖机器人·军犬压制侧翼步兵", kind="video",
         src=f"{V10_C}/V10_15_TanyaK9Logic.mp4", ss=0.0, dur=3.70, upscale_720=True),
    dict(id="A4-04w", act="MOV IV", title="娜塔莎35米高层铁桥架枪掩护·装甲战熊地面冲阵", kind="video",
         src=f"{V10_C}/V10_16_NatashaHigh.mp4", ss=0.20, dur=4.40, upscale_720=True),
    dict(id="A4-04a", act="MOV IV", title="娜塔莎高台狙击拉栓抛壳", kind="video",
         src=f"{V6_P2}/scene-09.mp4", ss=0.15, dur=1.95),
    dict(id="A4-04b", act="MOV IV", title="装甲战熊破防弹玻璃狂扑升阳武士", kind="video",
         src=f"{V8_P2}/scene-02.mp4", ss=0.10, dur=3.00, upscale_720=True),
    # [FIX 11] Dramatic low-angle Dutch-tilt Akira/Dune Yuriko psionic dominance!
    dict(id="A4-05a", act="MOV IV", title="【V15修复11】低仰角广角推镜·百合子失重念力将三名盾兵连机柜掀向天花板", kind="video",
         src=f"{V15_W2}/scene-06.mp4", ss=0.0, dur=4.90, v16_new=True),
    dict(id="A4-05b", act="MOV IV", title="百合子推掌释放念力冲击波掀飞三名盟军", kind="video",
         src=f"{V9_P2}/V9_08_YurikoPsionicBlast.mp4", ss=0.0, dur=3.10, upscale_720=True),
    dict(id="A4-06", act="MOV IV", title="泥泞中垂头的年轻伤兵与疾奔战靴", kind="video",
         src=f"{A4}/scene-08.mp4", ss=0.30, dur=3.40),
    dict(id="A4-07e", act="MOV IV", title="三方残部从三道气密门同步突入核心实验室", kind="video",
         src=f"{V10_C}/V10_17_3WayEntry.mp4", ss=0.0, dur=3.60, upscale_720=True,
         corner_stamp=("核心穹顶", "CORE DOME · DEEPEST LEVEL")),
    dict(id="A4-08b", act="MOV IV", title="总科学家直面三方揭露真相（完整原声）", kind="video",
         src=f"{V9_P2}/V9_09_ScientistLiveSpeech.mp4", ss=0.0, dur=8.04, upscale_720=True, speech=True,
         subs=[(0.38, 1.88,
                "总科学家：放下武器。",
                "Chief Scientist: Put your weapons down."),
               (1.89, 3.26,
                "总科学家：看看玻璃后面是什么。",
                "Chief Scientist: Look behind the glass."),
               (3.40, 4.82,
                "总科学家：这里没有武器。",
                "Chief Scientist: There is no weapon here."),
               (5.30, 6.45,
                "总科学家：只有孩子。",
                "Chief Scientist: Only children."),
               (6.46, 7.95,
                "总科学家：你们谁也别想带走他们。",
                "Chief Scientist: None of you are taking them.")]),
    dict(id="A4-09", act="MOV IV", title="空神经接口椅与低温舱儿童手印", kind="video",
         src=f"{A4}/scene-10.mp4", ss=0.0, dur=5.40),
    dict(id="A4-10a", act="MOV IV", title="谭雅震惊特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=0.40, dur=1.35,
         vf_crop="crop=604:252:8:247,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10b", act="MOV IV", title="娜塔莎失色特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=1.90, dur=1.35,
         vf_crop="crop=604:252:658:237,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10c", act="MOV IV", title="百合子瞳孔微颤特写", kind="video",
         src=f"{A4}/scene-11.mp4", ss=3.10, dur=1.65,
         vf_crop="crop=604:252:1308:247,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-11", act="MOV IV", title="实验室兜底自毁程序自动过载", kind="video",
         src=f"{V10_C}/V10_18_AutoOverload.mp4", ss=0.85, dur=4.35, upscale_720=True),

    # ==================== MOVEMENT V: SWALLOWED BY THE DEEP ====================
    dict(id="A5-01", act="MOV V", title="核心爆白冲击波无差别掀翻三方士兵", kind="video",
         src=f"{V6_P3}/scene-03.mp4", ss=0.0, dur=3.40,
         corner_stamp=("Ⅴ  深海吞噬", "V · SWALLOWED BY THE DEEP")),
    dict(id="A5-02", act="MOV V", title="穹顶崩裂黑色深海倒灌", kind="video",
         src=f"{V6_P3}/scene-04.mp4", ss=0.0, dur=3.60),
    # [FIX 12] Grounded Titanic/Abyss flooded dome escape (ZERO morphing, ZERO cartoon colored doors!)
    dict(id="A5-02b", act="MOV V", title="【V15修复12】真水体进水穹顶·钢梁砸落中抱低温箱涉水奔向工业隔水门", kind="video",
         src=f"{V15_W2}/scene-07.mp4", ss=0.0, dur=4.90, v16_new=True),
    dict(id="A5-03a", act="MOV V", title="齐腰黑水撤离·娜塔莎拎箱搀扶伤兵", kind="video",
         src=f"{V9_P2}/V9_10_NatashaFloodNoSwap.mp4", ss=0.20, dur=3.20, upscale_720=True),
    dict(id="A5-03b", act="MOV V", title="谭雅抱低温箱与德牧军犬冲入潜艇舱门", kind="video",
         src=f"{V9_P2}/V9_11_TanyaSubHatchNoSwap.mp4", ss=0.20, dur=3.00, upscale_720=True),
    dict(id="A5-03c", act="MOV V", title="百合子抱焦黑数据核心登艇破浪逃生", kind="video",
         src=f"{V8_P0}/scene-04.mp4", ss=0.20, dur=3.80, upscale_720=True),
    dict(id="A5-04", act="MOV V", title="黎明前钢礁孤岛半塌·白色蒸汽冲天", kind="video",
         src=f"{V6_P1}/scene-08.mp4", ss=0.20, dur=3.60),
    dict(id="A5-05", act="MOV V", title="暴雨骤歇·金色阳光撕裂乌云", kind="video",
         src=f"{A56}/scene-06.mp4", ss=0.0, dur=3.80),

    # ==================== MOVEMENT VI: SUNLIT GRAVEYARD & ORBITAL BOOKEND ====================
    dict(id="A6-01", act="MOV VI", title="暴晴蔚蓝海面漂浮焦黑残骸与油膜", kind="video",
         src=f"{A56}/scene-07.mp4", ss=0.0, dur=4.20,
         corner_stamp=("Ⅵ  晴日坟场", "VI · SUNLIT GRAVEYARD")),
    dict(id="A6-02a", act="MOV VI", title="苏军退场·莫罗佐夫与娜塔莎回望空海", kind="video",
         src=f"{A56}/scene-08.mp4", ss=0.20, dur=3.80),
    dict(id="A6-02b", act="MOV VI", title="卡特晴日舰桥凝视单只低温箱·谭雅抱狗静坐", kind="video",
         src=f"{V10_B}/V10_20_CarterSunlit.mp4", ss=0.0, dur=3.50, upscale_720=True),
    dict(id="A6-02c", act="MOV VI", title="升阳退场·神崎凛与百合子守着烧毁模块", kind="video",
         src=f"{A56}/scene-10.mp4", ss=0.20, dur=3.80),
    dict(id="A6-03", act="MOV VI", title="空钢盔沉浮·海鸥落在焦黑炮管", kind="video",
         src=f"{A56}/scene-11.mp4", ss=0.0, dur=4.60),
    dict(id="A6-04", act="MOV VI", title="3000m高空航拍·三支舰队背离浮岛残骸各自远去", kind="video",
         src=f"{V9_P2}/V9_12_ThreeFleetsLeavingOutward.mp4", ss=0.20, dur=4.20, upscale_720=True),
    dict(id="A6-05", act="MOV VI", title="垂直穿云拉升重返轨道红星卫星网首尾闭环", kind="video",
         src=f"{V10_C}/V10_21_SatBookend.mp4", ss=1.45, dur=4.55, upscale_720=True, fade_out=0.8),
    dict(id="A6-06", act="MOV VI", title="彻底静音中英双语电影落版", kind="end_card", dur=5.00),
]


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def build_corner_stamp_vf(line1: str, line2: str, start_t: float = 0.30, hold: float = 2.2) -> str:
    t0, t1, t2, t3 = start_t, start_t + 0.30, start_t + 0.30 + hold, start_t + 0.70 + hold
    alpha_expr = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    e1, e2 = esc_dt(line1), esc_dt(line2)
    return (
        f"drawbox=x=64:y=856:w=3:h=52:color=0xD8E2EC@0.75:t=fill:enable='between(t,{t0:.2f},{t3:.2f})',"
        f"drawtext=fontfile='{FONT_CN}':text='{e1}':fontcolor=0xF0F5FA:fontsize=24:"
        f"x=80:y=854:shadowcolor=0x000000@0.85:shadowx=2:shadowy=2:alpha='{alpha_expr}',"
        f"drawtext=fontfile='{FONT_EN}':text='{e2}':fontcolor=0xB2C0CE:fontsize=16:"
        f"x=80:y=888:shadowcolor=0x000000@0.85:shadowx=2:shadowy=2:alpha='{alpha_expr}'"
    )


def build_opening_title_vf(line1: str, line2: str, line3_en: str) -> str:
    t0, t1, t2, t3 = 0.45, 1.15, 4.45, 5.30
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
    if sid not in ("A2-07b", "A3-04a", "A3-04c"):
        import glob
        matches = glob.glob(f"{ROOT}/final_film_v15/_build_tmp/*_{sid}.mp4")
        if matches:
            shutil.copy2(matches[0], out)
            return idx, sid, out, probe_dur(out)
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "end_card":
        dur = seg["dur"]
        t1 = esc_dt("2035 · 浮岛海战：钢礁之下")
        t2 = esc_dt("风停了，海晴了。没有赢家。")
        t3 = esc_dt("THE STORM IS GONE. NO ONE WON.")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF5F7FA:fontsize=58:x=(w-text_w)/2:y=425,"
            f"drawtext=fontfile='{FONT_CN}':text='{t2}':fontcolor=0xD0DAE6:fontsize=34:x=(w-text_w)/2:y=515,"
            f"drawtext=fontfile='{FONT_EN}':text='{t3}':fontcolor=0x8FA0B5:fontsize=20:x=(w-text_w)/2:y=572,"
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
            "-f", "lavfi", "-i", f"anoisesrc=color=white:r=48000:a=0.18:d={dur:.3f},bandpass=f=2200:w=1800,afade=t=out:st=0.18:d=0.07",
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
        vf_parts.append(build_corner_stamp_vf(c1, c2, start_t=0.25, hold=min(2.2, max(1.1, dur - 0.95))))
    if seg.get("fade_in"):
        vf_parts.append(f"fade=t=in:st=0:d={seg['fade_in']:.2f}")
    if seg.get("fade_out"):
        fo = float(seg["fade_out"])
        vf_parts.append(f"fade=t=out:st={max(0.1, dur - fo):.2f}:d={fo:.2f}")
    vf = ",".join(vf_parts)

    is_speech = bool(seg.get("speech", False))
    is_quiet_aftermath = sid in ("A6-01", "A6-02a", "A6-02b", "A6-02c", "A6-03", "A6-04")

    if seg.get("cockpit_glitch"):
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,"
            f"equalizer=f=2800:width_type=o:width=1.4:g=2.2,loudnorm=I=-16:TP=-1.5:LRA=8,"
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur-0.04):.3f}:d=0.04[a0];"
            f"anoisesrc=color=white:r=48000:a=0.16:d=1.40,bandpass=f=2400:w=2200,tremolo=f=18:d=0.75,"
            f"afade=t=in:st=0:d=0.12,afade=t=out:st=1.05:d=0.35,aformat=channel_layouts=stereo,adelay=5150|5150[static];"
            f"sine=frequency=1850:sample_rate=48000:duration=0.22,volume=0.07,afade=t=out:st=0.14:d=0.08,"
            f"aformat=channel_layouts=stereo,adelay=5220|5220[beep];"
            f"[a0][static][beep]amix=inputs=3:duration=first:dropout_transition=0.05:normalize=0[aout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}", out
        ], check=True)
    elif is_quiet_aftermath and has_audio(src):
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.5,"
            f"afade=t=in:st=0:d=0.10,afade=t=out:st={max(0.1, dur-0.10):.3f}:d=0.10[a0];"
            f"anoisesrc=color=pink:r=48000:a=0.025:d={dur:.4f},lowpass=f=480,highpass=f=65,"
            f"tremolo=f=0.18:d=0.35,aformat=channel_layouts=stereo[sea];"
            f"[a0][sea]amix=inputs=2:duration=first:normalize=0[aout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}", out
        ], check=True)
    elif has_audio(src):
        if is_speech:
            af = (
                f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,"
                f"equalizer=f=2800:width_type=o:width=1.4:g=2.4,"
                f"acompressor=threshold=-20dB:ratio=2.4:attack=12:release=140:makeup=2,"
                f"loudnorm=I=-15.5:TP=-1.5:LRA=8,"
                f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.04, dur-0.04):.3f}:d=0.04"
            )
        else:
            af = (
                f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=36,"
                f"loudnorm=I=-19.0:TP=-2.0:LRA=10,"
                f"afade=t=in:st=0:d=0.05,afade=t=out:st={max(0.05, dur-0.05):.3f}:d=0.05"
            )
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

    return idx, sid, out, probe_dur(out)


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


def main():
    print(f"Rendering {len(SEGMENTS)} v16 Visual-Locked Pure Diegetic (No-Music) segments in parallel (6 workers)...")
    results = [None] * len(SEGMENTS)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for idx, sid, out, dur in ex.map(render_seg, enumerate(SEGMENTS)):
            results[idx] = (sid, out, dur)
            print(f"  [{idx:02d}/{len(SEGMENTS)-1:02d}] {sid:<8s} -> {dur:5.2f}s")

    concat_txt = f"{TMP}/concat_list.txt"
    with open(concat_txt, "w") as f:
        for _, out, _ in results:
            f.write(f"file '{out}'\n")

    timeline, srt_lines, ass_events = [], [], []
    cur, sub_idx = 0.0, 1
    for seg, (sid, out, dur) in zip(SEGMENTS, results):
        src_s = seg.get("src", seg["kind"])
        timeline.append({
            "id": sid, "act": seg["act"], "title": seg["title"],
            "start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3),
            "ss": seg.get("ss", 0.0), "src": src_s,
            "speech": bool(seg.get("speech", False)),
            "v16_new": bool(seg.get("v16_new", False))
        })
        for s0, s1, zh, en in seg.get("subs", []):
            a0 = cur + min(s0, dur - 0.1)
            a1 = cur + min(s1, dur - 0.02)
            if a1 > a0 + 0.1:
                srt_lines.append(f"{sub_idx}\n{fmt_srt_time(a0)} --> {fmt_srt_time(a1)}\n{zh}\n{en}\n")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},CN,,0,0,0,,{zh}")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},EN,,0,0,0,,{en}")
                sub_idx += 1
        cur += dur

    total_dur = cur
    with open(f"{OUT_DIR}/shot_manifest_v15.json", "w") as f:
        json.dump({"total_duration_sec": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)

    srt_path = f"{OUT_DIR}/FullFilm_v16_Bilingual_Subtitles.srt"
    with open(srt_path, "w") as f:
        f.write("\n".join(srt_lines))

    ass_path = f"{OUT_DIR}/FullFilm_v16_Bilingual_Subtitles.ass"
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

    # Pure Diegetic SFX + Dialogue Master (NO MUSIC!) leveled cleanly to -14 LUFS
    clean_nomus = f"{OUT_DIR}/FullFilm_v16_1080p_NoMusic_Clean.mp4"
    print(f"Mastering v16 Pure Diegetic No-Music Clean 1080p -> {clean_nomus} ...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", raw_concat,
        "-af", "loudnorm=I=-14.5:TP=-1.0:LRA=11",
        "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
        "-movflags", "+faststart", clean_nomus
    ], check=True)

    sub_nomus = f"{OUT_DIR}/FullFilm_v16_1080p_NoMusic_BilingualSub.mp4"
    print(f"Burning v16 Bilingual CN+EN Subtitles -> {sub_nomus} ...")
    ass_esc = ass_path.replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", clean_nomus,
        "-vf", f"ass='{ass_esc}'",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", sub_nomus
    ], check=True)

    # Build QA board showing ALL 13 visual fixes directly from the final subtitled v16 master!
    by_id = {s["id"]: s for s in timeline}
    spots = [
        ("00 SatFix Clean",     by_id["A1-01"]["start"] + 2.5),
        ("01 Bridge Roll",      by_id["A1-08a2"]["start"] + 2.2),
        ("02a Giga SeaSalvo",   by_id["A2-01a"]["start"] + 2.0),
        ("02b Giga FLF Mid",    by_id["A2-01b"]["start"] + 4.4),
        ("02c Giga FLF Air",    by_id["A2-01b"]["end"] - 0.5),
        ("03 MiG Matched",      by_id["A2-05a"]["start"] + 3.4),
        ("04 Locked ZeusHit",   by_id["A3-01"]["start"] + 2.8),
        ("05 Iron BeamPos",     by_id["A2-07b"]["start"] + 3.2),
        ("06 Carter Retreat",   by_id["A2-09"]["start"] + 4.5),
        ("07 Morozov Fire",     by_id["A2-11"]["start"] + 4.6),
        ("08a Apoc AirFire",   by_id["A3-04a"]["start"] + 1.7),
        ("09 Hammer Breach",    by_id["A3-08b"]["start"] + 2.4),
        ("08b Cruiser Hit",    by_id["A3-04c"]["start"] + 1.3),
        ("11 Yuriko LowAng",    by_id["A4-05a"]["start"] + 3.5),
        ("12 Flood Escape",     by_id["A5-02b"]["start"] + 2.6),
        ("End Orbital Loop",    by_id["A6-05"]["end"] - 0.8),
    ]
    inp, fp = [], []
    for i, (lbl, tt) in enumerate(spots):
        inp += ["-ss", f"{tt:.2f}", "-i", sub_nomus]
        fp.append(f"[{i}:v]scale=480:270,drawbox=x=0:y=0:w=220:h=24:color=black@0.80:t=fill,drawtext=text='{esc_dt(lbl)}':x=6:y=5:fontsize=14:fontcolor=yellow[v{i}]")
    layout = "|".join(f"{(i%4)*480}_{(i//4)*270}" for i in range(16))
    fp.append("".join(f"[v{i}]" for i in range(16)) + f"xstack=inputs=16:layout={layout}[out]")
    qa_all = f"{QA}/QA_FinalFilm_v16_All13VisualFixes.jpg"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inp, "-filter_complex", ";".join(fp), "-map", "[out]", "-frames:v", "1", "-q:v", "2", qa_all], check=True)

    sz_c = os.path.getsize(clean_nomus) / (1024 * 1024)
    sz_s = os.path.getsize(sub_nomus) / (1024 * 1024)
    print(f"\nDONE! v16 No-Music Clean:        {clean_nomus} ({total_dur:.2f}s / {sz_c:.1f} MB)")
    print(f"DONE! v16 No-Music BilingualSub: {sub_nomus} ({total_dur:.2f}s / {sz_s:.1f} MB)")
    print(f"QA Board: {qa_all}")


if __name__ == "__main__":
    main()
