#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》V8 PRECISION MASTER (1080p, NO MUSIC, ALL 11 PRECISION RESHOOTS INTEGRATED)
Builds on V7 Narrative Director's Cut and integrates all 11 motion-QA-verified V8 precision reshoots:
  P0 — 4 Narrative Keystones:
    - A2-00  (NEW):  Kanzaki Rin Japanese ambush order ("全艦、一斉射撃！") + Giga-Fortress beam outside bridge
    - A2-10b (NEW):  Morozov OTS witnessing fleeing Allied destroyers (L) & burning Iron Fortress (R) + fist slam
    - A3-08c (NEW):  Captain Carter live bridge breach order ("Tanya, breach that gate!", trimmed cleanly at 2.86s)
    - A5-03c (NEW):  Yuriko clutching scorched data core rescued onto white-and-gunmetal Empire boat in flooding tunnel
  P1 — 5 Naval Visual Clarity Shots:
    - A2-02b (REP):  Soviet olive-green red-star V4 slamming directly into white-and-crimson Empire Naginata cruiser
    - A2-04  (REP):  80m torpedo water column snapping distinct white-and-crimson Empire cruiser bow
    - A2-05b1+b2:    Horrified MiG pilot face (0.0–7.00s) hard-cutting into unified CYAN-WHITE floating samurai head beam vaporizing MiG
    - A2-12  (REP):  Unmistakable Soviet red-star Dreadnought deck firing V4s directly into fleeing Allied sterns
    - A2-13  (REP):  Photorealistic 1500m aerial 3-way crossfire around ONE completely intact unbroken black volcanic island
  P2 — 2 Act IV CQB Opponent-in-Frame Shots:
    - A4-04b (REP):  Soviet Armored War Bear smashing shattered glass charging two white-kabuto Empire guards
    - A4-05b (REP):  Yuriko physical industrial shockwave driving three blue-visored Allied shield breachers backward
"""
import concurrent.futures
import json
import os
import subprocess

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
FLOW = "/Users/kelovp/flow-mcp-out"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"
PB   = f"{ROOT}/clips/planB_locked"
VO   = f"{FLOW}/V7_VO_Lines"

OUT_DIR = f"{ROOT}/final_film_v8"
TMP     = f"{OUT_DIR}/_build_tmp"
QA      = f"{OUT_DIR}/qa"
os.makedirs(TMP, exist_ok=True)
os.makedirs(QA, exist_ok=True)

FPS = 24
FONT_CN = "/System/Library/Fonts/Hiragino Sans GB.ttc"
FONT_EN = "/System/Library/Fonts/Helvetica.ttc"

FIX3  = f"{FLOW}/V5_VID_Fix3_L02_A201"
FIX2Z = f"{FLOW}/V5_VID_Fix2_ZeusSplit"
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
    # ==================== PROLOGUE & ACT I ====================
    dict(id="PROLOG", act="PROLOGUE", title="开场序幕定调", kind="prologue_card", dur=5.6),
    dict(id="CARD1", act="ACT I", title="第一幕 · 雾墙伏击", subtitle="ACT I  |  AMBUSH IN THE FOG", kind="title_card", dur=1.6),
    dict(id="A1-01", act="ACT I", title="轨道卫星俯冲太平洋气旋", kind="video", src=f"{LT}/L01_space_to_cyclone_10s.mp4", ss=0.0, dur=7.8,
         subs=[(0.6, 4.2, "【太平洋无名气旋 · 钢礁失联海域】")]),
    dict(id="A1-02", act="ACT I", title="盟苏联合舰队逼近死寂雾墙", kind="video", src=f"{FIX3}/scene-01.mp4", ss=0.0, dur=5.0,
         subs=[(0.4, 3.8, "【盟军—苏联 临时联合侦查舰队】")]),
    dict(id="A1-03", act="ACT I", title="穿过钢铁堡垒巨足望向雾墙", kind="video", src=f"{FIX3}/scene-02.mp4", ss=0.0, dur=3.9),
    dict(id="A1-04", act="ACT I", title="苏军舰桥·莫罗佐夫（俄语）", kind="video", src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.0, dur=6.0, af_extra="volume=1.22",
         subs=[(0.55, 5.75, "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！")]),
    dict(id="A1-05", act="ACT I", title="盟军舰桥·卡特（英语）", kind="video", src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.0, dur=9.8, af_extra="volume=1.22",
         subs=[(2.80, 6.20, "卡特：不行，莫罗佐夫，雷达彻底失灵了。"),
               (6.25, 9.65, "卡特：全舰压速，派一架侦察机进雾探路。")]),
    dict(id="A1-06", act="ACT I", title="盟军航母暴雨弹射「猎鹰一号」", kind="video", src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=0.0, dur=8.6),
    dict(id="A1-07", act="ACT I", title="座舱盲飞撞见升阳五瓣超级要塞（配真实无线电）", kind="video", src=f"{V6_P1}/scene-01.mp4",
         vo=f"{VO}/narration-01.m4a", vo_mode="radio", vo_delay=0.05, clip_duck=0.58,
         subs=[(0.1, 3.1, "猎鹰一号（无线电）：进入雾墙，雷达彻底失灵……"),
               (3.2, 5.85, "猎鹰一号（无线电）：等等——正前方发现巨型舰体——！")]),
    dict(id="A1-07S", act="ACT I", title="6帧无线电静电断切", kind="static6f", dur=0.25),
    dict(id="A1-08a", act="ACT I", title="盟军舰桥失联→一级战备", kind="video", src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=9.25, af_extra="volume=1.22",
         subs=[(0.50, 4.10, "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！"),
               (6.60, 7.75, "卡特：太安静了……"),
               (8.20, 9.20, "卡特：全体一级战备——")]),
    dict(id="A1-08b", act="ACT I", title="雾墙暴亮·甲板水兵抬手遮眼", kind="video", src=f"{V3}/X1_sailor_glare_3s.mp4", ss=0.15, dur=2.55),

    # ==================== ACT II: THREE-ROUND BATTLE + BETRAYAL ====================
    dict(id="CARD2", act="ACT II", title="第二幕 · 绝境与背叛", subtitle="ACT II  |  THE TRAP & THE BETRAYAL", kind="title_card", dur=1.6),
    # Round 1: Empire Ambush (V8 P0-01 NEW!)
    dict(id="A2-00", act="ACT II", title="【V8新增】升阳舰桥·神崎凛下令伏击齐射（日语原声）", kind="video",
         src=f"{V8_P0}/scene-01.mp4", ss=0.0, dur=4.03, upscale_720=True, af_extra="volume=1.24",
         subs=[(1.30, 3.95, "神崎凛（升阳舰桥）：全舰，一齐射击！")]),
    dict(id="A2-01", act="ACT II", title="雾墙撕裂·升阳五瓣海形超级要塞总齐射", kind="video", src=f"{V6_P1}/scene-02.mp4",
         vo=f"{VO}/narration-02.m4a", vo_mode="radio", vo_delay=0.2, clip_duck=0.58,
         subs=[(0.2, 4.4, "盟军无线电：正前方是升阳帝国超级要塞！中伏了——全舰开火！")]),
    dict(id="A2-01b", act="ACT II", title="升阳超级要塞折瓣变形升空", kind="video", src=f"{A2}/scene-02.mp4", ss=0.0, dur=5.6),
    # Round 2: Joint Counterattack vs Sky Fortress (V8 P1-01, P1-02, P1-03 UPGRADED!)
    dict(id="A2-02a", act="ACT II", title="苏联无畏舰满弦齐射反击", kind="video", src=f"{A2}/scene-03.mp4",
         vo=f"{VO}/narration-03.m4a", vo_mode="radio", vo_delay=0.25, clip_duck=0.60,
         subs=[(0.25, 2.9, "苏军无线电：无畏舰满弦齐射！撕碎升阳巡洋舰！")]),
    dict(id="A2-02b", act="ACT II", title="【V8精拍】苏军红星V4导弹轰中升阳白红巡洋舰", kind="video",
         src=f"{V8_P1}/scene-01.mp4", ss=0.0, dur=4.03, upscale_720=True),
    dict(id="A2-03", act="ACT II", title="水下阿库拉潜艇与升阳海翼鱼雷对轰", kind="video", src=f"{A2}/scene-05.mp4", ss=0.0, dur=5.0),
    dict(id="A2-04", act="ACT II", title="【V8精拍】80米鱼雷水柱顶断升阳白红巡洋舰艏", kind="video",
         src=f"{V8_P1}/scene-02.mp4", ss=0.0, dur=5.03, upscale_720=True),
    dict(id="A2-05a", act="ACT II", title="苏军米格-31穿云俯冲截击", kind="video", src=f"{A2}/scene-07.mp4", ss=0.0, dur=3.4),
    dict(id="A2-05b1", act="ACT II", title="米格击落敌机→座舱飞行员惊恐仰望", kind="video",
         src=f"{PB}/S23_24_MiG_Vaporize_Locked.mp4", ss=0.0, dur=7.00),
    dict(id="A2-05b2", act="ACT II", title="【V8精拍】升阳空形态武士头统一青白死光汽化米格", kind="video",
         src=f"{V8_P1}/scene-03.mp4", ss=0.0, dur=5.03, upscale_720=True),
    # Round 3: Allied Zeus Support Hit + Iron Fortress Sunk -> Earns the Withdrawal!
    dict(id="A2-06a", act="ACT II", title="甲板停雨·陆战队员仰望巨影", kind="video", src=f"{FIX2Z}/scene-01.mp4", ss=0.0, dur=2.8),
    dict(id="A2-06b", act="ACT II", title="盟军宙斯巨舰破云齐射支援", kind="video", src=f"{FIX2Z}/scene-02.mp4", ss=0.0, dur=5.2),
    dict(id="A3-01", act="ACT II", title="盟军水翼艇激战·宙斯左引擎中弹起火", kind="video", src=f"{A3}/scene-01.mp4",
         vo=f"{VO}/narration-04.m4a", vo_mode="radio", vo_delay=0.15, clip_duck=0.55,
         subs=[(0.15, 4.75, "盟军无线电：宙斯号中弹，左引擎起火！钢铁堡垒暴露在火力下了！")]),
    dict(id="A2-07a", act="ACT II", title="苏联六足钢铁堡垒三联主炮还击", kind="video", src=f"{V6_P1}/scene-03.mp4", ss=0.0, dur=3.8),
    dict(id="A2-07b", act="ACT II", title="升阳空形态武士头死光劈穿钢铁堡垒", kind="video", src=f"{V6_P1}/scene-04.mp4", ss=0.0, dur=3.9),
    dict(id="A2-08", act="ACT II", title="钢铁堡垒前腿坍折沉海", kind="video", src=f"{V6_P1}/scene-05.mp4", ss=0.0, dur=5.6),
    # The Betrayal (V8 P0-02, P1-04, P1-05 UPGRADED!)
    dict(id="A2-09", act="ACT II", title="盟军总部零号撤离密令", kind="video", src=f"{A2}/scene-12.mp4",
         af_extra="volume=enable='between(t,0,1.4)':volume=0.08",
         subs=[(0.2, 3.6, "通讯官：长官，总部急令——全军立即撤离战场。"),
               (3.8, 7.6, "卡特：愿上帝保佑我们……全舰队，停止交战，撤离。")]),
    dict(id="A2-10", act="ACT II", title="盟军舰队甩尾脱战·宙斯退入云层", kind="video", src=f"{V6_P1}/scene-06.mp4", ss=0.0, dur=4.8),
    dict(id="A2-10b", act="ACT II", title="【V8新增】莫罗佐夫过肩目睹盟军脱战与钢铁堡垒燃烧砸窗", kind="video",
         src=f"{V8_P0}/scene-02.mp4", ss=0.0, dur=4.03, upscale_720=True),
    dict(id="A2-11", act="ACT II", title="莫罗佐夫暴怒下令向盟军开火（俄语）", kind="video", src=f"{A2}/scene-14.mp4", af_extra="volume=1.18",
         subs=[(1.8, 4.6, "莫罗佐夫：叛徒——开火！")]),
    dict(id="A2-12", act="ACT II", title="【V8精拍】苏军红星无畏舰甲板探照灯锁敌+V4直击盟舰舰尾", kind="video",
         src=f"{V8_P1}/scene-04.mp4", ss=0.0, dur=5.03, upscale_720=True,
         vo=f"{VO}/narration-05.m4a", vo_mode="radio", vo_delay=0.15, clip_duck=0.55,
         subs=[(0.15, 4.85, "盟军无线电：苏军朝我们开火了！无畏舰正在追击舰尾——分散规避！")]),
    dict(id="A2-13", act="ACT II", title="【V8精拍】1500米写实航拍·三方围绕完整黑色玄武岩孤礁混战", kind="video",
         src=f"{V8_P1}/scene-05.mp4", ss=0.0, dur=5.03, upscale_720=True),

    # ==================== ACT III: STEEL REEF REVEALED ====================
    dict(id="CARD3", act="ACT III", title="第三幕 · 钢礁现身", subtitle="ACT III  |  BENEATH THE STEEL REEF", kind="title_card", dur=1.6),
    dict(id="A3-03", act="ACT III", title="苏军开拓者吊运天启坦克加入混战", kind="video", src=f"{A3}/scene-02.mp4", ss=0.0, dur=4.2),
    dict(id="A3-04", act="ACT III", title="天启坦克半空齐射轰穿升阳巡洋舰", kind="video", src=f"{A3}/scene-03.mp4", ss=0.0, dur=5.2),
    dict(id="A3-06", act="ACT III", title="热诱弹偏转火箭误击黑色孤礁岩壁", kind="video", src=f"{A3}/scene-05.mp4", ss=0.0, dur=4.8),
    dict(id="A3-07", act="ACT III", title="岩壳剥落露出90m幽蓝地下钢门", kind="video", src=f"{A3}/scene-06.mp4",
         vo=f"{VO}/narration-06.m4a", vo_mode="radio", vo_delay=1.2, clip_duck=0.60,
         subs=[(1.2, 6.4, "侦查无线电：外层岩壁塌了——那就是「钢礁」！整座岛是座地下基地！")]),
    dict(id="A3-08a", act="ACT III", title="升阳指挥官神崎凛下令突入（日语原声）", kind="video", src=f"{A3}/scene-07.mp4", af_extra="volume=1.22",
         subs=[(0.4, 3.7, "神崎凛（升阳舰桥）：全员，立刻强行突入！")]),
    dict(id="A3-08b", act="ACT III", title="莫罗佐夫冷笑派娜塔莎抢先登岛", kind="video", src=f"{A3}/scene-08.mp4", ss=0.0, dur=2.45,
         vo=f"{VO}/narration-10.m4a", vo_mode="radio", vo_delay=0.15, clip_duck=0.45,
         subs=[(0.15, 2.35, "莫罗佐夫（无线电）：娜塔莎——抢在所有人之前冲进去。")]),
    dict(id="A3-08c", act="ACT III", title="【V8新增】盟军舰桥·卡特亲自下令谭雅破门（英语原声）", kind="video",
         src=f"{V8_P0}/scene-03.mp4", ss=0.0, dur=2.86, upscale_720=True, af_extra="volume=1.26",
         subs=[(0.95, 2.82, "卡特（盟军舰桥）：谭雅，立刻破门！")]),
    dict(id="A3-09", act="ACT III", title="三路突击艇同步包抄幽蓝巨门", kind="video", src=f"{A3}/scene-09.mp4", ss=0.0, dur=4.8),
    dict(id="A3-10", act="ACT III", title="暗坞巨门轰然落锁隔绝海战", kind="video", src=f"{A3}/scene-10.mp4", ss=0.0, dur=4.8),

    # ==================== ACT IV: SHADOW WAR & REVELATION ====================
    dict(id="CARD4", act="ACT IV", title="第四幕 · 钢礁暗战", subtitle="ACT IV  |  SHADOW WAR INSIDE", kind="title_card", dur=1.6),
    dict(id="A4-01a", act="ACT IV", title="东区红警廊·盟军谭雅突击队", kind="video", src=f"{V6_P2}/scene-01.mp4", ss=0.0, dur=3.7,
         subs=[(0.2, 2.4, "【东区通道 · 盟军突击队】")]),
    dict(id="A4-01b", act="ACT IV", title="南区蒸汽廊·苏军娜塔莎强攻组", kind="video", src=f"{V6_P2}/scene-02.mp4", ss=0.0, dur=3.7,
         subs=[(0.2, 2.4, "【南区通道 · 苏军强攻组】")]),
    dict(id="A4-01c", act="ACT IV", title="西区机房廊·升阳百合子特遣队", kind="video", src=f"{V6_P2}/scene-03.mp4", ss=0.0, dur=3.7,
         subs=[(0.2, 2.4, "【西区通道 · 升阳特遣队】")]),
    dict(id="A4-02a", act="ACT IV", title="狭廊遭遇·维和盾兵掷震爆弹", kind="video", src=f"{V6_P2}/scene-04.mp4", ss=0.0, dur=3.0),
    dict(id="A4-02b", act="ACT IV", title="震爆弹爆白·盾兵破烟冲锋", kind="video", src=f"{V6_P2}/scene-05.mp4", ss=0.0, dur=2.8),
    dict(id="A4-03a", act="ACT IV", title="苏军恐怖机器人双锯切盾", kind="video", src=f"{V6_P2}/scene-06.mp4", ss=0.0, dur=2.9),
    dict(id="A4-03b", act="ACT IV", title="盟军军犬声波震飞恐怖机器人", kind="video", src=f"{V6_P2}/scene-07.mp4", ss=0.0, dur=2.9),
    dict(id="A4-03c", act="ACT IV", title="谭雅滑铲双枪爆头处决", kind="video", src=f"{V6_P2}/scene-08.mp4", ss=0.0, dur=2.9),
    dict(id="A4-04a", act="ACT IV", title="娜塔莎狙击拉栓抛壳", kind="video", src=f"{V6_P2}/scene-09.mp4", ss=0.0, dur=2.9),
    dict(id="A4-04b", act="ACT IV", title="【V8精拍】苏军装甲战熊破防弹玻璃狂扑两名白兜升阳武士", kind="video",
         src=f"{V8_P2}/scene-02.mp4", ss=0.0, dur=4.03, upscale_720=True),
    dict(id="A4-05a", act="ACT IV", title="百合子热浪定住金属罐反甩", kind="video", src=f"{V6_P2}/scene-11.mp4", ss=0.0, dur=2.9),
    dict(id="A4-05b", act="ACT IV", title="【V8精拍】百合子写实物理冲击波震退三名盟军盾牌突击手", kind="video",
         src=f"{V8_P2}/scene-03.mp4", ss=0.0, dur=4.03, upscale_720=True),
    dict(id="A4-06", act="ACT IV", title="泥泞中垂头的年轻伤兵与疾奔战靴", kind="video", src=f"{A4}/scene-08.mp4", ss=0.0, dur=5.2),
    # The Core Dome Revelation
    dict(id="A4-08", act="ACT IV", title="圆形穹顶三方死锁·总科学家开口", kind="video", src=f"{V6_P3}/scene-01.mp4",
         vo=f"{VO}/narration-08.m4a", vo_mode="dome", vo_delay=1.2, clip_duck=0.50,
         subs=[(1.2, 4.4, "总科学家：放下武器。看看玻璃后面是什么。")]),
    dict(id="A4-09", act="ACT IV", title="空神经接口椅与低温舱儿童手印（真相揭晓）", kind="video", src=f"{A4}/scene-10.mp4",
         vo=f"{VO}/narration-09.m4a", vo_mode="dome", vo_delay=0.15, clip_duck=0.45,
         subs=[(0.15, 2.3, "总科学家：这里没有你们要的超级武器。"),
               (2.35, 5.1, "总科学家：只有被你们当成实验品的孩子。"),
               (5.15, 6.9, "总科学家：我绝不会交给你们任何一方。")]),
    # 3 Separate Cinematic Eye Close-Ups cropped cleanly from A4-10 (NO split screen!)
    dict(id="A4-10a", act="ACT IV", title="谭雅震惊特写（独立裁切）", kind="video", src=f"{A4}/scene-11.mp4", ss=0.4, dur=1.6,
         vf_crop="crop=612:256:4:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10b", act="ACT IV", title="娜塔莎失色特写（独立裁切）", kind="video", src=f"{A4}/scene-11.mp4", ss=1.9, dur=1.6,
         vf_crop="crop=612:256:654:235,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-10c", act="ACT IV", title="百合子瞳孔微颤特写（独立裁切）", kind="video", src=f"{A4}/scene-11.mp4", ss=3.1, dur=1.8,
         vf_crop="crop=612:256:1304:245,scale=1920:804:flags=lanczos,unsharp=3:3:0.5,pad=1920:1080:0:138:color=black"),
    dict(id="A4-11", act="ACT IV", title="总科学家毅然扳下红色核心自毁总闸", kind="video", src=f"{V6_P3}/scene-02.mp4"),

    # ==================== ACT V: SWALLOWED BY THE DEEP ====================
    dict(id="CARD5", act="ACT V", title="第五幕 · 深海吞噬", subtitle="ACT V  |  SWALLOWED BY THE DEEP", kind="title_card", dur=1.6),
    dict(id="A5-01", act="ACT V", title="核心爆白冲击波无差别掀翻三方士兵", kind="video", src=f"{V6_P3}/scene-03.mp4"),
    dict(id="A5-02", act="ACT V", title="穹顶崩裂黑色深海倒灌", kind="video", src=f"{V6_P3}/scene-04.mp4"),
    dict(id="A5-03a", act="ACT V", title="齐腰黑水撤离·娜塔莎拖伤员拎箱", kind="video", src=f"{A56}/scene-03.mp4", ss=0.0, dur=4.7),
    dict(id="A5-03b", act="ACT V", title="谭雅护军犬低温箱跃入潜艇封门", kind="video", src=f"{A56}/scene-04.mp4", ss=0.0, dur=4.7),
    dict(id="A5-03c", act="ACT V", title="【V8新增】百合子抱焦黑数据核心登上白甲升阳突击艇破浪逃生", kind="video",
         src=f"{V8_P0}/scene-04.mp4", ss=0.0, dur=5.03, upscale_720=True),
    dict(id="A5-04", act="ACT V", title="黎明前钢礁孤岛半塌·白色蒸汽冲天", kind="video", src=f"{V6_P1}/scene-08.mp4", ss=0.0, dur=4.8),
    dict(id="A5-05", act="ACT V", title="暴雨骤歇·金色阳光撕裂乌云", kind="video", src=f"{A56}/scene-06.mp4", ss=0.0, dur=4.8),

    # ==================== ACT VI: SUNLIT GRAVEYARD ====================
    dict(id="CARD6", act="ACT VI", title="第六幕 · 晴日坟场", subtitle="ACT VI  |  SUNLIT GRAVEYARD", kind="title_card", dur=1.6),
    dict(id="A6-01", act="ACT VI", title="暴晴蔚蓝海面漂浮焦黑残骸与油膜", kind="video", src=f"{A56}/scene-07.mp4", ss=0.0, dur=4.8),
    dict(id="A6-02a", act="ACT VI", title="苏军退场·莫罗佐夫与娜塔莎回望空海", kind="video", src=f"{A56}/scene-08.mp4", ss=0.0, dur=5.4),
    dict(id="A6-02b", act="ACT VI", title="盟军退场·卡特凝视低温箱与谭雅抱狗", kind="video", src=f"{A56}/scene-09.mp4", ss=0.0, dur=5.4),
    dict(id="A6-02c", act="ACT VI", title="升阳退场·神崎凛与百合子守着烧毁模块", kind="video", src=f"{A56}/scene-10.mp4", ss=0.0, dur=5.4),
    dict(id="A6-03", act="ACT VI", title="空钢盔沉浮·海鸥落在焦黑炮管", kind="video", src=f"{A56}/scene-11.mp4", ss=0.0, dur=5.4),
    dict(id="A6-04", act="ACT VI", title="垂直拉升3000m·三条远去尾迹彻底散去", kind="video", src=f"{A56}/scene-12.mp4", ss=0.0, dur=6.0),
    dict(id="A6-05", act="ACT VI", title="垂直升空重返轨道卫星闭环", kind="video", src=f"{A56}/scene-13.mp4", ss=0.0, dur=5.8),
    dict(id="A6-06", act="ACT VI", title="彻底静音落版", kind="end_card", dur=4.5),
]


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def render_seg(idx_seg):
    idx, seg = idx_seg
    sid = seg["id"]
    kind = seg["kind"]
    out = f"{TMP}/{idx:02d}_{sid}.mp4"
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "prologue_card":
        dur = seg["dur"]
        l1 = esc_dt("2035 · 太平洋无名气旋")
        l2 = esc_dt("代号「钢礁」的绝密研究孤礁突发失联，盟军与苏联组成临时联合舰队入雾侦查。")
        l3 = esc_dt("他们不知道，升阳帝国的伏击舰队早已藏在浓雾深处。")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{l1}':fontcolor=0xF2F6FA:fontsize=50:x=(w-text_w)/2:y=390,"
            f"drawtext=fontfile='{FONT_CN}':text='{l2}':fontcolor=0xC2CEDB:fontsize=30:x=(w-text_w)/2:y=495,"
            f"drawtext=fontfile='{FONT_CN}':text='{l3}':fontcolor=0xC2CEDB:fontsize=30:x=(w-text_w)/2:y=560,"
            f"fade=t=in:st=0:d=0.6,fade=t=out:st={dur-0.6:.2f}:d=0.6"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x040608:s=1920x1080:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.3f}",
            "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)
        return idx, sid, out, dur

    if kind == "title_card":
        dur = seg["dur"]
        t1 = esc_dt(seg["title"])
        t2 = esc_dt(seg.get("subtitle", ""))
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF0F4FA:fontsize=56:x=(w-text_w)/2:y=465,"
            f"drawtext=fontfile='{FONT_EN}':text='{t2}':fontcolor=0x8899AA:fontsize=24:x=(w-text_w)/2:y=550,"
            f"fade=t=in:st=0:d=0.32,fade=t=out:st={dur-0.32:.2f}:d=0.32"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x06080B:s=1920x1080:r={FPS}:d={dur:.3f}",
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.3f}",
            "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", out
        ], check=True)
        return idx, sid, out, dur

    if kind == "end_card":
        dur = seg["dur"]
        t1 = esc_dt("2035 · 浮岛海战")
        t2 = esc_dt("风停了，海晴了。没有赢家。")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF5F7FA:fontsize=64:x=(w-text_w)/2:y=445,"
            f"drawtext=fontfile='{FONT_CN}':text='{t2}':fontcolor=0xC8D2DE:fontsize=36:x=(w-text_w)/2:y=545,"
            f"fade=t=in:st=0:d=0.8,fade=t=out:st={dur-0.8:.2f}:d=0.8"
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
            "-f", "lavfi", "-i", f"anoisesrc=color=white:r=48000:a=0.30:d={dur:.3f},bandpass=f=2200:w=1800,afade=t=out:st=0.18:d=0.07",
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
        vf = f"{seg['vf_crop']},fps={FPS},setsar=1"
    elif seg.get("upscale_720"):
        vf = (
            f"scale=1920:1080:flags=lanczos:force_original_aspect_ratio=increase,"
            f"crop=1920:1080,unsharp=3:3:0.35,fps={FPS},setsar=1,{matte}"
        )
    else:
        vf = f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},setsar=1,{matte}"

    vo_path = seg.get("vo")
    if vo_path:
        if not os.path.exists(vo_path):
            raise FileNotFoundError(f"Missing VO for {sid}: {vo_path}")
        vo_delay_ms = int(round(float(seg.get("vo_delay", 0.1)) * 1000))
        duck = float(seg.get("clip_duck", 0.55))
        vo_mode = seg.get("vo_mode", "radio")
        if vo_mode == "radio":
            vo_fx = (
                f"aresample=48000,aformat=channel_layouts=stereo,"
                f"highpass=f=380,lowpass=f=2900,"
                f"acompressor=threshold=0.08:ratio=4:attack=5:release=60,"
                f"volume=1.55,adelay={vo_delay_ms}|{vo_delay_ms}"
            )
        else:  # dome concrete chamber reverb
            vo_fx = (
                f"aresample=48000,aformat=channel_layouts=stereo,"
                f"highpass=f=100,aecho=0.8:0.7:45|95:0.24|0.12,"
                f"volume=1.50,adelay={vo_delay_ms}|{vo_delay_ms}"
            )
        fc = (
            f"[0:v]{vf}[vout];"
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume={duck:.2f}[a0];"
            f"[1:a]{vo_fx}[a1];"
            f"[a0][a1]amix=inputs=2:duration=first:dropout_transition=0.1:normalize=0,"
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur-0.06):.3f}:d=0.06[aout]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
            "-i", vo_path,
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-t", f"{dur:.3f}", out
        ], check=True)
    elif has_audio(src):
        af_parts = [
            "aresample=48000",
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur-0.05):.3f}:d=0.05"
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
    print(f"Rendering {len(SEGMENTS)} v8 precision-master segments in parallel (6 workers)...")
    results = [None] * len(SEGMENTS)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for idx, sid, out, dur in ex.map(render_seg, enumerate(SEGMENTS)):
            results[idx] = (sid, out, dur)
            print(f"  [{idx:02d}/{len(SEGMENTS)-1:02d}] {sid:<7s} -> {dur:5.2f}s")

    concat_txt = f"{TMP}/concat_list.txt"
    with open(concat_txt, "w") as f:
        for _, out, _ in results:
            f.write(f"file '{out}'\n")

    timeline, srt_lines, ass_events = [], [], []
    cur, sub_idx = 0.0, 1
    for seg, (sid, out, dur) in zip(SEGMENTS, results):
        timeline.append({
            "id": sid, "act": seg["act"], "title": seg["title"],
            "start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3),
            "src": seg.get("src", seg["kind"]), "vo": seg.get("vo"),
            "v8_upgraded": bool(seg.get("upscale_720"))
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
    with open(f"{OUT_DIR}/shot_manifest_v8.json", "w") as f:
        json.dump({"total_duration_sec": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)
    srt_path = f"{OUT_DIR}/FullFilm_v8_Subtitles.srt"
    with open(srt_path, "w") as f:
        f.write("\n".join(srt_lines))

    ass_path = f"{OUT_DIR}/FullFilm_v8_Subtitles.ass"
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

    clean_master = f"{OUT_DIR}/FullFilm_6Acts_v8_1080p_CleanMaster_NoMusic.mp4"
    print(f"Mastering v8 Clean 1080p Master -> {clean_master} ...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", raw_concat,
        "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
        "-movflags", "+faststart", clean_master
    ], check=True)

    sub_master = f"{OUT_DIR}/FullFilm_6Acts_v8_1080p_PrecisionMaster_Subtitled.mp4"
    print(f"Burning v8 Subtitled Precision Master -> {sub_master} ...")
    esc_ass = ass_path.replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", clean_master,
        "-vf", f"ass='{esc_ass}'",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", sub_master
    ], check=True)

    # 1) Full-film 16-frame overview board
    qa_out = f"{QA}/QA_FinalFilm_v8_16frames.jpg"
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

    # 2) Dedicated 12-tile QA board of ALL 11 newly integrated v8 shots (+ MiG splice) inside the final subtitled master!
    v8_ids = ["A2-00", "A2-02b", "A2-04", "A2-05b1", "A2-05b2", "A2-10b", "A2-12", "A2-13", "A3-08c", "A4-04b", "A4-05b", "A5-03c"]
    qa_v8 = f"{QA}/QA_FinalFilm_v8_All11Upgrades.jpg"
    inp2, fp2 = [], []
    for i, sid in enumerate(v8_ids):
        seg_info = next(s for s in timeline if s["id"] == sid)
        t = seg_info["start"] + (seg_info["dur"] - 0.45 if sid == "A2-05b1" else seg_info["dur"] * 0.55)
        inp2 += ["-ss", f"{t:.2f}", "-i", sub_master]
        mm, ss_v = divmod(int(t), 60)
        lbl = f"{sid} ({mm:02d}\\:{ss_v:02d})"
        fp2.append(
            f"[{i}:v]scale=640:360,"
            f"drawbox=x=0:y=0:w=200:h=26:color=black@0.78:t=fill,"
            f"drawtext=text='{lbl}':fontcolor=yellow:fontsize=16:x=8:y=5[v{i}]"
        )
    layout2 = "|".join(f"{(i%4)*640}_{(i//4)*360}" for i in range(12))
    fp2.append("".join(f"[v{i}]" for i in range(12)) + f"xstack=inputs=12:layout={layout2}[out]")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inp2,
        "-filter_complex", ";".join(fp2), "-map", "[out]", "-frames:v", "1", "-q:v", "2", qa_v8
    ], check=True)

    sz1 = os.path.getsize(clean_master) / (1024 * 1024)
    sz2 = os.path.getsize(sub_master) / (1024 * 1024)
    print(f"\nDONE! v8 Clean Master: {clean_master} ({total_dur:.2f}s / {sz1:.1f} MB)")
    print(f"DONE! v8 Precision Subtitled Master: {sub_master} ({total_dur:.2f}s / {sz2:.1f} MB)")
    print(f"QA Boards: {qa_out} , {qa_v8}")


if __name__ == "__main__":
    main()
