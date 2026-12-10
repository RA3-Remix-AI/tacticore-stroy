#!/usr/bin/env python3
"""Stage Act 1 1920x1080 keyframes into browser_sandbox/uploads/ right before Flow browser upload."""
import shutil
import sys
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035')
KF = ROOT / 'keyframes/act1'
UPLOADS = Path('/Users/kelovp/.gemini/antigravity/brain/e3dc8637-da72-4baf-ae52-758ffb2d7f25/browser_sandbox/uploads')

MAPPING = {
    "M01.png": "M01_empire_fog_start.png",
    "M02.png": "M02_storm_reef_start.png",
    "M03.png": "M03_dual_armada_start.png",
    "M04.png": "M04_iron_fortress_sea_start.png",
    "M05.png": "M05_morozov_bridge_start.png",
    "M06.png": "M06_natasha_dreadnought_start.png",
    "M07.png": "M07_pioneer_cruise_start.png",
    "M08.png": "M08_zeus_air_armada_start.png",
    "M09.png": "M09_tanya_carrier_deck_start.png",
    "M10.png": "M10_carter_bridge_start.png",
    "M11.png": "M11_dolphins_sonar_start.png",
    "M12.png": "M12_rin_recon_deck_start.png",
    "M13.png": "M13_yuriko_shogun_deck_start.png",
    "M14.png": "M14_giga_sea_emerge_start.png",
    "M15.png": "M15_giga_air_charge_start.png",
    "M16.png": "M16_empire_fleet_line_start.png",
    "M17.png": "M17_giga_total_salvo_start.png",
}

def main():
    UPLOADS.mkdir(parents=True, exist_ok=True)
    keys = sys.argv[1:] if len(sys.argv) > 1 else list(MAPPING.keys())
    for dst_name in keys:
        if not dst_name.endswith('.png'):
            dst_name = f"{dst_name}.png"
        src = KF / MAPPING[dst_name]
        assert src.exists(), f"Missing keyframe: {src}"
        shutil.copy2(src, UPLOADS / dst_name)
    print(f"STAGED {len(keys)} ACT 1 KEYFRAMES -> {UPLOADS}")

if __name__ == '__main__':
    main()
