#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Author v2.3 prompt/notes/provenance drafts only. Never promote or submit."""
import copy,json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1];B=R/'production/intro-cg-v2';P=B/'project';A=P/'versions/v2.2-before-ra3-provenance-v2.3-20261030';D=B/'delivery/oiioii-handoff/v2.3'
def read(p,default=None):return json.loads(p.read_text()) if p.exists() else default
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
base=read(A/'seedance-shot-prompts.json');draft=copy.deepcopy(base);inventory={a['id']:a for a in read(A/'asset-breakdown.json')['assets']};plan={a['id']:a for a in read(P/'asset-detail-plan-v2.3.json')['assets']};reviews={a['id']:a for a in read(D/'review.json',{'entries':[]})['entries']};ledger={a['id']:a for a in read(D/'generations-v2.3.json',{'entries':[]})['entries']}
changes={9:['P_INFANTRY','R_ARCHER','D23_IMPERIAL_WARRIOR','R_TANKBUSTER'],16:['D23_FLEET_START','U_IRON_SEA','U_ZEUS','D23_ASSAULT_DESTROYER','D23_DREADNOUGHT'],17:['D23_AMBUSH_START','U_GIGA_AIR','U_IRON_SEA','D23_DREADNOUGHT'],18:['D23_TURN_START','D23_ASSAULT_DESTROYER'],19:['D23_LAUNCH_START','D23_DREADNOUGHT'],21:['D23_CROSSFIRE_START','D23_DREADNOUGHT','D23_ASSAULT_DESTROYER','U_GIGA_AIR','S_REEF'],22:['D23_EVAC_START','D23_DATA_CASE'],23:['D23_LANDING_START','D23_CONSCRIPT','D23_IMPERIAL_WARRIOR'],24:['D23_LAB_ENTRY','D23_CONSCRIPT'],25:['D23_GLOVE_DETAIL'],26:['D23_PLATFORM_START','D23_FUTURE_TANK','D23_ENGINEER'],27:['D23_HAND_START','D23_TEST_SUBJECT','D23_ENGINEER']}
roles={'BG_ORBIT':'仅卫星外壳与热控材料','BG_DEEPSEA':'仅密封舱、换热格栅材料','BG_NANOFAB':'仅白红制程机械材料','U_IRON_SEA':'仅钢铁堡垒低伏海形身份','U_ZEUS':'仅宙斯空舰双叉舰首与蓝核心','U_GIGA_SEA':'仅超级要塞海形中央塔楼及多向舷体','U_GIGA_AIR':'仅超级要塞无躯干鬼头空形','X_ROTOR_IDENTITY_R2':'仅原CG单中央旋翼小机轮廓','R_KING':'仅拳臂鬼王结构','P_LAND':'仅后排重装队列结构','R_RONIN':'仅持刀浪人结构','R_TSUNAMI':'仅单炮履带海啸结构','R_ARCHER':'仅弓箭少女外观','R_WARRIOR':'仅帝国武士外观','R_TANKBUSTER':'仅坦克杀手外观','U_CRIMSON':'仅已确认赤鳍前身外观','R_RAZOR':'仅参考巡洋舰轮廓','R_SEAWING':'仅海翼水中形态','U_COLD':'仅已确认寒棱前身外观','S_REEF':'仅岩层与露钢壁材质','D23_ASSAULT_DESTROYER':'仅突击驱逐舰船体、两侧履带及原炮塔身份','D23_DREADNOUGHT':'仅无畏级舰体及三座导弹发射架身份','D23_CONSCRIPT':'仅征召兵毛皮帽、红大衣、皮带和黑手套','D23_IMPERIAL_WARRIOR':'仅帝国武士露面头盔、胸甲、卡其布衣及裹腿','D23_ENGINEER':'仅盟军工程师服装和工具，人物只在背景','D23_FUTURE_TANK':'仅未来坦克原作底盘与上部结构','D23_TEST_SUBJECT':'仅征召兵衍生红袖口及成年裸手身份','D23_DATA_CASE':'仅封闭数据箱形状与把手','C_HAMMER':'仅铁锤原图同一脸、制服与装备','C_BASTION':'仅卡特原图同一脸、制服与装备','C_GHOST':'仅凛原图同一脸、制服与装备'}
constraints={3:['蓝色太阳能板已展开且不动，只展开深色散热翼'],4:['计算舱始终密封，流动仅在格栅外，不出现漏水或气泡爆炸'],5:['芯片始终水平对准水平插座，夹爪不穿透'],7:['浮岛有海面基座与水线','海形中央塔楼与空形鬼头各自独立，旋翼机不变喷气机'],8:['近足先悬空再落地一次，支撑足不滑动','拳臂鬼王不变持刀浪人，履带不变腿'],9:['保持参考步兵各自服装、武器和队列，不互相融合'],10:['只用超级要塞海形，不在镜内变形','海翼保持水中形态'],11:['近机一个顶部旋翼盘真实旋转','远鬼头保持远层低速，不拉近或长躯干'],12:['赤鳍按确认外形直航，不新增武器'],13:['钢铁堡垒海形低伏，腿部分浸水，不站立水面'],14:['宙斯始终在空中，护航艇始终接水'],15:['近景小机单中央旋翼；鬼头保持远层无躯干','浮岛不飞起，海陆空通道分层'],16:['冷灰海面，舰群分离，不互换位置','宙斯在空中，钢铁堡垒低伏水线'],17:['攻击来自右远，仅一次命中前沿','钢铁堡垒不增防空武器，海水不透明剖切'],18:['起初近盟舰与远苏舰同向直航、尾流笔直','仅近盟舰向左转，苏舰不转向，盟舰不开火'],19:['三座原作发射架保持结构，仅一枚V4火箭点火离架','其余导弹留架，不齐射、不生成双炮管或转炮'],20:['同一枚火箭只击中一次，岩层局部剥落露钢壁','不炸穿地下设施，不切发射者'],21:['左盟舰向左撤离，苏军居中、升阳在右远','苏军一次火箭、升阳一次攻击各自独立，不变共同舰队'],22:['独立运输艇舱，不是突击驱逐舰货舱','箱体始终沿导轨接触移动，不瞬移或打开'],23:['苏升分两处天然礁岛，各有独立入口，隔海绝不共门','已经登陆，不显示离艇、坡道或新增载具能力；武士刀留鞘'],24:['一扇隔离门沿原轨道打开，征召兵只持灯站门侧','不展示儿童伤害，不添加被确认身份的科学家'],25:['只见征召兵红袖口和黑手套，指尖将焦纸右卷边抚平，纸主体不折叠','纸面无字无图表，不出现调查者脸或武器'],26:['未来坦克保持原作机械结构，前朝右、仅向左倒退','工程师只在观察窗后，不新增维修动作'],27:['红袖口成年裸手，五指从松弛到环抱黑色控制柄','只握紧不旋转，无手套、植入操作或伤口'],28:['悬章垂直落下一次，印痕无可读字','不增加三方共用设施或联合合同标识'],29:['原图同一人同一制服装备，仅眼神变化'],30:['原图同一人同一制服装备，仅眼神变化'],31:['原图同一人同一制服装备，仅眼神变化']}
custom={16:('前侧斜角，冷灰海面上突击驱逐舰与无畏级分列直航，远处普通礁体。','两支舰群保持分离航路，平稳接近礁区。','在舰群外侧缓慢平移，保持两列间距可读。','两列仍在各自航道，远礁尚未露钢壁。','低沉舰艇动力、海浪，无武器声。'),17:('低水线前侧机位，苏军无畏级与低伏海形钢铁堡垒前方水面完整，右远鬼头很小。','右远一次攻击击中苏军编队前沿，形成一股水柱。','轻随编队，命中时短促轻震，不切镜。','水柱遮住部分苏舰，钢铁堡垒仍低伏水线。','一次远程攻击冲击与水柱落海。'),18:('近景突击驱逐舰右后侧，远处苏舰同向直航，尾流笔直。','近盟舰平滑向画面左侧转出原航路。','保持同侧右后机位，小幅跟随转向。','近盟舰向左撤出，弧形尾流与远处苏舰直航分开。','引擎升转和海浪，盟舰炮位寂静。'),19:('无畏级甲板斜后侧，三座发射架可辨，一枚V4火箭已抬起待发，朝向左远盟舰航路。','这一枚V4火箭点火，沿发射架导向离架升出画面。','固定斜后机位，轻跟随单枚火箭离架，不切镜。','选定导弹已离架，其余仍留在原位。','一次点火轰鸣、火箭尾焰与甲板低频震动。'),21:('同侧高斜角，突击驱逐舰左退，无畏级居中，升阳在右远，单处礁壁已露钢。','苏军一枚火箭与升阳一次独立攻击向左侧撤离航路汇聚，水柱在盟舰两侧升起。','轻向前移，三方位置与唯一礁壁同时保持可读。','盟舰仍向左留有退路，苏升位置不变。','两次错开的独立发射声与近失弹水柱。'),22:('独立运输艇舱内，封闭科研数据箱尚在门槛外，导轨和牵引索清楚。','牵引索将数据箱沿导轨平稳拖入舱内。','舱内固定低机位，缓慢后移给箱体留空间。','箱体越过门槛，完整停在舱内导轨上。','绞索电机、滚轮摩擦与金属轻碰。'),23:('冷灰海面，两处天然礁岸间有水面分隔；征召兵与帝国武士已各自在自己的岸上，门口分别可见。','两队从各自礁岸向各自入口前进。','高斜角轻轻前移，始终保留两岛间水面与各自门口。','两队分别接近各自入口，仍隔海分开。','两侧脚步、布料和海浪拍岩。'),24:('地下门侧可见征召兵红大衣与毛皮帽剪影，隔离门尚未打开，灯束贴近门缝。','隔离门沿轨道缓慢滑开，灯束随门缝显出空椅和封闭设备。','门外轻轻前推，不越过门叶或变换房间。','门后空实验空间可读，门侧士兵不进入主景。','门轨摩擦、密封气声和轻微衣料声。'),25:('湿冷实验桌近景，焦纸主体部分平放，右缘卷起被征召兵黑手套指尖轻持，红袖口可见。','手套指尖把右侧卷边轻轻抚平，纸主体不动，少量焦屑自然落下。','固定近景，只做很轻前移，不抬到人物脸。','纸页摊平，手指停在边缘。','手套与焦纸摩擦、少量碎屑落桌。'),26:('未来坦克仍暴露在墙外，车体前朝右，左后有连续退入掩体的空路，工程师只在观察窗后。','未来坦克保持车头朝右，缓慢向左倒退进入掩体。','低机位小幅侧移，保留履带接地和后退空路。','车体隐入掩体后，观察窗人物保持背景。','履带反转、低沉动力、远处零散战斗声。'),27:('成年受试者红袖口与裸手近景，五指放松悬在黑色控制柄旁，空椅与工程师在远处虚化。','五指逐渐环抱并握紧控制柄。','极轻侧移，保持手指与柄体接触可读。','手握稳，控制柄位置不动，背景设备稳定。','呼吸、衣料、手掌握柄摩擦与低频设备声。')}
provenance={};notes=[]
for shot in draft['shots']:
 n=int(shot['id'][-2:]);old=copy.deepcopy(shot);shot.update(ready_for_submission=False,uploaded=False,submitted=False)
 if shot['plan_type']!='generate_video':continue
 ids=changes.get(n,[r['asset_id'] for r in old['reference_images']]);refs=[]
 for i,id in enumerate(ids):
  oldref=next((r for r in old['reference_images'] if r['asset_id']==id),{})
  spec=plan.get(id,{});entry=ledger.get(id,{});rev=reviews.get(id,{})
  path=entry.get('path') or spec.get('target_path') or oldref.get('path') or str(B/'assets/detail-v2.3'/f'{id.lower().replace("_","-")}.jpg')
  role='唯一完整场景与动作起态' if i==0 else roles.get(id,'仅指定主体外观，禁止继承背景')
  if n==24 and id=='D23_CONSCRIPT':role='仅红大衣、毛皮帽及门侧持灯轮廓'
  exists=Path(path).is_file();new=id.startswith('D23_')
  refs.append({'order':i+1,'asset_id':id,'path':path,'role':role,'exists':exists,'review_status':rev.get('status','pending_independent_review') if new else oldref.get('review_status','baseline_static_reference'),'ready_for_submission':False})
  if id not in provenance:
   inv=inventory.get(id,{})
   sourceclass='ra3_original' if id in ['D23_CONSCRIPT','D23_IMPERIAL_WARRIOR','D23_ASSAULT_DESTROYER','D23_DREADNOUGHT','D23_FUTURE_TANK'] else 'ra3_structure_based_story_prop' if new or not id.startswith(('U_','C_','R_')) else 'user_approved_remix' if id.startswith(('U_','C_')) else None
   if id=='D23_ENGINEER':sourceclass='ra3_structure_based_story_prop'
   provenance[id]={'id':id,'source_class':sourceclass,'classification_status':'candidate_pending_independent_provenance_review','source_design_class':spec.get('source_class'), 'sources':spec.get('references',[]) or [inv.get('path',path)],'source_description':inv.get('source'),'actual_or_planned_path':path,'path_is_actual':exists,'original_ra3_claim':sourceclass=='ra3_original','permitted_extrapolation':'剧情行为及场景不是原作史实；匿名职务不新增剧情责任。' if sourceclass=='ra3_structure_based_story_prop' else '仅重建可见外观，不新增武器或性能。','independent_review':rev or None,'used_by_shots':[],'source_gap':not bool(spec.get('references')) if new else '需要来源台账逐项复核，不能将037模组参考直接称原版。'}
  provenance[id]['used_by_shots'].append(shot['id'])
 shot['reference_images']=refs
 opening,action,camera,end,sound=custom.get(n,(old['opening'],old['continuous_action'],old['camera']['path'],old['ending'],old['audio']['generation_intent']))
 shot.update(opening=opening,continuous_action=action,ending=end);shot['camera']['start']=opening;shot['camera']['path']=camera;shot['camera']['end']=end;shot['audio']['generation_intent']=sound
 shot['identity_and_weapon_constraints']=constraints[n]
 shot['opening_state_note']='第一张是本镜唯一完整起态；普通参考绑定不承诺准确首帧。'
 shot['depth_layers']='以第一张的前中后景为准，不继承辅助身份图背景。'
 shot['cut_continuity']='沿既定A/B轴和第一张空间延续；动作/舰型已按v2.3确认映射更新。' if n in changes else old.get('cut_continuity')
 shot['missing_asset_ids']=[r['asset_id'] for r in refs if not r['exists']]
 shot['pending_review_asset_ids']=[r['asset_id'] for r in refs if r['asset_id'].startswith('D23_') and r['review_status']!='pass']
 shot['status']='v23_draft_pending_image_and_provenance_review'
 shot['review_note']='仅已在独立review登记PASS的图可称静帧通过；来源全覆盖与新版文稿尚待总审。'
 roletext='；'.join(f'第{r["order"]}张：{r["role"]}' for r in refs)
 shot['prompt_zh']='\n'.join(['红警3电影CG，16:9，单个连续镜头。',roletext+'。其余图只锁指定外观，不复制背景。','起态：'+opening,'动作：'+action,'镜头：'+camera,'落幅：'+end,'保持：'+'；'.join(constraints[n]),'声音：'+sound,'无文字、UI、水印、对白或配乐；旁白与无线电后期另配。'])
 shot['execution_prompt_chars']=len(shot['prompt_zh'])
 note={'shot_id':shot['id'],'original_v22_prompt':old.get('prompt_zh'),'original_v22_camera':old.get('camera'),'original_v22_audio':old.get('audio'),'original_v22_constraints':old.get('identity_and_weapon_constraints'),'canon_limits':old.get('canon_limits'),'original_v22_continuity':old.get('cut_continuity'),'source_provenance_ids':ids,'current_review_constraints':{id:reviews[id].get('use_constraints') for id in ids if id in reviews},'prior_review_constraints_disposition':'旧身份/旧舰型使用限制只作历史，不附加到新舰型。当前镜关键动作和结构限制已精写到execution；其余来源审阅仍待完成。','current_decision':'使用确认的新图与动作映射' if n in changes else '保留原图映射，压缩执行prompt，来源分类需独立复核','post_voiceover':old.get('audio',{}).get('voiceover_post',old.get('voiceover_post')),'post_radio':old.get('audio',{}).get('radio_post_proposal'),'post_music':old.get('audio',{}).get('music_post'),'provenance_pending':True}
 if n==19:
  note['authorized_radio_change']={'before':old['audio']['radio_post_proposal'],'after_text':'Огонь!','after_translation_zh':'开火！','reason':'主进程明确授权本轮原作武器纠错，单枚V4发射替代转炮，只有这一条radio_proposal调整；旁白与其它radio不变。'}
  note['change_scope']='无畏级三架中一枚V4从抬起待发到点火离架；删除旧转炮、双炮管、一次炮口火光、盟舰近失弹等未在本镜执行的连串动作。旁白“向盟军开火”不变。'
 if n==22:note['change_scope']='独立盟军撤离运输舱为剧情空间补完，只以RA3箱、门、阵营颜色建立关系；不声称原作已出现该舰内，不继承突击驱逐舰货舱功能。'
 if n==23:note['change_scope']='主进程确认略去离艇；两队已登陆各自礁岸，向各自入口前进。不沿用通用Higgins艇，不添加Bullfrog坡道等未证实能力。'
 if n==9:note['acceptance_dependency']='阅兵帝国武士身份改D23_IMPERIAL_WARRIOR；P_INFANTRY主景是否需同步重制由主进程实际查看决定，当前不可因新身份图存在就认定旧主景兼容。'
 if n==25:note['acceptance_dependency']='主进程确认D23_GLOVE_DETAIL由旧焦纸主场景与新征召兵身份生成，完整包含桌面、焦纸、红袖黑手套，可作唯一第一图；独立审图仍需核实。'
 if n in [26,27]:note['canon_boundary']='盟军工程师服装只服务匿名背景技术员；未来坦克回避战争/征召兵衍生受试角色均为本故事，不声称是原作单位属性或历史。'
 notes.append(note);shot['production_notes_ref']='production-notes-v2.3-draft.json#'+shot['id']
# Source-backed current boundaries; superseded limitations remain in production_notes only.
for s in draft['shots']:
 n=int(s['id'][-2:])
 if n==19:
  s['audio']['radio_post_proposal'].update(text='Огонь!',translation_zh='开火！')
  next(x for x in notes if x['shot_id']==s['id'])['post_radio']=copy.deepcopy(s['audio']['radio_post_proposal'])
  s['canon_limits']=['采用原作无畏级导弹结构；攻击盟军是本故事事件，后期无线电是制作提案。']
  s['audio']['transition_post']='本镜单枚V4点火尾音接下一镜火箭掠空，切镜后不凭声音断言是同一发射来源。'
 if n==22:
  s['canon_limits']=['盟军撤离运输舱为依RA3箱、门和阵营颜色设计的剧情空间，不是已见原作舰内，也不是突击驱逐舰货舱。','不新增样本种类或确定数据缺失比例。']
  s['audio']['transition_post']='箱体锁止声接下一镜礁岸脚步与海浪。'
 if n==23:s['audio']['transition_post']='礁岸脚步接地下设施通道声；不声称两门地下互通。'
 if n==26:s['canon_limits']=['未来坦克外观依据原作结构；自主后退避战仅是本故事试验行为，不是原作单位属性。','不确立所有机器统一拒战机制，不指定首次意识年份或技术员历史责任。']
# Remove stale V26-to-V27 olive/armrest implications, preserving speech.
for s in draft['shots']:
 if s['id']=='V2S26':s['audio']['transition_post']='机器制动声匹配下镜手掌握紧黑色控制柄的摩擦声。'
for before,after in zip(base['shots'],draft['shots']):
 assert before.get('voiceover_post')==after.get('voiceover_post')
 for k in ['voiceover_post','radio_post_proposal']:
  if before['id']=='V2S19' and k=='radio_post_proposal':
   expected=copy.deepcopy(before['audio'][k]);expected.update(text='Огонь!',translation_zh='开火！');assert after['audio'][k]==expected
  else:assert before.get('audio',{}).get(k)==after.get('audio',{}).get(k)
assert len(draft['shots'])==32 and sum(s['cut_duration_seconds'] for s in draft['shots'])==180
assert sum(s['generation_duration_seconds'] for s in draft['shots'])==165
assert max(len(s.get('reference_images',[])) for s in draft['shots'])<=5
for record in provenance.values():
 record['source_evidence']=[{'path':str(path),'exists':Path(path).is_file(),'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest() if Path(path).is_file() else None} for path in record['sources'] if isinstance(path,str) and path.startswith('/')]
 record['immutable_anchors']=[roles.get(record['id'],'以已核来源的可见主体结构和指定场景关系为准，待逐项身份审核。')]
 record['identity_vs_story_role']='原作外观与本故事行为分开记录；匿名人不因此成为原作已命名人物。'
draft['authorized_audio_changes']=[{'shot_id':'V2S19','field':'audio.radio_post_proposal','before_text':'Развернуть орудия!','after_text':'Огонь!','after_translation_zh':'开火！','authorization':'parent_explicit_weapon_correction_authorization','voiceover_unchanged':True}];draft.update(version='2.3-draft',status='not_current_pending_assets_provenance_and_metadata_review',based_on=str(A),production_notes='production-notes-v2.3-draft.json',provenance='asset-provenance-v2.3-draft.json')
write(P/'seedance-shot-prompts-v2.3-draft.json',draft);write(P/'production-notes-v2.3-draft.json',{'version':'2.3-draft','shots':notes});write(P/'asset-provenance-v2.3-draft.json',{'version':'2.3-draft','status':'not_approved_provenance_incomplete','assets':list(provenance.values())})
md=['# Seedance 2.5｜v2.3逐镜执行提示词草稿','非现行版；图片与来源未全部通过独立审核，视频未上传或提交。32镜180秒；28生成镜165秒。长规范、旧版追溯与完整来源单独存档。']
for s in draft['shots']:
 md+=['',f'## {s["id"]}｜{s["title"]}｜{s["cut_duration_seconds"]}秒', '']
 for r in s.get('reference_images',[]):md.append(f'- {r["order"]}. `{r["asset_id"]}`：{r["role"]}；{r["review_status"]}；`{r["path"]}`')
 md+=['','```text',s.get('prompt_zh') or '原作素材复用／后期镜，不提交视频生成。','```','后期旁白：'+s.get('audio',{}).get('voiceover_post',s.get('voiceover_post','')),'后期无线电：'+json.dumps(s.get('audio',{}).get('radio_post_proposal',{}),ensure_ascii=False)]
(P/'seedance-shot-prompts-v2.3-draft.md').write_text('\n'.join(md)+'\n')
print(json.dumps({'shots':32,'edit_seconds':180,'generation_seconds':165,'max_prompt_chars':max(s.get('execution_prompt_chars',0) for s in draft['shots']),'formal_files_modified':False},ensure_ascii=False))
