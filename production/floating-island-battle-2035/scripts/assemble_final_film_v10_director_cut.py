#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》V10 DIRECTOR'S CUT (1080p, 24fps, 2.39:1, NO MUSIC, 100% LIVE NATIVE VO)
Resolves ALL 22 time-coded director's notes with 23 freshly shot / refined clips:
  #01 Orbital Meteoroid Impact -> Red-Star Satellite Shears Off -> Storm Descent -> Sea Fog Panorama (V10_01a/b + V9_01c)
  #02 Bridge Ambush Camera Shake & Blast Flare at 01:05 when Carter shouts Battle Stations (A1-08a bridge_shake)
  #03 Deck Sailors Ducking & Bracing Rails in Starboard Ambush Fireball (V10_02)
  #04 Matte Weathered Sea Giga-Fortress + Allied Deck Gunners Returning Heavy Fire (V10_03)
  #05 Canonical 2-Stage Origami Sea-to-Sky Giga-Fortress Transformation (V10_04a Canon1->ClosedFold + V10_04b ClosedFold->Canon4, ZERO premature face)
  #06 Grounded V4 Rocket Direct Waterline Cruiser Hull Impact (V10_05)
  #07 Realistic Top Gun MiG-31 Dive vs Widely Spaced Jet Tengus (V10_06)
  #08 Grounded Cockpit POV (Lowered Dark Visor) + Distant 3km Monolith Beam Killing Wingman Ahead (V10_07, replaces cartoon pilot & side-scroller beam)
  #09 Exact Locked Dark Gunmetal Zeus Gliding Overhead Above Deck Marines (V10_08)
  #10 Exact Locked Short-Hair Carter Delivering Live English Priority Zero Order (V10_09, word-synced subs 2.75-5.96s)
  #11 True 3-Way Fleet-vs-Fleet Crossfire on Open Storm Sea, Untouched Rock Reef Off-Center (V10_10)
  #12 Clean Deflected Stray Missile Slamming Straight Into Black Rock Cliff Face (V10_12)
  #13 Tracked Apocalypse Tank Ejecting Glowing 125mm Brass Shell Casing Tumbling Into Storm Sea (V10_11)
  #14 Massive Wet Steel Blast Door Slamming Shut With Steam, ZERO Pacing Soldiers (V10_13)
  #15 Visceral High-Impact Kinetic Red-Corridor Heavy Shield Advance (V10_14)
  #16 Tactical Logic: Tanya Destroys Terror Drone Robot While German Shepherd Flushes Human Flanker (V10_15)
  #17 Tactical Logic: Natasha Perched High on 35m Catwalk Overwatch Covering Armored War Bear Below (V10_16)
  #18 Three Battered Squads Storming Simultaneously Into Core Dome Before Standoff (V10_17)
  #19 Canonical Automated Lab Failsafe Energy Overload (NO Manual Scientist Lever!) (V10_18)
  #20 Post-Explosion Three-Faction Flood Scramble Evacuation Carrying Cases Out 3 Doorways (V10_19)
  #21 Exact Locked Short-Hair Carter Sunlit Bridge Aftermath + Tanya & Dog (V10_20, cleanly trimmed at 3.60s)
  #22 Pixel-Exact Outward Fleets -> Ascending Orbital Red-Star Satellite Bookend With Sheared Gap (V9_12 -> V10_21)
"""
import concurrent.futures
import json
import os
import subprocess

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
FLOW = "/Users/kelovp/flow-mcp-out"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"

OUT_DIR = f"{ROOT}/final_film_v10"
TMP     = f"{OUT_DIR}/_build_tmp"
QA      = f"{OUT_DIR}/qa"
os.makedirs(TMP, exist_ok=True)
os.makedirs(QA, exist_ok=True)

FPS = 24
FONT_CN = "/System/Library/Fonts/Hiragino Sans GB.ttc"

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


SEGMENTS = [
    # ==================== MOVEMENT I: INTO THE FOG (METEOROID SATELLITE OPENING) ====================
    dict(id="A1-01a", act="MOV I", title="【V10#01】陨石撞击庞大苏联红星卫星集群→单颗卫星脱离轨道", kind="video",
         src=f"{V10_A}/V10_01a_MeteorSat.mp4", ss=0.0, dur=6.00, upscale_720=True,
         opening_title=("2035 · 太平洋无名气旋", "代号「钢礁」的绝密孤礁突发失联，盟苏临时联合舰队入雾侦查"),
         fade_in=0.6),
    dict(id="A1-01b", act="MOV I", title="【V10#01】受损红星卫星穿云翻滚下坠逼近狂涛", kind="video",
         src=f"{V10_A}/V10_01b_SatDescent.mp4", ss=0.0, dur=6.00, upscale_720=True),
    dict(id="A1-01c", act="MOV I", title="卫星残骸砸入暴海拉开死寂雾墙全景", kind="video",
         src=f"{V9_P1}/V9_01c_DebrisSplashSeaPanorama.mp4", ss=0.0, dur=5.90, upscale_720=True),
    dict(id="A1-02", act="MOV I", title="盟军宙斯与六足钢铁堡垒同向进雾（左→右）", kind="video",
         src=f"{V9_P1}/V9_02_ZeusIronFortressUnified.mp4", ss=0.0, dur=6.00, upscale_720=True,
         corner_stamp=("Ⅰ  雾墙伏击", "太平洋无名气旋 · 盟苏临时联合舰队")),
    dict(id="A1-04", act="MOV I", title="苏军舰桥·莫罗佐夫（俄语原声）", kind="video",
         src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.0, dur=6.0, af_extra="volume=1.22",
         subs=[(0.55, 5.75, "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！")]),
    dict(id="A1-05", act="MOV I", title="盟军舰桥·卡特（英语原声）", kind="video",
         src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.0, dur=9.8, af_extra="volume=1.22",
         subs=[(2.80, 6.20, "卡特：不行，莫罗佐夫，雷达彻底失灵了。"),
               (6.25, 9.65, "卡特：全舰压速，派一架侦察机进雾探路。")]),
    dict(id="A1-06", act="MOV I", title="盟军航母暴雨弹射「猎鹰一号」", kind="video",
         src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=0.0, dur=8.6),
    dict(id="A1-07", act="MOV I", title="座舱冲雾→无线电干扰→原声 What the hell", kind="video",
         src=f"{V3}/L05_cockpit_giga_10s.mp4", ss=0.0, dur=9.80, cockpit_glitch=True, af_extra="volume=1.24",
         subs=[(0.15, 2.40, "猎鹰一号：已进入雾墙，能见度归零。"),
               (2.50, 4.60, "猎鹰一号：雷达屏幕一切正常……"),
               (7.80, 9.65, "猎鹰一号：等等——那究竟是什么鬼东西？！")]),
    dict(id="A1-07S", act="MOV I", title="6帧无线电静电断切", kind="static6f", dur=0.25),
    dict(id="A1-08a", act="MOV I", title="【V10#02】盟军舰桥遭伏击剧烈震荡+火光闪袭（英语原声）", kind="video",
         src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=9.25, bridge_shake=True, af_extra="volume=1.24",
         subs=[(0.50, 4.10, "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！"),
               (6.60, 7.75, "卡特：太安静了……"),
               (8.15, 9.20, "卡特：全体一级战备——")]),
    dict(id="A1-08b", act="MOV I", title="【V10#03】右舷近失弹爆燃·甲板水兵紧急抱头俯身躲避", kind="video",
         src=f"{V10_A}/V10_02_DeckBlast.mp4", ss=0.0, dur=3.80, upscale_720=True),

    # ==================== MOVEMENT II: THE TRAP, CANONICAL TRANSFORMATION & BETRAYAL ====================
    dict(id="A2-00", act="MOV II", title="升阳舰桥·神崎凛下令伏击齐射（日语原声）", kind="video",
         src=f"{V8_P0}/scene-01.mp4", ss=0.0, dur=4.00, upscale_720=True, af_extra="volume=1.24",
         corner_stamp=("Ⅱ  绝境与背叛", "升阳帝国伏击舰队"),
         subs=[(1.30, 3.92, "神崎凛：全舰，一齐射击！")]),
    dict(id="A2-01", act="MOV II", title="【V10#04】哑光做旧海形超级要塞齐射+盟军甲板炮手猛烈还击", kind="video",
         src=f"{V10_A}/V10_03_MatteGigaFire.mp4", ss=0.0, dur=5.80, upscale_720=True),
    dict(id="A2-01b1", act="MOV II", title="【V10#05】红警3原著连贯变形1/2：海形五角平台折纸收拢为全封闭钢壳静默离海", kind="video",
         src=f"{V10_A}/V10_04a_GigaTransform1.mp4", ss=0.0, dur=5.55, upscale_720=True),
    dict(id="A2-01b2", act="MOV II", title="【V10#05】红警3原著连贯变形2/2：封闭钢壳升空展开为完整空形态武士巨首", kind="video",
         src=f"{V10_A}/V10_04b_GigaTransform2.mp4", ss=0.20, dur=5.70, upscale_720=True),
    # Joint Counterattack vs Sky Giga-Fortress
    dict(id="A2-02a", act="MOV II", title="苏联无畏舰满弦齐射反击", kind="video",
         src=f"{A2}/scene-03.mp4", ss=0.0, dur=3.90),
    dict(id="A2-02b", act="MOV II", title="【V10#06】写实物理V4导弹直击巡洋舰水线船体爆燃", kind="video",
         src=f"{V10_A}/V10_05_V4Waterline.mp4", ss=0.0, dur=5.60, upscale_720=True),
    dict(id="A2-03", act="MOV II", title="水下阿库拉潜艇与升阳海翼鱼雷对轰", kind="video",
         src=f"{A2}/scene-05.mp4", ss=0.0, dur=5.00),
    dict(id="A2-04", act="MOV II", title="80米鱼雷水柱顶断升阳白红巡洋舰艏", kind="video",
         src=f"{V8_P1}/scene-02.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A2-05a", act="MOV II", title="【V10#07】写实壮志凌云质感：苏军米格-31高速俯冲空战", kind="video",
         src=f"{V10_A}/V10_06_TopGunMiG.mp4", ss=0.0, dur=5.60, upscale_720=True),
    dict(id="A2-05b", act="MOV II", title="【V10#08】写实座舱第一视角·远处超级要塞死光击落僚机→急转规避", kind="video",
         src=f"{V10_A}/V10_07_DistantBeamKill.mp4", ss=0.0, dur=5.80, upscale_720=True),
    # Allied Zeus Unified Left->Right Support + Iron Fortress Sinking
    dict(id="A2-06a", act="MOV II", title="【V10#09】锁定深枪灰盟军宙斯战舰掠过甲板陆战队员头顶", kind="video",
         src=f"{V10_A}/V10_08_ZeusOverhead.mp4", ss=0.0, dur=4.20, upscale_720=True),
    dict(id="A2-06b", act="MOV II", title="盟军宙斯破云同向（左→右）齐射支援", kind="video",
         src=f"{V9_P1}/V9_03_ZeusCloudBreakRight.mp4", ss=0.0, dur=6.00, upscale_720=True),
    dict(id="A3-01", act="MOV II", title="盟军水翼艇激战·宙斯左引擎中弹起火（左→右一致）", kind="video",
         src=f"{A3}/scene-01.mp4", ss=0.0, dur=4.95),
    dict(id="A2-07a", act="MOV II", title="苏联六足钢铁堡垒三联主炮还击", kind="video",
         src=f"{V6_P1}/scene-03.mp4", ss=0.0, dur=3.80),
    dict(id="A2-07b", act="MOV II", title="升阳空形态武士头青白死光劈穿钢铁堡垒", kind="video",
         src=f"{V6_P1}/scene-04.mp4", ss=0.0, dur=3.90),
    dict(id="A2-08", act="MOV II", title="钢铁堡垒前腿坍折沉海", kind="video",
         src=f"{V6_P1}/scene-05.mp4", ss=0.0, dur=5.60),
    # The Betrayal (100% locked short-hair Carter + consistent sunken Iron Fortress!)
    dict(id="A2-09", act="MOV II", title="【V10#10】锁定短发卡特接到零号密令·实拍英语原声下令全舰脱战", kind="video",
         src=f"{V10_B}/V10_09_CarterOrder.mp4", ss=0.0, dur=6.00, upscale_720=True, af_extra="volume=1.28",
         subs=[(2.65, 3.62, "卡特：零号优先密令……"),
               (3.64, 5.95, "卡特：全舰左满舵，立即脱离战斗。")]),
    dict(id="A2-10", act="MOV II", title="盟军舰队甩尾脱战·宙斯退入云层", kind="video",
         src=f"{V6_P1}/scene-06.mp4", ss=0.0, dur=4.80),
    dict(id="A2-10b", act="MOV II", title="莫罗佐夫过肩目睹盟军脱战与半沉燃烧钢铁堡垒砸窗", kind="video",
         src=f"{V9_P1}/V9_04_MorozovOTSSunkFortress.mp4", ss=0.0, dur=5.90, upscale_720=True),
    dict(id="A2-11", act="MOV II", title="莫罗佐夫暴怒下令向盟军开火（俄语原声）", kind="video",
         src=f"{A2}/scene-14.mp4", af_extra="volume=1.18",
         subs=[(1.8, 4.6, "莫罗佐夫：叛徒——开火！")]),
    dict(id="A2-12", act="MOV II", title="苏军红星无畏舰甲板探照灯锁敌+V4直击盟舰舰尾", kind="video",
         src=f"{V8_P1}/scene-04.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A2-13", act="MOV II", title="【V10#11】真正三方舰队海面互射大混战（黑色孤礁偏置未被攻击）", kind="video",
         src=f"{V10_B}/V10_10_True3Way.mp4", ss=0.0, dur=5.80, upscale_720=True),

    # ==================== MOVEMENT III: BENEATH THE STEEL REEF ====================
    dict(id="A3-03", act="MOV III", title="苏军开拓者吊运天启坦克加入混战", kind="video",
         src=f"{A3}/scene-02.mp4", ss=0.0, dur=4.20),
    dict(id="A3-04", act="MOV III", title="天启坦克半空齐射轰穿升阳巡洋舰", kind="video",
         src=f"{A3}/scene-03.mp4", ss=0.0, dur=4.80),
    dict(id="A3-04b", act="MOV III", title="【V10#13】标志性机械质感：吊运天启坦克抛出滚烫125mm黄铜炮壳坠海嘶鸣", kind="video",
         src=f"{V10_B}/V10_11_ApocTankShell.mp4", ss=0.0, dur=5.70, upscale_720=True),
    dict(id="A3-06", act="MOV III", title="【V10#12】偏转流弹干净直线撞击黑色玄武岩礁壁爆裂", kind="video",
         src=f"{V10_B}/V10_12_StrayMissile.mp4", ss=0.0, dur=5.60, upscale_720=True),
    dict(id="A3-07", act="MOV III", title="岩壳剥落露出90m幽蓝地下钢门", kind="video",
         src=f"{A3}/scene-06.mp4", ss=0.0, dur=7.00,
         corner_stamp=("Ⅲ  钢礁现身", "孤礁岩壳坍塌 · 地下暗坞暴露")),
    dict(id="A3-08a", act="MOV III", title="升阳指挥官神崎凛下令突入（日语原声）", kind="video",
         src=f"{A3}/scene-07.mp4", af_extra="volume=1.22",
         subs=[(0.4, 3.7, "神崎凛：全员，立刻强行突入！")]),
    dict(id="A3-08b", act="MOV III", title="莫罗佐夫冷笑示意抢先登岛", kind="video",
         src=f"{A3}/scene-08.mp4", ss=0.0, dur=2.40),
    dict(id="A3-08c", act="MOV III", title="盟军舰桥·卡特亲自下令谭雅破门（英语原声）", kind="video",
         src=f"{V8_P0}/scene-03.mp4", ss=0.0, dur=2.86, upscale_720=True, af_extra="volume=1.26",
         subs=[(0.95, 2.82, "卡特：谭雅，立刻破门！")]),
    dict(id="A3-09", act="MOV III", title="三路突击艇同步包抄幽蓝巨门", kind="video",
         src=f"{A3}/scene-09.mp4", ss=0.0, dur=4.80),
    dict(id="A3-10", act="MOV III", title="【V10#14】重型湿钢防爆巨门轰然砸落锁死（零士兵来回穿帮）", kind="video",
         src=f"{V10_B}/V10_13_BlastDoor.mp4", ss=0.0, dur=5.60, upscale_720=True),

    # ==================== MOVEMENT IV: SHADOW WAR (TACTICAL LOGIC FIXED!) & AUTO FAILSAFE ====================
    dict(id="A4-00", act="MOV IV", title="钢礁地下三通道汇聚中枢空间总览（左红/中琥珀/右蓝→核心穹顶）", kind="video",
         src=f"{V9_P2}/V9_05a_Act4_CentralHubMap.mp4", ss=0.0, dur=6.00, upscale_720=True,
         corner_stamp=("Ⅳ  钢礁暗战", "地下设施中枢 · 东/南/西三通道")),
    dict(id="A4-01a", act="MOV IV", title="东区红警廊·盟军谭雅突击队（左→右推进）", kind="video",
         src=f"{V6_P2}/scene-01.mp4", ss=0.0, dur=3.50,
         corner_stamp=("东区红警通道", "盟军突击队 · 谭雅")),
    dict(id="A4-01b", act="MOV IV", title="南区蒸汽廊·苏军娜塔莎强攻组", kind="video",
         src=f"{V6_P2}/scene-02.mp4", ss=0.0, dur=3.50,
         corner_stamp=("南区蒸汽通道", "苏军强攻组 · 娜塔莎")),
    dict(id="A4-01c", act="MOV IV", title="西区机房廊·升阳百合子特遣队", kind="video",
         src=f"{V6_P2}/scene-03.mp4", ss=0.0, dur=3.50,
         corner_stamp=("西区主控机房", "升阳特遣队 · 百合子")),
    # Skirmish 1: Visceral Kinetic Red Corridor Advance + Logical Tanya vs Robot / K9 vs Human Flanker
    dict(id="A4-02w", act="MOV IV", title="【V10#15】强力量感红警通道重盾顶弹强推·铁甲火星四溅", kind="video",
         src=f"{V10_C}/V10_14_KineticCQB.mp4", ss=0.0, dur=5.80, upscale_720=True),
    dict(id="A4-02a", act="MOV IV", title="红警廊·维和盾兵掷震爆弹", kind="video",
         src=f"{V6_P2}/scene-04.mp4", ss=0.0, dur=2.95),
    dict(id="A4-02b", act="MOV IV", title="震爆弹爆白·盾兵破烟冲锋", kind="video",
         src=f"{V6_P2}/scene-05.mp4", ss=0.0, dur=2.75),
    dict(id="A4-03a", act="MOV IV", title="苏军恐怖机器人从右扑上双锯切盾", kind="video",
         src=f"{V6_P2}/scene-06.mp4", ss=0.0, dur=2.90),
    dict(id="A4-03b", act="MOV IV", title="【V10#16】合乎战术逻辑：谭雅火力击毁恐怖机器人，军犬压制侧翼人类步兵", kind="video",
         src=f"{V10_C}/V10_15_TanyaK9Logic.mp4", ss=0.0, dur=5.60, upscale_720=True),
    # Skirmish 2: Tactical Sniper Overwatch (Natasha on 35m Upper Catwalk covering Armored War Bear below!)
    dict(id="A4-04w", act="MOV IV", title="【V10#17】合乎战术逻辑：娜塔莎占领35米高层铁桥架枪掩护，装甲战熊地面冲阵", kind="video",
         src=f"{V10_C}/V10_16_NatashaHigh.mp4", ss=0.0, dur=5.80, upscale_720=True),
    dict(id="A4-04a", act="MOV IV", title="娜塔莎高台狙击拉栓抛壳", kind="video",
         src=f"{V6_P2}/scene-09.mp4", ss=0.0, dur=2.90),
    dict(id="A4-04b", act="MOV IV", title="装甲战熊破防弹玻璃狂扑两名白兜升阳武士", kind="video",
         src=f"{V8_P2}/scene-02.mp4", ss=0.0, dur=4.00, upscale_720=True),
    # Skirmish 3: Yuriko Unmistakable Omega Psionics
    dict(id="A4-05a", act="MOV IV", title="百合子双瞳泛紫蓝光·念力将两名盟军盾兵与钢板悬空举起", kind="video",
         src=f"{V9_P2}/V9_07_YurikoPsionicLevitate.mp4", ss=0.0, dur=6.00, upscale_720=True),
    dict(id="A4-05b", act="MOV IV", title="百合子推掌释放折射念力冲击波·震碎玻璃掀飞三名盟军", kind="video",
         src=f"{V9_P2}/V9_08_YurikoPsionicBlast.mp4", ss=0.0, dur=5.90, upscale_720=True),
    # Human Cost -> Three-Faction Simultaneous Dome Breach -> Live Speech -> Automated Failsafe Overload!
    dict(id="A4-06", act="MOV IV", title="泥泞中垂头的年轻伤兵与疾奔战靴", kind="video",
         src=f"{A4}/scene-08.mp4", ss=0.0, dur=5.20),
    dict(id="A4-07e", act="MOV IV", title="【V10#18】三方残部从红/琥珀/蓝三道气密门同步突入核心实验室", kind="video",
         src=f"{V10_C}/V10_17_3WayEntry.mp4", ss=0.0, dur=5.60, upscale_720=True,
         corner_stamp=("核心穹顶", "钢礁最深层")),
    dict(id="A4-08b", act="MOV IV", title="实拍原声·总科学家直面三方说出真相（8秒自然原声）", kind="video",
         src=f"{V9_P2}/V9_09_ScientistLiveSpeech.mp4", ss=0.0, dur=8.04, upscale_720=True, af_extra="volume=1.30",
         subs=[(0.38, 1.86, "总科学家：放下武器。"),
               (1.88, 3.25, "总科学家：看看玻璃后面是什么。"),
               (3.40, 4.82, "总科学家：这里没有你们要的超级武器。"),
               (5.30, 6.44, "总科学家：只有孩子。"),
               (6.46, 7.95, "总科学家：你们谁也别想带走他们。")]),
    dict(id="A4-09", act="MOV IV", title="空神经接口椅与低温舱儿童手印（无声震撼特写）", kind="video",
         src=f"{A4}/scene-10.mp4", ss=0.0, dur=6.80),
    # 3 Separate Cinematic Eye Close-Ups cropped cleanly from A4-10
    dict(id="A4-10a", act="MOV IV", title="谭雅震惊特写（独立裁切）", kind="video",
         src=f"{A4}/scene-11.mp4", ss=0.4, dur=1.80,
         vf_crop="crop=612:256:4:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10b", act="MOV IV", title="娜塔莎失色特写（独立裁切）", kind="video",
         src=f"{A4}/scene-11.mp4", ss=1.9, dur=1.80,
         vf_crop="crop=612:256:654:235,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10c", act="MOV IV", title="百合子瞳孔微颤特写（独立裁切）", kind="video",
         src=f"{A4}/scene-11.mp4", ss=3.1, dur=2.00,
         vf_crop="crop=612:256:1304:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-11", act="MOV IV", title="【V10#19】严格遵循剧本：实验室兜底自毁程序自动触发过载（无人拉闸）", kind="video",
         src=f"{V10_C}/V10_18_AutoOverload.mp4", ss=0.0, dur=5.80, upscale_720=True),

    # ==================== MOVEMENT V: SWALLOWED BY THE DEEP (SEAMLESS EVACUATION BRIDGE!) ====================
    dict(id="A5-01", act="MOV V", title="核心爆白冲击波无差别掀翻三方士兵", kind="video",
         src=f"{V6_P3}/scene-03.mp4",
         corner_stamp=("Ⅴ  深海吞噬", "实验室兜底自毁程序激活")),
    dict(id="A5-02", act="MOV V", title="穹顶崩裂黑色深海倒灌", kind="video",
         src=f"{V6_P3}/scene-04.mp4"),
    dict(id="A5-02b", act="MOV V", title="【V10#20】爆炸后补拍连贯撤离：海水倾泻中三方拎起金属箱分三门突围撤出", kind="video",
         src=f"{V10_C}/V10_19_ScrambleExit.mp4", ss=0.0, dur=5.80, upscale_720=True),
    dict(id="A5-03a", act="MOV V", title="齐腰黑水撤离·娜塔莎（右）拎箱搀扶雷锋帽伤兵（左）", kind="video",
         src=f"{V9_P2}/V9_10_NatashaFloodNoSwap.mp4", ss=0.0, dur=6.00, upscale_720=True),
    dict(id="A5-03b", act="MOV V", title="谭雅抱低温箱（右中）与德牧军犬（左）同步冲入潜艇舱门", kind="video",
         src=f"{V9_P2}/V9_11_TanyaSubHatchNoSwap.mp4", ss=0.0, dur=6.00, upscale_720=True),
    dict(id="A5-03c", act="MOV V", title="百合子抱焦黑数据核心登上白甲升阳突击艇破浪逃生", kind="video",
         src=f"{V8_P0}/scene-04.mp4", ss=0.0, dur=5.00, upscale_720=True),
    dict(id="A5-04", act="MOV V", title="黎明前钢礁孤岛半塌·白色蒸汽冲天", kind="video",
         src=f"{V6_P1}/scene-08.mp4", ss=0.0, dur=4.80),
    dict(id="A5-05", act="MOV V", title="暴雨骤歇·金色阳光撕裂乌云", kind="video",
         src=f"{A56}/scene-06.mp4", ss=0.0, dur=4.80),

    # ==================== MOVEMENT VI: SUNLIT GRAVEYARD (LOCKED CARTER + TRUE OUTWARD BOOKEND!) ====================
    dict(id="A6-01", act="MOV VI", title="暴晴蔚蓝海面漂浮焦黑残骸与油膜", kind="video",
         src=f"{A56}/scene-07.mp4", ss=0.0, dur=4.80,
         corner_stamp=("Ⅵ  晴日坟场", "次日黎明 · 风暴散去")),
    dict(id="A6-02a", act="MOV VI", title="苏军退场·莫罗佐夫与娜塔莎回望空海", kind="video",
         src=f"{A56}/scene-08.mp4", ss=0.0, dur=5.40),
    dict(id="A6-02b", act="MOV VI", title="【V10#21】锁定短发卡特晴日舰桥凝视低温箱·谭雅抱狗静坐", kind="video",
         src=f"{V10_B}/V10_20_CarterSunlit.mp4", ss=0.0, dur=3.60, upscale_720=True),
    dict(id="A6-02c", act="MOV VI", title="升阳退场·神崎凛与百合子守着烧毁模块", kind="video",
         src=f"{A56}/scene-10.mp4", ss=0.0, dur=5.40),
    dict(id="A6-03", act="MOV VI", title="空钢盔沉浮·海鸥落在焦黑炮管", kind="video",
         src=f"{A56}/scene-11.mp4", ss=0.0, dur=5.40),
    dict(id="A6-04", act="MOV VI", title="3000m高空航拍·三支舰队背离浮岛残骸各自远去", kind="video",
         src=f"{V9_P2}/V9_12_ThreeFleetsLeavingOutward.mp4", ss=0.0, dur=7.80, upscale_720=True),
    dict(id="A6-05", act="MOV VI", title="【V10#22】无缝定帧接续三方背离航向→垂直拉升重返缺口红星卫星网闭环", kind="video",
         src=f"{V10_C}/V10_21_SatBookend.mp4", ss=0.15, dur=5.85, upscale_720=True, fade_out=0.7),
    dict(id="A6-06", act="MOV VI", title="彻底静音电影落版", kind="end_card", dur=4.80),
]


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def build_corner_stamp_vf(line1: str, line2: str, start_t: float = 0.45, hold: float = 3.1) -> str:
    t0 = start_t
    t1 = t0 + 0.40
    t2 = t1 + hold
    t3 = t2 + 0.50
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
        f"drawtext=fontfile='{FONT_CN}':text='{e2}':fontcolor=0xB2C0CE:fontsize=18:"
        f"x=80:y=886:shadowcolor=0x000000@0.85:shadowx=2:shadowy=2:alpha='{alpha_expr}'"
    )


def build_opening_title_vf(line1: str, line2: str) -> str:
    t0, t1, t2, t3 = 0.70, 1.40, 4.40, 5.20
    alpha_expr = (
        f"if(lt(t,{t0:.2f}),0,"
        f"if(lt(t,{t1:.2f}),(t-{t0:.2f})/{t1-t0:.2f},"
        f"if(lt(t,{t2:.2f}),1,"
        f"if(lt(t,{t3:.2f}),({t3:.2f}-t)/{t3-t2:.2f},0))))"
    )
    e1 = esc_dt(line1)
    e2 = esc_dt(line2)
    return (
        f"drawtext=fontfile='{FONT_CN}':text='{e1}':fontcolor=0xF4F7FA:fontsize=34:"
        f"x=80:y=816:shadowcolor=0x000000@0.90:shadowx=2:shadowy=2:alpha='{alpha_expr}',"
        f"drawtext=fontfile='{FONT_CN}':text='{e2}':fontcolor=0xCBD6E2:fontsize=22:"
        f"x=80:y=866:shadowcolor=0x000000@0.90:shadowx=2:shadowy=2:alpha='{alpha_expr}'"
    )


def render_seg(idx_seg):
    idx, seg = idx_seg
    sid = seg["id"]
    kind = seg["kind"]
    out = f"{TMP}/{idx:02d}_{sid}.mp4"
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "end_card":
        dur = seg["dur"]
        t1 = esc_dt("2035 · 浮岛海战")
        t2 = esc_dt("风停了，海晴了。没有赢家。")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF5F7FA:fontsize=64:x=(w-text_w)/2:y=445,"
            f"drawtext=fontfile='{FONT_CN}':text='{t2}':fontcolor=0xC8D2DE:fontsize=36:x=(w-text_w)/2:y=545,"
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
        # Note #02: violent hull-impact bridge camera shake + sudden explosion flash pulse at 6.8-9.25s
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
        l1, l2 = seg["opening_title"]
        vf_parts.append(build_opening_title_vf(l1, l2))
    if seg.get("corner_stamp"):
        c1, c2 = seg["corner_stamp"]
        vf_parts.append(build_corner_stamp_vf(c1, c2, start_t=0.45, hold=min(3.1, max(1.6, dur - 1.5))))
    if seg.get("fade_in"):
        vf_parts.append(f"fade=t=in:st=0:d={seg['fade_in']:.2f}")
    if seg.get("fade_out"):
        fo = float(seg["fade_out"])
        vf_parts.append(f"fade=t=out:st={max(0.1, dur - fo):.2f}:d={fo:.2f}")
    vf = ",".join(vf_parts)

    if seg.get("cockpit_glitch"):
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.26,"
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
        # Add heavy low-frequency hull shockwave boom at 6.8s and 8.3s under Carter's live bridge voice!
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.24,"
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
            f"afade=t=in:st=0:d=0.06,afade=t=out:st={max(0.05, dur-0.06):.3f}:d=0.06"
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


def main():
    print(f"Rendering {len(SEGMENTS)} v10 Director's Cut segments in parallel (6 workers)...")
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
            "src": src_s,
            "v10_new": any(k in src_s for k in ("V10_VID_WaveA", "V10_VID_WaveB", "V10_VID_WaveC")) or bool(seg.get("bridge_shake"))
        })
        for s0, s1, txt in seg.get("subs", []):
            a0 = cur + min(s0, dur - 0.1)
            a1 = cur + min(s1, dur - 0.03)
            if a1 > a0 + 0.1:
                srt_lines.append(f"{sub_idx}\n{fmt_srt_time(a0)} --> {fmt_srt_time(a1)}\n{txt}\n")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},Default,,0,0,0,,{txt}")
                sub_idx += 1
        cur += dur

    total_dur = cur
    with open(f"{OUT_DIR}/shot_manifest_v10.json", "w") as f:
        json.dump({"total_duration_sec": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)
    srt_path = f"{OUT_DIR}/FullFilm_v10_Subtitles.srt"
    with open(srt_path, "w") as f:
        f.write("\n".join(srt_lines))

    ass_path = f"{OUT_DIR}/FullFilm_v10_Subtitles.ass"
    ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Hiragino Sans GB,38,&H00F4F8FC,&H000000FF,&H00080C10,&H64000000,0,0,0,0,100,100,1,0,1,2.2,1.2,2,80,80,44,1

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

    clean_master = f"{OUT_DIR}/FullFilm_v10_1080p_DirectorCut_NoMusic.mp4"
    print(f"Mastering v10 Clean 1080p Director's Cut -> {clean_master} ...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", raw_concat,
        "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
        "-movflags", "+faststart", clean_master
    ], check=True)

    sub_master = f"{OUT_DIR}/FullFilm_v10_1080p_DirectorCut_Subtitled.mp4"
    print(f"Burning v10 Subtitled Director's Cut -> {sub_master} ...")
    esc_ass = ass_path.replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", clean_master,
        "-vf", f"ass='{esc_ass}'",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", sub_master
    ], check=True)

    # 1) Full-film 16-frame overview board
    qa_out = f"{QA}/QA_FinalFilm_v10_16frames.jpg"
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

    # 2) Dedicated 24-tile (4x6) QA board covering ALL 22 Director's Cut fixes inside final subtitled master!
    v10_ids = [
        "A1-01a", "A1-01b", "A1-08a", "A1-08b",
        "A2-01",  "A2-01b1", "A2-01b2", "A2-02b",
        "A2-05a", "A2-05b", "A2-06a", "A2-09",
        "A2-13",  "A3-04b", "A3-06",  "A3-10",
        "A4-02w", "A4-03b", "A4-04w", "A4-07e",
        "A4-11",  "A5-02b", "A6-02b", "A6-05"
    ]
    qa_v10 = f"{QA}/QA_FinalFilm_v10_All22Fixes.jpg"
    inp2, fp2 = [], []
    for i, sid in enumerate(v10_ids):
        seg_info = next(s for s in timeline if s["id"] == sid)
        frac = 0.88 if sid == "A1-08a" else (0.72 if sid in ("A2-09", "A6-05") else 0.42)
        t = seg_info["start"] + seg_info["dur"] * frac
        inp2 += ["-ss", f"{t:.2f}", "-i", sub_master]
        mm, ss_v = divmod(int(t), 60)
        lbl = f"{sid} ({mm:02d}\\:{ss_v:02d})"
        fp2.append(
            f"[{i}:v]scale=480:270,"
            f"drawbox=x=0:y=0:w=180:h=24:color=black@0.80:t=fill,"
            f"drawtext=text='{lbl}':fontcolor=yellow:fontsize=15:x=8:y=5[v{i}]"
        )
    layout2 = "|".join(f"{(i%4)*480}_{(i//4)*270}" for i in range(24))
    fp2.append("".join(f"[v{i}]" for i in range(24)) + f"xstack=inputs=24:layout={layout2}[out]")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inp2,
        "-filter_complex", ";".join(fp2), "-map", "[out]", "-frames:v", "1", "-q:v", "2", qa_v10
    ], check=True)

    sz1 = os.path.getsize(clean_master) / (1024 * 1024)
    sz2 = os.path.getsize(sub_master) / (1024 * 1024)
    print(f"\nDONE! v10 Clean Director's Cut:     {clean_master} ({total_dur:.2f}s / {sz1:.1f} MB)")
    print(f"DONE! v10 Subtitled Director's Cut: {sub_master} ({total_dur:.2f}s / {sz2:.1f} MB)")
    print(f"QA Boards: {qa_out} , {qa_v10}")


if __name__ == "__main__":
    main()
