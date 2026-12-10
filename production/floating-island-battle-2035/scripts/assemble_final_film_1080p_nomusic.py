#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》FINAL COMPLETE 6-ACT 1080p LIVE-ACTION MASTER ASSEMBLER (NO MUSIC)
- 100% REAL 1080p VIDEO CLIPS across all 6 Acts (ZERO static keyframes!)
- Incorporates EVERY user-approved v5/v6 fix:
  * L02a_v6 (6-leg Iron Fortress barrels aiming right + Kodiak Zeus)
  * L02b_v6 (exact 6-leg cathedral tunnel)
  * L07_v5  (olive-steel SAAV4 + blue-white God's Breath plasma beam + 14f light-before-sound silence)
  * A2-01_v6 (armed marines + twin deck autocannon)
  * A2-01b  (NEW Giga-Fortress Sea->Sky 70-deg mechanical folding transformation)
  * A2-06a + A2-06b (2-shot split: armed M4 marines + hyper-detailed Kodiak Zeus cloud-waterfalls)
  * A2-07b  (exact 3-barrel SAAV4 + blue-white beam, zero Godzilla)
  * A2-08 Retake (true 45-deg capsizing into foaming waves)
  * A3-04/05/08a/10, A4-01..11, A5-01..05, A6-01..05 (seamless FLF orbital loop to L01)
- Audio: STRICTLY NO BACKGROUND MUSIC (raw diegetic ambient/weather/mechanical/gunfire/explosion SFX + Act I dialogue only), normalized to -14 LUFS for post-production scoring & dubbing.
- Outputs:
  1) final_film_v5/FullFilm_6Acts_1080p_CleanMaster_NoMusic.mp4  (clean 2.39:1 master, NO subtitles/HUD)
  2) final_film_v5/FullFilm_6Acts_1080p_SubtitledReview_NoMusic.mp4 (2.39:1 review cut w/ PingFang SC subtitles)
  3) final_film_v5/FullFilm_6Acts_Subtitles.srt + shot_manifest.json + qa/QA_FinalFilm_16frames.jpg
"""
import concurrent.futures
import json
import os
import subprocess
import sys

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
FLOW = "/Users/kelovp/flow-mcp-out"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"
PB   = f"{ROOT}/clips/planB_locked"

OUT_DIR = f"{ROOT}/final_film_v5"
TMP     = f"{OUT_DIR}/_build_tmp"
QA      = f"{OUT_DIR}/qa"
os.makedirs(TMP, exist_ok=True)
os.makedirs(QA, exist_ok=True)

FPS = 24
FONT_CN = "/System/Library/Fonts/PingFang.ttc"
FONT_EN = "/System/Library/Fonts/Helvetica.ttc"

A1_3  = f"{FLOW}/V5_VID_Act1_3Fix"
FIX3  = f"{FLOW}/V5_VID_Fix3_L02_A201"
FIX2Z = f"{FLOW}/V5_VID_Fix2_ZeusSplit"
A2    = f"{FLOW}/V5_VID_Act2_16Shots"
A208R = f"{FLOW}/V5_VID_Act2_A208_Retake"
A3    = f"{FLOW}/V5_VID_Act3_10Shots"
A4    = f"{FLOW}/V5_VID_Act4_12Shots"
A4F2  = f"{FLOW}/V5_VID_Act4_Final2"
A56   = f"{FLOW}/V5_VID_Act5_Act6_13Shots"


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


# Each segment:
# dict(id, act, title, kind, src=..., ss=0.0, dur=None, af_extra="", subs=[(s0,s1,txt), ...])
SEGMENTS = [
    # ==================== ACT I ====================
    dict(id="CARD1", act="ACT I", title="第一幕 · 天眼落雾", subtitle="ACT I  |  SKY EYE INTO THE FOG", kind="title_card", dur=1.8),
    dict(id="A1-01", act="ACT I", title="L01 轨道算力卫星俯冲气旋", kind="video", src=f"{LT}/L01_space_to_cyclone_10s.mp4", ss=0.0, dur=9.8,
         subs=[(0.8, 5.5, "【2035 · 太平洋无名气旋】苏联轨控卫星激光锁死台风眼")]),
    dict(id="A1-02", act="ACT I", title="L02a 破云掠宙斯Kodiak→T0双列舰队(朝右6足)", kind="video", src=f"{FIX3}/scene-01.mp4",
         subs=[(0.3, 5.5, "盟北（280m航母+驱逐舰）· 苏南（无畏舰+155m六足钢铁堡垒）")]),
    dict(id="A1-03", act="ACT I", title="L02b 穿钢铁堡垒6足拱门→驱逐舰与雾墙", kind="video", src=f"{FIX3}/scene-02.mp4",
         subs=[(0.3, 4.5, "穿过 155m 钢铁堡垒六足瀑布拱门，1500m 死寂雾墙横亘前方")]),
    dict(id="A1-04", act="ACT I", title="L03A 苏军舰桥·莫罗佐夫（俄语）", kind="video", src=f"{LT}/L03A_morozov_russian_6s.mp4", ss=0.0, dur=6.0, af_extra="volume=1.18",
         subs=[(0.55, 5.75, "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！")]),
    dict(id="A1-05", act="ACT I", title="L03B 盟军舰桥·卡特（英语）", kind="video", src=f"{LT}/L03B_carter_english_10s.mp4", ss=0.0, dur=10.0, af_extra="volume=1.18",
         subs=[(2.80, 6.30, "卡特：不行，莫罗佐夫，雷达全盲。"),
               (6.35, 9.85, "卡特：全舰压速，派一架侦察机进雾。")]),
    dict(id="A1-06", act="ACT I", title="L04 280m航母暴雨弹射飓风战机", kind="video", src=f"{V3}/L04_carrier_catapult_9s.mp4", ss=0.0, dur=9.0,
         subs=[(0.5, 4.8, "280m 盟军航母暴雨甲板弹射「猎鹰一号」"),
               (5.2, 8.6, "尾焰缩成 1500m 雾墙前一颗火星，彻底被白雾吞没")]),
    dict(id="A1-07", act="ACT I", title="L05 座舱盲飞→240m海形要塞现身", kind="video", src=f"{V3}/L05_cockpit_giga_10s.mp4", ss=0.0, dur=9.62, af_extra="volume=1.18",
         subs=[(0.15, 4.55, "猎鹰一号：已进入雾墙，能见度零，屏幕干净。"),
               (7.80, 9.55, "猎鹰一号：等等，那他妈是——")]),
    dict(id="A1-07S", act="ACT I", title="6帧无线电静电断切", kind="static6f", dur=0.25),
    dict(id="A1-08a", act="ACT I", title="L06 盟军舰桥失联→一级战备", kind="video", src=f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4", ss=0.0, dur=9.25, af_extra="volume=1.18",
         subs=[(0.50, 4.10, "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！"),
               (6.60, 7.75, "卡特：太安静了……"),
               (8.20, 9.20, "卡特：全体一级战备——")]),
    dict(id="A1-08b", act="ACT I", title="X1 甲板水兵直面雾墙暴亮遮眼", kind="video", src=f"{V3}/X1_sailor_glare_3s.mp4", ss=0.15, dur=2.55,
         subs=[(0.2, 2.4, "雾墙内瞬间暴亮成白昼，甲板水兵本能抬手遮眼")]),
    dict(id="A1-09", act="ACT I", title="L07 蓝白死光劈中钢铁堡垒（14f光先于声）", kind="video", src=f"{A1_3}/scene-03.mp4",
         af_extra="volume=enable='between(t,0,0.58)':volume=0",
         subs=[(0.2, 2.4, "【光先于声 · 14 帧彻底静音】"),
               (2.6, 7.5, "蓝白电浆死光撕裂雾墙劈中 155m 六足钢铁堡垒，百米火柱与延迟音爆拍镜")]),

    # ==================== ACT II ====================
    dict(id="CARD2", act="ACT II", title="第二幕 · 立体炼狱与骤然背叛", subtitle="ACT II  |  3D INFERNO & SUDDEN BETRAYAL", kind="title_card", dur=1.8),
    dict(id="A2-01", act="ACT II", title="S15+X2 持枪陆战队员直面雾墙撕碎·海形要塞总齐射", kind="video", src=f"{FIX3}/scene-03.mp4",
         subs=[(0.3, 5.7, "雾墙被撕碎：240m 海形超级要塞与升阳舰队全显，漫天火箭跨海总齐射")]),
    dict(id="A2-01b", act="ACT II", title="★新增·超级要塞海→空70°机械折瓣变形", kind="video", src=f"{A2}/scene-02.mp4",
         subs=[(0.2, 5.7, "240m 海形要塞喷射蓝白尾焰破海升空，五片巨型钢瓣 70° 机械折拢为武士兜空形态")]),
    dict(id="A2-02a", act="ACT II", title="S16 无畏舰三发V4起竖怒射", kind="video", src=f"{A2}/scene-03.mp4",
         subs=[(0.2, 3.7, "莫罗佐夫（画外）：无畏舰满弦齐射！撕碎它们！")]),
    dict(id="A2-02b", act="ACT II", title="S17 V4贴海5m穿黑烟直扑薙刀", kind="video", src=f"{A2}/scene-04.mp4",
         subs=[(0.2, 3.7, "V4 导弹贴海 5m 穿过高炮黑烟墙直扑升阳薙刀巡洋舰")]),
    dict(id="A2-03", act="ACT II", title="S19+S20 水下30m阿库拉vs海翼鱼雷对轰", kind="video", src=f"{A2}/scene-05.mp4",
         subs=[(0.3, 5.7, "水下 30m：62m 阿库拉超空泡鱼雷迎面撞上三架升阳海翼扇面鱼雷")]),
    dict(id="A2-04", act="ACT II", title="S21 200mm长焦·80m水柱顶断薙刀舰艏", kind="video", src=f"{A2}/scene-06.mp4",
         subs=[(0.2, 4.7, "200mm 长焦：80m 沸腾水柱将薙刀舰艏凌空顶断")]),
    dict(id="A2-05a", act="ACT II", title="S22 米格-31穿云扑杀", kind="video", src=f"{A2}/scene-07.mp4",
         subs=[(0.2, 3.7, "米格-31 编队撕裂风暴云层俯冲扑杀")]),
    dict(id="A2-05b", act="ACT II", title="S23+S24 实拍锁定·双杀三杀→吐息一秒汽化", kind="video", src=f"{PB}/S23_24_MiG_Vaporize_Locked.mp4", ss=0.0, dur=10.7,
         subs=[(0.3, 4.8, "米格编队双杀、三杀刚刚得手——"),
               (5.2, 10.4, "停顿一口气，20m 粗死光横扫将整架米格一秒汽化，只留空荡暴雨天")]),
    dict(id="A2-06a", act="ACT II", title="X3 持枪陆战队员惊觉停雨仰头", kind="video", src=f"{FIX2Z}/scene-01.mp4",
         subs=[(0.2, 2.8, "头顶暴雨骤然停歇，巨影笼罩整艘驱逐舰甲板，陆战队员骇然仰头")]),
    dict(id="A2-06b", act="ACT II", title="S25 195m高细节宙斯Kodiak压云齐射", kind="video", src=f"{FIX2Z}/scene-02.mp4",
         subs=[(0.2, 5.7, "195m 宙斯 Kodiak 巨舰裹挟滚滚云瀑压出风暴云，两舷蓝白火箭满弦齐射")]),
    dict(id="A2-07a", act="ACT II", title="S26 救生艇仰拍·六足钢铁堡垒三炮齐发", kind="video", src=f"{A2}/scene-09.mp4",
         subs=[(0.2, 3.7, "155m 六足钢铁堡垒巨腿稳姿，三联主炮与顶置火箭轰鸣还击")]),
    dict(id="A2-07b", act="ACT II", title="S27 空形机械武士头蓝白死光斜劈钢铁堡垒", kind="video", src=f"{A2}/scene-10.mp4",
         subs=[(0.2, 3.7, "云底空形机械武士头「神之吐息」蓝白电浆死光斜劈炸穿钢铁堡垒顶甲")]),
    dict(id="A2-08", act="ACT II", title="S28+X4 四万吨钢铁堡垒极慢倾覆沉海", kind="video", src=f"{A208R}/scene-01.mp4",
         subs=[(0.3, 5.7, "135mm 长焦：4 万吨钢铁堡垒极慢倾覆，三联巨炮扎入怒海，瀑布从巨腿倾泻而下")]),
    dict(id="A2-09", act="ACT II", title="S29+S30【48f炮火全寂】零号撤离死令", kind="video", src=f"{A2}/scene-12.mp4",
         af_extra="volume=enable='between(t,0,1.6)':volume=0.05",
         subs=[(0.2, 3.6, "通讯官递上总部零号密令：立即脱离战场，保全力量。"),
               (3.8, 7.6, "卡特（压抑）：……左满舵。全舰队，撤离。")]),
    dict(id="A2-10", act="ACT II", title="S31 盟军三驱逐舰左满舵甩尾北撤·宙斯退云", kind="video", src=f"{A2}/scene-13.mp4",
         subs=[(0.3, 5.7, "三艘盟军驱逐舰左满舵外倾 20° 拉出三道平行白弧，宙斯停火退入云层")]),
    dict(id="A2-11", act="ACT II", title="S32 莫罗佐夫视线反转砸台怒吼", kind="video", src=f"{A2}/scene-14.mp4",
         subs=[(0.2, 4.7, "莫罗佐夫（额头带血砸台）：叛徒！！全舰调转炮口——无差别开火！")]),
    dict(id="A2-12", act="ACT II", title="S33+S34 探照灯锁死盟舰·V4直插纵深", kind="video", src=f"{A2}/scene-15.mp4",
         subs=[(0.3, 5.7, "无畏舰探照灯死死咬住撤离盟舰，前景 V4 火箭直插纵深爆出红焰")]),
    dict(id="A2-13", act="ACT II", title="S35+S36 2000m俯拍三色混战全图", kind="video", src=f"{A2}/scene-16.mp4",
         subs=[(0.2, 4.7, "2000m 高空垂直俯拍：红、蓝、金三色弹道彻底绞杀，盟友顷刻沦为三方死敌")]),

    # ==================== ACT III ====================
    dict(id="CARD3", act="ACT III", title="第三幕 · 铁壁惊雷", subtitle="ACT III  |  THUNDER AGAINST THE IRON CLIFF", kind="title_card", dur=1.8),
    dict(id="A3-01", act="ACT III", title="S37 水翼艇绿激光贴身对射薙刀·受损宙斯冒黑烟", kind="video", src=f"{A3}/scene-01.mp4",
         subs=[(0.2, 4.7, "1.5m 水线乱战：盟军水翼艇贴身对射薙刀，头顶受损宙斯单引擎冒黑烟")]),
    dict(id="A3-02", act="ACT III", title="S38A+S38B 实拍锁定·袋狸泼油→死寂滴油→油火炼狱", kind="video", src=f"{PB}/S38_OilSpill_Ignite_Locked.mp4", ss=0.0, dur=10.5,
         subs=[(0.3, 4.0, "袋狸轰炸机泼洒重油铺满战海——"),
               (4.2, 6.2, "死寂一瞬，仅剩滴油落海声"),
               (6.4, 10.2, "一发曳光弹点燃 150m 油火炼狱吞没战舰！")]),
    dict(id="A3-03", act="ACT III", title="S39 四旋翼开拓者吊运60吨天启坦克掠顶", kind="video", src=f"{A3}/scene-02.mp4",
         subs=[(0.2, 4.7, "40m 下洗白色水环拍镜，32m 开拓者吊运 60 吨天启坦克轰鸣掠顶")]),
    dict(id="A3-04", act="ACT III", title="S40+S41 天启半空双炮下俯齐射轰穿薙刀", kind="video", src=f"{A3}/scene-03.mp4",
         subs=[(0.2, 5.7, "绷紧钢缆中天启双炮半空下俯齐射后坐摆动，下方薙刀巡洋舰甲板瞬间被轰穿")]),
    dict(id="A3-05", act="ACT III", title="S41B 120fps烧蓝125mm黄铜弹壳慢旋坠海", kind="video", src=f"{A3}/scene-04.mp4",
         subs=[(0.2, 3.7, "120fps 微距：滚烫烧蓝的 125mm 黄铜弹壳清鸣坠海，远海亮起升阳反击火箭焰")]),
    dict(id="A3-06", act="ACT III", title="S42+S43-1 热诱弹偏转火箭擦舰轰击孤礁", kind="video", src=f"{A3}/scene-05.mp4",
         subs=[(0.2, 4.7, "升阳重型火箭被热诱弹偏转，擦过无畏舰桥翼台失控轰向 600m 黑色玄武岩壁")]),
    dict(id="A3-07", act="ACT III", title="S43-2+S44 岩壳剥落露出90m幽蓝钢门", kind="video", src=f"{A3}/scene-06.mp4",
         subs=[(0.2, 6.7, "玄武岩外壳如蛋壳剥落，露出 90m×60m 铆钉钢门与全片第一抹幽蓝")]),
    dict(id="A3-08a", act="ACT III", title="S45 神崎凛（正典战装）舰桥下令登岛", kind="video", src=f"{A3}/scene-07.mp4",
         subs=[(0.2, 3.7, "神崎凛（日语）：那根本不是荒礁……百合子，准备强行登岛！")]),
    dict(id="A3-08b", act="ACT III", title="S46+S47 莫罗佐夫冷笑派娜塔莎 / 卡特急令谭雅", kind="video", src=f"{A3}/scene-08.mp4",
         subs=[(0.2, 3.7, "莫罗佐夫（冷笑）：娜塔莎，抢在所有人之前。 / 卡特（画外）：谭雅，登岛！")]),
    dict(id="A3-09", act="ACT III", title="S48 800m斜俯·三路突击艇包抄600m孤礁", kind="video", src=f"{A3}/scene-09.mp4",
         subs=[(0.2, 4.7, "800m 高空斜俯：三道雪白航迹自三路同步包抄幽蓝巨门")]),
    dict(id="A3-10", act="ACT III", title="S49 巨型暗坞钢门落锁隔绝燃烧海战", kind="video", src=f"{A3}/scene-10.mp4",
         subs=[(0.2, 4.7, "中央暗坞巨门轰然落锁，门外燃烧海战缩成一条细缝后化作沉闷隔墙低频")]),

    # ==================== ACT IV ====================
    dict(id="CARD4", act="ACT IV", title="第四幕 · 钢礁暗战", subtitle="ACT IV  |  SHADOW WAR INSIDE THE STEEL REEF", kind="title_card", dur=1.8),
    dict(id="A4-01a", act="ACT IV", title="S50 红警灯窄廊·谭雅、军犬与维和盾兵潜入", kind="video", src=f"{A4}/scene-01.mp4",
         subs=[(0.1, 3.7, "东区红警灯 3.2m 窄廊：谭雅、军犬与维和盾兵无声向纵深推进")]),
    dict(id="A4-01b", act="ACT IV", title="S51 钠黄蒸汽廊·娜塔莎与三台4足恐怖机器人", kind="video", src=f"{A4}/scene-02.mp4",
         subs=[(0.1, 3.7, "南区钠黄蒸汽廊：炸飞的防爆门后，娜塔莎与三台 4 足恐怖机器人疾掠而入")]),
    dict(id="A4-01c", act="ACT IV", title="S52 青蓝机房廊·战装百合子走过顶灯逐灭", kind="video", src=f"{A4}/scene-03.mp4",
         subs=[(0.1, 3.7, "西区青蓝服务器廊：百合子迎镜稳步走来，零魔光，身后顶灯逐盏熄灭")]),
    dict(id="A4-02", act="ACT IV", title="S53+S54 十字通道交火·爆闪耳鸣", kind="video", src=f"{FLOW}/V5_VID_Act4_A402_Macro/scene-01.mp4",
         subs=[(0.2, 3.0, "红黄十字通道遭遇战：震撼弹滚停战靴边——"),
               (3.2, 5.7, "爆白冲击波过后，世界只剩尖锐耳鸣")]),
    dict(id="A4-03", act="ACT IV", title="S55+S56 4足恐怖机器人扑盾·警犬声波·滑铲点杀", kind="video", src=f"{A4F2}/scene-02.mp4",
         subs=[(0.2, 6.6, "4 足恐怖机器人扑锁防暴盾磨出火星→警犬声波震水环僵敌→滑铲双枪点杀")]),
    dict(id="A4-04", act="ACT IV", title="S57+S58 娜塔莎冷静拉栓·2.6m装甲战熊破玻璃", kind="video", src=f"{A4}/scene-06.mp4",
         subs=[(0.2, 5.7, "娜塔莎冷静拉栓抛壳连杀；防爆玻璃炸裂，2.6m 装甲战熊在白烟中狂暴碾压")]),
    dict(id="A4-05", act="ACT IV", title="S59+S60 百合子零光效热浪反弹手雷", kind="video", src=f"{A4}/scene-07.mp4",
         subs=[(0.2, 5.7, "零光效，唯有空气热浪扭曲将手雷凌空反弹轰塌钢壁，百合子鼻端渗出一缕鲜血")]),
    dict(id="A4-06", act="ACT IV", title="S61+S62【反战微针#2】灰泥年轻士兵靠墙垂头", kind="video", src=f"{A4}/scene-08.mp4",
         subs=[(0.3, 5.7, "灰泥遮面、分不清阵营的年轻士兵靠墙垂头；前景战靴踏水疾奔，无人驻足")]),
    dict(id="A4-07a", act="ACT IV", title="S63 三路逼近气闸门快切（苏）", kind="video", src=f"{A4}/scene-02.mp4", ss=2.3, dur=1.4,
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-07b", act="ACT IV", title="S63 三路逼近气闸门快切（升阳）", kind="video", src=f"{A4}/scene-03.mp4", ss=2.3, dur=1.4,
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-07c", act="ACT IV", title="S63 三路逼近气闸门快切（盟）", kind="video", src=f"{A4}/scene-01.mp4", ss=2.3, dur=1.4,
         subs=[(0.0, 1.4, "三路死士同步逼近核心实验室环形气闸门——")]),
    dict(id="A4-08", act="ACT IV", title="S64【全幕唯一全景】40m圆形穹顶三向死锁", kind="video", src=f"{A4}/scene-09.mp4",
         subs=[(0.2, 5.7, "40m×18m 环形穹顶三门齐爆，三队残兵红激光死锁死亡三角，中央白大褂纹丝不动")]),
    dict(id="A4-09", act="ACT IV", title="S65+S66 制冷机寂静·空椅与霜面儿童小手印", kind="video", src=f"{A4}/scene-10.mp4",
         subs=[(0.3, 6.7, "隔离玻璃后仅有制冷机低鸣：空荡神经接口椅，与低温舱霜面上一个小小的体温手印")]),
    dict(id="A4-10", act="ACT IV", title="S67 同一冰蓝光下三张战损脸", kind="video", src=f"{A4}/scene-11.mp4",
         subs=[(0.2, 4.7, "同一冰蓝光下，谭雅垂枪嫌恶、娜塔莎失色、百合子瞳孔微颤")]),
    dict(id="A4-11", act="ACT IV", title="S68+S69 三方扑抢样本·总科学家启动自毁迎光", kind="video", src=f"{A4}/scene-12.mp4",
         subs=[(0.2, 4.7, "三方技术兵本能扑抢样本箱与低温箱；控制台红转爆白，总科学家抬头迎向死光")]),

    # ==================== ACT V ====================
    dict(id="CARD5", act="ACT V", title="第五幕 · 深海吞噬", subtitle="ACT V  |  SWALLOWED BY THE DEEP", kind="title_card", dur=1.8),
    dict(id="A5-01", act="ACT V", title="S70+S71 核心爆白·冲击波无差别掀翻三方士兵", kind="video", src=f"{A56}/scene-01.mp4",
         subs=[(0.2, 5.7, "48fps 慢镜：核心爆白吞没白大褂剪影，冲击波无差别掀翻三方士兵")]),
    dict(id="A5-02", act="ACT V", title="S72+S73 18m穹顶崩裂·黑色海水墙倒灌灭火", kind="video", src=f"{A56}/scene-02.mp4",
         subs=[(0.2, 6.7, "18m 穹顶肋梁崩裂，七个大气压的黑色深海巨墙轰然倒灌，瞬间扑灭一切火光")]),
    dict(id="A5-03a", act="ACT V", title="S74+S75 齐腰黑水撤离·娜塔莎拖伤员拎箱不举枪", kind="video", src=f"{A56}/scene-03.mp4",
         subs=[(0.2, 4.7, "全员反向狼狈撤离：齐腰黑水中娜塔莎拖起伤员、拎紧样本箱，步枪背在身后再未举起")]),
    dict(id="A5-03b", act="ACT V", title="S76 谭雅护军犬低温箱跃入潜艇封死舱门", kind="video", src=f"{A56}/scene-04.mp4",
         subs=[(0.2, 4.7, "谭雅死护军犬与低温箱跃入撤离艇，维和兵拼力拧死潜艇舱门，黑水瞬间吞没暗坞")]),
    dict(id="A5-04", act="ACT V", title="S77 黎明前600m孤礁半塌·300m白蒸汽冲天", kind="video", src=f"{A56}/scene-05.mp4",
         subs=[(0.2, 4.7, "黎明前深蓝微光：600m 孤礁半塌露焦黑钢肋，300m 白蒸汽柱直冲云霄")]),
    dict(id="A5-05", act="ACT V", title="S78 暴雨骤歇·金蓝阳光撕开乌云", kind="video", src=f"{A56}/scene-06.mp4",
         subs=[(0.2, 4.7, "暴雨戛然而止，数公里宽的金蓝阳光撕裂乌云，明暗分界线缓缓扫过漂浮残骸")]),

    # ==================== ACT VI ====================
    dict(id="CARD6", act="ACT VI", title="第六幕 · 晴日坟场", subtitle="ACT VI  |  SUNLIT GRAVEYARD", kind="title_card", dur=1.8),
    dict(id="A6-01", act="ACT VI", title="S79 暴晴蔚蓝海面滑入焦黑残骸与彩虹油膜", kind="video", src=f"{A56}/scene-07.mp4",
         subs=[(0.2, 4.7, "暴晴高饱和蔚蓝海面极美——随后焦黑翻转舰壳与大片彩虹油膜无尽滑入画面")]),
    dict(id="A6-02a", act="ACT VI", title="S80 苏军退场·莫罗佐夫与娜塔莎回望空海", kind="video", src=f"{A56}/scene-08.mp4",
         subs=[(0.3, 5.7, "残破无畏舰向左缓退，莫罗佐夫与娜塔莎靠栏望着样品箱与空荡晴海")]),
    dict(id="A6-02b", act="ACT VI", title="S81 盟军退场·卡特凝视融水低温箱与谭雅抱狗", kind="video", src=f"{A56}/scene-09.mp4",
         subs=[(0.3, 5.7, "蛛网碎裂的舰桥玻璃后，卡特凝视融水滴落的低温箱；舱尾谭雅静静抱着湿透的军犬")]),
    dict(id="A6-02c", act="ACT VI", title="S82 升阳退场·神崎凛与百合子守着焦黑数据块", kind="video", src=f"{A56}/scene-10.mp4",
         subs=[(0.3, 5.7, "弹孔累累的薙刀舰向右缓退，神崎凛靠在焦黑舱壁旁，百合子望着空海，脚边是烧毁的模块")]),
    dict(id="A6-03", act="ACT VI", title="S83+X6 空钢盔起伏·白色海鸥落在巨型焦黑炮管", kind="video", src=f"{A56}/scene-11.mp4",
         subs=[(0.3, 5.7, "空钢盔在晴朗碎浪间沉浮，一只白色海鸥轻轻落在斜插海面的巨型焦黑炮管口")]),
    dict(id="A6-04", act="ACT VI", title="S84 3000m垂直俯拍·孤礁黑点与三条远去白尾迹", kind="video", src=f"{A56}/scene-12.mp4",
         subs=[(0.3, 6.7, "垂直拉升至 3000m：600m 孤礁缩成蓝海黑点，三条微弱白尾迹朝三个方向彻底散去")]),
    dict(id="A6-05", act="ACT VI", title="S85 物理闭环·实拍垂直升空重返L01轨道卫星", kind="video", src=f"{A56}/scene-13.mp4",
         subs=[(0.3, 5.7, "继续拉升至地球弧线，天空转黑——无缝回归开场 L01 同一轨道卫星视角")]),
    dict(id="A6-06", act="ACT VI", title="S86 彻底静音落版", kind="end_card", dur=4.5),
]


def esc_dt(s: str) -> str:
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def render_seg(idx_seg):
    idx, seg = idx_seg
    sid = seg["id"]
    kind = seg["kind"]
    out = f"{TMP}/{idx:02d}_{sid}.mp4"
    # 2.39:1 Cinemascope matte: top 138px & bottom 138px black bars over 1920x1080
    matte = "drawbox=x=0:y=0:w=1920:h=138:color=black:t=fill,drawbox=x=0:y=942:w=1920:h=138:color=black:t=fill"

    if kind == "title_card":
        dur = seg["dur"]
        t1 = esc_dt(seg["title"])
        t2 = esc_dt(seg.get("subtitle", ""))
        vf = (
            f"drawtext=fontfile='{FONT_CN}':text='{t1}':fontcolor=0xF0F4FA:fontsize=56:x=(w-text_w)/2:y=465,"
            f"drawtext=fontfile='{FONT_EN}':text='{t2}':fontcolor=0x8899AA:fontsize=24:x=(w-text_w)/2:y=550,"
            f"fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35:.2f}:d=0.35"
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

    # Real 1080p video segment
    src = seg["src"]
    if not os.path.exists(src):
        raise FileNotFoundError(f"Missing clip for {sid}: {src}")
    ss = float(seg.get("ss", 0.0))
    raw_d = probe_dur(src)
    dur = float(seg.get("dur")) if seg.get("dur") is not None else max(0.5, raw_d - ss)
    vf = f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps={FPS},setsar=1,{matte}"

    if has_audio(src):
        af_parts = [
            "aresample=48000",
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur-0.06):.3f}:d=0.06"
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
    print(f"Rendering {len(SEGMENTS)} real-video segments in parallel (6 workers)...")
    results = [None] * len(SEGMENTS)
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for idx, sid, out, dur in ex.map(render_seg, enumerate(SEGMENTS)):
            results[idx] = (sid, out, dur)
            print(f"  [{idx:02d}/{len(SEGMENTS)-1:02d}] {sid:<7s} -> {dur:5.2f}s")

    concat_txt = f"{TMP}/concat_list.txt"
    with open(concat_txt, "w") as f:
        for _, out, _ in results:
            f.write(f"file '{out}'\n")

    # Build timeline manifest + SRT + ASS subtitles
    timeline = []
    srt_lines = []
    ass_events = []
    cur = 0.0
    sub_idx = 1
    for seg, (sid, out, dur) in zip(SEGMENTS, results):
        timeline.append({"id": sid, "act": seg["act"], "title": seg["title"], "start": round(cur, 3), "end": round(cur + dur, 3), "dur": round(dur, 3), "src": seg.get("src", seg["kind"])})
        for s0, s1, txt in seg.get("subs", []):
            a0 = cur + min(s0, dur - 0.1)
            a1 = cur + min(s1, dur - 0.05)
            if a1 > a0 + 0.1:
                srt_lines.append(f"{sub_idx}\n{fmt_srt_time(a0)} --> {fmt_srt_time(a1)}\n{txt}\n")
                ass_events.append(f"Dialogue: 0,{fmt_ass_time(a0)},{fmt_ass_time(a1)},Default,,0,0,0,,{txt}")
                sub_idx += 1
        cur += dur

    total_dur = cur
    with open(f"{OUT_DIR}/shot_manifest.json", "w") as f:
        json.dump({"total_duration_sec": round(total_dur, 2), "segments": timeline}, f, ensure_ascii=False, indent=2)
    srt_path = f"{OUT_DIR}/FullFilm_6Acts_Subtitles.srt"
    with open(srt_path, "w") as f:
        f.write("\n".join(srt_lines))

    ass_path = f"{OUT_DIR}/FullFilm_6Acts_Subtitles.ass"
    ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,PingFang SC,36,&H00F2F6FA,&H000000FF,&H00080C10,&H64000000,0,0,0,0,100,100,1,0,1,2.2,1.2,2,80,80,46,1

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

    # 1. Clean 1080p Master (NO subtitles, NO HUD, NO music — -14 LUFS pure diegetic SFX/ambient/Act1 dialogue)
    clean_master = f"{OUT_DIR}/FullFilm_6Acts_1080p_CleanMaster_NoMusic.mp4"
    print(f"Mastering Clean 1080p No-Music Master -> {clean_master} ...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", raw_concat,
        "-c:v", "copy",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
        "-movflags", "+faststart", clean_master
    ], check=True)

    # 2. Subtitled 1080p Review Cut (same clean audio, burned-in PingFang SC subtitles in bottom 2.39:1 matte)
    sub_master = f"{OUT_DIR}/FullFilm_6Acts_1080p_SubtitledReview_NoMusic.mp4"
    print(f"Burning Subtitled Review Cut -> {sub_master} ...")
    esc_ass = ass_path.replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", clean_master,
        "-vf", f"ass='{esc_ass}'",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", sub_master
    ], check=True)

    # 3. 16-frame Full-Film QA overview board
    qa_out = f"{QA}/QA_FinalFilm_16frames.jpg"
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

    sz1 = os.path.getsize(clean_master) / (1024 * 1024)
    sz2 = os.path.getsize(sub_master) / (1024 * 1024)
    print(f"\nDONE! Clean Master: {clean_master} ({total_dur:.2f}s / {sz1:.1f} MB)")
    print(f"DONE! Subtitled Cut: {sub_master} ({total_dur:.2f}s / {sz2:.1f} MB)")
    print(f"QA Board: {qa_out}")


if __name__ == "__main__":
    main()
