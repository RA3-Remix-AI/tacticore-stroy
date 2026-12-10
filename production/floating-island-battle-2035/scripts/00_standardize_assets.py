#!/usr/bin/env python3
"""Standardize all 2035 Floating Island Battle reference assets into unified 1920x1080 16:9 sRGB PNGs."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy')
PROJ = ROOT / 'production/floating-island-battle-2035'
UNITS = PROJ / 'assets/units'
OUT = PROJ / 'assets/refs_16x9_1920x1080'
OUT.mkdir(parents=True, exist_ok=True)

ASSETS = [
    # --- SOVIET UNITS (8) ---
    ("REF_UNIT_SOV01_iron_fortress_sea", "unit", "soviet", 155.0, UNITS / "sov_t4_iron_fortress_sea_storm.png"),
    ("REF_UNIT_SOV01b_iron_fortress_sub", "unit", "soviet", 155.0, UNITS / "sov_t4_iron_fortress_underwater.png"),
    ("REF_UNIT_SOV02_pioneer_apoc_airfire", "unit", "soviet", 32.0, UNITS / "sov_pioneer_apocalypse_airfire.png"),
    ("REF_UNIT_SOV03_twinblade_escort", "unit", "soviet", 22.0, UNITS / "sov_twinblade_apocalypse_airfire.png"),
    ("REF_UNIT_SOV04_dreadnought", "unit", "soviet", 115.0, UNITS / "sov_dreadnought.png"),
    ("REF_UNIT_SOV05_mig31_squadron", "unit", "soviet", 19.0, UNITS / "sov_mig31_squadron.png"),
    ("REF_UNIT_SOV06_akula_sub", "unit", "soviet", 62.0, UNITS / "sov_akula_sub.png"),
    ("REF_UNIT_SOV07_desolater_bomber", "unit", "soviet", 28.0, UNITS / "proto_sov_toxic_flame_airstrike.png"),
    # --- ALLIED UNITS (10) ---
    ("REF_UNIT_ALL01_zeus_warship", "unit", "allied", 195.0, UNITS / "allied_t4_zeus_warship.png"),
    ("REF_UNIT_ALL02_aircraft_carrier", "unit", "allied", 138.0, UNITS / "allied_aircraft_carrier.png"),
    ("REF_UNIT_ALL03_assault_destroyer", "unit", "allied", 65.0, UNITS / "allied_assault_destroyer.png"),
    ("REF_UNIT_ALL04_paladin", "unit", "allied", 24.0, UNITS / "allied_paladin_antimissile.png"),
    ("REF_UNIT_ALL05_hurricane", "unit", "allied", 16.0, UNITS / "allied_hurricane_recon.png"),
    ("REF_UNIT_ALL06_hydrofoil", "unit", "allied", 26.0, UNITS / "allied_hydrofoil.png"),
    ("REF_UNIT_ALL07_cryocopter", "unit", "allied", 21.0, UNITS / "allied_cryocopter.png"),
    ("REF_UNIT_ALL08_harbinger_gunship", "unit", "allied", 46.0, UNITS / "allied_harbinger_gunship.png"),
    ("REF_UNIT_ALL09_war_dolphins", "unit", "allied", 3.0, UNITS / "allied_dolphin_pod.png"),
    ("REF_UNIT_ALL10_cryo_legionnaire", "unit", "allied", 2.15, UNITS / "allied_cryo_legionnaire.png"),
    # --- EMPIRE UNITS (7) ---
    ("REF_UNIT_EMP01_giga_sea", "unit", "empire", 240.0, UNITS / "emp_t4_giga_fortress_sea.png"),
    ("REF_UNIT_EMP02_giga_air", "unit", "empire", 110.0, UNITS / "emp_t4_giga_fortress_air.png"),
    ("REF_UNIT_EMP03_shogun_battleship", "unit", "empire", 125.0, UNITS / "emp_shogun_battleship.png"),
    ("REF_UNIT_EMP04_naginata_cruiser", "unit", "empire", 76.0, UNITS / "emp_naginata_cruiser.png"),
    ("REF_UNIT_EMP05_seawing_skywing", "unit", "empire", 15.0, UNITS / "emp_seawing_skywing.png"),
    ("REF_UNIT_EMP06_tengu_dual", "unit", "empire", 12.0, UNITS / "emp_tengu_jet_mecha.png"),
    ("REF_UNIT_EMP07_chopper_vx", "unit", "empire", 16.0, UNITS / "emp_chopper_vx.png"),
    # --- HEROES (3) ---
    ("REF_HERO_SOV_natasha", "hero", "soviet", 1.75, UNITS / "hero_sov_natasha.png"),
    ("REF_HERO_ALL_tanya", "hero", "allied", 1.74, UNITS / "hero_allied_tanya.png"),
    ("REF_HERO_EMP_yuriko", "hero", "empire", 1.62, UNITS / "hero_emp_yuriko.png"),
    # --- TECH PROTOCOLS (4) ---
    ("REF_PROTO_ALL_cryo_strike", "protocol", "allied", 40.0, UNITS / "proto_allied_cryo_strike.png"),
    ("REF_PROTO_SOV_toxic_flame", "protocol", "soviet", 100.0, UNITS / "proto_sov_toxic_flame_airstrike.png"),
    ("REF_PROTO_SOV_orbital_drop", "protocol", "soviet", 120.0, UNITS / "proto_sov_orbital_satellite.png"),
    ("REF_PROTO_EMP_nano_storm", "protocol", "empire", 125.0, UNITS / "proto_emp_nano_storm.png"),
    # --- 2035 COMMANDERS (3, PRE-IMPLANT, NO CHIPS) ---
    ("REF_CHR_morozov_2035", "character", "soviet", 1.84, ROOT / "assets/commanders/hammer/turnarounds/v1/young-r2.png"),
    ("REF_CHR_carter_2035", "character", "allied", 1.74, ROOT / "production/bastion-cut-v1/assets/chr_carter_2035_bridge_turnaround.png"),
    ("REF_CHR_rin_2035", "character", "empire", 1.66, ROOT / "assets/commanders/ghost/turnarounds/v1/young.png"),
    # --- VERIFIED CORE ENVIRONMENTS & PROPS (7) ---
    ("REF_ENV_reef_intact", "environment", "neutral", 600.0, ROOT / "production/intro-cg-v2/assets/scenes/reef-intact-start-v1.png"),
    ("REF_ENV_reef_steel_exposed", "environment", "allied", 600.0, ROOT / "production/intro-cg-v1/assets/scenes/reef-reveal-v1.png"),
    ("REF_ENV_allied_bridge_2035", "environment", "allied", 12.0, ROOT / "production/bastion-cut-v1/assets/env_allied_bridge_2035.png"),
    ("REF_ENV_sub_dock_2035", "environment", "allied", 35.0, ROOT / "production/bastion-cut-v1/assets/env_reef_sub_dock_2035.png"),
    ("REF_PRP_cryo_child_hand", "prop", "allied", 1.2, ROOT / "production/bastion-cut-v1/assets/prp_cryo_pod_child_hand_macro.png"),
    ("REF_PRP_data_case", "prop", "allied", 1.8, ROOT / "production/intro-cg-v2/assets/detail-v2.3/d23-data-case.jpg"),
    ("REF_CHR_comms_allied_2035", "character", "allied", 1.76, ROOT / "production/bastion-cut-v1/assets/chr_comms_officer_2035_concept.png"),
]

registry = {
    "spec": {
        "resolution": "1920x1080",
        "aspect_ratio": "16:9",
        "format": "PNG",
        "colorspace": "sRGB",
        "naming": "REF_<CATEGORY>_<CODE>_<slug>.png",
        "zero_original_units": True,
    },
    "count": 0,
    "assets": [],
}

for ref_id, cat, fac, meters, src in ASSETS:
    assert src.exists(), f"Missing source asset: {src}"
    dst = OUT / f"{ref_id}.png"
    # Character turnarounds (3:2) -> pad with dark neutral studio #10141c so no head/foot is cropped!
    # 16:9 cinema stills -> scale-to-cover + centered 1920x1080 crop (removes tiny 1.792 vs 1.778 margin cleanly)
    if cat == "character":
        vf = "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#10141c,format=rgb24"
    else:
        vf = "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,format=rgb24"
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(src), "-vf", vf, "-frames:v", "1", str(dst)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
    )
    sha = hashlib.sha256(dst.read_bytes()).hexdigest()[:16]
    registry["assets"].append({
        "ref_id": ref_id,
        "category": cat,
        "faction": fac,
        "scale_meters": meters,
        "path": str(dst),
        "source": str(src),
        "size_bytes": dst.stat().st_size,
        "sha256_16": sha,
    })

registry["count"] = len(registry["assets"])
(OUT / "asset_registry.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n")
print(f"STANDARDIZED {registry['count']} ASSETS -> 1920x1080 16:9 PNG in {OUT}")
