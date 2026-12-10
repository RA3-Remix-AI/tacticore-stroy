// =============================================================================
// 《2035 浮岛海战：钢礁之下》Full-Film 3D White-Model Animatic Engine — PART 1
// Enhanced 1:1 Meter RA3 Silhouettes + 2.39:1 Director HUD + Acts I, II, III
// =============================================================================
window.Animatic = (function() {
  const P = window.Previs3D;

  // Faction-readable white-model palette (muted greyscale + subtle faction accent)
  const PAL = {
    ALL:  [0.72, 0.78, 0.86],
    ALLD: [0.36, 0.42, 0.50],
    SOV:  [0.48, 0.49, 0.50],
    SOVD: [0.24, 0.25, 0.27],
    SOVR: [0.74, 0.24, 0.18],
    EMP:  [0.92, 0.93, 0.96],
    EMPD: [0.40, 0.42, 0.46],
    EMPR: [0.85, 0.28, 0.16],
    ROCK: [0.18, 0.20, 0.23],
    FOG:  [0.76, 0.80, 0.84],
    HUM:  [0.95, 0.90, 0.45], // High-vis 1.8m scale human marker!
    CYAN: [0.35, 0.88, 1.00],
    BLUE: [0.25, 0.65, 1.00],
    BEAM: [1.00, 0.94, 0.72],
    FIRE: [1.00, 0.52, 0.14],
    OIL:  [0.06, 0.06, 0.08],
    RED:  [0.95, 0.22, 0.16],
    AMB:  [0.98, 0.72, 0.22],
    WHT:  [0.98, 0.99, 1.00],
  };

  function box(M, sx, sy, sz, c, e=0, a=1) { P.draw(P.BOX, P.mul(M, P.S(sx, sy, sz)), c, e, a); }
  function cyl(M, rx, ry, rz, c, e=0, a=1) { P.draw(P.CYL, P.mul(M, P.S(rx, ry, rz)), c, e, a); }
  function sph(M, sx, sy, sz, c, e=0, a=1) { P.draw(P.SPHERE, P.mul(M, P.S(sx, sy, sz)), c, e, a); }
  function cone(M, sx, sy, sz, c, e=0, a=1){ P.draw(P.CONE, P.mul(M, P.S(sx, sy, sz)), c, e, a); }

  // 1.8m Human Scale Marker (always readable!)
  function drawHuman(x, y, z, kneeling=false, col=PAL.HUM, facingDir=0) {
    const h = kneeling ? 1.15 : 1.8;
    const M = P.mul(P.T(x, y, z), P.RY(facingDir));
    box(P.mul(M, P.T(0, h*0.46, 0)), 0.48, h*0.72, 0.36, col, 0.25);
    sph(P.mul(M, P.T(0, h*0.92, 0)), 0.34, 0.36, 0.34, col, 0.3);
  }

  // Authentic 155m 6-Legged RA3 Iron Fortress (NO shoebox! Compact sloped mech + 3 huge hexagonal barrels + rooftop rocket pod!)
  function drawIronFortressV31(M, damage=0, includeCrew=true, gunElev=0.04) {
    // Sloped angular main mech chassis (compact & aggressive, NOT a long freight box!)
    box(P.mul(M, P.T(0, 26, 0)), 74, 18, 48, PAL.SOV);
    box(P.mul(M, P.mul(P.T(14, 34, 0), P.RZ(-0.22))), 44, 14, 38, PAL.SOVD);
    box(P.mul(M, P.T(-12, 39, 0)), 34, 12, 32, PAL.SOVR, 0.15);
    // Glowing red forward optical sensor cluster
    for (const ez of [-6, 0, 6]) sph(P.mul(M, P.T(37, 34, ez)), 3.2, 3.2, 3.2, PAL.RED, 0.95);
    // Rooftop twin red-nosed rocket box (bare top deck = no AA!)
    box(P.mul(M, P.T(-18, 49, 0)), 18, 10, 22, PAL.SOVD);
    for (const rz of [-6, 0, 6]) sph(P.mul(M, P.T(-9, 50, rz)), 3.5, 3.5, 3.5, PAL.RED, 0.5);
    // Twin angled rear cannons
    for (const rz of [-8, 8]) {
      const rm = P.mul(M, P.mul(P.T(-30, 44, rz), P.RZ(0.55)));
      cyl(P.mul(rm, P.mul(P.T(-14, 0, 0), P.RZ(Math.PI/2))), 2.2, 28, 2.2, PAL.SOVD);
    }
    // 3 COLOSSAL parallel hexagonal main siege barrels jutting far forward (+X)!
    for (const gz of [-9.5, 0, 9.5]) {
      const gm = P.mul(M, P.mul(P.T(28, 30, gz), P.RZ(gunElev)));
      cyl(P.mul(gm, P.mul(P.T(32, 0, 0), P.RZ(Math.PI/2))), 5.2, 68, 5.2, PAL.SOVD);
      cyl(P.mul(gm, P.mul(P.T(66, 0, 0), P.RZ(Math.PI/2))), 6.0, 5, 6.0, PAL.SOV);
    }
    // 6 Muscular articulated spider legs splayed into ocean
    const legX = [-30, 0, 30];
    for (const side of [-1, 1]) {
      for (let i=0;i<3;i++) {
        const lx = legX[i];
        const yaw = side * (0.35 - i * 0.35);
        const hip = P.mul(M, P.mul(P.T(lx, 22, side*24), P.RY(yaw)));
        box(P.mul(hip, P.mul(P.T(0, 5, side*14), P.RX(-side*0.35))), 11, 10, 28, PAL.SOVR);
        box(P.mul(hip, P.mul(P.T(0, -10, side*30), P.RX(side*1.05))), 10, 9, 36, PAL.SOVD);
        // Splash foam at waterline foot
        sph(P.mul(hip, P.T(0, -22, side*38)), 14, 5, 14, PAL.WHT, 0.25, 0.55);
      }
    }
    if (includeCrew) {
      for (const cx of [-20, -4, 12, 26]) {
        const p = P.mul(M, P.T(cx, 35.5, 22));
        drawHuman(p[12], p[13], p[14], false, PAL.HUM);
      }
    }
    if (damage > 0.05) {
      sph(P.mul(M, P.T(26, 30, 0)), 22*damage, 28*damage, 22*damage, PAL.FIRE, 1.0, 0.88);
    }
  }

  // 280m Monumental True-Scale Allied Aircraft Carrier
  function drawCarrier280(M, withParkedJets=true) {
    box(P.mul(M, P.T(0, 8, 0)), 280, 16, 54, PAL.ALLD);
    box(P.mul(M, P.T(4, 17, -4)), 276, 2.5, 68, PAL.ALL);
    // Catapult tracks
    box(P.mul(M, P.T(35, 18.4, 8)), 135, 0.4, 2.4, PAL.CYAN, 0.7);
    box(P.mul(M, P.T(35, 18.4, -12)), 135, 0.4, 2.4, PAL.CYAN, 0.7);
    // Aft faceted stealth island (starboard / far side Z=-24)
    box(P.mul(M, P.T(-72, 32, -24)), 44, 28, 15, PAL.ALL);
    box(P.mul(M, P.T(-68, 52, -24)), 14, 18, 10, PAL.ALLD);
    if (withParkedJets) {
      for (let i=0;i<5;i++) {
        drawHurricane(P.mul(M, P.T(-115 + i*22, 19.6, -24)), 0);
      }
    }
  }

  // 16m Hurricane Recon Jet (+X nose)
  function drawHurricane(M, burner=0) {
    box(M, 15.5, 2.1, 3.6, PAL.ALL);
    box(P.mul(M, P.T(-1.5, 0, 0)), 5.4, 0.6, 13.5, PAL.ALL);
    box(P.mul(M, P.T(-5.8, 2.0, 2.1)), 3.2, 2.8, 0.4, PAL.ALLD);
    box(P.mul(M, P.T(-5.8, 2.0, -2.1)), 3.2, 2.8, 0.4, PAL.ALLD);
    if (burner > 0.05) {
      cyl(P.mul(M, P.mul(P.T(-8.5 - 6*burner, 0, 0), P.RZ(Math.PI/2))), 1.5, 12*burner, 1.5, PAL.CYAN, 1.0, 0.9);
    }
  }

  // 195m Zeus Flying Battleship (Twin Prow + 4 Glowing Belly Lift Engines)
  function drawZeus195(M, smoking=false, t=0) {
    // Twin forward faceted prows (+X)
    box(P.mul(M, P.T(46, 0, -22)), 105, 20, 24, PAL.ALL);
    box(P.mul(M, P.T(46, 0,  22)), 105, 20, 24, PAL.ALL);
    box(P.mul(M, P.T(-28, 4, 0)), 118, 26, 68, PAL.ALLD);
    // Tall conning bridge
    box(P.mul(M, P.T(-14, 30, 0)), 40, 32, 22, PAL.ALL);
    // 4 Giant underside vertical lift engines + downward plasma wash!
    for (const [nx, nz] of [[28, -36], [28, 36], [-56, -44], [-56, 44]]) {
      box(P.mul(M, P.T(nx, -2, nz)), 26, 22, 18, PAL.ALLD);
      cyl(P.mul(M, P.T(nx, -15, nz)), 15, 6, 15, PAL.CYAN, 1.0, 0.95);
      cone(P.mul(M, P.mul(P.T(nx, -42, nz), P.RX(Math.PI))), 20, 52, 20, PAL.CYAN, 0.9, 0.35);
    }
    if (smoking) {
      for (let k=0;k<6;k++) {
        sph(P.mul(M, P.T(-62 - k*20 - (t*20%20), 6+k*5, 44)), 14+k*5, 14+k*5, 14+k*5, [0.12,0.13,0.15], 0, 0.72);
      }
    }
  }

  // 60m Orbital Computing Satellite (Soviet/Global relay array)
  function drawSatellite60(M, laserTarget=null) {
    box(M, 60, 5.5, 6.0, PAL.SOV);
    box(P.mul(M, P.T(-10, 0, 0)), 16, 11, 11, [0.82, 0.68, 0.30], 0.15); // gold foil server block
    box(P.mul(M, P.T(18, 0, 0)), 12, 9, 9, PAL.SOVR, 0.15);
    // Giant dark solar wings
    for (const sz of [-28, 28]) {
      box(P.mul(M, P.T(-8, 1, sz)), 18, 0.6, 44, [0.14, 0.17, 0.24], 0.1);
      box(P.mul(M, P.T(20, 1, sz)), 14, 0.6, 38, [0.14, 0.17, 0.24], 0.1);
    }
    if (laserTarget) {
      P.seg([M[12], M[13]-6, M[14]], laserTarget, 0.75, [0.35, 1.0, 0.55], 1.0, 0.88);
    }
  }

  // 62m Akula Attack Sub (+X nose)
  function drawAkula62(M) {
    cyl(P.mul(M, P.RZ(Math.PI/2)), 9, 54, 9, PAL.SOVD);
    sph(P.mul(M, P.T(27, 0, 0)), 14, 9, 9, PAL.SOVD);
    box(P.mul(M, P.T(6, 7.5, 0)), 14, 7, 3.2, PAL.SOV); // low swept sail
    box(P.mul(M, P.T(-28, 4.5, 0)), 6, 8, 1.2, PAL.SOV); // rudder + sonar pod
    sph(P.mul(M, P.T(-28, 9, 0)), 5, 2.6, 2.6, PAL.SOVR);
  }

  // 15m Empire Seawing Manta Sub (-X nose)
  function drawSeawing15(M) {
    box(M, 12, 1.6, 15, PAL.EMP);
    box(P.mul(M, P.T(2, 1.2, 0)), 5, 1.6, 3.2, PAL.EMPD);
    box(P.mul(M, P.T(-4, 0, 5)), 6, 1.2, 4, PAL.EMPR, 0.2);
    box(P.mul(M, P.T(-4, 0, -5)), 6, 1.2, 4, PAL.EMPR, 0.2);
  }

  // 28m Soviet Desolater Twin-Boom Bomber (+X nose)
  function drawDesolater28(M, spraying=false) {
    box(M, 14, 4.2, 5.5, PAL.SOV); // central armored pod
    box(P.mul(M, P.T(-1, 0.5, 0)), 7.5, 1.2, 28, PAL.SOV); // main wing
    box(P.mul(M, P.T(-10, 0.5, 8)), 22, 2.0, 2.2, PAL.SOVD); // twin tail booms
    box(P.mul(M, P.T(-10, 0.5, -8)), 22, 2.0, 2.2, PAL.SOVD);
    box(P.mul(M, P.T(-20, 2.8, 0)), 3.2, 4.0, 17, PAL.SOVR); // tail bridge
    if (spraying) {
      box(P.mul(M, P.T(-4, -22, 0)), 24, 42, 16, PAL.OIL, 0, 0.78);
    }
  }

  // 600m Reef States (a=intact, b=90x60 steel door exposed, c=half-collapsed ribs, d=dawn)
  function drawReefV31(M, state='a', shatter=0) {
    if (state === 'a') {
      cone(P.mul(M, P.T(-120, 42, 0)), 220, 92, 240, PAL.ROCK);
      cone(P.mul(M, P.T(110, 38, -20)), 240, 86, 220, PAL.ROCK);
      cone(P.mul(M, P.T(0, 52, 10)), 210, 104, 210, PAL.ROCK);
    } else if (state === 'b') {
      // Intact wings + exposed 90m x 60m riveted steel blast door glowing cold blue!
      cone(P.mul(M, P.T(-160, 44, -15)), 210, 92, 220, PAL.ROCK);
      cone(P.mul(M, P.T(160, 40, -15)), 210, 88, 220, PAL.ROCK);
      cone(P.mul(M, P.T(0, 76, -45)), 240, 62, 160, PAL.ROCK);
      // 90m x 60m steel blast door
      box(P.mul(M, P.T(0, 30, 35)), 90, 60, 14, PAL.SOVD);
      box(P.mul(M, P.T(-46, 30, 42)), 2.5, 60, 2, PAL.CYAN, 0.95);
      box(P.mul(M, P.T(46, 30, 42)), 2.5, 60, 2, PAL.CYAN, 0.95);
      box(P.mul(M, P.T(0, 61, 42)), 94, 2.5, 2, PAL.CYAN, 0.95);
      // Catwalk + 2m hatch on right side of door!
      box(P.mul(M, P.T(58, 4, 44)), 22, 1.2, 4, PAL.ALL);
      box(P.mul(M, P.T(56, 6, 42)), 2.0, 3.0, 1.5, PAL.CYAN, 0.85);
      if (shatter > 0.02 && shatter < 0.98) {
        for (let i=0;i<10;i++) {
          const sx = ((i%5)-2)*22, sy = 15 + Math.floor(i/5)*28 - shatter*shatter*85;
          if (sy > -20) box(P.mul(M, P.T(sx, sy, 48 + shatter*45)), 24, 22, 10, PAL.ROCK);
        }
      }
    } else {
      // 'c' or 'd': half collapsed exposing scorched black steel ribs!
      cone(P.mul(M, P.T(-130, 34, -10)), 200, 72, 200, PAL.ROCK);
      for (let r=-4;r<=4;r++) {
        box(P.mul(M, P.mul(P.T(40 + r*22, 22, 0), P.RZ(0.18*r))), 5, 52, 8, [0.10, 0.11, 0.13]);
      }
    }
  }

  // Smooth Fog Wall Plane (NO giant spheres!)
  function drawFogWall(x, glow=0.18, height=1500) {
    box(P.T(x, height*0.45, 0), 30, height, 6000, PAL.FOG, glow, 0.92);
  }

  // Interior Bridge Blocking (with directional look cone!)
  function drawBridgeInterior(faction, lookRight, t, flash=0, redAlert=false) {
    const isSov = faction === 'SOV';
    const bg = isSov ? [0.10, 0.04, 0.04] : [0.04, 0.08, 0.11];
    P.beginFrame([0, 1.7, 3.6], [lookRight ? 0.5 : -0.5, 1.65, -1.5], 44, t, 80, 0.0, bg);
    // Floor + ceiling + back bulkhead
    box(P.T(0, 0, 0), 10, 0.2, 10, [0.14, 0.16, 0.18]);
    box(P.T(0, 3.2, 0), 10, 0.2, 10, [0.12, 0.14, 0.16]);
    box(P.T(0, 1.6, -2.5), 10, 3.2, 0.3, isSov ? [0.24, 0.12, 0.12] : [0.14, 0.20, 0.25]);
    // Armoured window on look side
    const wx = lookRight ? 2.8 : -2.8;
    const winCol = flash > 0.1 ? [1.0, 0.95, 0.78] : [0.65, 0.74, 0.80];
    box(P.T(wx, 1.85, 0.2), 0.15, 1.6, 4.5, winCol, 0.45 + flash*0.55);
    // Console
    box(P.T(0, 0.75, 0.8), 3.6, 1.0, 0.9, [0.18, 0.21, 0.25]);
    box(P.T(0, 1.28, 0.8), 1.4, 0.08, 0.6, redAlert ? PAL.RED : (isSov ? PAL.AMB : PAL.CYAN), 0.9);
    // Commander silhouette + directional look-cone arrow!
    const px = lookRight ? -0.9 : 0.9;
    drawHuman(px, 0.1, 0.5, false, isSov ? PAL.SOVR : PAL.ALL, lookRight ? 0 : Math.PI);
    // Look direction line toward window
    P.seg([px, 1.65, 0.5], [px + (lookRight ? 1.8 : -1.8), 1.65, 0.3], 0.04, isSov ? PAL.RED : PAL.CYAN, 0.9, 0.85);
    if (redAlert) sph(P.T(0, 2.9, -1.5), 0.35, 0.35, 0.35, PAL.RED, 0.5 + 0.5*Math.sin(t*14));
  }

  // ===========================================================================
  // SHOT REGISTRY — ACTS I, II, III (Part 2 appends Acts IV, V, VI!)
  // ===========================================================================
  const SHOTS = [
    // ===================== ACT I: 天眼落雾 =====================
    { id:'L01', act:'ACT I · 天眼落雾', title:'轨道卫星集群 → 垂直俯冲气旋云眼', dur:10.0, mode:'W2-FLF', lens:'24mm',
      note:'【开场】卫星太阳翼切出画框 + 绿光链路锁死太平洋气旋 → 6-10s 持续加速俯冲云眼', map:null,
      render(t, d) {
        const plunge = P.ss(3.8, 9.8, t);
        const accel = Math.pow(plunge, 2.4);
        const eye = [P.lerp(-65, 0, P.ss(0, 6.5, t)), P.lerp(420, 24, accel), P.lerp(110, 10, P.ss(0, 8.5, t))];
        const tgt = [P.lerp(10, 0, P.ss(2, 6, t)), P.lerp(280, -35, P.ss(2, 9, t)), 0];
        const sky = [P.lerp(0.01,0.22,P.ss(6.5,10,t)), P.lerp(0.015,0.25,P.ss(6.5,10,t)), P.lerp(0.025,0.28,P.ss(6.5,10,t))];
        P.beginFrame(eye, tgt, P.lerp(46, 78, P.ss(4, 10, t)), t, 2800, 0.0, sky);
        for (let i=0;i<5;i++) {
          const sx = -25 + i*85 + t*6;
          drawSatellite60(P.T(sx, 385 + i*14, 30 - i*45), t > 1.5 && t < 5.5 ? [0, 20, 0] : null);
        }
        // Cyclone eye rings
        for (let r=0;r<22;r++) {
          const a = r*0.72 - t*0.5, rad = 28 + r*12;
          sph(P.T(Math.cos(a)*rad, 8 + r*6, Math.sin(a)*rad), 36, 18, 36, PAL.FOG, 0.05, 0.72);
        }
      }
    },
    { id:'L02a', act:'ACT I · 天眼落雾', title:'破云贴宙斯舰腹 → 盟北苏南双列舰队', dur:6.0, mode:'W2-R2V', lens:'35mm',
      note:'【T0站位】头顶 195m 宙斯双艏舰腹滑过 → 下方盟北(280m航母+3驱逐舰) / 苏南(2无畏+155m六足钢铁堡垒) 全朝右', map:'T0',
      render(t, d) {
        const p = P.ss(0, 5.6, t), adv = t*12;
        const eye = [P.lerp(-220, -30, p), P.lerp(280, 48, Math.pow(p, 0.9)), P.lerp(130, 195, p)];
        const tgt = [P.lerp(-40, 120, p), P.lerp(292, 22, P.ss(0.9, 3.8, t)), P.lerp(20, -20, p)];
        P.beginFrame(eye, tgt, 58, t*1.6, 3600, 0.0, [0.16, 0.20, 0.24]);
        drawZeus195(P.T(-105 + adv*1.3, 315, 72));
        // Allied NORTH (far)
        drawCarrier280(P.T(-180 + adv, 0, -195));
        for (let i=0;i<3;i++) P.drawAssaultDestroyer(P.T(55 + i*105 + adv, 0, -165 + i*8));
        // Soviet SOUTH (near)
        P.drawDreadnought(P.T(-210 + adv, 0, 22));
        P.drawDreadnought(P.T(-75 + adv, 0, 36));
        drawIronFortressV31(P.T(95 + adv, 0, 18), 0, true);
        drawReefV31(P.T(920, 0, -30), 'a');
        drawFogWall(1180, 0.22);
      }
    },
    { id:'L02b', act:'ACT I · 天眼落雾', title:'贴钢铁堡垒舷侧 → 2m水线驱逐舰艏与孤礁雾墙', dur:5.0, mode:'W1-FLF', lens:'24mm',
      note:'【巨物标尺】30m贴155m六足堡垒(栏杆1.8m水兵) → 降至2m水线掠过65m驱逐舰艏，右见600m孤礁+1500m雾墙', map:'T0',
      render(t, d) {
        const p = P.ss(0, 4.8, t);
        const eye = [P.lerp(-145, 78, p), P.lerp(32, 3.0, Math.pow(p, 0.85)), P.lerp(168, 52, p)];
        const tgt = [P.lerp(55, 240, p), P.lerp(24, 18, p), P.lerp(-10, -22, p)];
        P.beginFrame(eye, tgt, P.lerp(52, 62, p), t*1.8, 3400, 0.0, [0.17, 0.21, 0.25]);
        drawIronFortressV31(P.T(-60 + t*6, 0, 24), 0, true);
        P.drawAssaultDestroyer(P.T(106 + t*7, 0, 24));
        P.drawAssaultDestroyer(P.T(240 + t*7, 0, -55));
        drawReefV31(P.T(660, 0, -25), 'a');
        drawFogWall(920, 0.25);
      }
    },
    { id:'L03A', act:'ACT I · 天眼落雾', title:'苏军舰桥：莫罗佐夫（原班锁定）催促强行突入', dur:6.0, mode:'W0-I2V', lens:'50mm',
      note:'莫罗佐夫（俄，画左朝右）：「卡特，我们在浪费时间。直接冲过浓雾！」（听筒半遮嘴，暗红战备灯）', map:null,
      render(t, d) { drawBridgeInterior('SOV', true, t, (t>3.8 && t<4.15)?0.85:0, true); }
    },
    { id:'L03B', act:'ACT I · 天眼落雾', title:'盟军舰桥：女舰长卡特（原班锁定）否决并派侦察机', dur:9.0, mode:'W0-FLF', lens:'40-65mm',
      note:'卡特（英，画左朝右）：「不行，莫罗佐夫，雷达全盲。全舰压速，派一架侦察机进雾。」（冷青光，同朝右=盟友）', map:null,
      render(t, d) { drawBridgeInterior('ALL', true, t, 0, false); }
    },
    { id:'L04', act:'ACT I · 天眼落雾', title:'280m盟军航母甲板：暴雨蒸汽弹射入1500m雾墙', dur:9.0, mode:'W2-FLF', lens:'35mm',
      note:'1.5m甲板低机位+1.8m跪姿弹射官 → 3s放飞16m飓风战机左→右弹射 → 缩成1500m雾墙前一颗火星(第8s吞没)', map:null,
      render(t, d) {
        const launchT = 2.8, post = Math.max(0, t - launchT);
        const pan = P.ss(launchT, 8.2, t);
        const eye = [-52, 20.0, 24];
        const tgt = [P.lerp(58, 280, pan), P.lerp(21, 58, pan), P.lerp(-6, -24, pan)];
        P.beginFrame(eye, tgt, 50, t*1.8, 3200, 0.0, [0.18, 0.22, 0.26]);
        drawCarrier280(P.T(-40, 0, 0), true);
        drawHuman(-19, 18.3, 14, true, [1.0, 0.85, 0.15]);
        drawHuman(-28, 18.3, 16, true, [0.2, 0.8, 0.3]);
        drawHuman(-34, 18.3, 12, false, [0.85, 0.25, 0.2]);
        const jx = t < launchT ? -8 : -8 + post*28 + post*post*34;
        const jy = t < launchT ? 19.6 : 19.6 + Math.max(0, post-1.0)*Math.max(0, post-1.0)*14;
        const pitch = t < launchT+0.8 ? 0 : Math.min(0.26, (post-0.8)*0.12);
        if (jx < 760) drawHurricane(P.mul(P.T(jx, jy, 5), P.RZ(pitch)), t > 2.0 ? 1.4 : 0.4);
        P.drawAssaultDestroyer(P.T(230, 0, -130));
        drawFogWall(780, 0.32);
      }
    },
    { id:'L05', act:'ACT I · 天眼落雾', title:'座舱POV：十秒揭晓240m海形超级要塞 + 6帧静电切', dur:9.2, mode:'W1-FLF', lens:'18mm',
      note:'猎鹰一号（英）：「能见度零，屏幕干净……等等，那他妈是——」【240m要塞塞满风挡 + 80m巡洋舰像小船 + 6帧静电】', map:null,
      render(t, d) {
        if (t > 8.95) {
          P.beginFrame([0,0,5],[0,0,0],60,t,100,0,[0.75,0.78,0.80]); return; // 6-frame static cut!
        }
        const reveal = P.ss(5.8, 8.2, t);
        const eye = [P.lerp(-280, -195, t/9.0), 36 + Math.sin(t*12)*0.25, 0];
        P.beginFrame(eye, [0, 42, 0], 74, t*2.0, 2200, 0.0, [0.24, 0.28, 0.32]);
        // Cockpit frame
        box(P.T(eye[0]+1.8, eye[1]-0.9, 0), 0.5, 0.55, 1.4, [0.08,0.10,0.12]);
        P.seg([eye[0]+0.9, eye[1]-0.7, -0.58], [eye[0]+2.0, eye[1]+0.65, -0.32], 0.045, [0.08,0.10,0.12]);
        P.seg([eye[0]+0.9, eye[1]-0.7,  0.58], [eye[0]+2.0, eye[1]+0.65,  0.32], 0.045, [0.08,0.10,0.12]);
        // 240m Sea Giga-Fortress filling entire windscreen + 80m Naginata Cruiser!
        P.drawGigaSea(P.mul(P.T(25, 0, 0), P.RY(Math.PI)), reveal);
        sph(P.T(-55, 36, 0), 22, 22, 22, PAL.CYAN, 1.0, 0.9*reveal);
        P.drawNaginata(P.mul(P.T(-78, 0, 72), P.RY(Math.PI)));
        // Parting fog curtains
        if (reveal < 0.95) {
          box(P.T(eye[0]+45, 45, -18 - reveal*110), 4, 140, 120, PAL.FOG, 0.3, 0.95*(1-reveal*0.7));
          box(P.T(eye[0]+45, 45,  18 + reveal*110), 4, 140, 120, PAL.FOG, 0.3, 0.95*(1-reveal*0.7));
        }
      }
    },
    { id:'L06', act:'ACT I · 天眼落雾', title:'盟军舰桥：失联呼救 → 卡特话半突遭爆闪打断', dur:8.0, mode:'W0-FLF', lens:'65mm',
      note:'通讯官：「猎鹰一号请回答！」→ 卡特：「太安静了，全体一级战备——」【话音未落窗外白金爆闪震颤舰桥！】', map:null,
      render(t, d) {
        const flash = t > 6.8 ? P.ss(6.8, 7.2, t) : 0;
        drawBridgeInterior('ALL', true, t, flash, t > 6.5);
      }
    },
    { id:'X1', act:'ACT I · 天眼落雾', title:'【补镜X1】反应先于奇观：堡垒甲板水兵直面雾中白光', dur:2.5, mode:'W1-I2V', lens:'35mm',
      note:'【反应先于奇观】1.8m水兵站在巨型六角主炮炮根旁，浓雾2秒内暴亮刺眼冷白光，雨滴变白，抬手遮眼', map:null,
      render(t, d) {
        const glare = P.ss(0.3, 2.3, t);
        P.beginFrame([-11, 39.2, 19.5], [18, 39.0, 6], 48, t, 1800, 0.0, [0.22+glare*0.65, 0.25+glare*0.65, 0.28+glare*0.62]);
        drawIronFortressV31(P.T(-22, 0, -2), 0, false);
        drawHuman(-3.5, 37.0, 14.5, false, [0.8+glare*0.2, 0.8+glare*0.2, 0.85+glare*0.15]);
        drawFogWall(180, 0.3 + glare*0.7, 400);
      }
    },
    { id:'L07', act:'ACT I · 天眼落雾', title:'水线3m固定：白金吐息劈中钢铁堡垒 + 14帧光先于声静音', dur:8.0, mode:'W1-FLF', lens:'24mm',
      note:'【寂静点 14f】2s驱逐舰宽吐息右→左劈中155m六足堡垒，命中瞬间0.58s绝对静音 → 3s起100m火柱+冲击波5s拍镜！', map:'T0',
      render(t, d) {
        const hitT = 2.0, shockT = 4.8;
        const shake = (t > shockT && t < 6.8) ? Math.sin(t*95)*3.2*Math.exp(-(t-shockT)*1.4) : 0;
        P.beginFrame([-168+shake, 6.5+shake*0.4, 192], [52, 32, -8], 54, t*1.8, 3200, 0.0, [0.16, 0.20, 0.24]);
        const recoil = t > hitT ? Math.min(0.12, (t-hitT)*0.08)*Math.exp(-(t-hitT)*0.3) : 0;
        drawIronFortressV31(P.mul(P.T(-72 - (t>hitT?Math.min(10,(t-hitT)*4):0), 0, 18), P.RZ(recoil)), t>hitT?1.0:0, true);
        drawFogWall(360, 0.25 + P.ss(0.5, 2.0, t)*0.65, 600);
        if (t >= 1.85 && t < 4.5) {
          const sw = Math.min(1, (t-1.85)/0.25);
          const bx = P.lerp(355, -24, sw);
          P.seg([355, 34, -18], [bx, 31, 18], 10.5, PAL.BEAM, 1.0, 0.95);
          P.seg([355, 3, -18], [bx, 4, 18], 7.0, PAL.WHT, 0.4, 0.72); // boiling sea trench!
        }
        if (t > hitT) {
          const dt = t - hitT;
          P.drawPlume(-24, 18, Math.min(115, 25 + dt*32), 18 + dt*4, 0.85);
          P.drawExplosion(-22, 34 + dt*10, 18, 22 + Math.min(40, dt*18), 0.9);
          // Shockwave ring rushing across sea toward camera!
          const sr = dt * 62;
          P.draw(P.RING, P.mul(P.T(-24, 2.5, 18), P.S(sr, 4, sr)), PAL.WHT, 0.5, Math.max(0, 0.8 - dt*0.18));
        }
      }
    },

    // ===================== ACT II: 立体炼狱与骤然背叛 =====================
    { id:'S15', act:'ACT II · 立体炼狱', title:'升阳总齐射：三件套破雾，漫天橙白火箭跨海', dur:4.5, mode:'W1-FLF', lens:'28mm',
      note:'【三层景深】前景驱逐舰2名水兵背影 → 中景65m驱逐舰 → 远景240m海形要塞+110m云底龙头+2将军战列舰齐射', map:'T0',
      render(t, d) {
        P.beginFrame([-260, 12, 85], [140, 42, -30], 56, t*2.0, 3200, 0.0, [0.06, 0.09, 0.14]);
        drawHuman(-248, 8, 76, false); drawHuman(-244, 8, 78, false);
        P.drawAssaultDestroyer(P.T(-85, 0, 28));
        P.drawGigaSea(P.mul(P.T(210, 0, -25), P.RY(Math.PI)), 0.9);
        P.drawGigaAir(P.T(210, 138, -25), 0.95);
        P.drawShogun(P.mul(P.T(260, 0, -145), P.RY(Math.PI)));
        P.drawShogun(P.mul(P.T(290, 0, 110), P.RY(Math.PI)));
        // Hundreds of rocket arcs R->L!
        const p = P.ss(0.6, 4.2, t);
        for (let i=0;i<16;i++) {
          const rx = P.lerp(180, -220, (p + i*0.04)%1);
          const ry = 40 + Math.sin(((p + i*0.04)%1)*Math.PI)*95 + (i%4)*14;
          const rz = -120 + i*16;
          P.seg([rx, ry, rz], [rx+32, ry-4, rz], 1.1, PAL.FIRE, 1.0, 0.9);
        }
        if (t > 2.2) P.seg([160, 116, -25], [-180, 18, 25], 6.5, PAL.BEAM, 1.0, 0.9);
      }
    },
    { id:'X2', act:'ACT II · 立体炼狱', title:'【补镜X2】窗框装不下：舰桥窗外全是白瓷装甲与独眼', dur:2.5, mode:'W1-I2V', lens:'35mm',
      note:'【画框里的画框】整扇装甲窗被海形要塞塞满，不见天海不见边，3名舰员成剪影一动不动', map:null,
      render(t, d) {
        P.beginFrame([0, 1.7, P.lerp(4.0, 2.6, t/d)], [0, 1.7, -50], 50, t, 800, 0.0, [0.05, 0.08, 0.11]);
        // Window frame cutout
        box(P.T(-4.2, 1.7, 0), 3.0, 4.5, 0.4, [0.05,0.06,0.08]);
        box(P.T( 4.2, 1.7, 0), 3.0, 4.5, 0.4, [0.05,0.06,0.08]);
        box(P.T(0, 3.6, 0), 12, 1.5, 0.4, [0.05,0.06,0.08]);
        box(P.T(0, 0.1, 0), 12, 1.4, 0.4, [0.05,0.06,0.08]);
        for (const sx of [-1.4, 0, 1.2]) drawHuman(sx, 0.2, 1.2, false, [0.08,0.09,0.11]);
        // Colossal fortress sliding extremely slowly right outside window!
        P.drawGigaSea(P.mul(P.T(10 - t*6, -28, -95), P.RY(Math.PI/2)), 1.0);
        sph(P.T(10 - t*6, 4, -70), 22, 22, 22, PAL.WHT, 1.0);
      }
    },
    { id:'S16', act:'ACT II · 立体炼狱', title:'无畏级战列舰还击：三发V4重型火箭依次起竖点火', dur:4.0, mode:'W1-I2V', lens:'24mm',
      note:'莫罗佐夫画外音（俄）：「全炮——开火！」2m水线追逐艇拍115m无畏舰劈浪+三发V4依次向右上腾空', map:'T0',
      render(t, d) {
        P.beginFrame([88, 3.5 + Math.sin(t*7)*0.5, 72], [-10, 16, 0], 56, t*2.2, 2400, 0.0, [0.06, 0.08, 0.13]);
        P.drawDreadnought(P.T(-20 + t*5, 0, 0));
        for (let i=0;i<3;i++) {
          const lt = t - (0.6 + i*0.65);
          if (lt > 0) {
            const rx = 5 + i*16 + lt*55, ry = 18 + lt*42;
            P.seg([rx, ry, 0], [rx-22, ry-16, 0], 2.2, PAL.FIRE, 1.0, 0.95);
            P.drawExplosion(5 + i*16, 15, 0, Math.max(2, 18 - lt*12), 0.85);
          }
        }
      }
    },
    { id:'S17', act:'ACT II · 立体炼狱', title:'V4火箭贴海POV：1/x暴涨曲线穿高炮墙砸中薙刀巡洋舰', dur:4.0, mode:'W2-R2V', lens:'18mm',
      note:'【速度曲线】贴海5m 167m/s，前3s目标仅拇指大，最后12帧暴涨成一堵墙！3.5s橙白火球过曝', map:'T0',
      render(t, d) {
        const p = Math.min(1, t/3.6);
        const rx = P.lerp(-580, -18, p);
        P.beginFrame([rx-6, 7 + Math.sin(t*45)*0.3, 3.2], [0, 8, 0], 68, t*4.0, 2000, 0.0, [0.06, 0.08, 0.13]);
        // Rocket flank + fin in left foreground
        cyl(P.mul(P.T(rx+2, 6.2, 1.5), P.RZ(Math.PI/2)), 1.4, 14, 1.4, PAL.SOVR);
        for (let k=0;k<8;k++) P.drawFlak(-400 + k*48, 12 + (k%3)*8, (k%2?1:-1)*18, 9, k%2);
        P.drawNaginata(P.mul(P.T(0, 0, 0), P.RY(Math.PI/2)));
        if (t > 3.55) sph(P.T(rx+8, 7, 1), 35, 35, 35, PAL.FIRE, 1.0, 0.98);
      }
    },
    { id:'S18', act:'ACT II · 立体炼狱', title:'【反战微针 #1】空钢盔在倾斜积水甲板滚动停下', dur:2.5, mode:'W0-I2V', lens:'50mm',
      note:'【不拍血不拍脸】贴甲板20cm倾斜地平线：背景水浪卷走两名水兵，前景无标识钢盔滚过格栅停在水里', map:null,
      render(t, d) {
        P.beginFrame([0, 0.35, 2.2], [0, 0.25, -4], 45, t, 80, 0.0, [0.08, 0.07, 0.09]);
        box(P.mul(P.T(0, -0.1, 0), P.RZ(0.24)), 14, 0.2, 14, [0.16,0.18,0.20]);
        // Rolling steel helmet in foreground
        const hx = P.lerp(-0.9, 0.15, P.ss(0, 2.1, t));
        sph(P.T(hx, 0.18, 0.6), 0.34, 0.24, 0.34, PAL.SOV);
        // Distant silhouettes swept over rail
        if (t < 1.2) {
          drawHuman(-1.5 + t*3, 0.2, -3.5, false, PAL.HUM);
          drawHuman(-0.5 + t*3.2, 0.2, -3.8, false, PAL.HUM);
        }
      }
    },
    { id:'S19', act:'ACT II · 立体炼狱', title:'水下暗战①：两艘62m阿库拉潜艇超空泡鱼雷齐射', dur:4.5, mode:'W1-FLF', lens:'24mm',
      note:'水下30m暗青：近艇出画，头顶银色海面内侧掠过战舰黑龙骨，4枚超空泡鱼雷拉出笔直白尾迹右射', map:'T0',
      render(t, d) {
        P.beginFrame([-45, -26, 52], [25, -24, -10], 54, t, 600, 0.0, [0.02, 0.10, 0.14]);
        // Underside of sea surface + passing ship keel overhead
        box(P.T(0, 2, -10), 400, 0.5, 400, [0.22, 0.38, 0.45], 0.3, 0.45);
        box(P.T(-40 + t*15, -3, -20), 90, 8, 16, [0.05,0.06,0.08]);
        drawAkula62(P.T(-25 + t*3, -28, 15));
        drawAkula62(P.T(-55 + t*3, -34, -22));
        if (t > 1.2) {
          const dt = t - 1.2;
          for (let i=0;i<4;i++) {
            const tx = 8 + dt*65 - i*8, ty = i<2 ? -28 : -34, tz = i<2 ? 15+(i*3-1.5) : -22+((i-2)*3-1.5);
            P.seg([tx, ty, tz], [tx-38, ty, tz], 0.85, PAL.WHT, 0.9, 0.85);
          }
        }
      }
    },
    { id:'S20', act:'ACT II · 立体炼狱', title:'水下暗战②：3架15m海翼迎击，扇面鱼雷命中水下气泡火球', dur:4.0, mode:'W2-R2V', lens:'24mm',
      note:'潜艇鱼雷后方仰拍：3架蝠鲼海翼自右掠过+5道扇面鱼雷尾迹，3.2s左侧艇体被命中爆发水下橙白气泡火球', map:'T0',
      render(t, d) {
        P.beginFrame([-35, -32, 22], [35, -22, -10], 60, t, 600, 0.0, [0.02, 0.11, 0.15]);
        drawAkula62(P.T(-48, -36, 18));
        for (let i=0;i<3;i++) {
          drawSeawing15(P.mul(P.T(85 - t*38 + i*14, -18 + i*4, -16 + i*14), P.RX(0.35)));
        }
        for (let f=0;f<5;f++) {
          const tx = P.lerp(75, -42, t/3.4);
          P.seg([tx, -32, (f-2)*8], [tx+35, -32, (f-2)*12], 0.7, PAL.WHT, 0.8, 0.75);
        }
        if (t > 3.1) P.drawExplosion(-40, -34, 16, 14 + (t-3.1)*38, 0.95);
      }
    },
    { id:'S21', act:'ACT II · 立体炼狱', title:'200mm长焦压缩：80m水柱将薙刀巡洋舰舰艏折断', dur:3.5, mode:'W1-I2V', lens:'200mm',
      note:'【重力标尺#8】80m水柱与80m舰长等高，3.5秒结束时水柱仍在上升，一滴都没落下来！', map:'T0',
      render(t, d) {
        P.beginFrame([0, 14, 340], [0, 32, 0], 22, t*1.5, 1600, 0.0, [0.06, 0.09, 0.13]);
        const snap = P.ss(0.4, 3.2, t);
        P.drawNaginata(P.mul(P.T(0, 0, 0), P.RZ(-snap*0.18)));
        P.drawPlume(-28, 4, 8 + snap*82, 10 + snap*10, 0.9);
      }
    },
    { id:'S22', act:'ACT II · 立体炼狱', title:'空战①：6架19m米格截击机翻滚穿云洞3000m垂直扑杀', dur:4.0, mode:'W2-R2V', lens:'24mm',
      note:'云顶俯冲轴线：6架红橙尾焰米格成对倒扣扎穿云洞，下方海面战舰细如白线、高炮如针尖', map:'T0',
      render(t, d) {
        P.beginFrame([0, 380, 45], [0, 40, -10], 66, t*2.5, 2200, 0.0, [0.07, 0.09, 0.14]);
        for (let i=0;i<6;i++) {
          const dt = Math.max(0, t - i*0.28);
          const my = 420 - dt*140, mx = (i%2?-18:18) + (i-2.5)*6;
          P.drawMiG(P.mul(P.T(mx, my, -15 - i*8), P.mul(P.RZ(-1.35), P.RX(dt*3))), true);
        }
        // Tiny fleet 3000m below
        P.drawGigaSea(P.T(60, 0, -40), 0.5);
        for (let f=0;f<8;f++) P.seg([f*18-60, 0, -20], [f*15-50, 140, -10], 0.6, PAL.FIRE, 1.0, 0.7);
      }
    },
    { id:'S23', act:'ACT II · 立体炼狱', title:'空战②：米格机翼挂架机位滚转60°双杀两架天狗', dur:4.5, mode:'W2-R2V', lens:'24mm',
      note:'【已锁Plan B精修参考】挂架绑镜地平线倾60°+，1.5s首杀、3.0s次杀，穿火球拉起', map:null,
      render(t, d) {
        const roll = Math.sin(t*1.6)*1.1;
        P.beginFrame([-140 + t*32, 95, 28], [40 + t*20, 88, 0], 64, t*3, 1800, roll, [0.07, 0.09, 0.14]);
        // Wing pylon foreground
        box(P.T(-134 + t*32, 93, 26), 8, 0.6, 5, PAL.SOV);
        if (t < 1.6) P.drawVX(P.T(-20 + t*22, 94, -10));
        else P.drawExplosion(-20 + 1.6*22, 94, -10, 18, 0.9);
        if (t < 3.1) P.drawVX(P.T(35 + t*18, 86, 12));
        else P.drawExplosion(35 + 3.1*18, 86, 12, 20, 0.9);
        for (let k=0;k<6;k++) P.drawFlak(-40+k*35, 92+(k%2)*14, (k%3-1)*18, 8, 0);
      }
    },
    { id:'S24', act:'ACT II · 立体炼狱', title:'空战③：三杀平飞停顿1秒 → 20m粗吐息一秒汽化留空天', dur:4.0, mode:'W2-R2V', lens:'85mm',
      note:'【已锁Plan B + 寂静点18f】2s三杀 → 2-3s一口气平飞停顿 → 3.0-3.3s 20m粗白金吐息横扫汽化 → 留空天火星！', map:null,
      render(t, d) {
        P.beginFrame([-55 + t*14, 110, 48], [15 + t*14, 108, 0], 42, t*2.0, 1800, 0.0, [0.06, 0.08, 0.13]);
        if (t < 3.18) P.drawMiG(P.mul(P.T(t*18, 108, 0), P.RX(t<1.4 ? Math.PI*(1-t/1.4) : 0)), true);
        if (t < 1.8) P.drawVX(P.T(48 + t*14, 108, -6));
        else if (t < 2.6) P.drawExplosion(48 + 1.8*14, 108, -6, 16, 0.85);
        if (t >= 2.98 && t < 3.45) {
          P.seg([180, 110, 0], [-140, 108, 0], 11.5, PAL.BEAM, 1.0, 0.96);
        }
      }
    },
    { id:'X3', act:'ACT II · 立体炼狱', title:'【补镜X3】雨停了：头顶195m宙斯挡雨，3名水兵仰头', dur:2.5, mode:'W1-I2V', lens:'28mm',
      note:'【反应先于奇观】四周海面暴雨倾盆唯独甲板干影笼罩，3名水兵诧异仰头，头顶云层蓝白鼓起', map:null,
      render(t, d) {
        P.beginFrame([-12, 8, 22], [0, 32 + t*18, -10], 56, t, 1200, 0.0, [0.08, 0.13, 0.20]);
        P.drawAssaultDestroyer(P.T(0, 0, 0));
        drawHuman(-4, 7.5, 4, false); drawHuman(0, 7.5, 5, false); drawHuman(4, 7.5, 3, false);
        sph(P.T(0, 135 - t*10, -15), 110, 30, 80, PAL.CYAN, 0.55 + t*0.15, 0.8);
      }
    },
    { id:'S25', act:'ACT II · 立体炼狱', title:'宙斯破云齐射：195m舰艏慢压出云，底边65m驱逐舰如玩具', dur:4.5, mode:'W1-FLF', lens:'18mm',
      note:'海面2m仰角40°：5s只前移1/3身长，云瀑倒灌舰体，两舷蓝白火箭齐射右飞', map:'T0',
      render(t, d) {
        P.beginFrame([-40, 4, 145], [20, 82, 0], 68, t*1.8, 2200, 0.0, [0.06, 0.09, 0.14]);
        P.drawAssaultDestroyer(P.T(15, 0, 45));
        const p = P.ss(0, 4.5, t);
        drawZeus195(P.T(-45 + p*58, 128 - p*22, -25));
        if (t > 2.2) {
          for (let i=0;i<10;i++) {
            const rt = t - 2.2 - i*0.1;
            if (rt > 0) P.seg([rt*120, 105 - i*2, -10 + (i%2?20:-20)], [rt*120-25, 105, -10], 1.2, PAL.CYAN, 1.0, 0.9);
          }
        }
      }
    },
    { id:'S26', act:'ACT II · 立体炼狱', title:'钢铁堡垒带伤怒射：救生艇1m仰拍巨腿如大楼，三门主炮齐发', dur:4.5, mode:'W1-I2V', lens:'18mm',
      note:'【水线巨物】前景一条液压巨腿粗如高楼，堡垒下沉半米稳姿，顶巢红鼻火箭+三门主炮齐发压平海面', map:'T0',
      render(t, d) {
        const recoil = (t > 2.2 && t < 3.4) ? -Math.sin((t-2.2)*2.6)*2.5 : 0;
        P.beginFrame([-32, 2.5, 76], [28, 36, -5], 68, t*2, 1800, 0.0, [0.06, 0.08, 0.12]);
        drawIronFortressV31(P.T(0, recoil, 0), 0.35, true);
        box(P.T(-20, 1.0, 48), 5, 1.0, 3, PAL.FIRE); // tiny orange life raft!
        if (t > 2.1 && t < 3.0) {
          P.drawExplosion(96, 32, 0, 26, 0.95);
          P.draw(P.RING, P.mul(P.T(96, 2, 0), P.S(70, 3, 70)), PAL.WHT, 0.6, 0.85);
        }
      }
    },
    { id:'S27', act:'ACT II · 立体炼狱', title:'致命缺口：堡垒光秃无防空顶甲遭空形龙头三道光束斜劈', dur:4.0, mode:'W1-FLF', lens:'35mm',
      note:'莫罗佐夫画外音（俄）：「护住堡垒！」前景光秃顶甲无任何防空炮，1.5s起龙头俯头三束白金死光斜劈', map:'T0',
      render(t, d) {
        P.beginFrame([-52, 46, 22], [115, 58, -10], 56, t*2, 2600, 0.0, [0.07, 0.09, 0.13]);
        drawIronFortressV31(P.T(-25, 0, 0), 0.4, true);
        P.drawGigaSea(P.mul(P.T(210, 0, -25), P.RY(Math.PI)), 0.8);
        P.drawGigaAir(P.T(200, 128, -25), 1.0);
        if (t > 1.4) {
          for (let b=-1;b<=1;b++) P.seg([160, 108, -25+b*10], [-20+b*14, 38, b*12], 4.2, PAL.BEAM, 1.0, 0.92);
          P.drawExplosion(-18, 42, 0, 18 + (t-1.4)*14, 0.92);
        }
      }
    },
    { id:'S28', act:'ACT II · 立体炼狱', title:'4万吨巨兽倾覆：135mm长焦48fps慢镜，5秒仅慢倾20°', dur:5.0, mode:'W2-FLF', lens:'135mm',
      note:'【巨物迟钝感#7】从15°极慢倾到35°耗时整5秒，迎风三条巨腿抬离水面成瀑布，10m白浪在它身旁仅如白边', map:'T0',
      render(t, d) {
        P.beginFrame([0, 22, 340], [0, 24, 0], 26, t*1.2, 2000, 0.0, [0.06, 0.08, 0.12]);
        const listAngle = P.lerp(0.26, 0.64, t/d);
        drawIronFortressV31(P.mul(P.T(0, -t*3.2, 0), P.RX(-listAngle)), 0.7 + (t%1.2)*0.3, false);
        P.drawPlume(12, 24, 24 + t*8, 12, 0.7);
      }
    },
    { id:'X4', act:'ACT II · 立体炼狱', title:'【补镜X4】巨腿下的救生筏：4名幸存者仰望巨腿悬顶砸落', dur:2.0, mode:'W1-I2V', lens:'24mm',
      note:'【尺度对比】水线橙色救生筏4名微缩水兵，背后倾覆的一条液压巨腿遮天蔽日砸回海面掀起巨浪', map:null,
      render(t, d) {
        P.beginFrame([0, 2.0, 38], [0, 22, -10], 62, t*2, 1200, 0.0, [0.06, 0.08, 0.12]);
        box(P.T(0, 1.0, 20), 6, 1.0, 3.5, PAL.FIRE);
        drawHuman(-1.5, 1.6, 20, true); drawHuman(0.5, 1.6, 20, true); drawHuman(1.8, 1.6, 20, true);
        // Giant leg swinging slowly down overhead!
        const a = P.lerp(0.55, -0.25, t/d);
        box(P.mul(P.T(0, 28, -12), P.RX(a)), 14, 58, 14, PAL.SOVR);
      }
    },
    { id:'S29', act:'ACT II · 立体炼狱', title:'盟军舰桥：最高指挥部零号死令【48帧全炮火切断！】', dur:4.5, mode:'W0-I2V', lens:'65mm',
      note:'【寂静点 48f】切进瞬间所有炮火切断只留雨敲玻璃！通讯官递电文：「最高指挥部零号死令：立即停火撤离！」', map:null,
      render(t, d) { drawBridgeInterior('ALL', true, t, 0, true); }
    },
    { id:'S30', act:'ACT II · 立体炼狱', title:'女舰长卡特违心服从：火控屏锁死琥珀色，下令左满舵撤离', dur:4.5, mode:'W0-I2V', lens:'75mm',
      note:'卡特（英）：「我们刚才还在并肩作战，他们的堡垒沉了！……全舰停火，宙斯编队撤离，左满舵。」', map:null,
      render(t, d) { drawBridgeInterior('ALL', true, t, 0, true); }
    },
    { id:'S31', act:'ACT II · 立体炼狱', title:'全舵甩尾向西北脱离（T0→T1）：驱逐舰外倾20°，宙斯退入云中', dur:4.5, mode:'W2-R2V', lens:'35mm',
      note:'【T0→T1转折】3艘盟军驱逐舰左满舵向画面左后纵深(西北)画3条平行白弧，宙斯停火1°/s极慢转回云层', map:'T1',
      render(t, d) {
        const p = P.ss(0, 4.5, t);
        P.beginFrame([-160, 68, 185], [-40, 26, -80], 54, t*2, 2600, 0.0, [0.06, 0.09, 0.13]);
        for (let i=0;i<3;i++) {
          const ang = p * 1.15;
          const dx = -80 + i*55 - Math.sin(ang)*85;
          const dz = -20 + i*24 - p*110;
          P.drawAssaultDestroyer(P.mul(P.T(dx, 0, dz), P.mul(P.RY(ang + 0.6), P.RX(-0.32))));
        }
        drawZeus195(P.mul(P.T(-120 - p*40, 115 + p*30, -140 - p*45), P.RY(0.4 + p*0.35)));
      }
    },
    { id:'S32', act:'ACT II · 立体炼狱', title:'苏军舰桥：莫罗佐夫视线首次反转（画右朝左）怒吼叛徒！', dur:4.0, mode:'W0-I2V', lens:'65mm',
      note:'【视线反转】莫罗佐夫站画右朝画左纵深看撤离尾迹，额头带血猛砸控制台（俄）：「叛徒！炮口对准他们——无差别开火！」', map:'T1',
      render(t, d) { drawBridgeInterior('SOV', false, t, 0, true); }
    },
    { id:'S33', act:'ACT II · 立体炼狱', title:'【背叛轴 Z】无畏舰探照灯锁死盟军驱逐舰，V4直飞画面纵深！', dur:4.0, mode:'W1-FLF', lens:'28mm',
      note:'【背叛轴 Z】火力不再左右横飞，而是从前景无畏舰发射架射向画面深处撤离中的盟军驱逐舰，炸出红火球！', map:'T1',
      render(t, d) {
        P.beginFrame([0, 14, 155], [-25, 14, -180], 56, t*2, 2200, 0.0, [0.06, 0.08, 0.12]);
        P.drawDreadnought(P.mul(P.T(0, 0, 120), P.RY(Math.PI/2)));
        P.drawAssaultDestroyer(P.mul(P.T(-32, 0, -145 - t*12), P.RY(Math.PI/2 + 0.35)));
        // Searchlight beam into depth!
        P.seg([6, 22, 115], [-32, 8, -145 - t*12], 2.2, PAL.WHT, 0.7, 0.25);
        if (t > 1.0 && t < 3.0) {
          const z = P.lerp(110, -165, (t-1.0)/1.9);
          P.seg([P.lerp(0,-32,(t-1)/1.9), 18+Math.sin((t-1)*1.5)*24, z], [P.lerp(0,-32,(t-1)/1.9), 14, z+28], 2.0, PAL.FIRE, 1.0, 0.95);
        }
        if (t >= 2.9) P.drawExplosion(-32, 14, -180, 26, 0.95);
      }
    },
    { id:'S34', act:'ACT II · 立体炼狱', title:'盟军驱逐舰仓促自卫：近防炮左右甩射蓝白曳光，舰体起火', dur:3.5, mode:'W0-I2V', lens:'28mm',
      note:'手持剧震：中弹起火的盟军驱逐舰近防炮先向右射再猛甩向左射，应对两面夹击', map:'T1',
      render(t, d) {
        P.beginFrame([-18, 9, 28], [15, 11, -15], 58, t*3, 1200, Math.sin(t*18)*0.04, [0.07, 0.09, 0.13]);
        P.drawAssaultDestroyer(P.T(0, 0, 0));
        P.drawExplosion(-8, 12, -2, 10, 0.8);
        const side = t < 1.8 ? 1 : -1;
        P.seg([12, 10, 0], [12 + side*95, 22, -40], 0.9, PAL.CYAN, 1.0, 0.95);
      }
    },
    { id:'S35', act:'ACT II · 立体炼狱', title:'2000m高空垂直俯拍：三色弹道死斗地图（T1全景确认）', dur:3.5, mode:'W1-I2V', lens:'35mm',
      note:'【给观众的地图】上北下南：左下苏(红)同时向左上盟(蓝白)与右侧升阳(橙白)交火，黑孤礁居中央！', map:'T1',
      render(t, d) {
        P.beginFrame([0, 480, 25], [0, 0, 0], 54, t*1.5, 2200, 0.0, [0.04, 0.06, 0.10]);
        drawReefV31(P.T(0, 0, -15), 'a');
        // Soviet SW (lower-left)
        P.drawDreadnought(P.T(-140, 0, 95));
        // Allied NW (upper-left withdrawing)
        P.drawAssaultDestroyer(P.mul(P.T(-135 - t*10, 0, -110 - t*8), P.RY(0.6)));
        P.drawAssaultDestroyer(P.mul(P.T(-95 - t*10, 0, -135 - t*8), P.RY(0.6)));
        // Empire East (right)
        P.drawGigaSea(P.mul(P.T(185, 0, 15), P.RY(Math.PI)), 0.9);
        // 3-color criss-crossing tracers!
        P.seg([-130, 10, 95], [-130, 10, -110], 2.2, PAL.RED, 1.0, 0.9);
        P.seg([-130, 10, 95], [160, 10, 15], 2.2, PAL.RED, 1.0, 0.9);
        P.seg([-115, 10, -120], [-135, 10, 85], 2.0, PAL.CYAN, 1.0, 0.9);
        P.seg([165, 10, 15], [-125, 10, 90], 2.6, PAL.FIRE, 1.0, 0.9);
      }
    },
    { id:'S36', act:'ACT II · 立体炼狱', title:'双线对称快切：卡特(画左朝右) vs 莫罗佐夫(画右朝左)', dur:3.0, mode:'W0-I2V×2', lens:'75mm',
      note:'【视觉对立】前1.5s卡特在画左朝右紧抓剧震控制台，后1.5s莫罗佐夫在画右朝左——剪在一起面对面成死敌！', map:null,
      render(t, d) {
        if (t < 1.5) drawBridgeInterior('ALL', true, t, 0.35*Math.abs(Math.sin(t*12)), true);
        else drawBridgeInterior('SOV', false, t, 0.35*Math.abs(Math.sin(t*12)), true);
      }
    },

    // ===================== ACT III: 铁壁惊雷 =====================
    { id:'S37', act:'ACT III · 铁壁惊雷', title:'低水线混战：25m水翼艇擦身80m薙刀巡洋舰，头顶宙斯引擎冒黑烟', dur:4.0, mode:'W1-I2V', lens:'28mm',
      note:'1.5m水线横移：水翼艇左→右、薙刀右→左贴身对射，头顶受损宙斯一只升力引擎拖出浓黑烟', map:'T1',
      render(t, d) {
        P.beginFrame([0, 3.0, 78], [0, 14, -20], 58, t*2.4, 2400, 0.0, [0.06, 0.08, 0.12]);
        P.drawHydrofoil(P.T(-65 + t*34, 0, 18));
        P.drawNaginata(P.mul(P.T(75 - t*26, 0, -15), P.RY(Math.PI)));
        drawZeus195(P.T(-20 + t*6, 98, -85), true, t);
        P.seg([-40+t*30, 8, 16], [50-t*20, 10, -14], 1.2, PAL.CYAN, 1.0, 0.9);
      }
    },
    { id:'S38A-1', act:'ACT III · 铁壁惊雷', title:'火上浇油①：两架28m袋狸轰炸机贴桅泼洒厚重黑油幕', dur:2.0, mode:'W1-I2V', lens:'35mm',
      note:'【已锁Plan B参考】双尾撑袋狸左→右贴桅掠过，黑油成幕挂在空中1.5s拍落覆盖整艘白色薙刀巡洋舰', map:'T1',
      render(t, d) {
        P.beginFrame([-55, 8, 95], [10, 18, 0], 54, t*2, 1800, 0.0, [0.06, 0.08, 0.12]);
        P.drawNaginata(P.mul(P.T(10, 0, 0), P.RY(Math.PI)));
        drawDesolater28(P.T(-95 + t*115, 36, -4), true);
        drawDesolater28(P.T(-125 + t*115, 42, -22), true);
      }
    },
    { id:'S38A-2', act:'ACT III · 铁壁惊雷', title:'火上浇油②：【寂静点60帧死寂】满身黑油的升阳水兵擦拭面罩', dur:2.5, mode:'W0-I2V', lens:'85mm',
      note:'【寂静点 60f】声音整体下沉只留雨声与滴油声！白甲糊满黑油的水兵抹开面罩、困惑四望……', map:null,
      render(t, d) {
        P.beginFrame([0, 1.8, 3.2], [0, 1.7, 0], 32, t, 80, 0.0, [0.05, 0.06, 0.08]);
        drawHuman(0, 0.1, 0, false, [0.10, 0.11, 0.12]); // drenched in black oil!
        box(P.T(0, 1.75, 0.2), 0.3, 0.14, 0.1, PAL.OIL);
        cyl(P.mul(P.T(1.2, 2.3, -1), P.RZ(Math.PI/2)), 0.3, 3.0, 0.3, PAL.EMP);
      }
    },
    { id:'S38B-1', act:'ACT III · 铁壁惊雷', title:'一发点燃①：7帧白热火箭刺入黑油甲板瞬间过曝白场！', dur:0.5, mode:'W0-I2V', lens:'85mm',
      note:'【硬切顿挫】0.3s单发白热火箭左→右刺入水兵身后黑油甲板 → 5帧全白闪爆！', map:null,
      render(t, d) {
        const fl = P.ss(0.22, 0.42, t);
        P.beginFrame([0, 1.8, 3.2], [0, 1.7, 0], 32, t, 80, 0.0, [0.05+fl*0.95, 0.06+fl*0.94, 0.08+fl*0.92]);
        drawHuman(0, 0.1, 0, false, [0.1,0.1,0.12]);
        P.seg([-4, 1.9, -0.8], [P.lerp(-3, 2, t/0.3), 1.4, -0.8], 0.18, PAL.WHT, 1.0);
      }
    },
    { id:'S38B-2', act:'ACT III · 铁壁惊雷', title:'一发点燃②：同机位后拉600m，150m深橙油火柱与百米海面火环', dur:4.2, mode:'W1-FLF', lens:'24mm',
      note:'150m油火柱是舰长两倍，海面浮油一起烧成百米扩散火环，远处两架袋狸仅剩剪影小黑点', map:'T1',
      render(t, d) {
        const p = P.ss(0, 3.8, t);
        P.beginFrame([-160, 18, 220], [10, 48, 0], 56, t*1.8, 2600, 0.0, [0.12, 0.07, 0.06]);
        P.drawNaginata(P.mul(P.T(10, 0, 0), P.RY(Math.PI)));
        P.drawExplosion(10, 22 + p*55, 0, 24 + p*48, 0.95);
        P.draw(P.RING, P.mul(P.T(10, 2, 0), P.S(25 + p*120, 6, 25 + p*120)), PAL.FIRE, 1.0, 0.85);
        drawDesolater28(P.T(140 + t*18, 95, -80), false);
      }
    },
    { id:'S39', act:'ACT III · 铁壁惊雷', title:'开拓者吊运60吨天启坦克掠顶：40m海面下洗水环先到！', dur:4.5, mode:'W2-R2V', lens:'18mm',
      note:'2m水线仰拍：40m下洗水环先拍镜头，随后32m四涵道运输机吊11m天启坦克擦顶轰鸣掠过+双刃护航', map:'T1',
      render(t, d) {
        const p = P.ss(0, 4.5, t);
        const px = P.lerp(-140, 120, p);
        P.beginFrame([0, 3.0, 48], [px*0.6, 24, 0], 68, t*2.5, 1800, 0.0, [0.06, 0.08, 0.12]);
        P.drawPioneerWithApoc(P.T(px, 32, 0), 0, false);
        P.draw(P.RING, P.mul(P.T(px, 1.5, 0), P.S(42, 4, 42)), PAL.WHT, 0.5, 0.78);
        P.drawTwinblade(P.T(px - 28, 38, -28), t);
        P.drawTwinblade(P.T(px - 28, 38,  28), t);
      }
    },
    { id:'S40', act:'ACT III · 铁壁惊雷', title:'钢缆与炮塔：绑在天启车体上，从绷紧钢缆下摇至炮塔75°慢转锁定', dur:3.5, mode:'W0-FLF', lens:'50mm',
      note:'【重量感】手腕粗钢缆绷直震颤 → 炮塔以25°/s稳重转75°耗时3秒，双联125mm长炮俯锁下方巡洋舰', map:null,
      render(t, d) {
        const p = P.ss(0, 3.2, t);
        P.beginFrame([-14, P.lerp(42, 26, p), 14], [0, P.lerp(40, 12, p), -6], 46, t*2, 1200, 0.0, [0.07, 0.09, 0.13]);
        P.drawPioneerWithApoc(P.T(0, 32, 0), p*1.2, false);
        P.drawNaginata(P.T(45, 0, -45));
      }
    },
    { id:'S41', act:'ACT III · 立体炼狱', title:'半空双炮齐射：60吨天启后坐力向后甩15°，钢缆弓起、运输机下沉！', dur:4.0, mode:'W2-R2V', lens:'135mm',
      note:'护航双刃并飞长焦：双炮齐发点亮运输机腹，60吨坦克后荡15°拉弯钢缆，运输机下沉2m再拉回，下方巡洋舰炸穿', map:'T1',
      render(t, d) {
        const fire = t > 1.2 && t < 2.2;
        const swing = t > 1.2 ? Math.sin((t-1.2)*2.6)*0.28*Math.exp(-(t-1.2)*0.7) : 0;
        const sink = t > 1.2 ? -Math.sin(Math.min(Math.PI, (t-1.2)*2.2))*2.4 : 0;
        P.beginFrame([-35, 30, 88], [15, 20, -15], 36, t*2, 1600, 0.0, [0.06, 0.08, 0.12]);
        P.drawPioneerWithApoc(P.T(0, 34 + sink, 0), swing, fire);
        P.drawNaginata(P.T(55, 0, -35));
        if (t > 1.6) P.drawExplosion(55, 10, -35, 22, 0.92);
      }
    },
    { id:'S41B', act:'ACT III · 铁壁惊雷', title:'120fps微距抛壳：烧蓝的90cm 125mm黄铜弹壳慢旋坠海', dur:3.5, mode:'W0-I2V', lens:'100mm',
      note:'【全片唯一静物微距】背景炮火抽空，只留炽热黄铜壳撞击车体发出清脆长鸣，雨滴触壳化烟慢坠黑海', map:null,
      render(t, d) {
        P.beginFrame([0, 0.4, 2.8], [0, -0.3 - t*0.2, 0], 34, t, 60, 0.0, [0.05, 0.07, 0.10]);
        box(P.T(-1.4, 0.5, -0.4), 1.6, 1.2, 1.2, PAL.SOVD); // turret rear hatch
        // Spinning brass casing!
        const cm = P.mul(P.T(-0.4 + t*0.35, 0.4 - t*t*0.18, 0), P.RZ(t*2.4));
        cyl(cm, 0.18, 0.92, 0.18, [0.92, 0.72, 0.25], 0.35);
      }
    },
    { id:'S42', act:'ACT III · 立体炼狱', title:'升阳火箭擦过无畏舰桥翼台：水兵紧抓栏杆，火箭被诱饵偏转掠顶', dur:4.0, mode:'W2-R2V', lens:'24mm',
      note:'【几何衔接T1】无畏舰位于礁东南800m，升阳火箭从画右深处射来，受白热诱饵弹干扰擦过湿钢舰桥向画左后飞走', map:'T1',
      render(t, d) {
        P.beginFrame([-15, 22, 18], [85, 22, 0], 62, t*2.4, 2000, -0.14*P.ss(0.5,2.5,t), [0.06, 0.08, 0.12]);
        P.drawDreadnought(P.T(-10, 0, 0));
        drawHuman(-10, 19.5, 13, false);
        const rx = P.lerp(280, -35, t/3.4);
        P.seg([rx, 24 + (t>2.2?(t-2.2)*6:0), P.lerp(0, 10, t/3.4)], [rx+24, 24, 0], 1.6, PAL.FIRE, 1.0, 0.95);
        for (let f=0;f<5;f++) sph(P.T(12+f*8, 16+f*3, 18+f*5), 2.5, 2.5, 2.5, PAL.WHT, 1.0, 0.9);
      }
    },
    { id:'S43-1', act:'ACT III · 铁壁惊雷', title:'火箭插进孤礁①：尾部绑镜贴浪失控直扑600m黑色玄武岩壁', dur:2.2, mode:'W2-R2V', lens:'18mm',
      note:'沿用S17视角：失控火箭掠过礁体东南面浪花，最后8帧黑色玄武岩壁扑满全屏 → 2帧黑场', map:'T1',
      render(t, d) {
        const rx = P.lerp(340, 82, t/d);
        P.beginFrame([rx+6, 16 + Math.sin(t*22)*1.5, 4], [0, 22, 0], 68, t*3, 1800, Math.sin(t*14)*0.25, [0.06, 0.08, 0.12]);
        cyl(P.mul(P.T(rx-2, 15.2, 2), P.RZ(Math.PI/2)), 1.2, 10, 1.2, PAL.EMPR);
        drawReefV31(P.T(-20, 0, 0), 'a');
      }
    },
    { id:'S43-2', act:'ACT III · 铁壁惊雷', title:'火箭插进孤礁②：【24帧悬停 + 第12帧空洞金属回响！】', dur:1.8, mode:'W0-I2V', lens:'50mm',
      note:'【寂静点 43f】没爆！尾翼高频颤动漏白烟，第12帧岩石深处传来一声空洞金属回响——第一次暗示里面是空的！', map:null,
      render(t, d) {
        P.beginFrame([0, 12, 22], [0, 12, 0], 42, t, 400, 0.0, [0.06, 0.08, 0.11]);
        box(P.T(0, 12, -4), 40, 35, 8, PAL.ROCK);
        // Buried rocket tail vibrating!
        cyl(P.mul(P.T(Math.sin(t*90)*0.08, 12, 2), P.RX(Math.PI/2)), 1.2, 6, 1.2, PAL.EMPR);
      }
    },
    { id:'S44', act:'ACT III · 铁壁惊雷', title:'岩裂露90m×60m铆钉钢门：鸡蛋壳崩碎，门缝透出全片第一抹幽蓝！', dur:4.5, mode:'W1-FLF', lens:'24mm',
      note:'【全片反转核爆点】爆后12帧抽掉炮火背景声！门边2m检修舱门作标尺，幽蓝应急光从90m钢门缝漏出', map:'T1',
      render(t, d) {
        const sh = P.ss(0.4, 3.2, t);
        P.beginFrame([0, 6, 165], [0, 34, 0], 56, t*1.6, 1800, 0.0, [0.06, 0.09, 0.14]);
        drawReefV31(P.T(0, 0, 0), 'b', sh);
        if (t > 0.35 && t < 1.3) P.drawExplosion(0, 26, 45, 36, 0.9);
      }
    },
    { id:'X5', act:'ACT III · 铁壁惊雷', title:'【补镜X5】人在门前：铆钉大小的检修员跑回2m舱门关闭蓝光', dur:2.5, mode:'W1-I2V', lens:'200mm',
      note:'【巨物标尺#1】长焦拍90m钢门脚下：一名铆钉大的安全帽人员出舱望海后转身狂奔回舱，蓝光切断', map:null,
      render(t, d) {
        P.beginFrame([56, 8, P.lerp(42, 28, t/d)], [56, 7, 0], 26, t, 600, 0.0, [0.05, 0.08, 0.12]);
        drawReefV31(P.T(0, 0, -40), 'b', 1.0);
        if (t < 1.8) drawHuman(58 - Math.max(0, t-0.8)*2.5, 4.6, 4.5, false, PAL.HUM);
      }
    },
    { id:'S45', act:'ACT III · 铁壁惊雷', title:'升阳侦察艇：神崎凛（画右朝左）日语急报秘密基地！', dur:3.5, mode:'W0-I2V', lens:'65mm',
      note:'神崎凛（日）：「礁石是伪装，下面是盟军秘密基地！」旗舰回令：「海面压制，百合子小队从西侧缺口突入！」', map:null,
      render(t, d) { drawBridgeInterior('EMP', false, t, 0.2, false); }
    },
    { id:'S46', act:'ACT III · 铁壁惊雷', title:'苏军舰桥：莫罗佐夫（重回画左朝右）冷笑命令娜塔莎突入东口', dur:3.5, mode:'W0-I2V', lens:'65mm',
      note:'莫罗佐夫（俄）：「原来他们藏的是这个。娜塔莎，东侧裂口，火力掩护！」（眼映钢门蓝光）', map:null,
      render(t, d) { drawBridgeInterior('SOV', true, t, 0.15, true); }
    },
    { id:'S47', act:'ACT III · 铁壁惊雷', title:'盟军舰桥：卡特手微颤急令谭雅从中央暗坞下去守核或毁核', dur:3.5, mode:'W0-I2V', lens:'65mm',
      note:'卡特（英）：「基地暴露了。谭雅，带队从中央暗坞下去。守住核心，或者毁掉它。」', map:null,
      render(t, d) { drawBridgeInterior('ALL', true, t, 0, true); }
    },
    { id:'S48', act:'ACT III · 铁壁惊雷', title:'800m高空三路抢滩地图：三条白色小艇航迹包抄600m孤礁', dur:5.0, mode:'W2-FLF', lens:'35mm',
      note:'【第二张地图】12m突击艇仅3个白点：苏直取东南破口，盟从南面进暗坞，升阳从北绕向西侧隧道！', map:'T1',
      render(t, d) {
        const p = P.ss(0, 4.8, t);
        P.beginFrame([0, 360, 260], [0, 10, 0], 48, t*1.5, 2200, 0.0, [0.05, 0.07, 0.11]);
        drawReefV31(P.T(0, 0, 0), 'b', 1.0);
        // 3 converging assault boat wakes!
        const sPos = [P.lerp(240, 75, p), 2, P.lerp(180, 65, p)];
        const aPos = [P.lerp(-40, 0, p), 2, P.lerp(260, 75, p)];
        const ang = P.lerp(-0.4, Math.PI*0.95, p);
        const ePos = [Math.cos(ang)*P.lerp(270, 165, p), 2, -Math.sin(ang)*P.lerp(210, 130, p)];
        P.seg([240, 2, 180], sPos, 2.5, PAL.RED, 0.9);
        P.seg([-40, 2, 260], aPos, 2.5, PAL.CYAN, 0.9);
        P.seg([220, 2, -160], ePos, 2.5, PAL.FIRE, 0.9);
        sph(P.T(...sPos), 8, 4, 8, PAL.WHT, 1.0);
        sph(P.T(...aPos), 8, 4, 8, PAL.WHT, 1.0);
        sph(P.T(...ePos), 8, 4, 8, PAL.WHT, 1.0);
      }
    },
    { id:'S49', act:'ACT III · 铁壁惊雷', title:'中央暗坞钢门合拢：落锁瞬间整场海战变成隔墙低频！', dur:4.5, mode:'W1-FLF', lens:'24mm',
      note:'【声场转场】门外是整场燃烧海战，门内是谭雅小队剪影；巨门稳速下落锁死，另两扇落锁声画外回响！', map:null,
      render(t, d) {
        const p = P.ss(0.4, 3.8, t);
        P.beginFrame([0, 4.5, 26], [0, 5.5, -35], 58, t*1.5, 800, 0.0, [0.04, 0.05, 0.07]);
        // Tunnel walls
        box(P.T(-14, 7, 0), 4, 16, 48, [0.14,0.16,0.18]);
        box(P.T( 14, 7, 0), 4, 16, 48, [0.14,0.16,0.18]);
        box(P.T(0, 15, 0), 32, 3, 48, [0.12,0.14,0.16]);
        // Burning sea visible outside doorway
        box(P.T(0, 6, -32), 28, 12, 2, PAL.FIRE, 0.7*(1-p));
        // Descending massive steel blast door!
        box(P.T(0, P.lerp(18, 6.5, p), -18), 26, 14, 2, PAL.SOVD);
        // Rotating red alarm lamp inside
        sph(P.T(10, 11, 8), 0.9, 0.9, 0.9, PAL.RED, 0.4 + 0.6*Math.sin(t*10));
        for (const x of [-4, 0, 3]) drawHuman(x, 0.5, 10, false, [0.1,0.11,0.13]);
      }
    },
  ];

  // ===========================================================================
  // 2.39:1 CINEMASCOPE MATTE + DIRECTOR HUD + LIVE TACTICAL MINIMAP OVERLAY
  // ===========================================================================
  function drawHUD(ctx, W, H, shot, localT, globalT, totalDur) {
    ctx.clearRect(0, 0, W, H);
    const barH = Math.round(H * 0.125); // True 2.39:1 safe area (central 75% height = 540px inside 720px!)

    // Top & Bottom 2.39:1 semi-opaque cinema matte bars
    ctx.fillStyle = 'rgba(8, 11, 16, 0.88)';
    ctx.fillRect(0, 0, W, barH);
    ctx.fillRect(0, H - barH, W, barH);

    // Crisp hairline framing border for 2.39:1 safe zone
    ctx.strokeStyle = 'rgba(130, 185, 225, 0.35)';
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, barH); ctx.lineTo(W, barH);
    ctx.moveTo(0, H - barH); ctx.lineTo(W, H - barH);
    ctx.stroke();

    // Top-left: Act + Shot ID + Title + Mode
    ctx.textBaseline = 'middle';
    ctx.font = 'bold 20px "PingFang SC", -apple-system, sans-serif';
    ctx.fillStyle = '#f5c84c';
    ctx.fillText(`[${shot.id}]`, 24, 30);

    ctx.font = 'bold 19px "PingFang SC", -apple-system, sans-serif';
    ctx.fillStyle = '#eef4fa';
    ctx.fillText(`${shot.act}  |  ${shot.title}`, 115, 30);

    ctx.font = '14px Menlo, Monaco, monospace';
    ctx.fillStyle = '#89b4d8';
    ctx.fillText(`MODE: ${shot.mode}   LENS: ${shot.lens}   SHOT: ${localT.toFixed(1)}s / ${shot.dur.toFixed(1)}s`, 24, 62);

    // Top-right: Global timecode + progress bar
    const mm = String(Math.floor(globalT / 60)).padStart(2, '0');
    const ss = (globalT % 60).toFixed(1).padStart(4, '0');
    const tm = String(Math.floor(totalDur / 60)).padStart(2, '0');
    const ts = String(Math.floor(totalDur % 60)).padStart(2, '0');
    ctx.textAlign = 'right';
    ctx.font = 'bold 18px Menlo, Monaco, monospace';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`TC ${mm}:${ss} / ${tm}:${ts}`, W - 24, 30);
    ctx.font = '13px "PingFang SC", sans-serif';
    ctx.fillStyle = '#9bb0c2';
    ctx.fillText('2.39:1 安全区白模预演 · 1u = 1m', W - 24, 60);
    ctx.textAlign = 'left';

    // Bottom bar: Director Beat / Dialogue / Silence Point
    ctx.textAlign = 'center';
    ctx.font = 'bold 20px "PingFang SC", -apple-system, sans-serif';
    ctx.fillStyle = shot.note.includes('寂静点') ? '#ff7666' : (shot.note.includes('背叛轴') ? '#ffaa44' : '#f0f5fa');
    ctx.fillText(shot.note, W / 2, H - barH / 2 - 4);
    ctx.textAlign = 'left';

    // Film progress hairline at very bottom
    ctx.fillStyle = '#253240';
    ctx.fillRect(0, H - 5, W, 5);
    ctx.fillStyle = '#48b8ff';
    ctx.fillRect(0, H - 5, W * (globalT / totalDur), 5);

    // Mini Tactical Map in upper-right inside safe zone for spatial verification!
    if (shot.map) {
      const mx = W - 186, my = barH + 14, mw = 166, mh = 96;
      ctx.fillStyle = 'rgba(10, 16, 24, 0.78)';
      ctx.fillRect(mx, my, mw, mh);
      ctx.strokeStyle = 'rgba(110, 170, 220, 0.5)';
      ctx.strokeRect(mx, my, mw, mh);
      ctx.font = 'bold 11px Menlo, sans-serif';
      ctx.fillStyle = '#9fd3ff';
      ctx.fillText(shot.map === 'T0' ? 'MAP T0 (N↑) X轴对攻' : (shot.map === 'T1' ? 'MAP T1 (N↑) Z轴背叛' : 'MAP ACT IV 礁底平面'), mx + 8, my + 14);
      if (shot.map === 'T0' || shot.map === 'T1') {
        // Reef center
        ctx.fillStyle = '#666'; ctx.beginPath(); ctx.arc(mx+98, my+52, 8, 0, Math.PI*2); ctx.fill();
        // Empire East
        ctx.fillStyle = '#f8f8ff'; ctx.fillRect(mx+136, my+36, 18, 32);
        // Soviet South
        ctx.fillStyle = '#e04838'; ctx.fillRect(mx+26, my+66, 36, 10);
        // Allied North (or NW retreating in T1)
        ctx.fillStyle = '#48a8ff';
        if (shot.map === 'T0') {
          ctx.fillRect(mx+26, my+32, 36, 10);
        } else {
          ctx.fillRect(mx+12, my+22, 28, 9);
          // Z-axis red betrayal arrow from Soviet -> Allied NW!
          ctx.strokeStyle = '#ff4433'; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(mx+42, my+66); ctx.lineTo(mx+28, my+34); ctx.stroke();
        }
        // Camera icon South
        ctx.fillStyle = '#ffd54f'; ctx.fillText('📷', mx+78, my+90);
      } else {
        // Act IV Reef Floorplan (South Red Tanya, East Amber Natasha, West Cyan Yuriko, Center Dome)
        ctx.strokeStyle = '#66d9ff'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(mx+83, my+46, 16, 0, Math.PI*2); ctx.stroke();
        ctx.strokeStyle = '#ff4444'; ctx.beginPath(); ctx.moveTo(mx+83, my+88); ctx.lineTo(mx+83, my+62); ctx.stroke();
        ctx.strokeStyle = '#ffbb33'; ctx.beginPath(); ctx.moveTo(mx+148, my+46); ctx.lineTo(mx+99, my+46); ctx.stroke();
        ctx.strokeStyle = '#44e5ff'; ctx.beginPath(); ctx.moveTo(mx+18, my+46); ctx.lineTo(mx+67, my+46); ctx.stroke();
        ctx.font = '10px sans-serif';
        ctx.fillStyle='#44e5ff'; ctx.fillText('百合子', mx+10, my+38);
        ctx.fillStyle='#ffbb33'; ctx.fillText('娜塔莎', mx+122, my+38);
        ctx.fillStyle='#ff6666'; ctx.fillText('谭雅↑', mx+92, my+84);
      }
    }
  }

  return {
    PAL, box, cyl, sph, cone, drawHuman, drawIronFortressV31, drawCarrier280,
    drawHurricane, drawZeus195, drawSatellite60, drawAkula62, drawSeawing15,
    drawDesolater28, drawReefV31, drawFogWall, drawBridgeInterior,
    SHOTS, drawHUD
  };
})();
