// =============================================================================
// 《2035 浮岛海战：钢礁之下》Full-Film 3D White-Model Animatic Engine — PART 2
// Acts IV (钢礁暗战), V (深海吞噬), VI (晴日坟场) — 39 Shots!
// =============================================================================
(function() {
  const P = window.Previs3D;
  const A = window.Animatic;
  const { PAL, box, cyl, sph, cone, drawHuman, drawReefV31, drawSatellite60 } = A;

  // 3.2m wide x 2.8m high narrow steel reef corridor (South=RED, East=AMBER, West=CYAN)
  function drawCorridor(axis, lightCol, t, floodY=0, darkBehindX=null) {
    // Length 36m along X (East/West) or Z (South)
    const alongX = axis === 'X';
    const len = 36;
    // Floor, ceiling, two walls (3.2m wide x 2.8m tall — strictly claustrophobic!)
    if (alongX) {
      box(P.T(0, -0.1, 0), len, 0.2, 3.4, [0.14, 0.16, 0.18]);
      box(P.T(0,  2.9, 0), len, 0.2, 3.4, [0.11, 0.13, 0.15]);
      box(P.T(0, 1.4, -1.7), len, 2.8, 0.2, [0.18, 0.20, 0.23]);
      box(P.T(0, 1.4,  1.7), len, 2.8, 0.2, [0.18, 0.20, 0.23]);
      for (let x=-14; x<=14; x+=3.5) {
        const isLit = darkBehindX === null ? true : (x < darkBehindX);
        box(P.T(x, 2.75, 0), 0.3, 0.08, 1.6, isLit ? lightCol : [0.06,0.07,0.08], isLit ? 0.95 : 0);
        // Steel wall ribs
        box(P.T(x, 1.4, -1.55), 0.2, 2.8, 0.2, [0.12,0.14,0.16]);
        box(P.T(x, 1.4,  1.55), 0.2, 2.8, 0.2, [0.12,0.14,0.16]);
      }
    } else {
      box(P.T(0, -0.1, 0), 3.4, 0.2, len, [0.14, 0.16, 0.18]);
      box(P.T(0,  2.9, 0), 3.4, 0.2, len, [0.11, 0.13, 0.15]);
      box(P.T(-1.7, 1.4, 0), 0.2, 2.8, len, [0.18, 0.20, 0.23]);
      box(P.T( 1.7, 1.4, 0), 0.2, 2.8, len, [0.18, 0.20, 0.23]);
      for (let z=-14; z<=14; z+=3.5) {
        const pulse = 0.45 + 0.55*Math.sin(t*6 + z);
        box(P.T(0, 2.75, z), 1.4, 0.08, 0.3, lightCol, pulse);
        box(P.T(-1.55, 1.4, z), 0.2, 2.8, 0.2, [0.12,0.14,0.16]);
        box(P.T( 1.55, 1.4, z), 0.2, 2.8, 0.2, [0.12,0.14,0.16]);
      }
    }
    if (floodY > 0.05) {
      box(P.T(0, floodY*0.5, 0), alongX?len:3.2, floodY, alongX?3.2:len, [0.04, 0.08, 0.11], 0.1, 0.88);
    }
  }

  // 40m diameter x 18m tall Ribbed Circular Core Lab Dome + 3 Airlocks + Console + Cryo Isolation Chamber
  function drawCoreLab40(t, doorsOpen=false, redAlert=false, floodProgress=0) {
    // Circular floor & ribbed dome walls
    cyl(P.T(0, -0.2, 0), 40, 0.4, 40, [0.16, 0.19, 0.23]);
    for (let i=0;i<12;i++) {
      const a = i/12 * Math.PI * 2;
      const rx = Math.cos(a)*20, rz = Math.sin(a)*20;
      box(P.mul(P.T(rx, 9, rz), P.RY(-a)), 0.9, 18, 1.2, [0.22, 0.25, 0.29]);
      // Overhead dome rib curving inward
      box(P.mul(P.T(Math.cos(a)*10, 17.5, Math.sin(a)*10), P.mul(P.RY(-a), P.RZ(0.32))), 19, 0.9, 0.9, [0.20, 0.23, 0.27]);
    }
    // 3 Circular Airlock Doors (South Z=+19, East X=+19, West X=-19)
    const airlocks = [[0, 19, 0, PAL.RED], [19, 0, Math.PI/2, PAL.AMB], [-19, 0, Math.PI/2, PAL.CYAN]];
    for (const [ax, az, rot, col] of airlocks) {
      const m = P.mul(P.T(ax, 2.5, az), P.RY(rot));
      if (!doorsOpen) box(m, 4.5, 4.8, 0.8, [0.28, 0.30, 0.34]);
      box(P.mul(m, P.T(0, 2.6, 0)), 5.0, 0.3, 1.0, col, 0.9);
    }
    // Central Transparent Control Console + Nameless Scientist (back turned!)
    box(P.T(0, 1.1, 2), 3.6, 1.4, 1.4, redAlert ? PAL.RED : PAL.CYAN, 0.65, 0.78);
    drawHuman(0, 0, 3.2, false, [0.92, 0.94, 0.96]); // White lab coat!
    // Ice-Blue Glass Isolation Chamber behind console (Z=-7) with rows of cryo pods
    box(P.T(0, 2.5, -7), 16, 5, 8, PAL.CYAN, 0.25, 0.28);
    for (let p=-2;p<=2;p++) {
      cyl(P.T(p*2.6, 1.4, -8.2), 1.0, 2.4, 1.0, PAL.WHT, 0.45);
    }
    if (floodProgress > 0.02) {
      // Solid black seawater wall collapsing through dome!
      box(P.T(0, 12 - floodProgress*5, -18 + floodProgress*32), 36, 19, 10, [0.03, 0.05, 0.08], 0.05, 0.92);
      box(P.T(0, 1.5, -12 + floodProgress*32), 36, 3.2, 4, PAL.WHT, 0.5, 0.85); // white foam leading edge
    }
  }

  function drawTerrorDrone(x, y, z) {
    box(P.T(x, y+0.35, z), 0.75, 0.28, 0.65, [0.10, 0.11, 0.13]);
    sph(P.T(x+0.38, y+0.38, z), 0.14, 0.14, 0.14, PAL.RED, 1.0);
    for (const sx of [-0.3, 0.3]) for (const sz of [-0.35, 0.35]) {
      P.seg([x+sx, y+0.35, z+sz], [x+sx*1.6, y, z+sz*1.8], 0.05, [0.15,0.16,0.18]);
    }
  }
  function drawWarDog(x, y, z) {
    box(P.T(x, y+0.55, z), 0.9, 0.42, 0.35, [0.35, 0.28, 0.20]);
    sph(P.T(x, y+0.72, z-0.48), 0.26, 0.24, 0.32, [0.35, 0.28, 0.20]);
    sph(P.T(x, y+0.68, z-0.32), 0.16, 0.16, 0.16, PAL.CYAN, 0.95); // sonic collar!
  }

  const PART2 = [
    // ===================== ACT IV: 钢礁暗战 =====================
    { id:'S50', act:'ACT IV · 钢礁暗战', title:'南线钢廊(红)：谭雅携警犬沿纵深推进，手势示意急停', dur:4.0, mode:'W0-I2V', lens:'35mm',
      note:'【3.2m逼仄钢廊】肩高跟拍谭雅背影+警犬往纵深走，红警灯旋转扫墙，举拳全队急停', map:'IV',
      render(t, d) {
        const z = P.lerp(12, 3, P.ss(0, 3.0, t));
        P.beginFrame([0.2, 1.55, z+2.1], [0, 1.45, z-8], 54, t*2, 80, Math.sin(t*7)*0.02, [0.06, 0.02, 0.02]);
        drawCorridor('Z', PAL.RED, t);
        drawHuman(0, 0, z, false, PAL.ALL);
        drawWarDog(-0.65, 0, z-0.4);
        drawHuman(0.85, 0, z+1.2, false, PAL.ALLD);
      }
    },
    { id:'S51', act:'ACT IV · 钢礁暗战', title:'东线气闸廊(钠黄)：娜塔莎破门左→右切角，3台恐怖机器人钻顶', dur:4.0, mode:'W0-FLF', lens:'28mm',
      note:'【东线轴：左→右 + 钠黄白烟】炸门瞬间娜塔莎冷静持枪左→右切角，3台四足恐怖机器人爬墙钻入通风管道', map:'IV',
      render(t, d) {
        const p = P.ss(0.6, 3.6, t);
        P.beginFrame([2, 1.4, 1.3], [-4, 1.4, -0.5], 60, t*2, 80, 0.0, [0.10, 0.07, 0.02]);
        drawCorridor('X', PAL.AMB, t);
        if (t < 0.7) box(P.T(-6, 1.4, 0), 0.3, 2.7, 3.1, PAL.SOVD);
        else {
          drawHuman(P.lerp(-6.5, -1.5, p), 0, 0.2, false, PAL.SOVR);
          for (let i=0;i<3;i++) drawTerrorDrone(P.lerp(-7, 1.5-i, p), Math.min(2.4, p*3.0), -1.2 + i*0.4);
        }
      }
    },
    { id:'S52', act:'ACT IV · 钢礁暗战', title:'西线服务器廊(青蓝)：百合子居中迎镜走来，身后顶灯逐盏熄灭', dur:4.0, mode:'W0-I2V', lens:'35mm',
      note:'【一点透视对称】百合子沿西廊稳步前行，每过一盏青蓝顶灯便闪烁熄灭——黑暗跟着她往前走', map:'IV',
      render(t, d) {
        const yx = P.lerp(10, 2, t/d);
        P.beginFrame([yx-4.5, 1.15, 0], [yx+8, 1.3, 0], 54, t, 80, 0.0, [0.02, 0.08, 0.12]);
        drawCorridor('X', PAL.CYAN, t, 0, yx);
        drawHuman(yx, 0, 0, false, PAL.EMP);
        drawHuman(yx+2.8, 0, -1.0, false, PAL.WHT);
        drawHuman(yx+3.4, 0,  1.0, false, PAL.WHT);
      }
    },
    { id:'S53', act:'ACT IV · 钢礁暗战', title:'十字通道遭遇战：红灯(南)与钠黄(东)首次混光激烈交火！', dur:4.5, mode:'W0-I2V', lens:'28mm',
      note:'谭雅过肩手持：双枪与走廊尽头烟中苏军剪影瞬间对射，枪口焰与火星频闪（不拍伤口只拍火花）', map:'IV',
      render(t, d) {
        P.beginFrame([0.6, 1.45, 5.2], [-0.4, 1.4, -10], 58, t*3, 80, Math.sin(t*15)*0.03, [0.09, 0.05, 0.03]);
        drawCorridor('Z', PAL.RED, t);
        drawCorridor('X', PAL.AMB, t);
        drawHuman(0.95, 0, 3.6, false, PAL.ALL);
        drawHuman(-0.5, 0, -8.5, false, PAL.SOVR);
        drawHuman( 0.6, 0, -9.2, false, PAL.SOVR);
        if (Math.sin(t*28) > 0) {
          P.seg([0.8, 1.35, 3.2], [-0.4, 1.3, -8.5], 0.05, PAL.AMB, 1.0);
          sph(P.T(0.8, 1.35, 3.0), 0.4, 0.4, 0.4, PAL.BEAM, 1.0);
        }
      }
    },
    { id:'S54', act:'ACT IV · 钢礁暗战', title:'手雷贴地微距：滚停靴边 → 谭雅喊Grenade扑救 → 白场+36帧耳鸣', dur:4.0, mode:'W0-FLF', lens:'100mm',
      note:'【寂静点 36f耳鸣】破片手雷滚停靴边，焦点拉向谭雅扑倒队友 → 3.2s白场爆闪接36帧高频耳鸣！', map:'IV',
      render(t, d) {
        const fl = t > 3.2 ? P.ss(3.2, 3.55, t) : 0;
        P.beginFrame([0, 0.25, 2.2], [0, 0.25, -4], 34, t, 60, 0.0, [0.08+fl*0.92, 0.03+fl*0.97, 0.03+fl*0.97]);
        drawCorridor('Z', PAL.RED, t);
        sph(P.T(0, 0.14, P.lerp(-2.5, 0.8, P.ss(0, 1.8, t))), 0.14, 0.18, 0.14, [0.25,0.32,0.22]);
        drawHuman(t>2.2 ? -0.4 : 0.2, t>2.2 ? -0.5 : 0, -2.5, t>2.2, PAL.ALL);
      }
    },
    { id:'S55', act:'ACT IV · 钢礁暗战', title:'恐怖机器人破顶扑杀：撕裂通风栅栏砸上防暴盾火星四溅', dur:4.5, mode:'W2-FLF', lens:'28mm',
      note:'仰拍天花板格栅撕裂 → 甩镜跟拍机器人扑锁防暴盾，圆锯高速磨出大片白色火星压跪士兵', map:'IV',
      render(t, d) {
        const p = P.ss(0.8, 2.4, t);
        P.beginFrame([0, P.lerp(1.0, 1.2, p), 3.0], [0, P.lerp(2.7, 0.85, p), -0.5], 62, t*3, 60, Math.sin(t*22)*0.04, [0.08,0.02,0.02]);
        drawCorridor('Z', PAL.RED, t);
        drawHuman(0, 0, -0.8, true, PAL.ALL);
        box(P.T(0, 0.9, -0.3), 0.9, 1.2, 0.12, PAL.ALLD); // ballistic shield
        drawTerrorDrone(0, P.lerp(2.8, 0.85, p), P.lerp(-0.5, -0.1, p));
        if (t > 2.2) sph(P.T(0, 0.95, 0.0), 0.7, 0.7, 0.7, PAL.BEAM, 1.0, 0.85);
      }
    },
    { id:'S56', act:'ACT IV · 钢礁暗战', title:'警犬声波反制 + 谭雅滑铲双枪补杀', dur:4.0, mode:'W0-FLF', lens:'35mm',
      note:'【无光效拍声波】警犬一吠地面水雾震起环形涟漪，半空机器人僵直坠地，谭雅滑铲双枪点射报废', map:'IV',
      render(t, d) {
        P.beginFrame([0, 0.7, 4.2], [0, 0.85, -4], 54, t*2, 60, 0.0, [0.06,0.03,0.05]);
        drawCorridor('Z', PAL.RED, t);
        drawWarDog(-0.4, 0, P.lerp(-1.0, 1.2, P.ss(0, 1.5, t)));
        if (t > 0.9 && t < 1.8) P.draw(P.RING, P.mul(P.T(-0.4, 0.08, 0.5), P.S((t-0.9)*4, 0.2, (t-0.9)*4)), PAL.CYAN, 0.9, 0.7);
        drawTerrorDrone(0.2, t < 1.3 ? 1.4 : 0.1, -1.8);
        drawHuman(0.55, 0, P.lerp(-4.5, 0.6, P.ss(1.5, 3.6, t)), true, PAL.ALL);
      }
    },
    { id:'S57', act:'ACT IV · 钢礁暗战', title:'娜塔莎冷静换弹压制：稳机位不手持，精准点射两发', dur:4.0, mode:'W0-I2V', lens:'65mm',
      note:'【镜头语言区分】谭雅全手持，娜塔莎永远是稳机位！冷静换弹拉栓探肩，间隔整整一秒精准两枪', map:'IV',
      render(t, d) {
        P.beginFrame([0, 1.55, 1.4], [0, 1.5, -1.5], 38, t, 60, 0.0, [0.10,0.07,0.02]);
        drawCorridor('X', PAL.AMB, t);
        drawHuman(0, 0, -0.8, false, PAL.SOVR);
        if (Math.abs(t-2.2)<0.12 || Math.abs(t-3.2)<0.12) sph(P.T(0.8, 1.45, -0.8), 0.35, 0.35, 0.35, PAL.BEAM, 1.0);
      }
    },
    { id:'S58', act:'ACT IV · 钢礁暗战', title:'装甲战熊破窗：白烟逆光仅露2.6m庞大黑影压碎机枪位！', dur:4.0, mode:'W0-FLF', lens:'35mm',
      note:'【看不清才吓人】防爆玻璃后白烟翻涌，2.5s起玻璃炸裂，2.6m装甲战熊纯逆光黑影如墙倒下压垮安保', map:'IV',
      render(t, d) {
        const br = P.ss(2.3, 3.6, t);
        P.beginFrame([0, 1.3, 4.2], [0, 1.5, -5], 54, t*2, 60, 0.0, [0.10,0.06,0.02]);
        drawCorridor('Z', PAL.AMB, t);
        drawHuman(-0.6, 0, 1.8, true, PAL.ALL); drawHuman(0.6, 0, 1.8, true, PAL.ALL);
        if (br < 0.15) box(P.T(0, 1.4, -1.2), 3.1, 2.7, 0.1, PAL.WHT, 0.5, 0.55);
        // Towering 2.6m armored bear backlit black silhouette!
        box(P.T(0, 1.35, P.lerp(-4.5, 0.6, br)), 1.75, 2.55, 1.4, [0.05,0.05,0.06]);
        sph(P.T(0, 1.4, -3.5), 2.5, 2.5, 2.5, PAL.WHT, 0.9, 0.55);
      }
    },
    { id:'S59', act:'ACT IV · 钢礁暗战', title:'西区机房突击：升阳白灰轻甲士兵右→左跃进，曲面屏爆蓝火花', dur:4.5, mode:'W0-I2V', lens:'35mm',
      note:'机柜间右→左横移跟拍：升阳特战班交替掩护，子弹击穿青蓝服务器机柜，碎玻璃与冷蓝电火花倾泻', map:'IV',
      render(t, d) {
        const cx = P.lerp(6, -6, t/d);
        P.beginFrame([cx, 1.4, 2.2], [cx-3, 1.3, -1.0], 54, t*2, 80, 0.0, [0.02,0.08,0.12]);
        drawCorridor('X', PAL.CYAN, t);
        for (let k=-8;k<=8;k+=2.5) box(P.T(k, 1.2, -1.1), 1.2, 2.2, 0.8, PAL.CYAN, 0.45);
        drawHuman(cx-1.2, 0, 0.2, true, PAL.EMP);
        drawHuman(cx+1.5, 0, 0.4, false, PAL.EMP);
      }
    },
    { id:'S60-1', act:'ACT IV · 钢礁暗战', title:'百合子念力①：零光效零手势，热浪空气扭曲将手雷倒飞轰墙', dur:3.0, mode:'W0-I2V', lens:'50mm',
      note:'【克制超能力】百合子双臂垂落仅抬眼，地面水洼外退一圈，手雷半空悬停倒飞炸塌尽头钢壁', map:'IV',
      render(t, d) {
        P.beginFrame([0, 1.3, 3.6], [0, 1.2, -3], 48, t, 80, 0.0, [0.02,0.08,0.12]);
        drawCorridor('X', PAL.CYAN, t);
        drawHuman(3.2, 0, 0, false, PAL.EMP);
        const gx = t < 1.2 ? P.lerp(-5, 0.8, t/1.2) : (t < 1.7 ? 0.8 : P.lerp(0.8, -6.5, (t-1.7)/0.9));
        sph(P.T(gx, t<1.7?0.35:0.9, 0), 0.16, 0.16, 0.16, PAL.AMB, 0.6);
        if (t > 2.55) P.drawExplosion(-6.5, 1.2, 0, 2.8, 0.95);
      }
    },
    { id:'S60-2', act:'ACT IV · 钢礁暗战', title:'百合子念力②：苍白下颌微距特写，一缕鼻血缓滑上唇毫无反应', dur:1.5, mode:'W0-I2V', lens:'100mm',
      note:'【代价】青蓝冷光下极近微距，细红血线从鼻孔缓滑，只有她一声极轻的呼吸', map:null,
      render(t, d) {
        P.beginFrame([0, 1.62, 1.0], [0, 1.62, 0], 26, t, 20, 0.0, [0.02,0.08,0.12]);
        sph(P.T(0, 1.68, 0), 0.24, 0.30, 0.24, [0.85,0.87,0.90]);
        box(P.T(0.02, 1.64 - t*0.03, 0.12), 0.012, 0.02 + t*0.05, 0.01, PAL.RED, 0.8);
      }
    },
    { id:'S61', act:'ACT IV · 钢礁暗战', title:'谭雅C4定向破门：侧身护住警犬起爆，冲开红光通道门', dur:4.0, mode:'W0-FLF', lens:'35mm',
      note:'谭雅贴锁装C4，退墙用身体护住警犬按下起爆器，定向爆破将铁门轰进内室', map:'IV',
      render(t, d) {
        P.beginFrame([0.4, 1.3, 3.8], [0, 1.3, -4], 54, t*2, 60, 0.0, [0.08,0.02,0.02]);
        drawCorridor('Z', PAL.RED, t);
        drawHuman(-1.1, 0, 0.6, true, PAL.ALL);
        drawWarDog(-1.2, 0, 1.2);
        if (t < 2.2) box(P.T(0, 1.4, -2.5), 2.8, 2.6, 0.25, PAL.SOVD);
        else P.drawExplosion(0, 1.4, -2.6, 2.4*(1-(t-2.2)*0.4), 0.9);
      }
    },
    { id:'S62', act:'ACT IV · 钢礁暗战', title:'【反战微针 #2】无声的消耗品：灰泥覆盖看不出阵营的年轻士兵垂头', dur:3.5, mode:'W0-I2V', lens:'50mm',
      note:'【无阵营】贴地固定镜：满身灰泥的年轻士兵靠墙浅息，前景战靴踏水急奔不停，他的手缓缓松开', map:null,
      render(t, d) {
        P.beginFrame([0, 0.45, 2.8], [0, 0.5, -2], 44, t, 40, 0.0, [0.04,0.04,0.05]);
        drawCorridor('X', [0.3,0.3,0.35], t);
        drawHuman(-0.3, -0.35, -1.0, true, [0.38,0.39,0.40]);
        // Boots rushing past in foreground left->right
        for (let k=0;k<3;k++) {
          const bx = -4 + ((t*4.5 + k*1.8)%8);
          box(P.T(bx, 0.25, 1.1), 0.35, 0.5, 0.25, [0.12,0.13,0.15]);
        }
      }
    },
    { id:'S63', act:'ACT IV · 钢礁暗战', title:'三路逼近核心气闸：娜塔莎(左→右)/百合子(右→左)/谭雅(纵深)', dur:4.5, mode:'W0-I2V×3', lens:'35mm',
      note:'1.5s×3交叉快切：三扇同款圆形气闸门+三色光+三向轴线，心跳鼓点逐步加速！', map:'IV',
      render(t, d) {
        if (t < 1.5) {
          P.beginFrame([0, 1.4, 2.4], [2, 1.4, 0], 50, t, 60, 0, [0.10,0.07,0.02]);
          drawCorridor('X', PAL.AMB, t);
          drawHuman(P.lerp(-2, 2.5, t/1.5), 0, 0, false, PAL.SOVR);
          cyl(P.mul(P.T(4.5, 1.4, 0), P.RZ(Math.PI/2)), 2.5, 0.4, 2.5, PAL.SOVD);
        } else if (t < 3.0) {
          P.beginFrame([0, 1.4, 2.4], [-2, 1.4, 0], 50, t, 60, 0, [0.02,0.08,0.12]);
          drawCorridor('X', PAL.CYAN, t);
          drawHuman(P.lerp(2, -2.5, (t-1.5)/1.5), 0, 0, false, PAL.EMP);
          cyl(P.mul(P.T(-4.5, 1.4, 0), P.RZ(Math.PI/2)), 2.5, 0.4, 2.5, PAL.SOVD);
        } else {
          P.beginFrame([0, 1.4, 4.0], [0, 1.4, -6], 50, t, 60, 0, [0.08,0.02,0.02]);
          drawCorridor('Z', PAL.RED, t);
          drawHuman(0, 0, P.lerp(1.5, -2.5, (t-3.0)/1.5), false, PAL.ALL);
          cyl(P.mul(P.T(0, 1.4, -5.0), P.RX(Math.PI/2)), 2.5, 0.4, 2.5, PAL.SOVD);
        }
      }
    },
    { id:'S64', act:'ACT IV · 钢礁暗战', title:'【全幕唯一全景】40m×18m环形穹顶实验室：三方破门死亡三角！', dur:5.0, mode:'W1-FLF', lens:'24mm',
      note:'【空间骤放】从2.8m走廊一步跨入18m穹顶！三门齐爆：谭雅(远中)、娜塔莎(左)、百合子(右)红激光交叉对峙！', map:'IV',
      render(t, d) {
        P.beginFrame([0, 14.5, -22], [0, 3.5, 6], 62, t, 200, 0.0, [0.04,0.09,0.14]);
        drawCoreLab40(t, t > 1.0, false, 0);
        if (t > 1.1) {
          const p = P.ss(1.1, 2.8, t);
          const tz = P.lerp(18, 10, p), nx = P.lerp(18, 10, p), yx = P.lerp(-18, -10, p);
          drawHuman(0, 0, tz, false, PAL.ALL); drawWarDog(1.2, 0, tz);
          drawHuman(nx, 0, 2, false, PAL.SOVR);
          drawHuman(yx, 0, 2, false, PAL.EMP);
          if (t > 2.6) {
            // Crossing red laser beams above console!
            P.seg([0, 1.4, 10], [10, 1.4, 2], 0.06, PAL.RED, 1.0);
            P.seg([10, 1.4, 2], [-10, 1.4, 2], 0.06, PAL.RED, 1.0);
            P.seg([0, 1.4, 10], [-10, 1.4, 2], 0.06, PAL.RED, 1.0);
          }
        }
      }
    },
    { id:'S65', act:'ACT IV · 钢礁暗战', title:'无名总科学家背影：全程不露脸，颤抖狂敲自毁倒计时！', dur:4.0, mode:'W0-I2V', lens:'50mm',
      note:'【红线】全程只拍白大褂背影与透明控制台上的红色抽象进度条，倒计时嘀嗒越来越快', map:null,
      render(t, d) {
        P.beginFrame([0, 1.6, 6.2], [0, 1.4, 1.0], 42, t, 80, 0.0, [0.04,0.09,0.14]);
        drawCoreLab40(t, true, true, 0);
      }
    },
    { id:'S66', act:'ACT IV · 钢礁暗战', title:'【寂静点5秒】禁忌真相：冰蓝隔离室神经椅、霜冻低温舱与小手印', dur:5.0, mode:'W1-I2V', lens:'35mm',
      note:'【寂静点 5s只留制冷机嗡鸣】极慢推近隔离室玻璃：空荡神经接口椅 + 挂霜银白低温舱 + 霜面融出的小手印', map:null,
      render(t, d) {
        P.beginFrame([0, 1.6, P.lerp(-1.0, -5.2, t/d)], [0, 1.5, -10], 48, t, 80, 0.0, [0.04,0.11,0.17]);
        drawCoreLab40(t, true, false, 0);
        sph(P.T(0, 1.55, -7.2), 0.25, 0.25, 0.05, PAL.WHT, 0.9); // frosted handprint cue
      }
    },
    { id:'S67', act:'ACT IV · 钢礁暗战', title:'三人的眼神：冰蓝光统一三张战损脸，谭雅放枪/娜塔莎失色/百合子瞳颤', dur:4.5, mode:'W0-I2V×3', lens:'85mm',
      note:'1.5s×3大特写配三声缓慢深沉心跳：三条线各自色温在此首次被同一冰蓝光取代，百合子仿佛认出了什么', map:null,
      render(t, d) {
        P.beginFrame([0, 1.65, 1.6], [0, 1.65, 0], 26, t, 40, 0.0, [0.04,0.12,0.18]);
        const c = t < 1.5 ? PAL.ALL : (t < 3.0 ? PAL.SOVR : PAL.EMP);
        drawHuman(0, 0, 0, false, c);
      }
    },
    { id:'S68', act:'ACT IV · 钢礁暗战', title:'最后的僵持：三方技术兵同时扑向样本箱、数据塔与低温撤离箱', dur:3.5, mode:'W0-I2V', lens:'35mm',
      note:'地平视角全景：三方技术兵抢夺战利品，背后三支小队再次举枪瞄准，警报升至尖啸', map:'IV',
      render(t, d) {
        const p = P.ss(0, 3.2, t);
        P.beginFrame([0, 2.2, 16], [0, 1.8, -4], 56, t, 120, 0.0, [0.05,0.10,0.15]);
        drawCoreLab40(t, true, true, 0);
        drawHuman(P.lerp(9, 4, p), 0, P.lerp(2, -2, p), false, PAL.SOVR);
        drawHuman(P.lerp(-9, -4, p), 0, P.lerp(2, -2, p), false, PAL.EMP);
        drawHuman(0, 0, P.lerp(10, 4, p), false, PAL.ALL);
      }
    },
    { id:'S69', act:'ACT IV · 钢礁暗战', title:'过载前兆：控制台深处红转白亮，防爆玻璃蛛网开裂，科学家抬头', dur:3.0, mode:'W0-I2V', lens:'50mm',
      note:'全程只拍背影：他停下双手挺直身子望向白光，过载尖啸冲破听觉上限', map:null,
      render(t, d) {
        const g = P.ss(0, 2.8, t);
        P.beginFrame([0, 1.6, 5.8], [0, 1.5, 1.0], 42, t, 80, 0.0, [0.06+g*0.4, 0.09+g*0.35, 0.14+g*0.3]);
        drawCoreLab40(t, true, true, 0);
        sph(P.T(0, 1.4, 2.0), 1.5 + g*2.8, 1.5 + g*2.8, 1.5 + g*2.8, PAL.WHT, 1.0, 0.9);
      }
    },

    // ===================== ACT V: 深海吞噬 =====================
    { id:'S70', act:'ACT V · 深海吞噬', title:'核心爆白：科学家在纯白光里化作剪影消失，蓝图纸屑起火成灰', dur:4.0, mode:'W0-I2V', lens:'35mm',
      note:'接S69末帧：不拍谁按按钮、不拍脸，刺眼白光吞没一切，纸张卷入气浪烧焦飞灰', map:null,
      render(t, d) {
        const fl = 1.0 - P.ss(1.8, 4.0, t)*0.5;
        P.beginFrame([0, 1.6, 5.8], [0, 1.5, 1.0], 46, t, 80, 0.0, [fl, fl, fl]);
        if (t < 1.2) drawHuman(0, 0, 3.2, false, [0.04,0.04,0.05]);
      }
    },
    { id:'S71', act:'ACT V · 深海吞噬', title:'气浪掀翻：48fps慢镜，三方士兵无差别抛飞、玻璃与火星如雨落下', dur:3.5, mode:'W0-I2V', lens:'28mm',
      note:'地面广角慢镜：不认人，三方士兵一同被冲击波掀飞砸向机柜，碎玻璃与火花同样盖在所有人身上', map:null,
      render(t, d) {
        const p = P.ss(0, 3.4, t);
        P.beginFrame([0, 1.2, 16], [0, 2.2, 0], 60, t, 120, 0.0, [0.18,0.16,0.16]);
        drawCoreLab40(t, true, true, 0);
        for (let i=0;i<8;i++) {
          const a = i/8*Math.PI*2;
          drawHuman(Math.cos(a)*(4+p*10), Math.sin(p*Math.PI)*3.2, Math.sin(a)*(4+p*10), true, PAL.HUM);
        }
      }
    },
    { id:'S72', act:'ACT V · 深海吞噬', title:'18m抗压穹顶崩裂：1m厚肋梁弯曲，7个大气压笔直高压水柱射穿钢桌！', dur:4.0, mode:'W1-I2V', lens:'18mm',
      note:'【深海巨物感】60m水深7大气压，水不是流进来而是笔直射进来！铆钉如子弹崩飞打火星', map:null,
      render(t, d) {
        P.beginFrame([0, 1.5, 4], [0, 18, 0], 72, t*2, 120, Math.sin(t*40)*0.03, [0.10,0.03,0.03]);
        drawCoreLab40(t, true, true, 0);
        if (t > 1.2) {
          for (let j=-2;j<=2;j++) P.seg([j*3, 18, j*2], [j*3.5, 0, j*2.5], 0.35, PAL.WHT, 1.0, 0.95);
        }
      }
    },
    { id:'S73', act:'ACT V · 深海吞噬', title:'黑色海水墙倒灌：比18m穹顶还高的黑水拍灭一切火光冲向门口！', dur:4.5, mode:'W2-FLF', lens:'24mm',
      note:'门口朝里固定镜：穹顶彻底垮塌，整片黑海倾泻而下，0.5秒吞没主控台与低温舱直扑前景逃兵', map:'IV',
      render(t, d) {
        const p = P.ss(0.4, 4.3, t);
        P.beginFrame([0, 1.4, 18], [0, 4.5, -10], 60, t*2, 120, 0.0, [0.06,0.03,0.04]);
        drawCoreLab40(t, true, true, p);
        drawHuman(-1.5, 0, 12 + p*4, false, PAL.HUM);
        drawHuman( 1.5, 0, 11 + p*4, false, PAL.HUM);
      }
    },
    { id:'S74', act:'ACT V · 深海吞噬', title:'娜塔莎反向撤离(右→左)：齐腰黑水单手拖伤员、单手拎样本箱不举枪', dur:4.0, mode:'W0-I2V', lens:'35mm',
      note:'【全员反向撤退】她是左→右进来的，现在右→左涉水撤离，不回头也不再向任何人举枪', map:'IV',
      render(t, d) {
        const x = P.lerp(4, -5, t/d);
        P.beginFrame([x-3.5, 1.4, 1.2], [x+2, 1.3, 0], 50, t*2, 60, 0.0, [0.09,0.06,0.02]);
        drawCorridor('X', PAL.AMB, t, P.lerp(0.8, 1.35, t/d));
        drawHuman(x, 0, 0, false, PAL.SOVR);
        drawHuman(x+0.9, -0.3, 0.3, true, PAL.SOV);
        box(P.T(x-0.4, 0.9, -0.5), 0.5, 0.4, 0.3, PAL.AMB, 0.5); // sample case
      }
    },
    { id:'S75', act:'ACT V · 深海吞噬', title:'百合子反向撤离(左→右)：全片首次被架着走，滑过下落防爆门', dur:4.0, mode:'W0-I2V', lens:'35mm',
      note:'两名升阳残兵一人抱冒烟数据模块、一人架起垂头失力的百合子滑过防爆门，黑水半秒后拍爆门窗', map:'IV',
      render(t, d) {
        const x = P.lerp(-5, 3.5, t/d);
        P.beginFrame([x+3.5, 1.35, 1.2], [x-2, 1.2, 0], 50, t*2, 60, 0.0, [0.02,0.08,0.12]);
        drawCorridor('X', PAL.CYAN, t, 0.6);
        drawHuman(x, 0, -0.2, false, PAL.EMP);
        drawHuman(x+0.6, 0, 0.3, false, PAL.WHT);
        // Falling blast door at X=2.5
        box(P.T(2.5, P.lerp(2.8, 1.4, P.ss(1.8, 3.1, t)), 0), 0.3, 2.8, 3.2, PAL.SOVD);
      }
    },
    { id:'S76', act:'ACT V · 深海吞噬', title:'谭雅撤离(迎镜进潜艇)：推入低温箱抱警犬反锁舱门，黑水吞没舷窗', dur:4.0, mode:'W0-FLF', lens:'28mm',
      note:'撤离艇舱内朝外：低温箱→伤员→警犬→谭雅最后跃入拧死手轮，0.5s后舷窗外只剩漆黑深海', map:'IV',
      render(t, d) {
        const seal = P.ss(2.0, 3.0, t);
        P.beginFrame([0, 1.4, 3.2], [0, 1.3, -4], 56, t*2, 60, 0.0, [0.04,0.03,0.04]);
        cyl(P.mul(P.T(0, 1.4, 0), P.RX(Math.PI/2)), 3.6, 8, 3.6, [0.16,0.18,0.22]);
        if (seal < 0.9) drawHuman(0, 0, P.lerp(-3.5, 0.8, P.ss(0, 2.2, t)), false, PAL.ALL);
        box(P.T(0, 1.4, -1.6), 2.2*seal, 2.2, 0.25, PAL.SOVD); // hatch closing!
        box(P.T(-0.6, 0.4, 1.0), 0.7, 0.5, 0.5, PAL.WHT, 0.4); // frosted cryo case
      }
    },
    { id:'S77', act:'ACT V · 深海吞噬', title:'黎明前孤礁沉陷：600m礁体半塌露焦黑钢肋，300m白蒸汽冲天', dur:4.0, mode:'W1-FLF', lens:'85mm',
      note:'【尺度标尺】前景受损65m驱逐舰作标尺，300m蒸汽柱升起，泥水浪圈到达驱逐舰时镜头快结束', map:null,
      render(t, d) {
        const p = P.ss(0.5, 3.6, t);
        P.beginFrame([-140, 14, 360], [20, 48, 0], 34, t*1.5, 2400, 0.0, [0.08, 0.14, 0.24]);
        P.drawAssaultDestroyer(P.T(-120, 0, 180));
        drawReefV31(P.T(40, -p*18, 0), p > 0.45 ? 'c' : 'b', 1.0);
        P.drawPlume(40, 0, 40 + p*260, 26 + p*18, 0.85);
        P.draw(P.RING, P.mul(P.T(40, 2, 0), P.S(40 + p*260, 4, 40 + p*260)), [0.45,0.48,0.42], 0.2, 0.65);
      }
    },
    { id:'S78', act:'ACT V · 深海吞噬', title:'第一缕天光：数公里宽金蓝阳光撕开乌云，明暗分界线扫过残骸', dur:4.0, mode:'W0-I2V', lens:'24mm',
      note:'【全片最大的东西其实是天】暴雨止歇，公里宽光柱边缘在海面移动，将灰海一寸寸照亮为蔚蓝', map:null,
      render(t, d) {
        const p = P.ss(0, 3.8, t);
        P.beginFrame([0, 4, 120], [0, 18, -200], 60, t*1.0, 2400, 0.0, [0.12+p*0.18, 0.20+p*0.28, 0.30+p*0.35]);
        // Giant dawn light shaft sweeping across floating wreckage
        cone(P.T(0, 140, -80 + p*120), 160, 320, 160, [1.0, 0.92, 0.72], 0.85, 0.26*p);
        for (let i=0;i<10;i++) box(P.T(-60+i*14, 0.8, -20+(i%3)*25), 7, 1.5, 4, PAL.ROCK);
      }
    },

    // ===================== ACT VI: 晴日坟场 =====================
    { id:'S79', act:'ACT VI · 晴日坟场', title:'暴晴海面：前2秒纯美蓝金晴海，第3秒焦黑钢骸与彩虹油膜滑入画底', dur:5.0, mode:'W1-I2V', lens:'35mm',
      note:'【唯一高饱和段落】无手持有序滑移，无鼓无铜管无人声——先让它美，再让残骸无尽滑入画面', map:null,
      render(t, d) {
        const p = P.ss(0, 5.0, t);
        P.beginFrame([0, 95, 160 - p*140], [0, 0, -40 - p*140], 54, t*0.8, 2800, 0.0, [0.22, 0.56, 0.88]);
        // Wreckage field entering from bottom of frame at t=2s!
        for (let i=0;i<18;i++) {
          box(P.T(((i*37)%180)-90, 1.2, -160 - (i*18)), 14+(i%3)*8, 3, 6, PAL.OIL);
          sph(P.T(((i*53)%160)-80, 0.5, -155 - (i*16)), 28, 0.5, 22, [0.35, 0.55, 0.65], 0.3, 0.45);
        }
      }
    },
    { id:'S80', act:'ACT VI · 晴日坟场', title:'苏联残部：伤痕累累无畏舰向左退走，莫罗佐夫回头望向空海(大提琴起)', dur:7.0, mode:'W0-FLF', lens:'50-75mm',
      note:'【大提琴第3秒极轻起音】舰向画左走，莫罗佐夫回头朝画右看堡垒沉没的空海；娜塔莎闭眼，脚边摆样本箱', map:null,
      render(t, d) {
        const p = P.ss(0, 6.8, t);
        P.beginFrame([P.lerp(40, 6, p), P.lerp(28, 12, p), P.lerp(130, 26, p)], [0, 11, 0], P.lerp(48, 30, p), t*0.8, 2200, 0.0, [0.25, 0.58, 0.90]);
        P.drawDreadnought(P.mul(P.T(-t*2.5, 0, 0), P.RY(Math.PI)));
        drawHuman(-t*2.5 + 8, 11, 6, false, PAL.SOVR);
        drawHuman(-t*2.5 + 5, 11, 6, false, PAL.SOV);
      }
    },
    { id:'S81', act:'ACT VI · 晴日坟场', title:'盟军残部：断桅驱逐舰拖油带向左退走，卡特凝视融化渗水的低温箱', dur:7.0, mode:'W0-FLF', lens:'50-75mm',
      note:'推过蛛网碎裂舰桥玻璃：卡特眼神空洞，低温箱化水一滴滴落下，远处后甲板谭雅抱警犬靠壁而坐', map:null,
      render(t, d) {
        const p = P.ss(0, 6.8, t);
        P.beginFrame([P.lerp(35, 4, p), P.lerp(22, 10, p), P.lerp(115, 22, p)], [0, 9, 0], P.lerp(48, 28, p), t*0.8, 2200, 0.0, [0.25, 0.58, 0.90]);
        P.drawAssaultDestroyer(P.mul(P.T(-t*2.5, 0, 0), P.RY(Math.PI)));
        drawHuman(-t*2.5 + 2, 9.5, 2, false, PAL.ALL);
        drawHuman(-t*2.5 - 18, 6.5, 2, true, PAL.ALLD);
      }
    },
    { id:'S82', act:'ACT VI · 晴日坟场', title:'升阳残部：残破薙刀巡洋舰向画右退走，神崎凛与百合子望向海平线', dur:7.0, mode:'W0-FLF', lens:'50-75mm',
      note:'【三路分飞】与上两镜反向朝画右退走：脚边烧焦数据模块，神崎凛眼中已无战意，百合子闭目靠壁', map:null,
      render(t, d) {
        const p = P.ss(0, 6.8, t);
        P.beginFrame([P.lerp(-35, -4, p), P.lerp(22, 10, p), P.lerp(115, 22, p)], [0, 9, 0], P.lerp(48, 28, p), t*0.8, 2200, 0.0, [0.25, 0.58, 0.90]);
        P.drawNaginata(P.T(t*2.5, 0, 0));
        drawHuman(t*2.5 - 2, 9, 3, false, PAL.EMP);
        drawHuman(t*2.5 - 8, 8.5, 3, true, PAL.EMPD);
      }
    },
    { id:'S83', act:'ACT VI · 晴日坟场', title:'漂浮的遗物：贴水面100mm微距，同一顶空钢盔在清澈蓝海起伏', dur:5.0, mode:'W0-I2V', lens:'100mm',
      note:'半浸水镜头：S18同一顶无标识钢盔倒扣漂浮，四周焦黑蓝图碎屑缓缓沉离阳光，油膜彩虹拉扯', map:null,
      render(t, d) {
        P.beginFrame([0, 0.35, 2.4], [0, 0.1, 0], 34, t*0.7, 100, 0.0, [0.28, 0.62, 0.92]);
        sph(P.T(0, 0.05 + Math.sin(t*2.2)*0.08, 0), 0.38, 0.25, 0.38, PAL.SOV);
        box(P.T(0.6, -0.05 - t*0.04, 0.2), 0.25, 0.02, 0.2, [0.15,0.15,0.16]);
      }
    },
    { id:'X6', act:'ACT VI · 晴日坟场', title:'【补镜X6】海鸥落在斜插海面的巨型焦黑炮管口，给拉远最小起点', dur:3.0, mode:'W0-I2V', lens:'85mm',
      note:'【最后一次尺度反转起点】一只白色海鸥在巨炮口小得像尘埃，身后失焦是半塌黑孤礁', map:null,
      render(t, d) {
        P.beginFrame([0, 4.5, 14], [0, 3.8, -10], 36, t*0.7, 600, 0.0, [0.28, 0.62, 0.92]);
        cyl(P.mul(P.T(0, 2, 0), P.RZ(-0.65)), 2.8, 18, 2.8, PAL.ROCK);
        sph(P.T(3.5, 6.8, 0), 0.45, 0.35, 0.65, PAL.WHT, 0.3); // tiny seabird!
        drawReefV31(P.T(25, 0, -180), 'd');
      }
    },
    { id:'S84', act:'ACT VI · 晴日坟场', title:'孤礁墓碑垂直拉远：80m匀速拉升至3000m，600m孤礁缩成蓝海黑点', dur:8.0, mode:'W2-FLF', lens:'24mm',
      note:'【巨物感终极反转】全片一直在把东西拍大，这8秒把600m孤礁拍成沧海一粟，三条微弱白尾迹朝三方散去', map:null,
      render(t, d) {
        const p = P.ss(0, 8.0, t);
        const h = P.lerp(95, 1400, Math.pow(p, 1.5));
        P.beginFrame([0, h, 8], [0, 0, 0], 56, t*0.7, 3600, 0.0, [0.22, 0.54, 0.88]);
        drawReefV31(P.T(0, 0, 0), 'd');
        P.drawPlume(0, 0, 85, 8, 0.35);
        // 3 faint departing wakes!
        P.seg([-80, 2, 35], [-620, 2, 160], 3.5, PAL.WHT, 0.4, 0.55);
        P.seg([-80, 2, -45], [-640, 2, -260], 3.5, PAL.WHT, 0.4, 0.55);
        P.seg([95, 2, 10], [660, 2, -40], 3.5, PAL.WHT, 0.4, 0.55);
      }
    },
    { id:'S85', act:'ACT VI · 晴日坟场', title:'回到近地轨道：镜像L01减速停稳，物理闭环重回首帧卫星阵列！', dur:8.0, mode:'W2-FLF', lens:'24mm',
      note:'【首尾物理闭环】尾帧直接复用L01首帧！海洋弯成地球弧线，天空转黑，卫星绿光闪烁如初，风声归零只留电流嗡鸣', map:null,
      render(t, d) {
        const p = P.ss(0, 7.6, t);
        const decel = 1.0 - Math.pow(1.0 - p, 2.2);
        const eye = [P.lerp(0, -65, decel), P.lerp(45, 420, decel), P.lerp(10, 110, decel)];
        const tgt = [P.lerp(0, 10, decel), P.lerp(-20, 280, decel), 0];
        const sky = [P.lerp(0.22,0.01,p), P.lerp(0.54,0.015,p), P.lerp(0.88,0.025,p)];
        P.beginFrame(eye, tgt, P.lerp(72, 46, decel), t, 2800, 0.0, sky);
        for (let i=0;i<5;i++) {
          drawSatellite60(P.T(-25 + i*85 + t*3, 385 + i*14, 30 - i*45), null);
        }
        sph(P.T(0, -420, -120), 950, 950, 950, [0.16, 0.42, 0.72], 0.15);
      }
    },
    { id:'S86', act:'ACT VI · 晴日坟场', title:'落版：2035 · 浮岛海战 — 风停了，海晴了。没有赢家。', dur:4.0, mode:'POST-TITLE', lens:'—',
      note:'【彻底静音留白】纯黑底极简白字缓缓浮现', map:null,
      render(t, d) {
        P.beginFrame([0,0,5],[0,0,0],50,t,100,0,[0.01,0.01,0.015]);
      }
    },
  ];

  A.SHOTS.push(...PART2);
})();
