/**
 * 12 Epic Director-Choreographed Naval Previs Scenes (PV-01 .. PV-12)
 * True 1:1 Meter Scale | Multi-Fleet Battlespace | Foreground Whip-by | Focal Breathing | Speed Ramp | Impact Shake
 */
window.SCENES_12 = {
  // =========================================================================
  // PV-01 | ACT 1: 120 KM DUAL-LANE ARMADA ESTABLISHING (22 Entities!)
  // =========================================================================
  PV01: {
    id: 'PV-01', act: 'ACT 1 · M02/M03', title: '120 KM DUAL-LANE ARMADA + 600m REEF ESTABLISHING',
    render(P, t) {
      const s = P.ss(0, 5, t);
      // Camera: 24mm ultra-low 3m skim -> Whip-by Allied Destroyer bow -> Soar to 78m crane reveal of 300m gap & 600m Reef!
      const eye = [P.lerp(-230, -85, s), P.lerp(4.5, 86, P.ss(0.8, 4.6, t)), P.lerp(135, 310, s)];
      const tgt = [P.lerp(-20, 140, s), P.lerp(14, 24, s), P.lerp(20, -45, s)];
      const fov = P.lerp(52, 38, s); // 24mm -> 35mm crane pull
      P.beginFrame(eye, tgt, fov, t, 1400);

      // 600m Black Sea Reef looming right-ahead
      P.drawReef(P.mul(P.T(440, 0, -45), P.RY(-0.35)), 0.0);

      // UPPER LANE (Z=-140): Soviet Fleet advancing Left->Right (2x Iron Fortress 155m + 3x Dreadnought 115m)
      const adv = t * 8.5;
      P.drawIronFortressSea(P.T(-60 + adv, 2, -145));
      P.drawIronFortressSea(P.T(-240 + adv, 2, -195));
      P.drawDreadnought(P.T(75 + adv, 3, -120));
      P.drawDreadnought(P.T(-120 + adv, 3, -245));
      P.drawDreadnought(P.T(30 + adv, 3, -230));

      // LOWER LANE (Z=+150, 300m separation!): Allied Fleet (Carrier 138m + 4x Assault Destroyer 65m + 3x Hydrofoil 26m)
      P.drawAssaultDestroyer(P.T(-150 + adv*1.2, 2.5, 95)); // Foreground Whip-By hero!
      P.drawAssaultDestroyer(P.T(35 + adv, 2.5, 130));
      P.drawAssaultDestroyer(P.T(-65 + adv, 2.5, 195));
      P.drawAssaultDestroyer(P.T(140 + adv, 2.5, 175));
      P.drawCarrier(P.T(-140 + adv, 3.5, 155));
      for (const [hx, hz] of [[110, 95], [-10, 88], [190, 140]]) P.drawHydrofoil(P.T(hx + adv*1.4, 0, hz));

      // HIGH AIRSPACE (L5): Allied T4 Zeus (195m) + 2x Harbinger (46m) + 6x Soviet MiG-31 (19m)
      P.drawZeus(P.T(-40 + adv*1.3, 128, 120), 0.0);
      P.drawHarbinger(P.T(90 + adv*1.6, 86, 85));
      P.drawHarbinger(P.T(-140 + adv*1.6, 94, 175));
      for (let i=0;i<6;i++) P.drawMiG(P.T(-210 + i*28 + t*48, 72 + (i%2)*14, -140 - i*22));

      return {
        phase: t < 1.8 ? '1/2 LOW-WATER 24mm WHIP-BY DESTROYER BOW' : '2/2 CRANE SOAR -> 300m LANE GAP & 600m REEF REVEAL',
        cam: `CAM: 24mm->35mm CRANE · ALT ${eye[1].toFixed(0)}m · 22 ENTITIES IN FRAME`,
        phys: 'SOVIET UPPER LANE (Z=-140m) | 300m GAP | ALLIED LOWER LANE (Z=+150m)'
      };
    }
  },

  // =========================================================================
  // PV-02 | ACT 1: GIGA-FORTRESS SEA (240m) + AIR HEAD (110m) AMBUSH SALVO!
  // =========================================================================
  PV02: {
    id: 'PV-02', act: 'ACT 1 · M14-M16', title: 'EMPIRE AMBUSH — 240m GIGA SEA + 110m AIR HEAD SALVO',
    render(P, t) {
      const fire = t >= 3.15;
      const fdt = fire ? t - 3.15 : 0;
      const shake = fire ? Math.exp(-fdt*2.4) * Math.sin(t*75) * 2.2 : 0;
      // Camera: Start ultra-low skimming past 76m Naginata bow, then DRAMATIC SCALE-WHIP TILT UP (+36 deg) revealing 240m Sea + 110m Air Head!
      const s = P.ss(0, 4.4, t);
      const eye = [P.lerp(-220, -340, s) + shake, P.lerp(4.0, 22.0, s) + shake*0.7, P.lerp(85, 165, s)];
      const tgt = [P.lerp(40, 120, s), P.lerp(18, 125, P.ss(0.9, 3.4, t)), P.lerp(10, -25, s)];
      P.beginFrame(eye, tgt, P.lerp(46, 52, s), t, 1500);

      // Foreground 76m Naginata fleet slicing right->left (Scale anchor: 3.1x smaller than Giga Sea!)
      const mv = -t * 10;
      P.drawNaginata(P.mul(P.T(-135 + mv, 2, 55), P.RY(Math.PI)));
      P.drawNaginata(P.mul(P.T(-60 + mv, 2, 130), P.RY(Math.PI)));
      P.drawNaginata(P.mul(P.T(-110 + mv, 2, -90), P.RY(Math.PI)));
      // Flanking 125m Shogun Battleships x3
      const shFire = fire ? Math.exp(-fdt*4) : 0;
      P.drawShogun(P.mul(P.T(30 + mv*0.7, 3, 115), P.RY(Math.PI)), shFire, 0);
      P.drawShogun(P.mul(P.T(15 + mv*0.7, 3, -125), P.RY(Math.PI)), shFire, 0);
      P.drawShogun(P.mul(P.T(190 + mv*0.6, 3, -165), P.RY(Math.PI)), shFire, 0);

      // CENTERPIECE: 240m T4 Giga-Fortress Sea + 110m T4 Giga-Fortress Air Head breaking through clouds!
      const charge = P.ss(1.8, 3.1, t);
      P.drawGigaSea(P.T(155 + mv*0.3, 4, 0), charge);
      const headY = P.lerp(240, 178, P.ss(0.5, 3.0, t));
      P.drawGigaAir(P.T(135 + mv*0.4, headY, -25), charge);

      // Escort Air Swarm (8x VX & Tengu)
      for (let i=0;i<8;i++) {
        P.drawVX(P.mul(P.T(40 + i*35 - t*38, 65 + (i%3)*26, -110 + i*34), P.RY(Math.PI)));
      }

      // 3.15s: APOCALYPTIC LONG-RANGE SALVO (Giant Cyan Mouth Beam + 48 Arcing Rockets!)
      if (fire) {
        const bLen = Math.min(950, fdt * 1200);
        const p1 = [85 + mv*0.4, headY - 22, -25];
        const p2 = [p1[0] - bLen, Math.max(0, p1[1] - bLen*0.24), p1[2] + bLen*0.08];
        P.seg(p1, p2, 11 + Math.sin(t*60)*2, P.C_CYAN, 1.0, 0.92);
        P.seg(p1, p2, 5.5, P.C_WHITE, 1.0, 0.98);
        for (let r=0;r<42;r++) {
          const rt = fdt - (r % 8) * 0.06;
          if (rt > 0) {
            const sx = 120 + (r%6)*22, sy = 24 + (r%3)*12, sz = -130 + r*6.5;
            const ex = sx - rt*240, ey = sy + Math.sin(Math.min(1, rt*0.65)*Math.PI)*95 - rt*18, ez = sz + (P.hash(r)-0.5)*35;
            P.seg([ex+32, ey-6, ez], [ex, ey, ez], 1.1, P.C_FIRE, 1.0, 0.92);
          }
        }
      }
      return {
        phase: !fire ? (t < 2.2 ? '1/3 LOW-WATER SCALE WHIP -> 240m GIGA SEA' : '2/3 110m GIGA AIR HEAD MOUTH CORE CHARGING!') : '3/3 APOCALYPTIC LONG-RANGE BEAM + 42-ROCKET SALVO!',
        cam: `CAM: 24mm LOW-WATER RETREAT -> +36° TILT UP · 18 EMPIRE UNITS`,
        phys: `SCALE RATIO: 76m NAGINATA : 125m SHOGUN : 240m GIGA SEA (1 : 1.6 : 3.1)`
      };
    }
  },

  // =========================================================================
  // PV-03 | ACT 2: IRON FORTRESS SEA (155m, NO AA) UNDER TOP-DOWN ASSAULT
  // =========================================================================
  PV03: {
    id: 'PV-03', act: 'ACT 2 · M19/M20', title: '155m IRON FORTRESS (NO AA) UNDER TOP-DOWN BOMBARDMENT',
    render(P, t) {
      // Micro speed-ramp on direct carapace hit at t=2.5s
      const hit = t >= 2.45;
      const hdt = hit ? t - 2.45 : 0;
      const shake = hit ? Math.exp(-hdt*3.0) * Math.sin(t*85) * 3.0 : Math.sin(t*22)*0.25;
      // Camera: High-speed low-water 110-deg orbit around 155m Iron Fortress
      const ang = P.lerp(0.85, -0.55, P.ss(0, 5, t));
      const rad = P.lerp(135, 115, P.ss(0, 5, t));
      const eye = [Math.cos(ang)*rad + shake, P.lerp(14, 24, t/5) + shake*0.6, Math.sin(ang)*rad];
      const tgt = [10, 12, 0];
      P.beginFrame(eye, tgt, 42, t, 1200);

      // Center Hero: 155m Soviet Iron Fortress Sea Mode (bare dome top, NO AA!)
      const dmg = hit ? Math.min(1.0, hdt * 1.4) : 0;
      P.drawIronFortressSea(P.mul(P.T(0, 3 + Math.sin(t*2)*0.8, 0), P.RZ(hit ? -0.07*Math.exp(-hdt) : 0)), dmg);

      // Flanking Soviet Dreadnoughts x2 fighting back in thick plumes
      P.drawDreadnought(P.T(-70, 3, -125), 0.3);
      P.drawDreadnought(P.T(40, 3, 145), 0.6);
      // Distant Empire Shogun w/ Hex Nano Defense Shield + Giga Air looming top-right
      P.drawShogun(P.mul(P.T(410, 4, -80), P.RY(Math.PI)), 0.5, 0.32);
      P.drawGigaAir(P.T(390, 220, -40), 0.7);

      // Top-down 60-deg incoming Energy Beam & Missiles raining on bare carapace!
      for (let m=0;m<10;m++) {
        const mt = (t*1.1 + m*0.33) % 2.4;
        const p = mt / 2.4;
        const tx = (P.hash(m*3)-0.5)*110, tz = (P.hash(m*7)-0.5)*110;
        const sx = tx + 150, sy = 260, sz = tz - 60;
        const cx = P.lerp(sx, tx, p), cy = P.lerp(sy, 14, p), cz = P.lerp(sz, tz, p);
        P.seg([cx+14, cy+26, cz-6], [cx, cy, cz], 1.2, P.C_CYAN, 1.0, 0.9);
        if (p > 0.88) P.drawPlume(tx, tz, 65*(1-(p-0.88)/0.12), 14);
      }
      // 12 towering water plumes surrounding the crippled behemoth
      for (let k=0;k<10;k++) {
        const px = Math.cos(k*0.72)*95, pz = Math.sin(k*0.72)*95;
        const ph = 35 + 48 * Math.abs(Math.sin(t*1.8 + k*1.1));
        P.drawPlume(px, pz, ph, 11, 0.72);
      }
      // Direct Beam Strike on bare dome at t=2.45s!
      if (hit && hdt < 1.2) {
        const ba = Math.exp(-hdt*2.2);
        P.seg([180, 290, -45], [0, 16, 0], 7.5*ba + 2, P.C_CYAN, 1.0, ba);
        P.drawExplosion(0, 22, 0, 26 + hdt*32, ba);
      }
      return {
        phase: !hit ? '1/2 LOW-WATER ORBIT — BARE TOP CARAPACE EXPOSED (NO AA)' : '2/2 DIRECT TOP-DOWN STRIKE + IMPACT SHAKE!',
        cam: `CAM: 32mm HIGH-SPEED 110° ORBIT · RAD ${rad.toFixed(0)}m`,
        phys: '155m IRON FORTRESS | 10x 70m WATER PLUMES | DISTANT NANO-SHIELD SHOGUN'
      };
    }
  },

  // =========================================================================
  // PV-04 | ACT 2: MIDWAY-STYLE 6x MiG-31 60° VERTICAL DIVE THROUGH FLAK WALL!
  // =========================================================================
  PV04: {
    id: 'PV-04', act: 'ACT 2 · M23/M24/M26', title: 'MIDWAY VERTICAL DIVE — 6x MiG-31 THROUGH FLAK & SEA-WINGS',
    render(P, t) {
      // Pure Midway (esqeRl4Py9Q) wingtip chase cam diving 60 deg from 620m down to 26m pull-up!
      const diveT = P.ss(0, 3.6, t);
      const pullT = P.ss(3.4, 5.0, t);
      const migX = P.lerp(-240, 220, t/5);
      const migY = P.lerp(480, 26, diveT) + pullT * 68;
      const migZ = Math.sin(t*1.5)*14;
      const pitch = P.lerp(-0.92, 0.42, P.ss(2.9, 4.6, t));
      const roll = Math.sin(t*2.4)*0.32 + pullT*0.4;
      const shake = Math.sin(t*58) * (0.9 + (t>1.2 && t<3.6 ? 1.4 : 0));

      // Wingtip chase camera trailing tight behind-left of Hero MiG! Dynamic FOV breathing 35mm -> 21mm!
      const eye = [migX - 24 + shake*0.4, migY + 12 + shake*0.5, migZ + 17];
      const tgt = [migX + 45, migY + Math.sin(pitch)*70 - 10, migZ - 12];
      const fov = P.lerp(38, 62, P.ss(0.4, 3.2, t)) - pullT * 12;
      P.beginFrame(eye, tgt, fov, t, 1800);

      // Hero MiG-31 + 5 Wingmen in tight Midway echelon (one wingman hit & spiraling!)
      const M_hero = mulRot(P, [migX, migY, migZ], pitch, roll);
      P.drawMiG(M_hero);
      const wOffs = [[-22, 18, -28], [-35, 32, 26], [-52, 46, -42], [-64, 58, 38], [-18, -12, 34]];
      wOffs.forEach(([ox, oy, oz], idx) => {
        const hitW = (idx === 4 && t > 1.8);
        const hdt = hitW ? t - 1.8 : 0;
        const wm = mulRot(P, [migX + ox - hdt*14, migY + oy - hdt*22, migZ + oz + hdt*18], pitch - hdt*0.5, roll + hdt*4.5);
        P.drawMiG(wm);
        if (hitW) P.drawExplosion(migX+ox-hdt*14, migY+oy-hdt*22, migZ+oz+hdt*18, 12, 0.85);
      });

      // Hero fires twin white-smoke missiles during pull-up at t=3.2s!
      if (t >= 3.0) {
        const mdt = t - 3.0;
        for (const mz of [-4, 4]) {
          const mx = migX + mdt*210, my = Math.max(8, migY - mdt*85);
          P.seg([mx-22, my+9, migZ+mz], [mx, my, migZ+mz], 0.9, P.C_WHITE, 1.0, 0.95);
        }
      }

      // 38 Midway Black-Smoke Flak Bursts + Red/Cyan AA Tracer Wall filling the dive corridor!
      for (let f=0;f<38;f++) {
        const fx = -80 + P.hash(f*11)*380;
        const fy = 45 + P.hash(f*17)*320;
        const fz = -120 + P.hash(f*23)*240;
        const fl = ((t*2.8 + P.hash(f*5)*4) % 1.8) < 0.25 ? 0.9 : 0.0;
        P.drawFlak(fx, fy, fz, 12 + P.hash(f*3)*16, fl);
      }
      for (let tr=0;tr<18;tr++) {
        const tx = -40 + tr*24, tz = -110 + (tr%5)*55;
        const ph = (t*2.5 + tr*0.21) % 1.0;
        const y0 = ph*340, y1 = y0 + 48;
        P.seg([tx, y0, tz], [tx - 35, y1, tz + 15], 0.65, tr%2 ? P.C_CYAN : P.C_EMP_R, 1.0, 0.85);
      }

      // Massive Empire Armada expanding rapidly far below on dark storm sea!
      P.drawGigaSea(P.T(260, 4, -50));
      P.drawShogun(P.mul(P.T(140, 3, 65), P.RY(Math.PI)));
      P.drawShogun(P.mul(P.T(170, 3, -155), P.RY(Math.PI)));
      P.drawNaginata(P.mul(P.T(40, 2, 15), P.RY(Math.PI)));
      P.drawNaginata(P.mul(P.T(75, 2, -95), P.RY(Math.PI)));
      P.drawIronFortressSea(P.T(-150, 2, 20)); // Friendly Iron Fortress we're diving to save!

      return {
        phase: t < 1.2 ? '1/3 480m CLOUD-BREAK 60° VERTICAL DIVE' : (t < 3.4 ? '2/3 WINGTIP CHASE THROUGH 38 FLAK BURSTS & AA WALL' : '3/3 26m LOW-ALTITUDE PULL-UP + TWIN MISSILE SALVO!'),
        cam: `CAM: WINGTIP CHASE · FOV BREATHING 35mm->21mm · ALT ${migY.toFixed(0)}m`,
        phys: '6x MiG-31 | 38 FLAK BURSTS | 18 AA TRACER STREAMS | GIGA + 2x SHOGUN BELOW'
      };
    }
  },

  // =========================================================================
  // PV-05 (EPIC UPGRADED!) | ACT 2: 3x PIONEER SLING-APOCALYPSE + 4x TWINBLADE vs VX & NAGINATA FLEET!
  // =========================================================================
  PV05: {
    id: 'PV-05', act: 'ACT 2 · M32-M35', title: 'EPIC UPGRADE — 3x PIONEER SLING-APOCALYPSE MID-AIR COUNTERFIRE!',
    render(P, t) {
      const yaw = 34.0 * P.ss(1.05, 2.45, t);
      const pitch = -13.0 * P.ss(1.2, 2.5, t);
      const fired = t >= 2.62;
      const dt = fired ? t - 2.62 : 0;
      const swing = fired ? 17.5 * Math.exp(-dt*1.1) * Math.sin(dt*4.2) : 0;
      const flash = fired ? Math.exp(-dt*7.5) : 0;
      const pioX = -15 + t * 5.2, pioY = 27.5 + Math.sin(t*2.4)*0.45;
      const shake = flash > 0.15 ? Math.sin(t*95)*1.2*flash : 0;

      // Dynamic Camera: Whip past escort Twinblade -> Sweep under Hero Pioneer -> Push in on turret slew -> Shake on fire -> Pan to Naginata kill!
      const s = P.ss(0, 5, t);
      const eye = [pioX - 38 + s*18 + shake, 12.5 + s*4.5 + shake*0.6, 62 - s*12];
      const tgt = [pioX + 16 + P.ss(2.4, 4.2, t)*18, 17.5 - P.ss(2.8, 4.2, t)*4.5, -6];
      const fov = P.lerp(46, 36, P.ss(0.9, 2.5, t)) + P.ss(2.6, 3.6, t)*7;
      P.beginFrame(eye, tgt, fov, t, 1400);

      // Ø40m White Ocean Downwash Rings beneath all 3 Pioneers
      for (const [px, pz] of [[pioX, 0], [pioX-55, -52], [pioX-42, 54]]) {
        for (let k=0;k<3;k++) {
          const rs = 16 + ((t*15 + k*11) % 30);
          P.draw(P.RING, P.mul(P.T(px, 0.8 + k*0.04, pz), P.S(rs, 1, rs)), [0.80,0.92,1.0], 0.65, Math.max(0.08, 0.65-(rs-16)/40));
        }
      }

      // HERO Pioneer (32m) + Apocalypse (11m) + 2 Wingman Pioneer-Apocalypse transports!
      P.drawPioneerWithApoc([pioX, pioY, 0], -0.05 - flash*0.04, yaw, pitch, swing, flash);
      P.drawPioneerWithApoc([pioX - 58, 32 + Math.cos(t*2)*0.5, -52], -0.06, yaw*0.6, pitch*0.5, 0, 0);
      P.drawPioneerWithApoc([pioX - 46, 24 + Math.sin(t*2.3)*0.5, 56], -0.05, yaw*0.4, 0, 0, 0);

      // 4x Escort Twinblades (22m) aggressively screening & firing rockets at incoming VX swarm!
      const tbPos = [[pioX-30, 31, -24], [pioX+16, 21, 34], [pioX-16, 36, 22], [pioX+26, 34, -36]];
      tbPos.forEach(([x,y,z], i) => {
        P.drawTwinblade(P.mul(P.T(x + (i===1?t*7:0), y + Math.sin(t*3+i)*0.7, z), P.RZ(-0.14)));
        // Rocket tracers firing forward-right!
        const rt = (t*2.2 + i*0.4) % 1.2;
        P.seg([x+10+rt*65, y-1-rt*8, z], [x+24+rt*65, y-2.5-rt*8, z-4], 0.45, P.C_FIRE, 1.0, 0.9);
      });

      // 6x Incoming Empire Chopper-VX (16m) swooping right->left firing missile volleys!
      for (let v=0;v<6;v++) {
        const vx = 145 - t*26 + v*18, vy = 32 + (v%3)*12, vz = -68 + v*26;
        P.drawVX(P.mul(P.T(vx, vy, vz), P.RY(Math.PI)));
        const mt = (t*1.8 + v*0.25) % 1.4;
        P.seg([vx-8-mt*70, vy-mt*5, vz], [vx-22-mt*70, vy-1-mt*5, vz], 0.55, P.C_EMP_R, 1.0, 0.9);
      }

      // Massive Sea Battlefield Below: 3x Empire Naginata (76m) + Distant Shogun (125m) + Distant Giga Sea (240m)!
      const nagX = 112 - t*4.5;
      P.drawNaginata(P.mul(P.T(nagX, 3.2, -56), P.RY(Math.PI + 0.25)));
      P.drawNaginata(P.mul(P.T(185 - t*4, 3.2, 22), P.RY(Math.PI + 0.15)));
      P.drawNaginata(P.mul(P.T(215 - t*4, 3.2, -135), P.RY(Math.PI + 0.2)));
      P.drawShogun(P.mul(P.T(320, 4, -85), P.RY(Math.PI)), 0.4, 0.22);
      P.drawGigaSea(P.T(460, 4, -30));

      // Shell tracers & Battle Plumes across the horizon
      for (let k=0;k<8;k++) P.drawPlume(40 + k*38, -110 + (k%3)*85, 28 + 30*Math.abs(Math.sin(t*2+k)), 9, 0.65);

      // Direct Twin-125mm Armor-Piercing Impact on Lead Naginata at t=3.20s!
      if (t >= 3.20) {
        const hdt = t - 3.20;
        const hf = Math.exp(-hdt*2.2);
        P.drawExplosion(nagX - 4, 14 + hdt*12, -56, 14 + (1-hf)*32, hf);
        P.drawPlume(nagX - 10, -56, 75*(1-hf*0.5), 18, hf*0.9);
      }

      return {
        phase: t < 1.05 ? '1/3 3x PIONEER + 4x TWINBLADE TRANSPORT CONVOY' : (t < 2.62 ? '2/3 AMBUSHED BY 6x VX & 3x NAGINATA — TURRET SLEWING +34°!' : '3/3 MID-AIR TWIN 125mm KILL + 17° RECOIL SWING!'),
        cam: `CAM: 28mm->38mm DYNAMIC TRACKING · 18 ACTIVE COMBATANTS`,
        phys: `TURRET: +${yaw.toFixed(0)}°/${pitch.toFixed(0)}° · SWING: ${swing.toFixed(1)}° · Ø40m DOWNWASH`
      };
    }
  },

  // =========================================================================
  // PV-06 | ACT 2: 155m IRON FORTRESS CAPSIZING -> WHIP-TILT TO SILENT 195m ZEUS!
  // =========================================================================
  PV06: {
    id: 'PV-06', act: 'ACT 2 · M41/M42', title: '155m IRON FORTRESS CAPSIZING -> IRONIC WHIP-TILT TO SILENT ZEUS',
    render(P, t) {
      const capsize = P.ss(0.2, 2.9, t);
      const whip = P.ss(2.65, 3.85, t);
      const shake = (t < 0.9) ? Math.sin(t*75)*2.0*(1-t) : 0;

      // Camera: Ultra-low water retreat from massive 38° rolling hull -> FAST WHIP TILT-UP locking onto silent 195m Allied Zeus hovering cold in clouds!
      const eye = [P.lerp(-125, -175, P.ss(0,2.8,t)) + shake, P.lerp(6, 28, capsize), P.lerp(110, 185, capsize)];
      const tgt = [P.lerp(0, -140, whip), P.lerp(18, 178, whip), P.lerp(0, -15, whip)];
      P.beginFrame(eye, tgt, P.lerp(46, 42, whip), t, 1500);

      // Dying 155m Iron Fortress rolling 38 deg starboard & sinking!
      const roll = capsize * 0.68;
      const sinkY = 3 - capsize * 14;
      P.drawIronFortressSea(P.mul(P.T(0, sinkY, 0), P.RX(roll)), 1.0 - capsize*0.4);
      for (let k=0;k<8;k++) {
        P.drawPlume(-55 + k*18, 42 + (k%2)*14, 15 + capsize*58, 16, 0.85);
      }
      if (t < 1.1) {
        const ba = Math.exp(-t*2.6);
        P.seg([260, 290, -80], [0, 14, 0], 10*ba, P.C_CYAN, 1.0, ba);
        P.drawExplosion(0, 26, 0, 48, ba);
      }
      P.drawDreadnought(P.T(-140, 2, -130));
      P.drawExplosion(-135, 18, -130, 22, 0.75);
      P.drawGigaAir(P.T(290, 210, -110), 0.25);

      // IRONIC CLIMAX REVEAL (Upper Left Clouds): Allied 195m T4 ZEUS + 2x Harbinger hovering COMPLETELY SILENT & WEAPONS COLD!
      P.drawZeus(P.mul(P.T(-140, 182, -15), P.RY(0.25)), 0.0);
      P.drawHarbinger(P.T(-60, 146, -45), 0.0);
      P.drawHarbinger(P.T(-225, 152, 20), 0.0);
      for (let i=0;i<4;i++) P.drawHydrofoil(P.T(-190 + i*45, 0, 95));

      return {
        phase: t < 2.65 ? '1/2 155m BEHEMOTH ROLLS 38° & CAPSIZES INTO STORM SEA' : '2/2 WHIP TILT-UP -> 195m ALLIED ZEUS HOVERING SILENT!',
        cam: `CAM: 26mm LOW-WATER RETREAT -> +44° IRONIC WHIP TILT-UP`,
        phys: `ROLL: ${(roll*57.3).toFixed(1)}° · SINK: ${sinkY.toFixed(1)}m · ALLIED AIR COVER: WEAPONS COLD`
      };
    }
  },

  // =========================================================================
  // PV-07 | ACT 3: BATTLESHIP "MISSOURI DRIFT" — UNDERWATER RUDDER -> 22° HARD-PORT BROADSIDE SLIDE!
  // =========================================================================
  PV07: {
    id: 'PV-07', act: 'ACT 3 · M48-M50', title: 'BATTLESHIP "MISSOURI DRIFT" — UNDERWATER RUDDER TO 22° HARD-PORT SLIDE!',
    render(P, t) {
      // 2-Beat Split Choreography matching nCqDdsZY7RA:
      // 0.0-1.75s: UNDERWATER tight shot of Assault Destroyer twin props & giant rudders slamming 35°!
      // 1.75-5.0s: BURST OUT TO 24mm LOW-WATER CHASE watching 3x 65m Destroyers + 138m Carrier heel 22° & carve 100m foam wall!
      const under = t < 1.75;
      const drift = P.ss(1.2, 4.8, t);
      const yaw = drift * 1.48; // ~85 deg violent hard-to-port turn!
      const heel = Math.sin(drift * Math.PI) * 0.38; // 22 deg heel!
      const shipX = Math.sin(yaw) * 65;
      const shipZ = 65 - Math.cos(yaw) * 65;

      if (under) {
        const u = t / 1.75;
        const eye = [shipX - 48 + u*8, -11.5, shipZ + 22 - u*6];
        const tgt = [shipX - 30, -5.5, shipZ];
        P.beginFrame(eye, tgt, 42, t, 280, 1.0, [0.02, 0.08, 0.13]);
        P.drawAssaultDestroyer(P.mul(P.T(shipX, 2, shipZ), P.mul(P.RY(yaw), P.RX(heel))), P.ss(0.1, 1.2, t)*0.65, t*22, false);
        // Cavitation vortex bubbles ripping off reversing props!
        for (let b=0;b<28;b++) {
          const bt = (t*2.4 + b*0.17) % 1.2;
          P.draw(P.SPHERE, P.mul(P.T(shipX - 34 - bt*22, -6 + (P.hash(b)-0.5)*7, shipZ + (b%2?5.5:-5.5) + (P.hash(b+9)-0.5)*6), P.S(1.6+bt*2, 1.6+bt*2, 1.6+bt*2)), [0.75,0.92,1.0], 0.6, 0.65*(1-bt/1.2));
        }
      } else {
        const s = P.ss(1.75, 5.0, t);
        const eye = [shipX - 55 + s*22, P.lerp(3.5, 11.5, s), shipZ + 72 - s*10];
        const tgt = [shipX + 12, 8, shipZ - 8];
        P.beginFrame(eye, tgt, 48, t, 1400);
        // 3x Allied 65m Assault Destroyers drifting hard-to-port in synchronized echelon!
        P.drawAssaultDestroyer(P.mul(P.T(shipX, 2.5, shipZ), P.mul(P.RY(yaw), P.RX(heel))), 0.65, t*22);
        P.drawAssaultDestroyer(P.mul(P.T(shipX+55, 2.5, shipZ-52), P.mul(P.RY(yaw*0.9), P.RX(heel*0.9))), 0.6, t*22);
        P.drawAssaultDestroyer(P.mul(P.T(shipX-42, 2.5, shipZ-78), P.mul(P.RY(yaw*0.85), P.RX(heel*0.85))), 0.6, t*22);
        // Towering 100m Curved White Broadside Drift Foam Wall!
        for (let w=0;w<14;w++) {
          const wa = w * 0.11 * drift;
          const wx = Math.sin(wa)*65 + 22, wz = 65 - Math.cos(wa)*65 + 16;
          P.drawPlume(wx, wz, 14 + Math.sin(w*0.5)*14, 12, 0.78);
        }
        // Allied 138m Carrier turning left in mid-distance + Zeus banking away in clouds + Straight-running Soviets far right!
        P.drawCarrier(P.mul(P.T(-85, 3.5, -135), P.RY(yaw*0.65)));
        P.drawZeus(P.mul(P.T(-60, 145, -110), P.RY(yaw*0.75 + 0.3)));
        P.drawDreadnought(P.T(210 + t*9, 3, -185)); // Soviets continuing straight into the trap!
        P.drawDreadnought(P.T(290 + t*9, 3, -240));
      }

      return {
        phase: under ? '1/2 UNDERWATER — TWIN PROPS REVERSE + 35° RUDDER SLAM!' : '2/2 24mm LOW-WATER — 3x 65m DESTROYERS 22° HARD-PORT DRIFT!',
        cam: under ? 'CAM: UNDERWATER 35mm RIG · CAVITATION VORTEX' : 'CAM: 24mm LOW-WATER BROADSIDE CHASE · 100m FOAM WALL',
        phys: `HEADING TURN: +${(yaw*57.3).toFixed(0)}° · HEEL ANGLE: ${(heel*57.3).toFixed(1)}° · SOVIETS STRAIGHT BEHIND`
      };
    }
  },

  // =========================================================================
  // PV-08 | ACT 3: BETRAYAL FIRST SHOT — V4 MISSILE 600km/h SEA-SKIM POV!
  // =========================================================================
  PV08: {
    id: 'PV-08', act: 'ACT 3 · M55-M57', title: 'BETRAYAL FIRST SHOT — V4 ROCKET 600km/h SEA-SKIM POV HIT!',
    render(P, t) {
      // 0.0-1.0s: V4 ignites off 115m Soviet Dreadnought launcher
      // 1.0-3.55s: 21mm ULTRA-WIDE MISSILE WINGMAN POV skimming 12m above storm waves through crossfire plumes!
      // 3.55-5.0s: Whip off to third-person impact as V4 slams into 65m Allied Destroyer starboard hull!
      const p = P.ss(0.35, 3.55, t);
      const mx = P.lerp(-240, 260, p);
      const my = 16 + Math.sin(p * Math.PI) * 58 - P.ss(0.65, 1.0, p) * 10;
      const mz = P.lerp(-40, 40, p);
      const mpitch = (p < 0.45) ? (0.45 - p) * 0.9 : -(p - 0.45) * 0.52;
      const hit = t >= 3.55;
      const hdt = hit ? t - 3.55 : 0;
      const shake = hit ? Math.exp(-hdt*2.4)*Math.sin(t*88)*3.2 : Math.sin(t*52)*0.55;

      let eye, tgt, fov;
      if (!hit) {
        if (t < 0.85) {
          // Beat 1: Tight low-deck hero shot of 115m Soviet Dreadnought V4 launcher igniting!
          eye = [-225, 14, 24];
          tgt = [-240, 18, -40];
          fov = 42;
        } else {
          // Beat 2: Bound directly behind-right of V4 fins at 600km/h!
          eye = [mx - 19 + shake*0.4, my + 4.5 + shake*0.4, mz + 9.5];
          tgt = [mx + 85, Math.max(4, my + mpitch*65), mz + 12];
          fov = P.lerp(44, 64, P.ss(0.85, 3.3, t));
        }
      } else {
        // Snap-whip to low-water impact angle on Allied Destroyer!
        eye = [205 + shake, 12 + hdt*6 + shake*0.6, 128];
        tgt = [265, 14, 40];
        fov = 44;
      }
      P.beginFrame(eye, tgt, fov, t, 1400);

      // Launching Soviet Dreadnought (115m) behind left + Escort Dreadnought
      P.drawDreadnought(P.T(-265, 3, -40), 1.0);
      P.drawDreadnought(P.T(-220, 3, -125), 0.3);
      if (t < 1.3) P.drawExplosion(-240, 14, -40, 20*(1-t/1.3)+6, 0.9);

      // THE V4 ROCKET (14m detailed missile flying with fiery exhaust plume!)
      if (!hit) {
        const M_v4 = P.mul(P.T(mx, my, mz), P.mul(P.RY(-0.15), P.RZ(mpitch - Math.PI/2)));
        P.draw(P.CYL, P.mul(M_v4, P.S(2.2, 13.5, 2.2)), P.C_SOV);
        P.draw(P.CONE, P.mul(M_v4, P.mul(P.T(0, 8.8, 0), P.S(2.4, 4.5, 2.4))), P.C_SOV_R, 0.45);
        // Blazing rocket tail plume
        P.draw(P.CONE, P.mul(M_v4, P.mul(P.T(0, -12, 0), P.mul(P.RX(Math.PI), P.S(3.2, 14, 3.2)))), P.C_FIRE, 1.0, 0.92);
        P.seg([mx-34, my - mpitch*12, mz-5], [mx-8, my, mz-1], 1.1, [0.92,0.92,0.95], 0.5, 0.55);
      }

      // Crossfire Water Plumes & Burning Escorts racing past at 600km/h!
      for (let k=0;k<12;k++) {
        P.drawPlume(-140 + k*36, (k%2?35:-55), 35 + (k%3)*22, 10, 0.65);
      }
      // Target: Allied 65m Assault Destroyers fleeing left-down + 138m Carrier beyond!
      P.drawAssaultDestroyer(P.mul(P.T(265, 2.5, 40), P.RY(2.35)));
      P.drawAssaultDestroyer(P.mul(P.T(320, 2.5, -25), P.RY(2.35)));
      P.drawCarrier(P.mul(P.T(370, 3.5, 95), P.RY(2.3)));

      if (hit) {
        P.drawExplosion(265, 16 + hdt*18, 40, 18 + hdt*46, Math.exp(-hdt*1.4));
        P.drawPlume(265, 40, 88*Math.min(1, hdt*2.5), 22, Math.exp(-hdt*1.1));
      }

      return {
        phase: t < 1.0 ? '1/3 V4 IGNITION OFF 115m DREADNOUGHT' : (!hit ? '2/3 21mm MISSILE POV — 600km/h SEA-SKIM LOCK ON DESTROYER!' : '3/3 DIRECT STARBOARD HIT — 100m FIREBALL ERUPTION!'),
        cam: !hit ? `CAM: 21mm BOUND MISSILE POV · ALT ${my.toFixed(0)}m` : 'CAM: SNAP-CUT 28mm IMPACT SHOCKWAVE SHAKE',
        phys: `V4 RANGE TRAVEL: ${(p*500).toFixed(0)}m · TARGET: 65m ALLIED ASSAULT DESTROYER`
      };
    }
  },

  // =========================================================================
  // PV-09 | ACT 3: SOVIET ORBITAL PROTOCOLS — MAGNETIC SAT + ORBITAL REFUSE METEORS!
  // =========================================================================
  PV09: {
    id: 'PV-09', act: 'ACT 3 · M60-M62', title: 'SOVIET ORBITAL DOUBLE STRIKE — MAGNETIC SAT LIFT + SPACE STATION METEORS!',
    render(P, t) {
      const imp1 = t >= 2.35, imp2 = t >= 3.25;
      const shake = (imp1 ? Math.exp(-(t-2.35)*3.5)*Math.sin(t*90)*2.8 : 0) + (imp2 ? Math.exp(-(t-3.25)*3.5)*Math.sin(t*82)*3.0 : 0);
      // Camera: 22mm ultra-wide low water pan + dramatic upward tilt tracking skyward debris & lifted ship!
      const s = P.ss(0, 5, t);
      const eye = [P.lerp(-45, 25, s) + shake, P.lerp(7, 16, s) + shake*0.7, P.lerp(185, 155, s)];
      const tgt = [P.lerp(-20, 35, s), P.lerp(36, 56, P.ss(0.4, 3.0, t)) - P.ss(3.0, 4.6, t)*18, -10];
      P.beginFrame(eye, tgt, 56, t, 1600);

      // LEFT: 30m Crimson MAGNETIC SATELLITE Beam ripping a 26m Allied Hydrofoil 52m into the sky!
      const magX = -75, magZ = -10;
      P.seg([magX, 420, magZ], [magX, 0, magZ], 13 + Math.sin(t*40)*1.5, P.C_SOV_R, 1.0, 0.52);
      P.seg([magX, 420, magZ], [magX, 0, magZ], 5.5, [1.0,0.65,0.65], 1.0, 0.85);
      const liftY = P.lerp(4, 58, P.ss(0.2, 4.2, t));
      P.drawHydrofoil(P.mul(P.T(magX + Math.sin(t*3)*4, liftY, magZ), P.mul(P.RY(t*2.4), P.RZ(0.55 + Math.sin(t*2)*0.25))));
      // Swirling vortex rings & lifted seawater chunks around Magnetic Beam
      for (let r=0;r<5;r++) {
        const ry = (t*28 + r*14) % 68;
        P.draw(P.RING, P.mul(P.T(magX, ry, magZ), P.S(26 + ry*0.35, 1, 26 + ry*0.35)), P.C_SOV_R, 0.9, 0.65);
      }

      // RIGHT: 6 FLAMING DECOMMISSIONED SOVIET SPACE STATION MODULES plummeting at 55 deg!
      const drops = [
        { tx: 70, tz: -15, tHit: 2.35, len: 44, rad: 8 },
        { tx: 145, tz: -60, tHit: 3.25, len: 36, rad: 6.5 },
        { tx: 25, tz: -85, tHit: 4.10, len: 28, rad: 5.5 },
        { tx: 195, tz: 15, tHit: 4.65, len: 32, rad: 6 },
      ];
      drops.forEach((d, idx) => {
        const rem = d.tHit - t;
        if (rem > 0) {
          const px = d.tx + rem*105, py = rem*165, pz = d.tz - rem*30;
          const M_deb = P.mul(P.T(px, py, pz), P.mul(P.RZ(0.95), P.RY(t*1.6 + idx)));
          P.draw(P.CYL, P.mul(M_deb, P.S(d.rad*2, d.len, d.rad*2)), P.C_SOV_D);
          // Broken solar truss wings on falling space station!
          P.draw(P.BOX, P.mul(M_deb, P.S(d.len*1.3, 1.5, 8)), P.C_SOV);
          // Incandescent reentry plasma nose fireball + thick fire tail!
          P.draw(P.SPHERE, P.mul(P.T(px-8, py-12, pz), P.S(d.rad*3.5, d.rad*3.5, d.rad*3.5)), P.C_FIRE, 1.0, 0.92);
          P.seg([px+75, py+120, pz-22], [px, py, pz], d.rad*0.9, P.C_FIRE, 1.0, 0.72);
        } else {
          const dt = -rem;
          const fade = Math.exp(-dt*0.9);
          P.drawPlume(d.tx, d.tz, Math.min(135, dt*180)*fade + 20, 26, fade*0.9);
          P.drawExplosion(d.tx, 22 + dt*15, d.tz, 26 + dt*28, Math.exp(-dt*1.5));
        }
      });

      // Allied Fleet caught in the orbital hellscape (138m Carrier + 2x 65m Destroyers + Soviet Dreadnought far left)
      P.drawCarrier(P.T(140, 3.5, 45));
      P.drawAssaultDestroyer(P.T(10, 2.5, 52));
      P.drawAssaultDestroyer(P.T(-145, 2.5, 48));
      P.drawDreadnought(P.T(-240, 3, -120));

      return {
        phase: !imp1 ? '1/2 MAGNETIC SAT LIFTS 26m HYDROFOIL + ORBITAL DEBRIS REENTRY!' : '2/2 44m SPACE STATION IMPACTS SEA -> 135m STEAM & FIRE COLUMNS!',
        cam: `CAM: 22mm ULTRA-WIDE LOW-WATER PAN + TILT-UP · IMPACT SHAKE`,
        phys: `MAG-BEAM LIFT: ${liftY.toFixed(0)}m · 4x ORBITAL MODULES (28–44m) · 138m CARRIER SCALE`
      };
    }
  },

  // =========================================================================
  // PV-10 | ACT 4: ROCKET POV SHATTERS 600m REEF -> 0.25x SLOW-MO STEEL WALL REVEAL!
  // =========================================================================
  PV10: {
    id: 'PV-10', act: 'ACT 4 · M68-M70', title: 'HISTORY TURNING POINT — ROCKET POV SHATTERS REEF -> 180m STEEL WALL REVEAL!',
    render(P, t) {
      // 0.0-1.9s: 24mm Rocket Salvo POV screaming right->center at 600m Black Reef!
      // 1.9-4.1s: 0.25x ULTRA SLOW-MO IMPACT — 14 massive basalt rock slabs shatter & fall into sea revealing 180m FutureTech Steel Wall + Blue Lights!
      // 4.1-5.0s: Locked low-water awe push-in onto the exposed glowing submarine gate!
      const hitT = 1.95;
      const hit = t >= hitT;
      const hdt = hit ? t - hitT : 0;
      const shatter = hit ? P.ss(0, 2.4, hdt) : 0;
      const shake = (hit && hdt < 0.7) ? Math.exp(-hdt*4)*Math.sin(t*95)*3.0 : 0;

      let eye, tgt, fov;
      if (!hit) {
        const p = t / hitT;
        eye = [P.lerp(240, 75, p), P.lerp(68, 34, p), P.lerp(260, 185, p)];
        tgt = [0, 48, 40];
        fov = P.lerp(42, 54, p);
      } else {
        const s = P.ss(0, 3.05, hdt);
        eye = [P.lerp(65, 8, s) + shake, P.lerp(32, 22, s) + shake*0.5, P.lerp(215, 165, s)];
        tgt = [0, P.lerp(50, 42, s), 35];
        fov = P.lerp(46, 36, s);
      }
      P.beginFrame(eye, tgt, fov, t, 1500);

      // CENTERPIECE: 600m Reef shattering its front basalt shell into the ocean!
      P.drawReef(P.T(0, 0, 0), shatter);

      // Incoming Empire Rocket Meteor Swarm (32 glowing rockets!)
      if (!hit) {
        const p = t / hitT;
        for (let r=0;r<24;r++) {
          const rx = P.lerp(340 + (r%5)*24, (P.hash(r)-0.5)*70, p);
          const ry = P.lerp(85 + (r%4)*16, 48 + (P.hash(r+5)-0.5)*36, p);
          const rz = P.lerp(290 + (r%6)*18, 62, p);
          P.seg([rx+32, ry+6, rz+26], [rx, ry, rz], r<3 ? 1.4 : 0.9, P.C_FIRE, 1.0, 0.95);
        }
      } else {
        const expFade = Math.exp(-hdt*1.9);
        P.drawExplosion(0, 52, 68, 22 + hdt*55, expFade);
        // Sea splash plumes as huge rock chunks hit the water!
        if (hdt > 0.7) {
          for (let k=0;k<6;k++) P.drawPlume(-75 + k*30, 88 + (k%2)*25, 45*Math.min(1, (hdt-0.7)*1.8), 16, 0.8);
        }
      }

      // Distant Battle Framing (Empire Shogun right, Allied Destroyers fleeing left)
      P.drawShogun(P.mul(P.T(320, 3, 210), P.RY(Math.PI)));
      P.drawAssaultDestroyer(P.mul(P.T(-270 - t*8, 2.5, 165), P.RY(2.8)));
      P.drawAssaultDestroyer(P.mul(P.T(-330 - t*8, 2.5, 120), P.RY(2.8)));

      return {
        phase: !hit ? '1/3 ROCKET SALVO POV STREAKING TOWARD 600m BLACK REEF' : (hdt < 2.1 ? '2/3 0.25x ULTRA SLOW-MO — BASALT SHELL SHATTERS!' : '3/3 180m FUTURETECH STEEL WALL & DEEP-SEA BLUE LIGHTS EXPOSED!'),
        cam: !hit ? 'CAM: 24mm ROCKET CHASE POV' : 'CAM: 0.25x SLOW-MO DOLLY PUSH-IN ON EXPOSED STEEL GATE',
        phys: `SHATTER PROGRESS: ${(shatter*100).toFixed(0)}% · 600m REEF -> 180m STEEL FACILITY`
      };
    }
  },

  // =========================================================================
  // PV-11 | ACT 4: 40m CRYO SATELLITE FREEZE -> CRANE THROUGH 46m HARBINGER -> 195m ZEUS SHIELD!
  // =========================================================================
  PV11: {
    id: 'PV-11', act: 'ACT 4 · M78/M80/M81', title: 'ALLIED DESPERATE COUNTER — 40m CRYO BEAM + 46m HARBINGER + 195m ZEUS SHIELD!',
    render(P, t) {
      const freeze = P.ss(0.45, 2.0, t);
      const crane = P.ss(1.6, 4.9, t);
      // EPIC 3-LAYER VERTICAL CRANE SWEEP:
      // Start low on ocean watching 40m Cryo Satellite Beam flash-freeze 76m Naginata ->
      // Crane rapidly UP past 46m Harbinger firing Collider Proton Beam ->
      // End looking up at 195m Zeus Warship holding glowing Aegis Shield under Giga Air fire!
      const eye = [P.lerp(-145, -165, crane), P.lerp(16, 138, crane), P.lerp(155, 225, crane)];
      const tgt = [P.lerp(35, 15, crane), P.lerp(18, 175, crane), P.lerp(-15, -35, crane)];
      P.beginFrame(eye, tgt, P.lerp(46, 50, crane), t, 1800);

      // L2 OCEAN: 40m Orbital Cryo Beam striking 76m Empire Naginata Cruiser -> instant Glacier Spikes!
      const cryoX = 45, cryoZ = -10;
      const beamAl = P.ss(0.1, 0.5, t) * (1.0 - P.ss(3.5, 4.8, t)*0.5);
      P.seg([cryoX, 460, cryoZ], [cryoX, 0, cryoZ], 18, P.C_CYAN, 1.0, beamAl*0.58);
      P.seg([cryoX, 460, cryoZ], [cryoX, 0, cryoZ], 8, P.C_WHITE, 1.0, beamAl*0.92);
      P.drawNaginata(P.mul(P.T(cryoX - 8, 3, cryoZ), P.RY(Math.PI)), freeze);
      // Expanding Frost Shockwave Ring on ocean surface!
      if (freeze > 0.05) {
        const r = 24 + freeze * 110;
        P.draw(P.RING, P.mul(P.T(cryoX, 1.2, cryoZ), P.S(r, 1, r)), P.C_CYAN, 1.0, (1-freeze*0.6)*0.85);
      }
      // Companion Empire Shogun & Allied Carrier below
      P.drawShogun(P.mul(P.T(195, 3.5, -95), P.RY(Math.PI)), 0.4, 0.25);
      P.drawCarrier(P.T(-150, 3.5, 40));

      // L4 MID-AIR (110m): TWO 46m Allied Harbinger Gunships unleashing belly Collider Proton Beams!
      const hx = -30 + t*14;
      P.drawHarbinger(P.T(hx, 108, 35), 0.85);
      P.drawPlume(hx + 2, 35, 85, 22, 0.85); // Massive glowing water plume under Harbinger beam!
      P.drawHarbinger(P.T(hx - 85, 122, -45), 0.72);
      // Escort Paladins/Hurricanes
      for (let i=0;i<4;i++) P.drawHydrofoil(P.T(-95 + i*45, 0, 95));

      // L5 CLOUD CEILING (215m): 195m T4 ZEUS holding glowing Aegis Shield while taking Giga Air beam & smoking!
      P.drawZeus(P.T(-15, 208, -45), 0.34 + Math.sin(t*18)*0.06, true, t);
      P.drawGigaAir(P.T(265, 235, -75), 0.9);
      // Giga Air beam hitting Zeus Shield!
      P.seg([215, 213, -75], [85, 208, -48], 6.5, P.C_CYAN, 1.0, 0.82);
      P.drawExplosion(88, 208, -48, 24 + Math.sin(t*30)*5, 0.78);

      return {
        phase: t < 1.8 ? '1/3 40m CRYO SATELLITE BEAM FLASH-FREEZES 76m NAGINATA!' : (t < 3.4 ? '2/3 CRANE SWEEP PAST 46m HARBINGER COLLIDER BEAM!' : '3/3 195m ZEUS HOLDING AEGIS SHIELD UNDER GIGA AIR FIRE!'),
        cam: `CAM: 24mm 3-LAYER VERTICAL CRANE (16m -> 138m ALTITUDE)`,
        phys: 'TRUE VERTICAL HIERARCHY: 76m NAGINATA (L2) -> 46m HARBINGER (L4) -> 195m ZEUS (L5)'
      };
    }
  },

  // =========================================================================
  // PV-12 | ACT 4: 1:60 HUMAN-TO-WARSHIP CONTRAST — CRYO LEGIONNAIRE DROP + TANYA C4 BRIDGE BLAST!
  // =========================================================================
  PV12: {
    id: 'PV-12', act: 'ACT 4 · M86-M88', title: '1:60 SCALE CONTRAST — 2.15m CRYO DROP vs 10m TENGU + TANYA C4 BLAST!',
    render(P, t) {
      const drop = P.ss(0.0, 1.5, t);
      const freezeBeam = P.ss(1.4, 2.9, t);
      const blink = t >= 2.75 && t < 3.15;
      const blast = t >= 3.35;
      const bdt = blast ? t - 3.35 : 0;
      const shake = blast ? Math.exp(-bdt*2.8)*Math.sin(t*90)*1.2 : 0;

      // Action Steadicam: Tight low-angle along wet reef catwalk against towering 180m Exposed Steel Wall!
      const s = P.ss(0, 5, t);
      const eye = [P.lerp(-22, 16, s) + shake, P.lerp(4.2, 6.5, s) + shake*0.4, P.lerp(76, 86, s)];
      const tgt = [P.lerp(-4, 18, s), P.lerp(7.5, 5.2, s), P.lerp(56, 62, s)];
      P.beginFrame(eye, tgt, 40, t, 1100);

      // Towering 180m Exposed FutureTech Steel Reef Wall directly behind (1:80 Scale Contrast!)
      P.drawReef(P.T(0, 0, -4), 1.0);
      // Wet Basalt Reef Dock + Elevated Steel Evacuation Bridge leading to Sub Gate
      P.draw(P.BOX, P.mul(P.T(-14, 1.5, 62), P.S(46, 3.2, 14)), [0.22,0.24,0.27]);
      // Destructible Steel Suspension Bridge spanning X=8..30!
      if (!blast) {
        P.draw(P.BOX, P.mul(P.T(20, 4.2, 62), P.S(24, 1.0, 5.5)), [0.34,0.38,0.42]);
      } else {
        // Collapsing bridge halves plunging into black sea!
        P.draw(P.BOX, P.mul(P.T(14, 4.2 - bdt*9, 62), P.mul(P.RZ(-bdt*0.9), P.S(12, 1.0, 5.5))), [0.34,0.38,0.42]);
        P.draw(P.BOX, P.mul(P.T(26, 4.2 - bdt*11, 62), P.mul(P.RZ(bdt*1.1), P.S(12, 1.0, 5.5))), [0.34,0.38,0.42]);
        P.drawExplosion(20, 6 + bdt*8, 62, 6 + bdt*14, Math.exp(-bdt*1.6));
      }

      // 3x 10m Empire Mecha Tengus landing & storming the reef catwalk!
      P.drawTenguMech(P.mul(P.T(12, 3.0, 59), P.RY(Math.PI)), freezeBeam);
      P.drawTenguMech(P.mul(P.T(28, 3.0, 56), P.RY(Math.PI)), 0);
      P.drawTenguMech(P.mul(P.T(38, 3.0, 64), P.RY(Math.PI)), 0);

      // 3x 2.15m Allied Cryo Legionnaires dropping on blue cryo-jets & flash-freezing Lead 10m Tengu!
      const c1Y = P.lerp(24, 3.1, drop);
      P.drawCryoTrooper(P.T(-8, c1Y, 61), freezeBeam > 0.1 ? [11, 5.5, 59] : null);
      if (drop < 0.95) P.seg([-8.4, c1Y+1.4, 61], [-8.4, c1Y-6, 61], 0.5, P.C_CYAN, 1.0, 0.85);
      P.drawCryoTrooper(P.T(-15, P.lerp(32, 3.1, P.ss(0.3, 1.9, t)), 58));
      P.drawCryoTrooper(P.T(-19, P.lerp(36, 3.1, P.ss(0.5, 2.2, t)), 64));

      // HERO TANYA (1.74m) planting C4 on bridge -> Chrono-Belt cyan blink -> Detonating bridge!
      const tanyaX = t < 2.85 ? P.lerp(18, 12, P.ss(0.5, 2.5, t)) : 3.5;
      P.drawTanya(P.T(tanyaX, 4.7, 62));
      if (blink) {
        P.draw(P.SPHERE, P.mul(P.T(12, 5.6, 62), P.S(3.2, 3.6, 3.2)), P.C_CYAN, 1.0, 0.85);
        P.seg([12, 5.6, 62], [3.5, 5.6, 62], 0.4, P.C_CYAN, 1.0, 0.9);
      }

      // Escaping Allied Sub Evacuation Boats bursting out of the 28m Steel Gate into burning sea!
      P.drawHydrofoil(P.mul(P.T(-26 - t*8, 0, 92), P.RY(Math.PI)));
      P.drawAssaultDestroyer(P.T(-155, 2.5, 195));
      P.drawShogun(P.mul(P.T(185, 3.5, 225), P.RY(Math.PI)), 0.4, 0);

      return {
        phase: t < 1.5 ? '1/3 2.15m CRYO LEGIONNAIRES AIRBORNE DROP vs 10m TENGUS!' : (t < 3.35 ? '2/3 CRYO BEAM FREEZES TENGU + TANYA CHRONO-BLINKS!' : '3/3 TANYA DETONATES C4 — STEEL BRIDGE COLLAPSES INTO SEA!'),
        cam: `CAM: 35mm ACTION STEADICAM · 1:5 HUMAN:MECH & 1:80 HUMAN:STEEL WALL`,
        phys: 'CRYO (2.15m) & TANYA (1.74m) vs TENGU (10m) vs EXPOSED REEF WALL (180m)'
      };
    }
  }
};

function mulRot(P, pos, pitch, roll) {
  return P.mul(P.T(...pos), P.mul(P.RZ(pitch), P.RX(roll)));
}
