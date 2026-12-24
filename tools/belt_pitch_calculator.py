#!/usr/bin/env python3
"""DIN / ISO Industrial Timing Belt Pitch Length, Tooth Count & Code Calculator (MIT License)."""
import argparse
import math

PITCH_MM = {
    "HTD-3M": 3.0,
    "HTD-5M": 5.0,
    "HTD-8M": 8.0,
    "HTD-14M": 14.0,
    "AT10": 10.0,
    "T10": 10.0,
    "STD-S8M": 8.0,
    "XL": 5.08,
    "L": 9.525,
    "H": 12.7,
}


def compute_belt(profile: str, teeth: int, width_mm: float) -> dict:
    p = PITCH_MM[profile]
    lp = teeth * p
    if profile in ("XL", "L", "H"):
        code_len = math.floor((lp / 25.4) * 10 + 1e-6)
        code_w = round((width_mm / 25.4) * 100)
        belt_code = f"{code_len}{profile}{code_w:03d}"
    elif profile.startswith("HTD-"):
        belt_code = f"{round(lp)}-{profile.split('-')[1]}-{round(width_mm)}"
    elif profile == "STD-S8M":
        belt_code = f"{round(lp)}-S8M-{round(width_mm)}"
    else:
        belt_code = f"{profile}-{round(lp)}-{round(width_mm)}"
    return {
        "profile": profile,
        "pitch_mm": p,
        "teeth": teeth,
        "pitch_length_mm": round(lp, 2),
        "ten_pitches_check_mm": round(p * 10, 2),
        "standard_belt_code": belt_code,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Compute industrial timing belt pitch length and standard designation.")
    p.add_argument("--profile", choices=list(PITCH_MM), default="HTD-8M")
    p.add_argument("--teeth", type=int, default=150)
    p.add_argument("--width-mm", type=float, default=30.0)
    a = p.parse_args()
    for k, v in compute_belt(a.profile, a.teeth, a.width_mm).items():
        print(f"{k}: {v}")
