# Allied Faction Visual & Combat Canon Specification (v4 Asset Overhaul)

> **Project**: 《2035 浮岛海战：钢礁之下》 — v4 Canon Asset Overhaul  
> **Primary Sources**:
> - Bilibili HD Gameplay Encyclopedia `BV1WkwmeqEpV` (*REMIX 百科 盟军篇*, 720p direct stream; TOC: Infantry `01:38`, Ground `05:17`, Naval `08:47`, Air `10:51`, Buildings `15:03`, Protocols `16:47`)
> - REMIX 0.3.7 Decoded Game Objects & Protocols (`/Users/kelovp/Work/remix-website/src/content/remix037.json`, `protocols037.json`, `protocol-notes.ts`)
> - Native 3D Renders & Portraits (`/Users/kelovp/Work/remix-website/public/materials/remix037/`)
> - Official Allied Commander Turnaround (`/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`)
> - Verified 24-Tile QA Contact Sheet: `/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/QA_HD_Allied.jpg`

---

## 0. Allied Faction Aesthetic DNA (Global Palette & Material Rules)

- **Signature Palette**: Clean high-tech **Titanium White / Brushed Light Silver-Grey** primary hull armor + **Matte Gunmetal Charcoal** structural frames + **Allied Royal Blue (`#2B5BFF` / cobalt-blue)** longitudinal trim rails, insignia strips, and armor highlights + **Electric Cyan-Turquoise (`#3CF0FF`)** emitters, thrusters, viewports, and chrono/cryo VFX.
- **Form Language**: Crisp beveled geometric aerospace/naval paneling, exposed ducted VTOL lift nacelles, clean modular robotics/exo-armor, optical/laser/cryogenic/chronosphere energy technology (distinct from Soviet heavy cast-iron/red/Tesla grime and Empire glossy white-gold origami/wave-force).
- **Commander Anchor (Evelyn Carter / BASTION)**: Mature Black woman (~45), short silver-flecked curly hair, dark navy/graphite long fortified command coat with high protective collar, bronze-trimmed modular shoulder pauldrons, silver winged Allied eagle insignia on left chest & upper back, black tactical gloves with subtle cyan-blue forearm status lights. Ref: `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`.

---

## 1. Priority Hero Flagship: 宙斯战舰 (Zeus Warship / `GameObject:Kodiak`)

- **Canon Identity**: Allied T4 Ultimate Flying Battleship (`Price $9000`, `Build Time 60s`, `HP 6000`). Unlocked via Protocol `Allied_Zeus_Warship` (Row 5, Col 3 — teleports one Zeus anywhere on map AND unlocks Airfield construction alongside Tech Center). Asset lineage: GDI *Kodiak* airborne dreadnought model ported into RA3 REMIX.
- **Primary Visual Refs**:
  - Clean unobstructed Royal-Blue hull close-up: `hd_frames/allied/zeus_idle.jpg` (`t=1231s`)
  - Native portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/Kodiak.png`
  - Protocol icon: `/Users/kelovp/Work/remix-website/public/materials/remix037/protocols/Allied_Zeus_Warship.png`
  - Flying / thrusters / water impact: `hd_frames/allied/zeus_flying_formation.jpg` (`t=885s`)
  - Dorsal VLS missile swarm & bombardment: `hd_frames/allied/zeus_fire_missiles.jpg` (`t=893s`), `zeus_fire_salvo.jpg` (`t=899s`)
  - Active Energy Shield: `hd_frames/allied/zeus_shield.jpg` (`t=876s`)
  - Chrono-Teleport entry: `hd_frames/allied/zeus_teleport_entry.jpg` (`t=1225s`), `proto_zeus_emerge.jpg` (`t=1229s`)

### Exact Silhouette & Structural Anatomy (Top-to-Stern)
1. **Overall Planform — T-Shaped / Hammerhead-Stern Flying Dreadnought**: Wide heavy rear propulsion cross-bar tapering through a pinched waist into a **single long, narrow, flat-topped rectangular forward weapon spine**.
2. **Wide Flared Stern & Twin Main Thruster Nacelles (Aft 35% of length)**:
   - Two massive dark-charcoal/gunmetal **rectangular armored engine nacelles** flaring diagonally outward on port and starboard flanks.
   - Each rear nacelle top features bright **cyan-turquoise glowing triangular exhaust/cooling vents**, rectangular white/silver heat-sink grilles, and Royal Blue armor edge striping.
   - Rear and ventral faces emit huge **incandescent blue-white ion thruster plumes** (`zeus_flying_formation.jpg`).
3. **Central Rear Command Bridge Dome**:
   - Sits directly between the two massive rear engine pods — a **compact, raised rounded-octagonal white/silver command superstructure** topped with a circular radar ring and wrap-around **glowing cyan-white forward viewport slits** (`zeus_idle.jpg`, `proto_zeus_emerge.jpg`).
   - *Not* a tall WWII/modern naval pagoda mast.
4. **Pinched Armored Waist / Neck**:
   - Immediately forward of the bridge is a narrow structural neck with twin circular mechanical hinge/capacitor nodes on both flanks.
5. **Long Rectangular Forward Weapon Spine (Forward 55–60% of length)**:
   - Flat-topped armored dorsal deck lined with **4 sequential pairs of rectangular silver/white VLS missile launch hatches** running down the centerline, framed on port and starboard by continuous **Royal Blue longitudinal trim rails**.
   - Terminates in a **single unified blunt, sloped, armored chisel-like prow** (never split catamaran twin prows).
6. **Forward Flank Outriggers & Under-Slung Weapon Turrets**:
   - **Mid-spine flanks**: Swept-forward stubby outrigger struts carrying **under-slung twin-barrel heavy artillery/cannon turrets**.
   - **Bow-flank pods**: Pair of compact blocky armored stabilizer/thruster pods flanking the forward third of the spine, each mounting heavy under-slung forward/downward cannon batteries (`zeus_idle.jpg`).

### Weapon Mount Positions & Combat VFX
- **Dorsal VLS Missile Barrage**: Launches dense, high-arcing **swarms of white-smoke-trailed missiles** straight upward out of the 4 dorsal spine hatch bays, curving downward onto targets with bright orange-yellow explosive fireballs (`zeus_fire_missiles.jpg`, `zeus_fire_salvo.jpg`).
- **Ventral / Flank Heavy Artillery Battery**: Fires rapid heavy broadside/bombardment salvos downward from the under-slung flank & bow turrets — bright orange-white muzzle flashes and cyan-white explosive water plumes (`zeus_flying_formation.jpg`, `zeus_shield.jpg`).
- **Active Ability — Stationary Self Energy Shield**: Zeus halts mid-air and projects a **translucent swirling spherical energy dome** tightly enveloping its hull (`zeus_shield.jpg`). Can continue firing while shielded, cannot move, protects **only itself** (cannot shield allied aircraft). Upgrading `Allied_Power_Shield` prevents incoming hits from shortening shield duration.
- **Chrono-Teleport Arrival VFX**: White circular tactical targeting reticle on ground/sea → **blinding crackling white-blue Chrono-energy lightning sphere** (`zeus_teleport_entry.jpg`) → Zeus materializes mid-air out of dissipating blue plasma arcs (`proto_zeus_emerge.jpg`).
- **Canon Combat Rule**: **Cannot attack submerged submarines (`无法反潜`)** — crucial tactical constraint for 浮岛海战 underwater beats.

---

## 2. Allied Infantry Roster (盟军步兵群像)

### 2.1 维和步兵 (Peacekeeper / PK)
- **Ref**: `hd_frames/allied/infantry_peacekeeper.jpg` (`t=112s`).
- **Uniform & Silhouette**: Full-body **heavy white/light-grey composite riot armor** over dark blue-black undersuit, rounded **enclosed blue-white visor helmet**, heavy shoulder pauldrons and shin guards.
- **Weapons & Stance**:
  - Primary: Heavy pump-action **Grinder-style riot shotgun** firing bright orange-gold penetrating cone blasts that knock back light infantry and deal close-range splash damage.
  - Secondary: Large rectangular **Allied Royal-Blue ballistic riot shield** held squarely in front (`infantry_peacekeeper.jpg` skill icon); in REMIX, shield mode does NOT slow movement and blocks Imperial Warrior katana one-shot kills.

### 2.2 标枪兵 (Javelin Soldier)
- **Ref**: `hd_frames/allied/infantry_javelin.jpg` (`t=150s`).
- **Uniform & Silhouette**: Lighter Allied blue/grey tactical fatigues with metallic chest/shoulder armor plates, combat helmet with red/cyan target-designator visor monocle, bulky shoulder-mounted **oversized rectangular Javelin missile tube** on right shoulder.
- **VFX**: Fires high-damage arcing rockets with white smoke trails (REMIX: high damage, longer interval); secondary **Laser Lock** projects a crisp red/cyan targeting beam onto armored/air targets for rapid-fire guided salvos.

### 2.3 榴弹兵 (Grenadier / `AlliedGrenadeInfantry`)
- **Ref**: `hd_frames/allied/infantry_grenadier.jpg` (`t=178s`), portrait `/Users/kelovp/Work/remix-website/public/materials/remix037/AlliedGrenadeInfantry.png`.
- **Uniform & Silhouette**: Muscular infantry trooper in **matte white/silver segmented chest & left-shoulder armor plate** over black tactical vest with diagonal **black/yellow bandolier strap** across chest, dark wrap-around tactical sunglasses (bare head/buzzcut in portrait), wielding a **heavy rotary/drum grenade launcher** in right hand.
- **VFX**: Lobs glowing arcing explosive grenades **over walls and cliffs** (knocks down light infantry, clears garrisons) plus blinding white-blue **Flashbang** tactical stun ability.

### 2.4 冰冻军团 (Cryo Legionnaire / `AlliedLegionnaireInfantry`)
- **Refs**:
  - Official 3D model render: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/CryoLegionnaire.png`
  - Native portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/AlliedLegionnaireInfantry.png`
  - Beam attack: `hd_frames/allied/infantry_cryo_beam.jpg` (`t=214s`)
  - Airborne hover flight: `hd_frames/allied/infantry_cryo_flight.jpg` (`t=236s`)
- **Uniform & Silhouette**:
  - Bulky **full-enclosed white, silver-grey & charcoal powered exo-armor suit** with heavy armored gauntlets and thick mechanical boots — **NO exposed human face/chin**.
  - **Enclosed Royal-Blue armored helmet** with a bright **glowing yellow/amber geometric visor** (`AlliedLegionnaireInfantry.png`).
  - **Twin angled winged white/silver rear cryo-thruster pods** mounted high behind the shoulders, featuring distinctive **yellow-and-black hazard stripes** and triple nozzle clusters underneath (`models/CryoLegionnaire.png`).
- **Weapon & VFX**:
  - **Right-arm-mounted elongated Cryo-Beam Cannon** with a split metallic fork/prong emitter muzzle (`models/CryoLegionnaire.png`).
  - Fires a thick, shimmering **ice-white & pale-cyan crystalline frost beam stream** surrounded by cold vapor mist (`infantry_cryo_beam.jpg`). Applies progressive armor-shred (`20%/40%/60%/80%`) before flash-freezing targets solid in translucent blue ice blocks.
  - **Airborne Force Flight Mode** (via Protocol `Allied_Airborne_Force`): Toggles between walking and **blue-white cryo-jet hover flight** over land and sea (`infantry_cryo_flight.jpg`); can spray frost downward while airborne (cannot shoot air) and shatters frozen targets on landing!

### 2.5 谭雅 (Tanya)
- **Ref**: `hd_frames/allied/infantry_tanya.jpg` (`t=286s`).
- **Uniform & Silhouette**: Athletic blonde female commando in fitted Allied navy/charcoal tactical vest, utility belt with **glowing cyan Chrono-Belt buckle** and C4 demolition pouches, dual sidearm holsters, combat trousers and boots.
- **Weapons & VFX**: Dual high-caliber pistols (instant infantry takedowns), C4 charges (destroys naval vessels/structures), amphibious swimmer, and **Chrono-Belt Blink** — dissolves into a sharp **cyan-blue spatial flash** and teleports to targeted point (`infantry_tanya.jpg`). Gains flight capability after `Allied_Airborne_Force`.

### 2.6 军犬 (Attack Dog)
- **Note**: Unchanged from base RA3 in REMIX 0.3.7 (thus not given a separate REMIX-changes card in `BV1WkwmeqEpV`).
- **Canon Visual**: Large German Shepherd fitted with an **Allied blue-and-silver armored chest harness and acoustic-amplifier collar**. Amphibian swimmer; secondary **Amplified Bark** emits concentric translucent white-blue sonic stun rings paralyzing nearby enemy infantry.

---

## 3. Allied Naval & Air Force Core Units (海军与空军主力)

### 3.1 航空母舰 (Aircraft Carrier)
- **Refs**: `hd_frames/allied/carrier_idle.jpg` (`t=624s`), `carrier_drones.jpg` (`t=634s`).
- **Silhouette & Proportions**: Massive rectangular-decked futuristic supercarrier (`Price $3000`, `Build Time 30s`). Dark slate-grey flight deck bisected by **twin parallel white-lined electromagnetic catapult tracks**, a **glowing cyan-blue forward bow catapult launch bay**, compact **starboard-aft futuristic radar/dome island** with **Allied Royal Blue armor trim** along the hull flanks and stern.
- **Weapons & VFX**:
  - Launches swarms of small **unmanned swept-wing Sky Knight UCAV drones** (`carrier_drones.jpg`) that circle targets and execute rapid multi-pass bombing runs with orange fiery bomb trails (upgraded to 100% accuracy & higher speed by `Allied_PrecisionStrike`).
  - **EMP Blackout Missile**: Launches a blue-trailed tactical missile from mid-ship VLS that detonates in an electric-cyan EMP shockwave, disabling structures/vehicles AND forcing submerged submarines to surface (can be intercepted by enemy Paladin PD lasers).

### 3.2 突击驱逐舰 (Assault Destroyer)
- **Refs**: `hd_frames/allied/destroyer_blackhole.jpg` (`t=592s`), `destroyer_hydrofoil_naval.jpg` (`t=602s`).
- **Silhouette & Proportions**: Heavy, broad-beamed **amphibious naval/land assault warship** (`Price $1500`). Unlike a sleek real-world stealth frigate, it has a **low-slung chunky armored catamaran/trimaran silhouette** with **twin oversized retractable armored side/rear track pontoons** (enabling it to crawl onto beaches as a super-heavy tank), bright **Allied Royal Blue hull plating & trim**, central compact bridge, and a **large heavy-caliber forward turret cannon**.
- **Weapons & VFX**:
  - Primary: Heavy naval cannon firing high-velocity orange-white shells (`destroyer_hydrofoil_naval.jpg`).
  - Active Ability — **Black Hole Armor**: Activates a **massive swirling, concentric cyan-blue gravitational vortex ring** across the surrounding sea (`destroyer_blackhole.jpg`), visibly **bending incoming enemy projectile trajectories into the Destroyer's reinforced hull** while shielding nearby allied ships. Cannot fire while active; cannot absorb beam weapons (e.g., Cryocopter/Athena).

### 3.3 水翼艇 (Hydrofoil)
- **Refs**: `hd_frames/allied/zeus_shield.jpg` (`t=876s`, lower-right firing green beam), `destroyer_hydrofoil_naval.jpg` (`t=602s`, top-center escort).
- **Silhouette & Proportions**: Fast, slender, narrow-hulled white-and-blue hydrofoil patrol craft riding high above the water on **angled submerged hydrofoil struts**, equipped with a **bow rapid-fire multi-barrel AA autocannon** and an **aft circular/dish electronic-warfare Scrambler emitter mast**.
- **Weapons & VFX**:
  - Primary: Rapid-fire anti-air autocannon tracers.
  - Secondary — **Weapon Jammer / Scrambler Beam**: Projects a **distinctive emerald-green geometric grid-lattice energy beam** (`zeus_shield.jpg` lower-right) that locks onto an enemy unit/ship and completely jams its weapons.

### 3.4 飓风战机 (Hurricane / `GameObject:Hurricane`)
- **Refs**: `hd_frames/allied/hurricane_fire.jpg` (`t=740s`), `hurricane_stealth.jpg` (`t=748s`), portrait `/Users/kelovp/Work/remix-website/public/materials/remix037/Hurricane.png`.
- **Silhouette & Proportions**: Agile low-altitude **twin-ducted-fan VTOL reconnaissance & ground-attack gunship** (`Price $1000`, `HP 260`). Sleek white/silver fuselage with blue canopy accent, **broad gull-angled wings housing two large circular glowing-blue lift-fan nacelles** mid-wing, and **long twin gun pods mounted directly on the wingtips** (`Hurricane.png`).
- **Weapons & VFX**:
  - Rapid-fire dual wingtip autocannons (requires periodic reload; `Allied_SatelliteSweep` protocol adds short-range stealth detection + an extra small-caliber anti-armor cannon, `hurricane_fire.jpg`).
  - Active Ability — **Stealth Cloak**: Shifts into a **translucent purple-blue refractive optical-camouflage shimmer** (`hurricane_stealth.jpg`), breaking cloak when firing and re-cloaking briefly after disengagement.

### 3.5 帕拉丁 (Paladin / `GameObject:Paladin`)
- **Refs**:
  - Official 3D model render: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/Paladin.png`
  - Unobstructed combat formation: `hd_frames/allied/paladin_intercept.jpg` (`t=762s`)
- **Silhouette & Proportions**: Heavy twin-boom VTOL anti-missile escort gunship (`Price $1400`, `HP 720`). Angular white/silver & gunmetal fuselage with cockpit glass nose, **twin inward-mounted circular ducted turbine engines**, **chunky rectangular wingtip VTOL thruster pods**, wide **twin vertical H-tail stabilizers**, and a **compact chin-mounted swivel laser turret** (`models/Paladin.png`).
- **Weapons & VFX**:
  - **Point-Defense Anti-Missile Laser**: Rapidly fires crisp **magenta/violet laser pulses** (`paladin_intercept.jpg`) that intercept and detonate incoming enemy rockets, dreadnought missiles, and carrier EMP missiles mid-air (with glowing purple impact flares).
  - **Ground Attack Laser**: Fires continuous **electric-cyan dual/focused energy beams** downward from the chin turret (`paladin_intercept.jpg`, left side) while moving.

---

## 4. Allied Key Protocols & Signature VFX (盟军关键协议特效)

| Protocol (CN / ID) | Tier / Cost | Canon Visual Effect & Mechanics | Verified HD Frame |
|---|---|---|---|
| **宙斯战舰 (`Allied_Zeus_Warship`)** | Row 5 Col 3 ($2000) | White circular targeting reticle → **massive crackling white-blue lightning Chrono-sphere** → Zeus materializes mid-air in dissipating blue arcs; unlocks Airfield build. | `zeus_teleport_entry.jpg`, `proto_zeus_emerge.jpg` |
| **冰冻轰击 / 低温卫星 (`Allied_CryoSatellite_Rank3`)** | Row 3 Col 1 ($1500) | Intense **vertical orbital ice-white cryogenic beam** slamming into target zone, erupting in dense **billowing white-blue frost vapor clouds** that flash-freeze units & structures + buffs all cryo weapons. | `proto_cryo_satellite.jpg` (`t=1102s`) |
| **能量护盾 (`Allied_Power_Shield`)** | Row 3 Col 2 ($1000) | Projects a **translucent iridescent electric-blue/white hemispherical dome** over target zone protecting friendly ground AND overhead air units from external fire (blocks Kamikaze & Cryo Satellite); also prevents Zeus/Athena shields from shrinking under fire. | `proto_power_shield.jpg` (`t=1114s`) |
| **精准打击 (`Allied_PrecisionStrike`)** | Row 2 Col 1 ($1000) | Glowing circular blue targeting ring locked onto a target → sleek **Royal-Blue delta-wing Goddess Bomber** swoops in at high speed dropping a high-explosive precision bomb; upgrades Vindicator & Carrier Sky Knight drones. | `proto_precision_strike.jpg` (`t=1060s`) |
| **时空裂缝 (`Allied_ChronoRift_Rank3`)** | Row 4 Col 2 ($2000) | Wide glowing **electric-blue translucent spatial stasis field** that phases all units & buildings inside out of reality (glowing cyan wireframe/ghost silhouettes) before returning them. | `proto_chrono_rift.jpg` (`t=1168s`) |
| **空中突袭 (`Allied_Airborne_Force`)** | Row 3 Col 3 | Teleports/drops Cryo Legionnaire squad into target zone + permanently unlocks **hover flight mode** for Cryo Legionnaires and Tanya. | `infantry_cryo_flight.jpg` (`t=236s`) |

---

## 5. Explicit DO / DO NOT Constraints (Fixing v3 Deviations)

### A. 宙斯战舰 (Zeus Warship / Kodiak) — *CRITICAL FIX vs v3 `V01_zeus_belly_scale_sheet.jpg`*
- **DO**: Render the exact **T-shaped Kodiak dreadnought silhouette**: wide flared stern with **two massive rectangular rear VTOL nacelles** (glowing cyan triangular top vents + huge blue-white ion thrusters), **compact rounded rear command dome** between the nacelles, pinched waist, **single long flat-topped rectangular forward spine** with **4 pairs of dorsal VLS missile hatches** and **Royal Blue side rails**, mid-hull/bow stub outriggers with **under-slung twin-barrel cannons**, and a **single blunt chisel prow**.
- **DO**: Show its signature **upward-arcing white-smoke dorsal VLS missile swarms**, heavy downward flank cannon salvos, translucent spherical **self-shield dome**, and **crackling blue-white Chrono-Teleport sphere entry**.
- **DO NOT**: Draw a generic dark-grey catamaran / split-twin-prow spaceship or WWII/modern battleship pagoda mast (like the off-model v3 `V01_zeus_belly_scale_sheet.jpg`). Do NOT omit Allied Royal Blue rails or cyan vents. Do NOT depict Zeus depth-charging submerged submarines (it canonically has zero anti-sub capability).

### B. 冰冻军团 (Cryo Legionnaire) — *CRITICAL FIX vs v3 `REF_UNIT_ALL10_cryo_legionnaire.png`*
- **DO**: Render a **full-enclosed bulky white/silver-grey & charcoal powered exo-suit** with a **Royal-Blue enclosed helmet + glowing yellow/amber visor**, **twin angled winged white/silver rear cryo-thruster pods marked with yellow hazard stripes**, **icy cyan-white jet thrust** (when flying), and a **right-arm-mounted split-prong cryo-beam projector** firing a dense shimmering ice-white frost beam.
- **DO NOT**: Draw an open-faced SWAT soldier with exposed chin/goggles, plain cylindrical tanks, or **orange fiery rocket-jetpack plumes** (v3 `REF_UNIT_ALL10_cryo_legionnaire.png` error). Cryo Legionnaire thrust and weapon VFX are cold cyan-white, NEVER fire-orange.

### C. 突击驱逐舰 (Assault Destroyer) — *CRITICAL FIX vs v3 `REF_UNIT_ALL03_assault_destroyer.png`*
- **DO**: Keep its chunky **broad-hull amphibious catamaran/trimaran silhouette** with **visible heavy armored side/rear amphibious tread pontoons**, **Allied Royal Blue armor trim**, oversized forward turret gun, and its unmistakable **swirling concentric cyan-blue Black Hole Armor gravitational vortex** physically curving incoming shells toward the ship.
- **DO NOT**: Turn it into a generic monochromatic grey Zumwalt/stealth frigate with no amphibious tracks or Allied blue trim (v3 `REF_UNIT_ALL03_assault_destroyer.png` error).

### D. 帕拉丁 (Paladin) — *REFINEMENT vs v3 `REF_UNIT_ALL04_paladin.png`*
- **DO**: Keep the accurate **twin H-tail, twin inboard circular ducted turbine nacelles, and rectangular wingtip thruster pods**, add clean **Allied titanium-white/silver + Royal Blue trim**, place its primary laser weapon on the **chin swivel turret**, and depict **magenta/violet anti-missile interception beams** + **electric-cyan ground beams**.
- **DO NOT**: Mount a heavy dorsal rotary cannon turret on top of the fuselage (v3 `REF_UNIT_ALL04_paladin.png` artifact — canon `models/Paladin.png` has a clean dorsal spine and a chin-mounted laser turret).

### E. 航空母舰 (Aircraft Carrier) & 水翼艇 (Hydrofoil) — *REFINEMENT vs v3*
- **DO (Carrier)**: Show the clean futuristic **twin white-lined parallel launch tracks**, **glowing cyan-blue forward catapult bay**, **Royal Blue hull trim**, starboard-aft compact dome island, and **small unmanned swept-wing Sky Knight UCAV drones** (plus EMP Blackout Missile).
- **DO NOT (Carrier)**: Populate the deck with manned twin-tail F-22 fighter jets or leave off Allied blue/cyan futuristic cues.
- **DO (Hydrofoil)**: Depict both its bow multi-barrel AA gun AND its iconic **emerald-green geometric grid-lattice Scrambler Beam** emitted from the aft dish mast.
- **DO (Tanya)**: Include her visible **glowing cyan Chrono-Belt buckle**, C4 charges, and dual pistols — never omit the Chrono-Belt glow when blinking.

---

## 6. Verified HD Reference Frame Index (All 24 Curated 720p Frames)

All frames extracted directly from `BV1WkwmeqEpV` (`allied_playurl.txt`) at `-q:v 2` and visually verified via `/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/QA_HD_Allied.jpg`.

Base folder: `/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/allied/`

| # | Filename | Video Timestamp | Verified Subject & Key Details |
|---|---|---|---|
| 01 | `zeus_idle.jpg` | `1231s` | **Unobstructed solo Royal-Blue Zeus Warship** — exact T-stern, twin rear nacelles, dome bridge, dorsal VLS hatches, flank turrets, blunt bow |
| 02 | `zeus_flying_formation.jpg` | `885s` | Zeus flying formation over sea, bright blue-white rear/ventral thruster plumes & cyan water impacts |
| 03 | `zeus_fire_missiles.jpg` | `893s` | Zeus dorsal VLS missile swarm launching upward with dense arcing white smoke trails |
| 04 | `zeus_fire_salvo.jpg` | `899s` | Zeus sustained missile + heavy artillery bombardment fireballs on coastal defenses |
| 05 | `zeus_shield.jpg` | `876s` | **Unobstructed Zeus active circular Energy Shield dome** + lower-right Hydrofoil emerald-green grid Scrambler beam |
| 06 | `zeus_teleport_entry.jpg` | `1225s` | Zeus Warship Protocol — massive crackling white-blue Chrono-Teleport arrival sphere |
| 07 | `infantry_peacekeeper.jpg` | `112s` | Peacekeeper (PK) shotgun fire, armor silhouette & riot-shield skill icon |
| 08 | `infantry_javelin.jpg` | `150s` | Javelin Soldier anti-armor missile salvo & laser-lock skill card |
| 09 | `infantry_grenadier.jpg` | `178s` | Grenadier lobbing arcing grenades over urban walls + portrait & flashbang icon |
| 10 | `infantry_cryo_beam.jpg` | `214s` | Cryo Legionnaire squad blasting dense ice-white crystalline frost beam downward |
| 11 | `infantry_cryo_flight.jpg` | `236s` | Cryo Legionnaire airborne hover flight over water/coastline on twin cryo-thrusters |
| 12 | `infantry_tanya.jpg` | `286s` | Tanya executing cyan-blue Chrono-Belt blink teleport assault |
| 13 | `carrier_idle.jpg` | `624s` | Three Royal-Blue Allied Aircraft Carriers cruising — twin flight tracks, cyan bow catapult, starboard dome island |
| 14 | `carrier_drones.jpg` | `634s` | Aircraft Carrier swept-wing Sky Knight UCAV drone swarm bombing run |
| 15 | `destroyer_blackhole.jpg` | `592s` | Royal-Blue Assault Destroyer activating swirling cyan-blue Black Hole Armor vortex bending incoming shells |
| 16 | `destroyer_hydrofoil_naval.jpg` | `602s` | Assault Destroyers firing main cannons + Hydrofoil scrambler escort in naval clash |
| 17 | `hurricane_fire.jpg` | `740s` | Hurricane VTOL gunships strafing ground targets + Hurricane portrait & upgrade card |
| 18 | `hurricane_stealth.jpg` | `748s` | Hurricane squadron shifting into translucent optical stealth cloak over sea |
| 19 | `paladin_intercept.jpg` | `762s` | **Unobstructed Paladin VTOL formation** firing electric-cyan ground lasers & magenta anti-missile PD beams |
| 20 | `proto_zeus_emerge.jpg` | `1229s` | Royal-Blue Zeus Warship emerging mid-air out of dissipating blue Chrono-lightning |
| 21 | `proto_cryo_satellite.jpg` | `1102s` | Cryo Satellite orbital cryogenic beam & massive frost vapor freeze cloud |
| 22 | `proto_chrono_rift.jpg` | `1168s` | Chrono Rift glowing electric-blue translucent phase-banished units |
| 23 | `proto_precision_strike.jpg` | `1060s` | Precision Strike Royal-Blue delta-wing Goddess Bomber swooping onto blue circular reticle |
| 24 | `proto_power_shield.jpg` | `1114s` | Power Shield shimmering electric-blue/white hemispherical area shield dome |

### Additional Native 3D / Concept Canon Paths (Sibling Repo & Workspace)
- Zeus / Kodiak portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/Kodiak.png`
- Cryo Legionnaire 3D model & portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/CryoLegionnaire.png`, `AlliedLegionnaireInfantry.png`
- Paladin 3D model & portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/Paladin.png`, `Paladin.png`
- Hurricane portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/Hurricane.png`
- Grenadier portrait: `/Users/kelovp/Work/remix-website/public/materials/remix037/AlliedGrenadeInfantry.png`
- Evelyn Carter / BASTION official turnaround: `/Users/kelovp/Work/tacticore-stroy/assets/commanders/bastion/turnarounds/v1/active.png`
