# Empire of the Rising Sun — Visual & Combat Canon Specification (v4)

> **Project**: 《2035 浮岛海战：钢礁之下》 v4 Canon Asset Overhaul  
> **Primary Visual Evidence**:
> - Bilibili Remix Update 55 (`BV12z4y1E7uU`, "红色警戒3【REMIX】更新视频 55 升阳单位特效") — 24 verified 720p HD frames extracted to `hd_frames/empire/`
> - Remix 0.37 3D Renders & Showcase Media (`/Users/kelovp/Work/remix-website/public/materials/`)
> - Official GHOST / Kanzaki Rin Turnarounds (`/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/`)
> - Verified QA Contact Sheet: `/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/QA_HD_Empire.jpg`

---

## 1. Faction Visual Language & Material Rules

- **Core Palette**: Matte/ceramic **pearl-white & cool steel-gray** armor plating, **crimson lacquer** trim & rising-sun markings, **charcoal/gunmetal** recessed mechanical trusses and joints.
- **Energy / VFX Signature**:
  - **Propulsion & Hover Wash**: Electric **cyan-blue** hydro-repulsor glow (`Giga-Fortress` Sea Mode underside & Sky Mode rear tail thruster).
  - **Primary Beam / Plasma Weapons**: Blinding **pure white core** with **electric cobalt-blue / violet-blue outer corona** (`God's Breath`, `Sky Mode AA Beam`, `Naginata Torpedoes`, `Striker-VX Missiles`).
  - **Heavy Mecha / Protocol Accents**: **Blazing crimson** (`King Oni` eye lasers, `Emperor's Rage` protocol aura) and **amber-gold** (`Giga-Fortress` geometric mouth aperture).
- **Hard Negative Constraints**:
  - **100% hard-surface retro-futurist Japanese mecha & naval engineering**.
  - **ZERO** anime cel-shading, **ZERO** organic/biological kaiju anatomy (NO Godzilla scales, NO dragon jaws/flesh/teeth on Giga-Fortress), **ZERO** supernatural ghost/invisibility VFX on Commander GHOST.

---

## 2. 超级要塞 (Giga-Fortress / `JapanFortressShip`) — 3-State Anatomy & Transformation Choreography

> **Canon Stats (Remix 0.37)**: Platform HP `5000` (Cost `6300`), Core Egg (`JapanFortressShipEgg`) HP `400` (Cost `9000`, 40s), Naval Power Protocol (`Japan_NavalPower`) converts a target warship into a Giga-Fortress or grants T3 naval-yard core deployment in AI Remix.

### State A: Sea Mode (海面五瓣星形平台形态)
- **Reference Assets**:
  - HD Frames: `01_gigafortress_sea_idle.jpg`, `02_gigafortress_sea_combat_salvo.jpg`, `12_gigafortress_sky2sea_splashdown.jpg`
  - 3D Render: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/GigaFortress.png`
- **Silhouette & Anatomy**:
  - Flat, massive **5-petal radial star platform** (1 forward bow-petal + 2 lateral wing-petals + 2 aft stabilizer-petals) floating low on the ocean with a luminous **cyan-white water wash** ringing all five hulls.
  - **Central Citadel**: Armored white/crimson stepped dome with **twin glowing blue inner plasma vents** flanking the base, crowned by a multi-tiered **Japanese pagoda radar/command mast** flying two small dark signal banners, with the folded silver-white **samurai brow-crest (kuwagata)** nestled at the front of the citadel.
  - **Armament & Combat VFX**: Multi-barrel deck cannon turrets and recessed missile pods distributed across the radial petals. Fires simultaneous **blue-white plasma cannon salvos** and **curving homing missile volleys** (up to 3 firing sectors simultaneously in Remix 0.36+), detonating in **cyan-turquoise plasma bursts** (`02_gigafortress_sea_combat_salvo.jpg`).

### State B: Sea -> Sky Mechanical Transformation (海空折叠变形四拍分镜规范)
> **Critical for Storyboard Transformation Shot**: Every step is purely mechanical origami/hydraulic folding — NO morphing fog, NO magic fade, NO organic growth.
- **Beat 1 — Liftoff & Sea-Spray Eruption (`03_gigafortress_transform_1_liftoff.jpg`, `t=942.5s`)**:
  - Hydro-repulsors surge at full thrust, blasting a **towering column of white-cyan ocean spray** downward beneath the star hull as the entire platform lifts vertically clear of the waves.
  - All **5 radial armor petals break lock and hinge steeply upward** around the central core like colossal mechanical armor flanges, exposing dark mechanical struts underneath.
- **Beat 2 — Mid-Air Radial Folding & Cranium Assembly (`04_gigafortress_transform_2_folding.jpg`, `t=943.5s`)**:
  - Still ascending atop a dense vertical plume of churning white mist, the 5 upturned hull petals **fold inward and interlock seamlessly** around the central spine, wrapping into an angular **ovoid samurai helmet (kabuto) shell**.
  - The forward faceplate locks downward into position while the rear petals converge into the **cyan-glowing stabilizer tail-fin**.
- **Beat 3 — Sky Mode Lock & Horn/Aperture Ignition (`05_gigafortress_transform_3_locked.jpg`, `t=945.5s`)**:
  - Sea-spray dissipates below; the fortress stabilizes high in mid-air as the complete **floating mechanical samurai head**.
  - The **pagoda command mast** stands locked vertically atop the crown, the **twin curved crimson-backed kuwagata crest horns** flare upward on the forehead, and the recessed **golden-amber geometric mouth aperture** ignites inside the lower jaw housing.
- **Reverse Reference (Sky -> Sea Splashdown)**: `12_gigafortress_sky2sea_splashdown.jpg` (`t=938.4s`) — the 5 interlocked armor petals splay open in mid-air during descent and slam onto the sea in a massive **5-lobed white foam shockwave**.

### State C: Sky Mode (空中浮空武士巨首形态) & God's Breath Beam
- **Reference Assets**:
  - HD Frames: `05_gigafortress_transform_3_locked.jpg`, `06_gigafortress_sky_3d_orthographic.jpg`, `07_gigafortress_sky_closeup_pair.jpg`, `08_gigafortress_sky_aa_beam.jpg`, `09_gigafortress_gods_breath_sea.jpg`, `10_gigafortress_gods_breath_land.jpg`, `11_gigafortress_gods_breath_trench.jpg`
  - 3D Render & High-Res Rear/3/4 Showcase:
    - `/Users/kelovp/Work/remix-website/public/materials/remix037/models/GigaAir.png` (front 3/4)
    - `/Users/kelovp/Work/remix-website/public/materials/showcase/giga-fortress.jpg` & `giga-fortress-art.webp` (rear 3/4 showing massive glowing cyan X-thruster & horizontal blue-tipped dorsal tail fin)
- **Strict Silhouette Lock**:
  - **Front**: Segmented **white/steel geometric samurai mask (menpō/kabuto)** with crimson brow markings, glowing cyan slit optics, angular mechanical cheek guards, recessed **crimson-and-gold slatted mouth aperture** (`GigaAir.png`), and a protruding geometric metallic chin plate.
  - **Crown**: Multi-tiered **pagoda mast** with twin black banners + **twin swept curved crest horns** rising from the brow.
  - **Rear**: Bulky interlocking mechanical cranium plates framing a **glowing cyan plasma core thruster** and a sharp **horizontal blue-edged rear stabilizer fin** (`06_gigafortress_sky_3d_orthographic.jpg`, `giga-fortress.jpg`).
  - **STRICT PROHIBITION**: NEVER draw biological eyes, scales, fangs, nostrils, neck, wings, or dragon/Godzilla silhouette. It is an autonomous floating **armored samurai head**.
- **Weapon VFX — God's Breath (天照神息 / 巨口离子光束) & Sky AA Beam**:
  - **Mouth Charge**: Intense golden-white flash inside the geometric mouth aperture.
  - **Beam Geometry**: A **razor-straight, high-collimation continuous plasma beam** — blinding **pure white core** wrapped in an **electric cobalt-blue / violet-blue outer corona** (`08`, `09`, `10`, `11`). Never wavy firebreath, never organic lightning tendrils.
  - **Surface Impact**:
    - **Ocean (`09_gigafortress_gods_breath_sea.jpg`)**: Carves a violent, towering **white steam & electric-blue vapor plume** directly along the sweeping line of fire.
    - **Land (`10_gigafortress_gods_breath_land.jpg`, `11_gigafortress_gods_breath_trench.jpg`)**: Sweeps cleanly across terrain in a straight line, leaving a **glowing blue-white superheated slag scar** that cools into a dark scorched trench.

---

## 3. 升阳指挥官与步兵群像 (GHOST Commander & Infantry Costume Constraints)

### 幽灵 / 神崎凛 (GHOST / Kanzaki Rin — Empire Recon Commander)
- **Authoritative Visual Canon**:
  - Turnarounds: `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/active.png` (primary combat armor) & `young.png` (lighter field rig)
  - Key Art Portrait: `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`
- **Strict Costume & Identity Lock**:
  - **Face & Hair**: East Asian woman ~32 years old, sharp focused gaze, **short dark asymmetrical bob tucked behind left ear**. Face **100% unobstructed** — NO helmet, NO gas mask, NO skull mask, NO hood pulled over eyes.
  - **Headgear**: Discreet **amber-lit optical sensor clipped above left temple** + compact black tactical comms earpiece.
  - **Cloak**: Weathered **olive-drab / charcoal-khaki asymmetric reconnaissance cloak** clasped at collar and draped back over shoulders, featuring a worn **crimson rising-sun circle intersected by twin cream geometric lines** on the back (`active.png`, `young.png`).
  - **Armor & Suit**: Lean dark **graphite tactical bodysuit** layered with **bone-white / ceramic-gray modular armor plates** (segmented chest plates, shoulder pauldrons bearing a **crimson rising-sun emblem above 3 horizontal black bars**, knee guards, shin armor, and a glowing **amber tactical wrist scanner** on the left forearm in `active.png`).
  - **Footwear & Gear**: Dark **split-toe tactical tabi combat boots** with bone-white shin-gaiter straps, dark utility belt with thigh holsters/pouches and crimson fabric strap accents.
  - **Tone**: Grounded AAA painted military realism; ZERO sexualization, ZERO anime stylization, ZERO supernatural invisibility effects.

### Empire Infantry Roster
| Unit | Visual & Costume Canon | Primary Weapon & Combat VFX | Reference |
| :--- | :--- | :--- | :--- |
| **帝国武士 (Imperial Warrior)** | Segmented **white & crimson lacquered samurai armor** over dark undersuit; wide **conical armored kasa helmet** with glowing cyan/amber eye-slit visor; shoulder sode plates. | Kinetic burst carbine (bright cyan-white muzzle flashes) + **glowing electric-cyan energy katana** for melee banzai charge. | Classic RA3 / Remix Empire infantry canon |
| **坦克杀手 (Tankbuster)** | Bulky armored **wide conical kasa hat** hiding upper face; heavier white/dark-gray exoskeleton armor + backpack power cell; deploys from underground ambush pods (`Japan_Ambush`). | Underslung heavy **plasma cutter** projecting a continuous **amber-orange / golden-white thermal cutting beam** against armor. | Remix 0.37 `Japan_Ambush` protocol canon |
| **弓箭少女 (Archer Maiden / `JapanArcherInfantry`)** | Horned metallic kabuto-style headgear, white-and-crimson segmented thigh/hip armor plates and greaves, tall vertical **white/crimson sashimono back banner**. | Oversized **mechanical recurve compound bow** with sharp crimson stabilizer fins, firing **luminous cyan-blue plasma energy arrows** (volleys vs. air & ground). | `/Users/kelovp/Work/remix-website/public/materials/remix037/models/ArcherMaiden.png` |
| **百合子 / 野泉 (Yuriko Omega / `JapanIzumi`)** | Distinct psionic commando (DO NOT merge with Commander GHOST): Japanese school-uniform-derived crimson/navy tactical attire (`JapanIzumi.png`: dark hair in low side ponytail, crimson collar). | **Blue-violet telekinetic shockwave rings** & levitation/crushing aura; no physical firearm. | `/Users/kelovp/Work/remix-website/public/materials/remix037/JapanIzumi.png` |

---

## 4. 升阳海空与机甲主力 (Empire Fleet & Mecha Combat Canon)

- **薙刀巡洋舰 (Naginata Cruiser)** — `13_naginata_cruiser_idle.jpg`, `14_naginata_torpedo_fan.jpg`
  - **Silhouette**: Sleek, low-slung pearl-white & steel **curved-bow cruiser** with orange-crimson trim and twin outrigger sponsons.
  - **VFX**: Launches a signature **5-torpedo glowing fan spread** (Type-S torpedo volley) skimming across the ocean surface with bright cyan-white/amber wakes (`14`).
- **将军战列舰 (Shogun Battleship)** — `15_shogun_battleship_ramming.jpg`, `16_shogun_battleship_hull_3d.jpg`, `17_shogun_plasma_salvo.jpg`
  - **Silhouette**: Towering **twin-hull catamaran dreadnought** in white/gray steel with crimson trim, central **pagoda command tower**, and **two massive triple-barrel plasma turrets** (fore and aft) (`16`).
  - **VFX**: High-speed **ramming bow wake** with blazing twin white foam plumes (`15`) + heavy **twin plasma artillery broadsides** impacting in towering **cobalt-blue / white shockwaves** (`17`).
- **海翼 / 空翼 (Sea-Wing / Sky-Wing)** — `18_seawing_skywing_transform.jpg`
  - **Silhouette**: Sleek **manta-ray / crescent-wing variable craft** (white/crimson or faction-trimmed hull).
  - **VFX**: Submerges underwater as an anti-air submersible, then **breaches vertically through circular white sea-foam plumes** to unfold into a fast crescent-wing ground-attack jet (`18`).
- **天狗机甲 (Mecha Tengu)** — `19_mecha_tengu_hero.jpg`
  - **Silhouette**: Compact angular white/crimson/gold-accented variable interceptor jet that transforms seamlessly into a nimble **bipedal walker mech** with twin rapid-fire autocannons.
- **打击者 VX / 直升机 VX (Striker-VX / Chopper-VX)** — `20_chopper_vx_air_salvo.jpg`, `21_chopper_vx_missiles.jpg`
  - **Silhouette**: White/crimson variable **anti-air bipedal missile walker** (`21`) that folds its legs into rear nacelles to become a **twin-ducted hover attack chopper** (`20`).
  - **VFX**: Rapid **white-blue contrail missile streaks** fired in salvos (ground-to-air in Striker mode, air-to-ground in Chopper mode).
- **鬼王 (King Oni)**, **海啸坦克 (Tsunami Tank)** & **长枪小潜艇 (Yari Mini-Sub)** — `22_king_oni_eye_lasers.jpg`, `23_tsunami_tank_firing.jpg`, `24_yari_minisub_torpedo.jpg`
  - **King Oni**: Towering crimson-and-gold armored samurai heavy mecha firing **twin blazing crimson eye lasers** (`22`) and executing bull-rush charges.
  - **Tsunami Tank**: Low, curved hover-amphibious main battle tank with secondary **nanotech cyan-green reflective armor** (`23`).
  - **Yari Mini-Sub**: Sleek needle-nosed midget sub firing cyan-wake torpedoes (`24`) and executing last-resort suicide ramming charges.

---

## 5. Verified Asset Paths Index

### Master QA Contact Sheet
- `/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/QA_HD_Empire.jpg` (4x6 grid, 24 verified 720p HD frames)

### Extracted 720p HD Frames (`/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/hd_frames/empire/`)
| # | File | Video Timestamp | Content / Storyboard Role |
| :- | :--- | :--- | :--- |
| 01 | `01_gigafortress_sea_idle.jpg` | `925s` | Giga-Fortress Sea Mode: 5-petal star platform, cyan hover wash, pagoda mast |
| 02 | `02_gigafortress_sea_combat_salvo.jpg` | `1097s` | Giga-Fortress Sea Mode: multi-sector plasma cannons & upgraded missile salvo |
| 03 | `03_gigafortress_transform_1_liftoff.jpg` | `942.5s` | **Transform Beat 1**: Sea -> Sky vertical liftoff, ocean spray plume, petals hinging up |
| 04 | `04_gigafortress_transform_2_folding.jpg` | `943.5s` | **Transform Beat 2**: Mid-air 5-petal mechanical folding into ovoid samurai kabuto |
| 05 | `05_gigafortress_transform_3_locked.jpg` | `945.5s` | **Transform Beat 3**: Sky Mode locked floating mechanical samurai head |
| 06 | `06_gigafortress_sky_3d_orthographic.jpg` | `921s` | Giga-Fortress Sky Mode clean 3D studio side/3/4 profile & tail fin |
| 07 | `07_gigafortress_sky_closeup_pair.jpg` | `1071s` | Giga-Fortress Sky Mode front-3/4 close-up (standard & protocol-upgraded glow) |
| 08 | `08_gigafortress_sky_aa_beam.jpg` | `1127s` | Giga-Fortress Sky Mode horizontal white-blue plasma beam firing from mouth |
| 09 | `09_gigafortress_gods_breath_sea.jpg` | `1146s` | **God's Breath (Ocean)**: straight blue-white plasma beam carving boiling sea plume |
| 10 | `10_gigafortress_gods_breath_land.jpg` | `1153s` | **God's Breath (Land)**: razor-straight plasma beam sweeping terrain |
| 11 | `11_gigafortress_gods_breath_trench.jpg` | `1159s` | **God's Breath (Scorch Trench)**: glowing blue-white slag trail & scorched furrow |
| 12 | `12_gigafortress_sky2sea_splashdown.jpg` | `938.4s` | Giga-Fortress Sky -> Sea reverse unfolding & 5-lobed ocean splashdown |
| 13 | `13_naginata_cruiser_idle.jpg` | `664s` | Naginata Cruiser clean hull silhouette on dark ocean |
| 14 | `14_naginata_torpedo_fan.jpg` | `683s` | Naginata Cruiser 5-torpedo glowing fan volley |
| 15 | `15_shogun_battleship_ramming.jpg` | `701s` | Shogun Battleship twin-hull dreadnought moving with twin ramming bow wakes |
| 16 | `16_shogun_battleship_hull_3d.jpg` | `731s` | Shogun Battleship clean 3D hull profile (catamaran hull, twin turrets, pagoda) |
| 17 | `17_shogun_plasma_salvo.jpg` | `777s` | Shogun Battleship plasma shells impacting coastal terrain |
| 18 | `18_seawing_skywing_transform.jpg` | `623s` | Sea-Wing <-> Sky-Wing ocean breach & manta-jet transformation |
| 19 | `19_mecha_tengu_hero.jpg` | `469s` | Mecha Tengu hero silhouette over dark water |
| 20 | `20_chopper_vx_air_salvo.jpg` | `553s` | Chopper-VX aerial hover gunship firing missile salvo to ground |
| 21 | `21_chopper_vx_missiles.jpg` | `543s` | Striker-VX bipedal walker launching white-blue AA missile streak |
| 22 | `22_king_oni_eye_lasers.jpg` | `434.5s` | King Oni firing twin blazing crimson eye lasers |
| 23 | `23_tsunami_tank_firing.jpg` | `248s` | Tsunami Tank amphibious hover tank hull profile & firing stance |
| 24 | `24_yari_minisub_torpedo.jpg` | `588s` | Yari Mini-Sub underwater torpedo launch & detonation plumes |

### Sibling Repo 3D Renders, Showcase & Official Character Turnarounds
- **Giga-Fortress Sea 3D Render**: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/GigaFortress.png`
- **Giga-Fortress Sky 3D Render (Front 3/4)**: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/GigaAir.png`
- **Giga-Fortress Sky Showcase (Rear 3/4 High-Res)**: `/Users/kelovp/Work/remix-website/public/materials/showcase/giga-fortress.jpg` & `/Users/kelovp/Work/remix-website/public/materials/showcase/giga-fortress-art.webp`
- **Giga-Fortress Icons**: `/Users/kelovp/Work/remix-website/public/materials/remix037/JapanFortressShip.png`, `JapanFortressShipEgg.png`
- **Archer Maiden 3D Render**: `/Users/kelovp/Work/remix-website/public/materials/remix037/models/ArcherMaiden.png`
- **Izumi Portrait**: `/Users/kelovp/Work/remix-website/public/materials/remix037/JapanIzumi.png`
- **GHOST / Kanzaki Rin Turnarounds & Key Art**:
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/active.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/turnarounds/v1/young.png`
  - `/Users/kelovp/Work/tacticore-stroy/assets/commanders/ghost/source.png`
