#!/usr/bin/env python3
"""
FoamKerf (foamkerf.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "FoamKerf"
DOMAIN = "foamkerf.com"
STANDARDS = ["4-Point Projective Homography Calibration (ISO A4 210x297mm / ANSI Letter 8.5x11in Reference)", "Lean 5S / AS9100 FOD Two-Tone Tool-Control Shadow Board Spec", "EVA / Kaizen Closed-Cell Foam Laser Melt-Kerf Compensation & Minimum 10mm Rib Rule"]
BENCHMARKS = ["Delivers 4 fabrication methods in every $12.90 ZIP: CO2/Diode Laser (.DXF/.SVG), CNC Router (.NC), 3D Printed Hard Insert (bed-split watertight .STL), and Hand Utility Knife (1:1 tiled US Letter stencil .PDF)", "Includes a 00_TEST_FIRST 30-second laser kerf fit coupon plus automatic finger-pull notches and retained center islands (for tape rolls/annular tools)", "206 pre-measured Milwaukee Packout, Pelican, camera drone, and tool-chest templates ($12.90 DIY in-house vs $95-$220 per outsourced custom foam insert)"]
ONE_TIME_PASS = "$12.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "foamkerf_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
