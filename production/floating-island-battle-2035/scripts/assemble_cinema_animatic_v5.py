#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》Full 6-Act Cinema Keyframe Storyboard Animatic (54 Shots / ~5m45s)
- Act I (9 shots): Real Act I v3.1 mastered video clips (with fixed L06->X1 monotonic glare + 14f light-before-sound silence)
- Act II (13 shots): 15 Nano Banana 2.1 Cinema Keyframes + real locked Plan B S23_24_MiG_Vaporize_Locked.mp4
- Act III (10 shots): 10 Nano Banana 2.1 Cinema Keyframes + real locked Plan B S38_OilSpill_Ignite_Locked.mp4
- Act IV (11 shots): 12 Nano Banana 2.1 Cinema Keyframes (+ triple airlock cut A4-07)
- Act V (5 shots): 6 Nano Banana 2.1 Cinema Keyframes
- Act VI (6 shots): 6 Nano Banana 2.1 Cinema Keyframes + orbital physical loop back to L01 start frame + minimalist silent end card
- Unified 2.39:1 Cinemascope matte, clean Director HUD + PingFang SC cinema subtitles, native audio + §8.3 sound-design track (-14 LUFS)
"""
import concurrent.futures
import json
import math
import os
import subprocess
import sys
import wave
import numpy as np

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"
PB   = f"{ROOT}/clips/planB_locked"
ANIM = f"{ROOT}/animatic_v5"
TMP  = f"{ANIM}/_build_tmp"
os.makedirs(TMP, exist_ok=True)
os.makedirs(f"{ANIM}/qa", exist_ok=True)

KF2 = f"{ANIM}/kf_act2"
KF3 = f"{ANIM}/kf_act3"
KF4 = f"{ANIM}/kf_act4"
KF5 = f"{ANIM}/kf_act5"
KF6 = f"{ANIM}/kf_act6"

FPS = 24

# Extract L01 frame 0 for A6-05 physical loop closing shot
L01_FIRST = f"{TMP}/L01_first_frame.jpg"
subprocess.run(
    f'ffmpeg -y -ss 0.05 -i "{LT}/L01_space_to_cyclone_10s.mp4" -frames:v 1 -q:v 2 "{L01_FIRST}" -loglevel error',
    shell=True, check=True
)

# Segment schema:
# dict(id, act, title, kind, badge, src, dur, ss=0, move="push_in", audio_mode="synth", subs=[(rel_s0, rel_s1, text), ...])
# kind: "title_card" | "video" | "kf" | "static6f" | "loop_end" | "end_card"
SEGMENTS = [
    # ==================== ACT I ====================
    dict(id="CARD1", act="ACT I", title="第一幕 · 天眼落雾", subtitle="ACT I  |  SKY EYE INTO THE FOG", kind="title_card", dur=1.8),
    dict(id="A1-01", act="ACT I", title="L01 轨道算力卫星俯冲气旋", kind="video", badge="REAL",
         src=f"{LT}/L01_space_to_cyclone_10s.mp4", ss=0.0, dur=9.8, audio_mode="real_space",
         subs=[(0.8, 5.5, "【2035 · 太平洋无名气旋】苏联轨控卫星激光锁死台风眼")]),
    dict(id="A1-02", act="ACT I", title="L02a 破云掠195m宙斯腹→T0双列舰队", kind="video", badge="REAL",
         src=f"{V3}/L02a_zeus_armada_6s.mp4", ss=0.0, dur=5.85, audio_mode="real_sea",
         subs=[(0.4, 5.5, "盟北（280m航母+3驱逐舰）· 苏南（无畏舰+155m六足钢铁堡垒）")]),
    dict(id="A1-03", act="ACT I", title="L02b 穿六足掠驱逐舰→600m孤礁雾墙", kind="video", badge="REAL",
         src=f"{V3}/L02b_fortress_to_destroyer_5s.mp4", ss=0.0, dur=4.85, audio_mode="real_sea",
         subs=[(0.4, 4.5, "155m 钢铁堡垒巨足之下，前方 1500m 死寂雾墙吞没孤礁")]),
    dict(id="A1-04", act="ACT I", title="L03A 苏军舰桥·莫罗佐夫（俄语）", kind="video", badge="REAL",
         src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.0, dur=6.0, audio_mode="real_dlg",
         subs=[(0.55, 5.75, "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！")]),
    dict(id="A1-05", act="ACT I", title="L03B 盟军舰桥·卡特（英语）", kind="video", badge="REAL",
         src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.0, dur=10.0, audio_mode="real_dlg",
         subs=[(2.80, 6.30, "卡特：不行，莫罗佐夫，雷达全盲。"),
               (6.35, 9.85, "卡特：全舰压速，派一架侦察机进雾。")]),
    dict(id="A1-06", act="ACT I", title="L04 280m航母暴雨弹射飓风战机", kind="video", badge="REAL",
         src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=0.0, dur=9.0, audio_mode="real_sea",
         subs=[(0.5, 4.8, "280m 盟军航母暴雨甲板弹射「猎鹰一号」"),
               (5.2, 8.6, "尾焰缩成 1500m 雾墙前一颗火星，彻底被白雾吞没")]),
    dict(id="A1-07", act="ACT I", title="L05 座舱盲飞→240m海形要塞现身", kind="video", badge="REAL",
         src=f"{V3}/L05_cockpit_giga_10s.mp4", ss=0.0, dur=9.62, audio_mode="real_dlg",
         subs=[(0.15, 4.55, "猎鹰一号：已进入雾墙，能见度零，屏幕干净。"),
               (7.80, 9.55, "猎鹰一号：等等，那他妈是——")]),
    dict(id="A1-07S", act="ACT I", title="6帧无线电静电断切", kind="static6f", badge="REAL", dur=0.25, audio_mode="static6f"),
    dict(id="A1-08a", act="ACT I", title="L06 盟军舰桥失联→一级战备", kind="video", badge="REAL",
         src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=9.25, audio_mode="real_dlg",
         subs=[(0.50, 4.10, "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！"),
               (6.60, 7.75, "卡特：太安静了……"),
               (8.20, 9.20, "卡特：全体一级战备——")]),
    dict(id="A1-08b", act="ACT I", title="X1 甲板水兵直面雾墙暴亮遮眼", kind="video", badge="REAL",
         src=f"{V3}/X1_sailor_glare_3s.mp4", ss=0.15, dur=2.55, audio_mode="real_x1",
         subs=[(0.2, 2.4, "【反应先于奇观】雾墙内瞬间暴亮成白昼，水兵本能抬手遮眼")]),
    dict(id="A1-09", act="ACT I", title="L07 白金吐息劈中钢铁堡垒（14f静音）", kind="video", badge="REAL",
         src=f"{V3}/L07_ambush_beam_8s.mp4", ss=0.0, dur=8.0, audio_mode="real_l07",
         subs=[(0.2, 2.4, "【§8.3 光先于声 · 14 帧彻底静音】"),
               (2.6, 7.6, "240m 超级要塞吐息劈中 155m 六足钢铁堡垒，百米火柱与延迟音爆拍镜")]),

    # ==================== ACT II ====================
    dict(id="CARD2", act="ACT II", title="第二幕 · 立体炼狱与骤然背叛", subtitle="ACT II  |  3D INFERNO & SUDDEN BETRAYAL", kind="title_card", dur=1.8),
    dict(id="A2-01", act="ACT II", title="S15+X2 雾墙撕碎·升阳海形总齐射", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-01.jpg", dur=6.0, move="pull_back", audio_mode="battle",
         subs=[(0.3, 5.7, "雾墙被撕碎：240m 海形超级要塞与两艘将军战列舰全显，漫天火箭跨海总齐射")]),
    dict(id="A2-01b", act="ACT II", title="★新增·超级要塞海→空70°机械折瓣变形", kind="kf", badge="NEW",
         src=f"{KF2}/KF_A2-01b.jpg", dur=5.5, move="slow_up", audio_mode="deep_groan",
         subs=[(0.2, 5.2, "【新增变身镜】240m 海形要塞喷射蓝白尾焰破海升空，五片巨型钢瓣 70° 机械折拢为武士兜空形态")]),
    dict(id="A2-02a", act="ACT II", title="S16 无畏舰三发V4起竖怒射", kind="kf", badge="PHYS",
         src=f"{KF2}/KF_A2-02a.jpg", dur=3.6, move="shake_push", audio_mode="battle_boom",
         subs=[(0.2, 3.4, "莫罗佐夫（俄语画外）：无畏舰满弦齐射！撕碎它们！")]),
    dict(id="A2-02b", act="ACT II", title="S17 V4贴海5m穿烟砸穿薙刀", kind="kf", badge="PHYS",
         src=f"{KF2}/KF_A2-02b.jpg", dur=3.8, move="fast_push", audio_mode="battle_boom",
         subs=[(0.2, 3.6, "【★高难物理】V4 弹体贴海 5m 穿高炮黑烟墙直扑薙刀巡洋舰（附反战微针#1 滚停空钢盔）")]),
    dict(id="A2-03", act="ACT II", title="S19+S20 水下30m阿库拉vs海翼鱼雷对轰", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-03.jpg", dur=6.5, move="pan_right", audio_mode="underwater",
         subs=[(0.3, 6.2, "水下 30m 幽暗深蓝：62m 阿库拉超空泡鱼雷迎面撞上 3 架升阳海翼扇面鱼雷")]),
    dict(id="A2-04", act="ACT II", title="S21 200mm长焦·80m水柱顶断薙刀舰艏", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-04.jpg", dur=4.5, move="slow_up", audio_mode="battle_boom",
         subs=[(0.2, 4.2, "200mm 长焦 0.7x 慢镜：80m 沸腾水柱将薙刀舰艏顶断，镜头结束时一滴未落")]),
    dict(id="A2-05a", act="ACT II", title="S22 米格-31穿云扑杀", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-05.jpg", dur=3.0, move="fast_push", audio_mode="battle",
         subs=[(0.2, 2.8, "米格-31 编队撕裂风暴云层俯冲扑杀升阳空翼")]),
    dict(id="A2-05b", act="ACT II", title="S23+S24 实拍锁定·双杀三杀→吐息一秒汽化", kind="video", badge="REAL",
         src=f"{PB}/S23_24_MiG_Vaporize_Locked.mp4", ss=0.0, dur=10.7, audio_mode="real_pb",
         subs=[(0.3, 4.8, "【Plan B 实拍已锁】米格双杀、三杀刚刚得手——"),
               (5.2, 10.4, "停顿一口气，20m 粗白金吐息横扫将整架米格一秒汽化，只留空荡暴雨天")]),
    dict(id="A2-06", act="ACT II", title="X3+S25 水兵惊觉停雨→195m宙斯压云齐射", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-06.jpg", dur=6.5, move="slow_down", audio_mode="battle_boom",
         subs=[(0.3, 6.2, "头顶暴雨骤停——195m 宙斯 Kodiak 巨舰裹挟云瀑压出低云，垂发导弹满弦齐射")]),
    dict(id="A2-07a", act="ACT II", title="S26 救生艇1m仰拍·钢铁堡垒三门主炮齐发", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-07a.jpg", dur=3.8, move="shake_push", audio_mode="battle_boom",
         subs=[(0.2, 3.6, "155m 六足钢铁堡垒巨腿稳姿，三门巨炮与顶置火箭轰鸣还击")]),
    dict(id="A2-07b", act="ACT II", title="S27 顶甲无防空遭空形龙头死光斜劈", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-07b.jpg", dur=3.6, move="pan_left", audio_mode="battle_boom",
         subs=[(0.2, 3.4, "毫无防空火力的宽阔顶甲，被云底空形机械武士头「神之吐息」蓝白电浆死光斜劈炸穿")]),
    dict(id="A2-08", act="ACT II", title="S28+X4 四万吨钢铁堡垒极慢倾覆", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-08.jpg", dur=6.5, move="slow_push", audio_mode="deep_groan",
         subs=[(0.3, 6.2, "135mm 长焦 0.65x 慢镜：4 万吨钢铁巨兽极慢倾覆 20°，瀑布从抬离海面的巨腿倾泻而下")]),
    dict(id="A2-09", act="ACT II", title="S29+S30【§8.3 48f炮火全断】零号撤离死令", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-09.jpg", dur=7.5, move="slow_push", audio_mode="silence_zero",
         subs=[(0.2, 3.4, "【§8.3 48 帧炮火硬切全寂】通讯官递上总部零号密令：立即脱离战场，保全力量。"),
               (3.6, 7.2, "卡特（英语，压抑）：……左满舵。全舰队，撤离。")]),
    dict(id="A2-10", act="ACT II", title="S31 T0→T1 盟军三驱逐舰左满舵甩尾北撤", kind="kf", badge="PHYS",
         src=f"{KF2}/KF_A2-10.jpg", dur=5.5, move="pan_left", audio_mode="sea_retreat",
         subs=[(0.3, 5.2, "【★高难物理】三艘盟军驱逐舰外倾 20° 向西北纵深拉出三道平行白弧，宙斯停火退入云层")]),
    dict(id="A2-11", act="ACT II", title="S32 莫罗佐夫视线首反转（右→左）怒吼", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-11.jpg", dur=4.5, move="shake_push", audio_mode="bridge_anger",
         subs=[(0.2, 4.3, "莫罗佐夫（俄语，额头带血砸台）：叛徒！！全舰调转炮口——无差别开火！")]),
    dict(id="A2-12", act="ACT II", title="S33+S34【背叛轴Z】探照灯锁死盟舰·V4直插纵深", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-12.jpg", dur=6.2, move="push_in", audio_mode="battle_boom",
         subs=[(0.3, 5.9, "无畏舰探照灯死死咬住撤离盟舰，前景 V4 火箭直插画面纵深爆出刺目红焰")]),
    dict(id="A2-13", act="ACT II", title="S35+S36 2000m俯拍三色混战全图", kind="kf", badge="KF",
         src=f"{KF2}/KF_A2-13.jpg", dur=5.0, move="pull_back", audio_mode="battle",
         subs=[(0.3, 4.7, "2000m 高空垂直俯拍：红、蓝、金三色弹道彻底绞杀，盟友顷刻沦为三方死敌")]),

    # ==================== ACT III ====================
    dict(id="CARD3", act="ACT III", title="第三幕 · 铁壁惊雷", subtitle="ACT III  |  THUNDER AGAINST THE IRON CLIFF", kind="title_card", dur=1.8),
    dict(id="A3-01", act="ACT III", title="S37 1.5m水线混战·水翼艇对射薙刀", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-01.jpg", dur=4.5, move="shake_push", audio_mode="battle",
         subs=[(0.2, 4.2, "1.5m 水线近距乱战：盟军水翼艇贴身对射薙刀，头顶受损宙斯单引擎冒滚滚黑烟")]),
    dict(id="A3-02", act="ACT III", title="S38A+S38B 实拍锁定·袋狸泼油→死寂滴油→油火炼狱", kind="video", badge="REAL",
         src=f"{PB}/S38_OilSpill_Ignite_Locked.mp4", ss=0.0, dur=10.5, audio_mode="real_pb",
         subs=[(0.3, 4.0, "【Plan B 实拍已锁】袋狸泼洒黑油铺满战海——"),
               (4.2, 6.2, "【§8.3 60 帧死寂 · 仅剩三声滴油】"),
               (6.4, 10.2, "一发曳光弹点燃 150m 油火炼狱吞没战舰！")]),
    dict(id="A3-03", act="ACT III", title="S39 开拓者吊运60吨天启坦克掠顶", kind="kf", badge="PHYS",
         src=f"{KF3}/KF_A3-03.jpg", dur=5.0, move="slow_up", audio_mode="chopper",
         subs=[(0.2, 4.8, "【★高难物理】40m 下洗白色水环先拍镜，32m 开拓者吊运 60 吨天启坦克轰鸣掠顶")]),
    dict(id="A3-04", act="ACT III", title="S40+S41 天启半空双炮齐射轰穿巡洋舰", kind="kf", badge="PHYS",
         src=f"{KF3}/KF_A3-04.jpg", dur=6.0, move="shake_push", audio_mode="battle_boom",
         subs=[(0.2, 5.8, "【★高难物理】绷紧钢缆中天启双炮半空齐射后坐摆动 15°，下方巡洋舰甲板瞬间被轰穿")]),
    dict(id="A3-05", act="ACT III", title="S41B 120fps烧蓝黄铜弹壳慢旋坠海", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-05.jpg", dur=3.5, move="slow_push", audio_mode="shell_ring",
         subs=[(0.2, 3.3, "120fps 微距：滚烫烧蓝的 125mm 黄铜弹壳清鸣坠海，远海同时亮起升阳反击火箭焰")]),
    dict(id="A3-06", act="ACT III", title="S42+S43-1 火箭受诱饵干扰擦舰直扑孤礁", kind="kf", badge="PHYS",
         src=f"{KF3}/KF_A3-06.jpg", dur=5.2, move="fast_push", audio_mode="missile_whoosh",
         subs=[(0.2, 5.0, "【★高难物理】升阳重型火箭被热诱弹偏转，贴着无畏舰桥翼台失控直扑 600m 黑色玄武岩壁")]),
    dict(id="A3-07", act="ACT III", title="S43-2+S44+X5【43f悬停空洞回响】钢门幽蓝首现", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-07.jpg", dur=6.5, move="pull_back", audio_mode="cliff_clang",
         subs=[(0.2, 2.5, "【§8.3 43 帧悬停静音 + 一声空洞金属巨响】火箭半插岩壁未爆——"),
               (2.7, 6.2, "玄武岩外壳如蛋壳剥落，露出 90m×60m 铆钉钢门与全片第一抹幽蓝，门边检修员仓皇退回")]),
    dict(id="A3-08a", act="ACT III", title="S45 升阳神崎凛（日语）惊觉人造地堡", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-08a.jpg", dur=3.6, move="slow_push", audio_mode="bridge_quiet",
         subs=[(0.2, 3.4, "神崎凛（日语）：那根本不是荒礁……百合子，准备强行登岛！")]),
    dict(id="A3-08b", act="ACT III", title="S46+S47 莫罗佐夫冷笑 / 卡特急令谭雅", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-08b.jpg", dur=3.6, move="slow_push", audio_mode="bridge_quiet",
         subs=[(0.2, 3.4, "莫罗佐夫（俄语冷笑）：娜塔莎，抢在所有人之前。 / 卡特（画外）：谭雅，登岛！")]),
    dict(id="A3-09", act="ACT III", title="S48 800m斜俯·三路突击艇包抄600m孤礁", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-09.jpg", dur=5.0, move="push_in", audio_mode="sea_rush",
         subs=[(0.2, 4.7, "800m 高空斜俯：三道雪白航迹自南、东南、绕北至西同步包抄幽蓝巨门")]),
    dict(id="A3-10", act="ACT III", title="S49 巨型暗坞钢门下落锁死隔绝海战", kind="kf", badge="KF",
         src=f"{KF3}/KF_A3-10.jpg", dur=4.5, move="slow_down", audio_mode="gate_seal",
         subs=[(0.2, 4.2, "中央暗坞巨门轰然落锁，门外燃烧海战缩成一条细缝后化作沉闷隔墙低频")]),

    # ==================== ACT IV ====================
    dict(id="CARD4", act="ACT IV", title="第四幕 · 钢礁暗战", subtitle="ACT IV  |  SHADOW WAR INSIDE THE STEEL REEF", kind="title_card", dur=1.8),
    dict(id="A4-01a", act="ACT IV", title="S50 红警灯窄廊·谭雅与警犬纵深潜入", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01a.jpg", dur=3.2, move="push_in", audio_mode="corridor",
         subs=[(0.1, 3.0, "东区红警灯 3.2m 窄廊：原班谭雅与军犬无声向纵深推进")]),
    dict(id="A4-01b", act="ACT IV", title="S51 钠黄白烟廊·娜塔莎与3恐怖机器人", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01b.jpg", dur=3.2, move="pan_right", audio_mode="corridor",
         subs=[(0.1, 3.0, "南区钠黄蒸汽廊：炸飞的防爆门后，三台恐怖机器人贴地疾掠")]),
    dict(id="A4-01c", act="ACT IV", title="S52 青蓝机房廊·百合子走过顶灯逐灭", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01c.jpg", dur=3.2, move="pull_back", audio_mode="corridor_eerie",
         subs=[(0.1, 3.0, "西区青蓝服务器廊：百合子迎镜稳步走来，零光效，身后顶灯逐盏熄灭")]),
    dict(id="A4-02", act="ACT IV", title="S53+S54 十字通道交火·手雷滚靴→36f耳鸣", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-02.jpg", dur=6.8, move="shake_push", audio_mode="grenade_tinnitus",
         subs=[(0.2, 3.5, "红黄十字通道遭遇战：手雷贴地微距滚停在谭雅军靴边——"),
               (3.7, 6.5, "【§8.3 爆白 + 36 帧高频耳鸣】谭雅纵身扑救，世界只剩尖锐耳鸣")]),
    dict(id="A4-03", act="ACT IV", title="S55+S56 恐怖机器人扑盾·警犬声波·谭雅滑铲", kind="kf", badge="PHYS",
         src=f"{KF4}/KF_A4-03.jpg", dur=6.8, move="pan_left", audio_mode="corridor_fight",
         subs=[(0.2, 6.5, "【★高难物理】恐怖机器人锁盾磨出火花→警犬声波震起地面水雾环→谭雅滑铲双枪点杀")]),
    dict(id="A4-04", act="ACT IV", title="S57+S58 娜塔莎冷静换弹·2.6m装甲战熊破窗", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-04.jpg", dur=6.5, move="push_in", audio_mode="corridor_fight",
         subs=[(0.2, 6.2, "娜塔莎冷静拉栓连杀两敌；白烟炸裂的防爆窗后，2.6m 装甲战熊纯逆光如钢墙碾压")]),
    dict(id="A4-05", act="ACT IV", title="S59+S60 西区机房·百合子热浪反弹手雷", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-05.jpg", dur=6.5, move="slow_push", audio_mode="psychic_hum",
         subs=[(0.2, 6.2, "零光效，唯有空气热浪扭曲将手雷凌空反弹轰塌钢壁，百合子鼻端渗出一缕鲜血")]),
    dict(id="A4-06", act="ACT IV", title="S61+S62【反战微针#2】灰泥年轻士兵靠墙垂头", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-06.jpg", dur=5.8, move="slow_push", audio_mode="corridor_sad",
         subs=[(0.3, 5.5, "【反战微针 #2】灰泥遮面、分不清阵营的年轻士兵靠墙垂头；前景战靴踏水疾奔，无人驻足")]),
    dict(id="A4-07a", act="ACT IV", title="S63 三路逼近气闸门快切（苏）", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01b.jpg", dur=1.4, move="fast_push", audio_mode="heartbeat_fast",
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-07b", act="ACT IV", title="S63 三路逼近气闸门快切（升阳）", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01c.jpg", dur=1.4, move="fast_push", audio_mode="heartbeat_fast",
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-07c", act="ACT IV", title="S63 三路逼近气闸门快切（盟）", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-01a.jpg", dur=1.4, move="fast_push", audio_mode="heartbeat_fast",
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-08", act="ACT IV", title="S64【全幕唯一全景】40m穹顶死亡三角对峙", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-08.jpg", dur=6.0, move="pull_back", audio_mode="dome_tense",
         subs=[(0.2, 5.8, "【全幕唯一全景】40m×18m 环形穹顶三门齐爆，三队残兵红激光死锁死亡三角，中央白大褂纹丝不动")]),
    dict(id="A4-09", act="ACT IV", title="S65+S66【§8.3 5s制冷机寂静】空椅与霜面小手印", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-09.jpg", dur=7.0, move="slow_push", audio_mode="fridge_silence",
         subs=[(0.3, 6.7, "【§8.3 5 秒仅有制冷机低鸣】隔离玻璃后：一排空荡神经接口椅，与低温舱霜面上一个小小的体温手印")]),
    dict(id="A4-10", act="ACT IV", title="S67 同一冰蓝光下三张战损脸与三声心跳", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-10.jpg", dur=4.8, move="slow_push", audio_mode="three_heartbeats",
         subs=[(0.2, 4.6, "【三声深沉心跳】同一冰蓝光下，谭雅垂枪嫌恶、娜塔莎失色、百合子瞳孔微颤")]),
    dict(id="A4-11", act="ACT IV", title="S68+S69 三方扑抢样本·科学家启动自毁迎光", kind="kf", badge="KF",
         src=f"{KF4}/KF_A4-11.jpg", dur=5.0, move="fast_push", audio_mode="destruct_alarm",
         subs=[(0.2, 4.8, "三方技术兵本能扑向样本箱、数据模块与低温箱；控制台红转爆白，总科学家抬头迎向死光")]),

    # ==================== ACT V ====================
    dict(id="CARD5", act="ACT V", title="第五幕 · 深海吞噬", subtitle="ACT V  |  SWALLOWED BY THE DEEP", kind="title_card", dur=1.8),
    dict(id="A5-01", act="ACT V", title="S70+S71 核心爆白·冲击波无差别掀翻三方士兵", kind="kf", badge="KF",
         src=f"{KF5}/KF_A5-01.jpg", dur=5.5, move="shake_pull", audio_mode="core_blast",
         subs=[(0.2, 5.2, "48fps 慢镜：核心爆白吞没白大褂剪影，冲击波无差别掀翻红、蓝、金三方士兵")]),
    dict(id="A5-02", act="ACT V", title="S72+S73 18m穹顶崩裂·黑色海水墙倒灌灭火", kind="kf", badge="PHYS",
         src=f"{KF5}/KF_A5-02.jpg", dur=6.8, move="shake_push", audio_mode="flood_roar",
         subs=[(0.2, 6.5, "【★高难物理】18m 穹顶肋梁崩裂，七个大气压的黑色深海巨墙轰然倒灌，瞬间扑灭一切火光")]),
    dict(id="A5-03a", act="ACT V", title="S74+S75 反向狼狈撤离（娜塔莎拖伤员拎箱不举枪）", kind="kf", badge="KF",
         src=f"{KF5}/KF_A5-03a.jpg", dur=4.4, move="pan_left", audio_mode="flood_escape",
         subs=[(0.2, 4.2, "全员反向狼狈撤离：齐腰黑水中娜塔莎死拖伤员、一手拎样本箱，步枪再未举起")]),
    dict(id="A5-03b", act="ACT V", title="S76 谭雅抱狗携低温箱跃入撤离艇封死舱门", kind="kf", badge="KF",
         src=f"{KF5}/KF_A5-03b.jpg", dur=4.4, move="shake_push", audio_mode="flood_escape",
         subs=[(0.2, 4.2, "百合子滑过下落防爆门；谭雅死护军犬与低温箱跃入撤离艇拧死舱门，黑水吞没舷窗")]),
    dict(id="A5-04", act="ACT V", title="S77 黎明前600m孤礁半塌·300m白蒸汽冲天", kind="kf", badge="KF",
         src=f"{KF5}/KF_A5-04.jpg", dur=4.5, move="pull_back", audio_mode="steam_hiss",
         subs=[(0.2, 4.2, "黎明前深蓝微光：受损驱逐舰前景标尺，600m 孤礁半塌露出焦黑钢肋，300m 白蒸汽柱直冲云霄")]),
    dict(id="A5-05", act="ACT V", title="S78 暴雨骤歇·数公里宽金蓝阳光撕开乌云", kind="kf", badge="KF",
         src=f"{KF5}/KF_A5-05.jpg", dur=4.5, move="pan_right", audio_mode="storm_clear",
         subs=[(0.2, 4.2, "暴雨戛然而止，数公里宽的金蓝阳光撕裂乌云，明暗分界线缓缓扫过漂浮残骸")]),

    # ==================== ACT VI ====================
    dict(id="CARD6", act="ACT VI", title="第六幕 · 晴日坟场", subtitle="ACT VI  |  SUNLIT GRAVEYARD", kind="title_card", dur=1.8),
    dict(id="A6-01", act="ACT VI", title="S79 暴晴蔚蓝海面滑入焦黑残骸与彩虹油膜", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-01.jpg", dur=5.2, move="pan_right", audio_mode="calm_sea",
         subs=[(0.2, 5.0, "暴晴高饱和蔚蓝海面极美——随后焦黑翻转舰壳与大片彩虹油膜无尽滑入画面")]),
    dict(id="A6-02a", act="ACT VI", title="S80 苏军退场·莫罗佐夫与娜塔莎回望空海", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-02a.jpg", dur=5.4, move="slow_push", audio_mode="cello_start",
         subs=[(0.3, 5.1, "【独奏低音大提琴轻起】残破无畏舰向左缓退，莫罗佐夫与娜塔莎靠栏望着样品箱与空荡海面")]),
    dict(id="A6-02b", act="ACT VI", title="S81 盟军退场·卡特凝视融水低温箱与谭雅抱狗", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-02b.jpg", dur=5.4, move="slow_push", audio_mode="cello_cont",
         subs=[(0.3, 5.1, "蛛网碎裂的舰桥玻璃后，卡特静静凝视正在滴水的低温箱；舱尾谭雅抱着湿透的军犬")]),
    dict(id="A6-02c", act="ACT VI", title="S82 升阳退场·神崎凛与百合子守着焦黑数据块", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-02c.jpg", dur=5.4, move="slow_push", audio_mode="cello_cont",
         subs=[(0.3, 5.1, "弹孔累累的薙刀舰向右缓退，神崎凛靠在焦黑舱壁旁，百合子望着海面，脚边是烧毁的模块")]),
    dict(id="A6-03", act="ACT VI", title="S83+X6 空钢盔起伏·白色海鸥落在巨型焦黑炮管", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-03.jpg", dur=6.0, move="slow_pull", audio_mode="cello_gull",
         subs=[(0.3, 5.7, "同一顶空钢盔在晴朗碎浪间沉浮，一只白色海鸥轻轻落在斜插海面的巨型焦黑炮管口")]),
    dict(id="A6-04", act="ACT VI", title="S84 3000m垂直俯拍·孤礁黑点与三条远去白尾迹", kind="kf", badge="KF",
         src=f"{KF6}/KF_A6-04.jpg", dur=7.0, move="pull_back", audio_mode="cello_end",
         subs=[(0.3, 6.7, "垂直匀速拉升至 3000m：600m 孤礁缩成蓝海黑点，三条微弱白尾迹朝三个方向彻底散去")]),
    dict(id="A6-05", act="ACT VI", title="S85 物理闭环·重返L01轨道卫星首帧", kind="loop_end", badge="REAL",
         src=L01_FIRST, dur=6.0, move="loop_to_orbit", audio_mode="orbit_fade",
         subs=[(0.3, 5.5, "继续拉升至地球弧线，天空转黑——精准减速停稳在开场 L01 同一轨道卫星视角")]),
    dict(id="A6-06", act="ACT VI", title="S86 彻底静音落版", kind="end_card", badge="", dur=4.5, audio_mode="dead_silence"),
]

# Helper to build smooth 24fps 1920x1080 zoompan filter on upscaled 2560x1440 canvas (zero jitter!)
def zoompan_filter(move, dur):
    frames = max(2, int(round(dur * FPS)))
    N = frames - 1
    # p goes 0..1 smoothly
    p = f"(on/{N})"
    # ease-in-out cubic approx or linear
    if move == "push_in":
        z = f"1.0+0.12*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    elif move == "slow_push":
        z = f"1.0+0.075*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    elif move == "fast_push":
        z = f"1.0+0.20*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    elif move == "pull_back":
        z = f"1.14-0.13*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    elif move == "slow_pull":
        z = f"1.08-0.075*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    elif move == "pan_right":
        z = "1.10"
        x = f"(iw-iw/zoom)*{p}"
        y = "ih/2-(ih/zoom/2)"
    elif move == "pan_left":
        z = "1.10"
        x = f"(iw-iw/zoom)*(1-{p})"
        y = "ih/2-(ih/zoom/2)"
    elif move == "slow_up":
        z = "1.12"
        x = "iw/2-(iw/zoom/2)"
        y = f"(ih-ih/zoom)*(1-{p})"
    elif move == "slow_down":
        z = "1.12"
        x = "iw/2-(iw/zoom/2)"
        y = f"(ih-ih/zoom)*{p}"
    elif move == "shake_push":
        z = f"1.06+0.12*{p}"
        x = f"iw/2-(iw/zoom/2)+sin(on*1.9)*14"
        y = f"ih/2-(ih/zoom/2)+cos(on*2.3)*10"
    elif move == "shake_pull":
        z = f"1.18-0.12*{p}"
        x = f"iw/2-(iw/zoom/2)+sin(on*2.1)*18"
        y = f"ih/2-(ih/zoom/2)+cos(on*1.7)*12"
    elif move == "loop_to_orbit":
        z = f"1.22-0.21*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    else:
        z = f"1.0+0.08*{p}"
        x = "iw/2-(iw/zoom/2)"
        y = "ih/2-(ih/zoom/2)"
    return (
        f"scale=2560:1440:flags=lanczos,"
        f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s=1920x1080:fps={FPS},"
        f"setsar=1"
    )

FONT_CN = "/System/Library/Fonts/PingFang.ttc"
FONT_EN = "/System/Library/Fonts/Helvetica.ttc"

def esc_dt(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")

def render_segment(idx_seg):
    idx, seg = idx_seg
    sid = seg["id"]
    kind = seg["kind"]
    dur = seg["dur"]
    out = f"{TMP}/{idx:02d}_{sid}.mp4"

    # 2.39:1 matte: top 138px & bottom 138px black bars over full 1920x1080
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "title_card":
        t1 = esc_dt(seg["title"])
        t2 = esc_dt(seg.get("subtitle", ""))
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF0F4FA:fontsize=56:x=(w-text_w)/2:y=465,"
            f"drawtext=fontfile='{FONT_EN}':text='{t2}':fontcolor=0x8899AA:fontsize=24:x=(w-text_w)/2:y=550,"
            f"fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35:.2f}:d=0.35"
        )
        cmd = (
            f'ffmpeg -y -f lavfi -i "color=c=0x06080B:s=1920x1080:r={FPS}:d={dur:.3f}" '
            f'-f lavfi -i "anullsrc=r=48000:cl=stereo:d={dur:.3f}" '
            f'-vf "{vf}" -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p '
            f'-c:a aac -ar 48000 -ac 2 -b:a 192k -shortest "{out}" -loglevel error'
        )
    elif kind == "end_card":
        t1 = esc_dt("2035 · 浮岛海战")
        t2 = esc_dt("风停了，海晴了。没有赢家。")
        t3 = esc_dt("FULL 6-ACT CINEMA STORYBOARD ANIMATIC  |  v5.0 REAL-STEEL")
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF5F7FA:fontsize=64:x=(w-text_w)/2:y=430,"
            f"drawtext=fontfile='{FONT_CN}':text='{t2}':fontcolor=0xC8D2DE:fontsize=36:x=(w-text_w)/2:y=530,"
            f"drawtext=fontfile='{FONT_EN}':text='{t3}':fontcolor=0x5E6C7A:fontsize=20:x=(w-text_w)/2:y=635,"
            f"fade=t=in:st=0:d=0.8,fade=t=out:st={dur-0.8:.2f}:d=0.8"
        )
        cmd = (
            f'ffmpeg -y -f lavfi -i "color=c=0x000000:s=1920x1080:r={FPS}:d={dur:.3f}" '
            f'-f lavfi -i "anullsrc=r=48000:cl=stereo:d={dur:.3f}" '
            f'-vf "{vf}" -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p '
            f'-c:a aac -ar 48000 -ac 2 -b:a 192k -shortest "{out}" -loglevel error'
        )
    elif kind == "static6f":
        cmd = (
            f'ffmpeg -y -f lavfi -i "color=c=0x161a1e:s=1920x1080:r={FPS}:d={dur:.3f},noise=alls=75:allf=t+u,{matte}" '
            f'-f lavfi -i "anoisesrc=color=white:r=48000:a=0.30:d={dur:.3f},bandpass=f=2200:w=1800,afade=t=out:st=0.18:d=0.07" '
            f'-c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 -b:a 192k '
            f'-shortest "{out}" -loglevel error'
        )
    elif kind == "video":
        ss = seg.get("ss", 0.0)
        am = seg.get("audio_mode", "real_sea")
        af = []
        if am == "real_dlg":
            af.append("volume=1.18")
        elif am == "real_x1":
            af.append(f"volume=0.85,afade=t=out:st={dur-0.75:.2f}:d=0.70")
        elif am == "real_l07":
            af.append("volume='if(between(t,1.92,2.50),0.0,if(gte(t,2.50),1.32,0.85))':eval=frame")
        elif am == "real_pb":
            af.append("volume=1.08")
        else:
            af.append("volume=0.98")
        af.append("aresample=48000,aformat=channel_layouts=stereo")
        vf = f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},setsar=1,{matte}"
        cmd = (
            f'ffmpeg -y -ss {ss:.3f} -t {dur:.3f} -i "{seg["src"]}" '
            f'-vf "{vf}" -af "{",".join(af)}" '
            f'-c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 -b:a 192k '
            f'"{out}" -loglevel error'
        )
    elif kind in ("kf", "loop_end"):
        zp = zoompan_filter(seg.get("move", "slow_push"), dur)
        extra = ""
        if kind == "loop_end":
            extra = f",fade=t=in:st=0:d=0.65,fade=t=out:st={dur-0.55:.2f}:d=0.55"
        elif sid == "A5-01":
            # subtle flash-in on core detonation
            extra = ",fade=t=in:st=0:d=0.22:color=white"
        elif sid == "A4-02":
            # subtle flash-out at end for grenade blast!
            extra = f",fade=t=out:st={dur-0.25:.2f}:d=0.25:color=white"
        vf = f"{zp}{extra},{matte}"
        cmd = (
            f'ffmpeg -y -i "{seg["src"]}" '
            f'-f lavfi -i "anullsrc=r=48000:cl=stereo:d={dur:.3f}" '
            f'-vf "{vf}" -t {dur:.3f} '
            f'-c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p '
            f'-c:a aac -ar 48000 -ac 2 -b:a 192k -shortest "{out}" -loglevel error'
        )
    else:
        raise ValueError(kind)

    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"Segment {sid} failed:\n{r.stderr[-1200:]}")
    # Probe actual duration so timeline stays frame-exact!
    actual_dur = float(subprocess.check_output(
        f'ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "{out}"', shell=True
    ).decode().strip())
    return idx, sid, out, actual_dur

print(f"Rendering {len(SEGMENTS)} segments in parallel (6 workers)...")
results = [None] * len(SEGMENTS)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for idx, sid, out, adur in ex.map(render_segment, enumerate(SEGMENTS)):
        results[idx] = (sid, out, adur)
        print(f"  [{idx:02d}/{len(SEGMENTS)-1}] {sid:6s} -> {adur:5.2f}s")

# Build exact frame-synced timeline
concat_txt = f"{TMP}/concat.txt"
timeline = []
cur_t = 0.0
with open(concat_txt, "w") as f:
    for seg, (sid, out, adur) in zip(SEGMENTS, results):
        f.write(f"file '{out}'\n")
        timeline.append(dict(
            id=sid, act=seg.get("act",""), title=seg.get("title",""),
            kind=seg["kind"], badge=seg.get("badge",""),
            audio_mode=seg.get("audio_mode","synth"),
            subs=seg.get("subs", []),
            start=cur_t, end=cur_t + adur, dur=adur
        ))
        cur_t += adur

total_dur = cur_t
print(f"\nTotal assembled duration: {total_dur:.2f}s ({total_dur/60:.2f} min)")

# Concatenate all segments
raw_joined = f"{TMP}/raw_joined.mp4"
subprocess.run(
    f'ffmpeg -y -f concat -safe 0 -i "{concat_txt}" -c copy "{raw_joined}" -loglevel error',
    shell=True, check=True
)

# ==================== SYNTHESIZE §8.3 SOUND-DESIGN BED FOR KEYFRAME SEGMENTS ====================
print("Synthesizing §8.3 cinema sound-design track for keyframe segments...")
SR = 24000
N = int(total_dur * SR) + SR
buf = np.zeros(N, dtype=np.float32)
rng = np.random.default_rng(2035)
white = rng.standard_normal(N).astype(np.float32)
k_storm = np.hanning(111).astype(np.float32); k_storm /= k_storm.sum()
storm = np.convolve(white, k_storm, mode="same") * 3.1
k_deep = np.hanning(461).astype(np.float32); k_deep /= k_deep.sum()
deep = np.convolve(white, k_deep, mode="same") * 4.4

def add_boom(t0, dur=1.2, amp=0.52, freq=56.0):
    i0 = max(0, int(t0 * SR))
    L = min(N - i0, int(dur * SR))
    if L <= 0: return
    tt = np.arange(L, dtype=np.float32) / SR
    env = np.exp(-tt * 3.6)
    sig = (np.sin(2*np.pi*freq*tt*(1.0 - 0.35*tt/dur)) * 0.72 + storm[i0:i0+L]*0.55) * env * amp
    buf[i0:i0+L] += sig

def add_tone(t0, dur, freq, amp=0.16, fi=0.05, fo=0.25, harmonics=None):
    i0 = max(0, int(t0 * SR))
    L = min(N - i0, int(dur * SR))
    if L <= 0: return
    tt = np.arange(L, dtype=np.float32) / SR
    env = np.ones(L, dtype=np.float32)
    n_fi = min(L, int(fi * SR))
    n_fo = min(L, int(fo * SR))
    if n_fi > 0: env[:n_fi] = np.linspace(0, 1, n_fi)
    if n_fo > 0: env[-n_fo:] *= np.linspace(1, 0, n_fo)
    sig = np.sin(2*np.pi*freq*tt)
    if harmonics:
        for mult, w in harmonics:
            sig += w * np.sin(2*np.pi*freq*mult*tt)
    buf[i0:i0+L] += sig * env * amp

def mute_win(t0, t1):
    i0, i1 = max(0, int(t0*SR)), min(N, int(t1*SR))
    if i1 > i0: buf[i0:i1] = 0.0

tmap = {s["id"]: s for s in timeline}

for s in timeline:
    if s["kind"] in ("video", "static6f", "end_card"):
        # Only add subtle continuous ocean rumble under Act I sea shots (skip space/static/x1/l07 silent hit)
        if s["audio_mode"] == "real_sea":
            i0, i1 = int(s["start"]*SR), min(N, int(s["end"]*SR))
            buf[i0:i1] += deep[i0:i1] * 0.055
        continue
    if s["kind"] == "title_card":
        add_tone(s["start"], s["dur"], 58.0, amp=0.11, fi=0.25, fo=0.55, harmonics=[(2.0, 0.25)])
        continue

    t0, t1, d = s["start"], s["end"], s["dur"]
    i0, i1 = int(t0*SR), min(N, int(t1*SR))
    am = s["audio_mode"]

    if am == "battle":
        buf[i0:i1] += storm[i0:i1] * 0.24 + deep[i0:i1] * 0.14
        add_boom(t0 + 0.5, dur=1.4, amp=0.38, freq=52.0)
        if d > 4.0: add_boom(t0 + d*0.58, dur=1.3, amp=0.35, freq=48.0)
    elif am == "battle_boom":
        buf[i0:i1] += storm[i0:i1] * 0.26 + deep[i0:i1] * 0.16
        add_boom(t0 + 0.25, dur=1.6, amp=0.55, freq=46.0)
        if d > 3.2: add_boom(t0 + d*0.55, dur=1.5, amp=0.48, freq=42.0)
    elif am == "underwater":
        buf[i0:i1] += deep[i0:i1] * 0.26
        add_tone(t0 + 0.6, 0.6, 860.0, amp=0.06, fi=0.02, fo=0.5)
        add_boom(t0 + 3.8, dur=1.8, amp=0.45, freq=38.0)
    elif am == "deep_groan":
        buf[i0:i1] += storm[i0:i1] * 0.18 + deep[i0:i1] * 0.22
        add_tone(t0 + 0.4, d - 0.6, 68.0, amp=0.16, fi=0.6, fo=1.0, harmonics=[(1.41, 0.35), (2.1, 0.15)])
    elif am == "silence_zero":
        # §8.3: 48f (2.0s) TOTAL hard battle cutoff -> quiet bridge tension hum
        add_tone(t0 + 2.0, d - 2.1, 95.0, amp=0.07, fi=0.3, fo=0.4, harmonics=[(2.0, 0.2)])
    elif am == "sea_retreat":
        buf[i0:i1] += storm[i0:i1] * 0.20 + deep[i0:i1] * 0.10
    elif am == "bridge_anger":
        buf[i0:i1] += deep[i0:i1] * 0.15
        add_boom(t0 + 1.1, dur=0.5, amp=0.35, freq=70.0)
    elif am == "chopper":
        buf[i0:i1] += storm[i0:i1] * 0.20 + deep[i0:i1] * 0.24
        # Rhythmic rotor chop pulses
        for k in range(int(d * 6)):
            add_boom(t0 + k/6.0, dur=0.12, amp=0.16, freq=62.0)
    elif am == "shell_ring":
        buf[i0:i1] += storm[i0:i1] * 0.08
        add_tone(t0 + 0.35, 1.8, 1780.0, amp=0.08, fi=0.01, fo=1.6, harmonics=[(1.52, 0.35)])
    elif am == "missile_whoosh":
        buf[i0:i1] += storm[i0:i1] * 0.28 + deep[i0:i1] * 0.15
        add_boom(t0 + 0.4, dur=1.4, amp=0.42, freq=64.0)
    elif am == "cliff_clang":
        # §8.3: 43f (1.8s) hover silence + hollow metallic steel clang at 0.5s -> rock crumble
        add_tone(t0 + 0.50, 1.25, 290.0, amp=0.22, fi=0.005, fo=1.1, harmonics=[(1.73, 0.45), (2.82, 0.22)])
        add_boom(t0 + 2.10, dur=1.8, amp=0.50, freq=42.0)
        buf[int((t0+3.5)*SR):i1] += deep[int((t0+3.5)*SR):i1] * 0.10
    elif am == "bridge_quiet":
        buf[i0:i1] += deep[i0:i1] * 0.12
    elif am == "sea_rush":
        buf[i0:i1] += storm[i0:i1] * 0.22 + deep[i0:i1] * 0.15
    elif am == "gate_seal":
        buf[i0:i1] += storm[i0:i1] * 0.16 * np.linspace(1.0, 0.15, max(1, i1-i0), dtype=np.float32)
        add_boom(t0 + d - 0.9, dur=0.9, amp=0.48, freq=40.0)
    elif am == "corridor":
        buf[i0:i1] += deep[i0:i1] * 0.16
        add_tone(t0, d, 84.0, amp=0.06, fi=0.1, fo=0.1, harmonics=[(2.0, 0.2)])
    elif am == "corridor_eerie":
        buf[i0:i1] += deep[i0:i1] * 0.10
        add_tone(t0, d, 62.0, amp=0.09, fi=0.2, fo=0.2, harmonics=[(1.5, 0.2)])
    elif am == "grenade_tinnitus":
        buf[i0:i1] += deep[i0:i1] * 0.18
        add_boom(t0 + d - 2.0, dur=0.55, amp=0.58, freq=62.0)
        # 36f (1.5s) high tinnitus ring!
        mute_win(t0 + d - 1.65, t1)
        add_tone(t0 + d - 1.65, 1.60, 3550.0, amp=0.065, fi=0.02, fo=0.75)
    elif am == "corridor_fight":
        buf[i0:i1] += deep[i0:i1] * 0.22
        for dt in (0.4, 1.3, 2.6, 4.1):
            if dt < d - 0.5:
                add_boom(t0 + dt, dur=0.45, amp=0.38, freq=68.0)
    elif am == "psychic_hum":
        buf[i0:i1] += deep[i0:i1] * 0.14
        add_tone(t0, d, 54.0, amp=0.14, fi=0.4, fo=0.4, harmonics=[(2.0, 0.3), (3.0, 0.12)])
        add_boom(t0 + d*0.58, dur=1.2, amp=0.45, freq=46.0)
    elif am == "corridor_sad":
        buf[i0:i1] += deep[i0:i1] * 0.10
    elif am == "heartbeat_fast":
        buf[i0:i1] += deep[i0:i1] * 0.12
        add_boom(t0 + 0.15, dur=0.30, amp=0.34, freq=52.0)
        add_boom(t0 + 0.78, dur=0.30, amp=0.38, freq=54.0)
    elif am == "dome_tense":
        add_tone(t0, d, 65.0, amp=0.11, fi=0.3, fo=0.5, harmonics=[(1.5, 0.25)])
    elif am == "fridge_silence":
        # §8.3: 5s refrigeration compressor hum ONLY
        add_tone(t0, d, 118.0, amp=0.085, fi=0.25, fo=0.25, harmonics=[(2.0, 0.22)])
    elif am == "three_heartbeats":
        # 3 slow deep heartbeats under ice-blue close-ups
        for dt in (0.4, 1.9, 3.4):
            add_boom(t0 + dt, dur=0.48, amp=0.42, freq=50.0)
    elif am == "destruct_alarm":
        buf[i0:i1] += deep[i0:i1] * 0.20
        for dt in (0.2, 1.2, 2.2, 3.2):
            add_tone(t0 + dt, 0.35, 680.0, amp=0.09, fi=0.02, fo=0.1)
    elif am == "core_blast":
        add_boom(t0 + 0.05, dur=2.6, amp=0.68, freq=40.0)
        buf[i0:i1] += deep[i0:i1] * 0.24
    elif am == "flood_roar":
        buf[i0:i1] += storm[i0:i1] * 0.30 + deep[i0:i1] * 0.32
        add_boom(t0 + 0.6, dur=2.8, amp=0.58, freq=44.0)
    elif am == "flood_escape":
        buf[i0:i1] += storm[i0:i1] * 0.22 + deep[i0:i1] * 0.24
    elif am == "steam_hiss":
        buf[i0:i1] += storm[i0:i1] * 0.16 + deep[i0:i1] * 0.14
    elif am == "storm_clear":
        env = np.linspace(1.0, 0.25, max(1, i1-i0), dtype=np.float32)
        buf[i0:i1] += storm[i0:i1] * 0.14 * env
    elif am in ("calm_sea", "cello_start", "cello_cont", "cello_gull", "cello_end"):
        buf[i0:i1] += storm[i0:i1] * 0.055
    elif am == "orbit_fade":
        add_tone(t0, d, 62.0, amp=0.09, fi=0.6, fo=1.5, harmonics=[(2.0, 0.28), (3.0, 0.10)])

# Continuous melancholic solo low cello chord across Act VI (A6-02a +2.2s -> A6-05 +2.0s)
if "A6-02a" in tmap and "A6-05" in tmap:
    c0 = tmap["A6-02a"]["start"] + 2.0
    c1 = tmap["A6-05"]["start"] + 2.5
    cd = c1 - c0
    add_tone(c0, cd, 73.42, amp=0.14, fi=2.5, fo=4.5, harmonics=[(2.0, 0.42), (3.0, 0.18), (4.0, 0.08)])
    add_tone(c0 + 2.0, cd - 2.0, 110.0, amp=0.085, fi=3.0, fo=4.5, harmonics=[(2.0, 0.30)])
    add_tone(c0 + 5.0, cd - 7.0, 174.61, amp=0.05, fi=3.5, fo=4.5)

# Guarantee total silence on A6-06 end card!
if "A6-06" in tmap:
    mute_win(tmap["A6-06"]["start"], total_dur)

buf = np.tanh(buf * 1.12) * 0.86
wav_path = f"{TMP}/sound_design_bed.wav"
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((buf * 32767.0).astype(np.int16).tobytes())

# ==================== BUILD CLEAN DIRECTOR HUD + CINEMA SUBTITLES ASS ====================
def ts(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ass_path = f"{ANIM}/FullFilm_6Acts_Cinema_Animatic.ass"
ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: HudLeft,PingFang SC,28,&H00DCE4EE,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0.8,0,1,0,0,7,48,48,48,1
Style: BadgeReal,PingFang SC,24,&H0078E6A0,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0.5,0,1,0,0,9,48,48,50,1
Style: BadgeKF,PingFang SC,24,&H00E8C87A,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0.5,0,1,0,0,9,48,48,50,1
Style: BadgePhys,PingFang SC,24,&H0058B8FF,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0.5,0,1,0,0,9,48,48,50,1
Style: Sub,PingFang SC,36,&H00F4F7FA,&H000000FF,&H000A0E12,&H40000000,0,0,0,0,100,100,1.0,0,1,1.6,0.8,2,100,100,46,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

BADGE_MAP = {
    "REAL": ("BadgeReal", "● 实拍成片已锁"),
    "KF":   ("BadgeKF",   "◆ 0积分关键帧预演"),
    "PHYS": ("BadgePhys", "★ 高难物理 · 后续精模R2V"),
}

with open(ass_path, "w", encoding="utf-8") as f:
    f.write(ass_header)
    for s in timeline:
        if s["kind"] in ("title_card", "end_card"):
            continue
        t0, t1 = s["start"], s["end"]
        hud = f"{s['act']} · {s['id']}  |  {s['title']}"
        f.write(f"Dialogue: 0,{ts(t0)},{ts(t1)},HudLeft,,0,0,0,,{hud}\n")
        if s["badge"] in BADGE_MAP:
            st, txt = BADGE_MAP[s["badge"]]
            f.write(f"Dialogue: 0,{ts(t0)},{ts(t1)},{st},,0,0,0,,{txt}\n")
        for r0, r1, stxt in s["subs"]:
            a0 = t0 + r0
            a1 = min(t1 - 0.04, t0 + r1)
            if a1 > a0 + 0.1:
                f.write(f"Dialogue: 0,{ts(a0)},{ts(a1)},Sub,,0,0,0,,{stxt}\n")

# Save timeline JSON for future Omni video production reference
with open(f"{ANIM}/timeline_54shots.json", "w", encoding="utf-8") as f:
    json.dump({"total_seconds": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)

# ==================== FINAL MUX + ASS BURN + -14 LUFS LOUDNESS ====================
final_mp4 = f"{ANIM}/FullFilm_6Acts_Cinema_Animatic_v5_5m50s.mp4"
print(f"Mixing audio + burning Director HUD & subtitles -> {final_mp4} ...")
subprocess.run(
    f'ffmpeg -y -i "{raw_joined}" -i "{wav_path}" '
    f'-filter_complex "'
    f'[0:v]ass=\'{ass_path}\'[vout];'
    f'[1:a]aresample=48000,aformat=channel_layouts=stereo[abed];'
    f'[0:a][abed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,'
    f'loudnorm=I=-14:TP=-1.5:LRA=11[aout]" '
    f'-map "[vout]" -map "[aout]" '
    f'-c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p '
    f'-c:a aac -ar 48000 -ac 2 -b:a 256k -movflags +faststart "{final_mp4}" -loglevel error',
    shell=True, check=True
)

# Generate 16-frame full-film verification overview sheet
qa_full = f"{ANIM}/qa/QA_FullFilm_16frames.jpg"
subprocess.run(
    f'ffmpeg -y -i "{final_mp4}" '
    f'-vf "fps={16.0/total_dur:.5f},scale=480:-1,drawtext=fontfile=\'{FONT_EN}\':text=\'%{{pts\\:hms}}\':x=10:y=10:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.65,tile=4x4" '
    f'-frames:v 1 -q:v 3 "{qa_full}" -loglevel error',
    shell=True, check=True
)

sz_mb = os.path.getsize(final_mp4) / 1048576.0
print(f"\nDONE! {final_mp4} ({total_dur:.2f}s / {total_dur/60:.2f} min / {sz_mb:.1f} MB)")
print(f"QA Overview: {qa_full}")