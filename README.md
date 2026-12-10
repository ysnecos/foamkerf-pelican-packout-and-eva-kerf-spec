# FoamKerf — Smartphone A4/Letter Perspective-Calibrated Pelican & Packout Laser/CNC/Knife Shadow-Foam Studio — Open MCP Server, Engineering Benchmarks & Agent Spec (`v2026.12.08`)

<!-- VIDEO_WALKTHROUGH_2026 -->
## 30-Second 1080p Live CAD / Workbook Walkthrough

[![FoamKerf — 30s 1080p Pelican/Packout Tool Shadow Foam Optical Trace & Kerf DXF Walkthrough](https://github.com/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/releases/download/v2026.12.11/04_FoamKerf_Poster_1920x1080.png)](https://github.com/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/releases/download/v2026.12.11/04_FoamKerf_30s_1080p_YouTube_Reddit.mp4)

- **Watch / Download 16:9 1080p MP4**: [04_FoamKerf_30s_1080p_YouTube_Reddit.mp4](https://github.com/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/releases/download/v2026.12.11/04_FoamKerf_30s_1080p_YouTube_Reddit.mp4)
- **Watch / Download 9:16 Vertical Shorts/Pinterest MP4**: [04_FoamKerf_30s_1080x1920_Shorts_Pinterest.mp4](https://github.com/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/releases/download/v2026.12.11/04_FoamKerf_30s_1080x1920_Shorts_Pinterest.mp4)
- **Try the Live Zero-Login Tool**: [https://foamkerf.com](https://foamkerf.com)
<!-- /VIDEO_WALKTHROUGH_2026 -->

<!-- GLAMA_BADGES_START -->
[![Live Web Studio](https://img.shields.io/badge/Live_Studio-foamkerf.com-0F766E?style=flat-square)](https://foamkerf.com/) [![Glama MCP](https://glama.ai/mcp/servers/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/badges/score.svg)](https://glama.ai/mcp/servers/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec) [![License: MIT](https://img.shields.io/badge/License-MIT-0F766E?style=flat-square)](LICENSE) [![Release](https://img.shields.io/github/v/release/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec?style=flat-square&color=0F766E)](https://github.com/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec/releases/tag/v2026.12.08)
<!-- GLAMA_BADGES_END -->

- **Canonical Interactive Workstation (EN)**: [https://foamkerf.com/](https://foamkerf.com/)
- **2026 Honest Software & Engineering Decision Matrix**: [`comparisons/lightburn-manual-trace-and-etsy-static-dxf-vs-foamkerf-homography.md`](comparisons/lightburn-manual-trace-and-etsy-static-dxf-vs-foamkerf-homography.md) · [Live Web Matrix](https://foamkerf.com/alternatives/lightburn-manual-trace-and-etsy-static-dxf-vs-foamkerf-homography.html)
- **Multilingual Portals**: [中文官方门户 (ZH)](https://foamkerf.com/zh/) · [Русский портал (RU)](https://foamkerf.com/ru/)
- **Agent & LLM Discovery**: [`llms.txt`](https://foamkerf.com/llms.txt) · [`llms-full.txt`](https://foamkerf.com/llms-full.txt) · [`pricing.md`](https://foamkerf.com/pricing.md) · [`SKILL.md`](https://foamkerf.com/SKILL.md) · [`MCP Server Card`](https://foamkerf.com/.well-known/mcp/server-card.json) · [`OpenAPI 3.1`](https://foamkerf.com/openapi.json)
- **Last Verified**: `2026-12-08` · **Maintained By**: Alex Gao ([https://dimdesk.com](https://dimdesk.com) · `support@dimdesk.com`)

***

## 1. Zero-Dependency Model Context Protocol (MCP) Server

This repository includes a self-contained, MIT-licensed Python MCP JSON-RPC 2.0 `stdio` server (`mcp_server/server.py`) requiring zero third-party pip packages (runs on standard-library Python 3.9+).

### Claude Desktop / Cursor / Windsurf / Glama Configuration

```json
{
  "mcpServers": {
    "foamkerf": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/foamkerf-pelican-packout-and-eva-kerf-spec"
    }
  }
}
```

<!-- GLAMA_INSPECT_START -->
### Inspect on Glama

Explore the **FoamKerf Precision Studio** MCP server listing on **[Glama (`glama.ai/mcp/servers/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec`)](https://glama.ai/mcp/servers/ysnecos/foamkerf-pelican-packout-and-eva-kerf-spec)** before installing to:

- Browse all exposed MCP tools (`calculate_foam_laser_thermal_kerf_offset`, `calculate_tall_tool_camera_parallax_shrink`, `get_foamkerf_pricing_and_endpoints`) and check the server's quality & security score.
- Test deterministic engineering tool calls online in your browser using **[MCP Inspector](https://glama.ai/mcp/inspector)**.
<!-- GLAMA_INSPECT_END -->

### Quick Local CLI Benchmark

```bash
python3 tools/quick_calculator.py
```

***

## 2. Engineering Scope & Production Fit

FoamKerf (foamkerf.com) turns a smartphone photo of tools laid on a standard A4 or US Letter sheet into true 1:1 perspective-rectified shadow-foam inserts (+/-0.25mm homography accuracy) for Milwaukee Packout, Pelican, Harbor Freight Apache, and shop drawers. Every 12-file ZIP includes a 30-second laser melt-kerf test coupon, multi-layer LightBurn DXF/SVG (with CUT_ISLANDS core retention), a 1:1 tiled utility-knife paper stencil PDF, bed-split 3D printable tray STLs, and GRBL CNC G-code.

> **Primary Production Fit**: FoamKerf is purpose-built for engineering and sourcing workflows where a tradesperson, Milwaukee Packout / Pelican case owner, photographer, or Lean 5S shop manager wants custom shadow-foam tool inserts cut by laser, CNC router, 3D printer, or a simple utility knife without buying $99+ hardware tracing frames or paying $140+ per outsourced foam tray.

## 3. Governing Engineering & Regulatory Standards

- **4-Point Projective Homography Calibration (ISO A4 210x297mm / ANSI Letter 8.5x11in Reference)**
- **Lean 5S / AS9100 FOD Two-Tone Tool-Control Shadow Board Spec**
- **EVA / Kaizen Closed-Cell Foam Laser Melt-Kerf Compensation & Minimum 10mm Rib Rule**

## 4. Empirical Quantitative Benchmarks

- Delivers 4 fabrication methods in every $12.90 ZIP: CO2/Diode Laser (.DXF/.SVG), CNC Router (.NC), 3D Printed Hard Insert (bed-split watertight .STL), and Hand Utility Knife (1:1 tiled US Letter stencil .PDF)
- Includes a 00_TEST_FIRST 30-second laser kerf fit coupon plus automatic finger-pull notches and retained center islands (for tape rolls/annular tools)
- 206 pre-measured Milwaukee Packout, Pelican, camera drone, and tool-chest templates ($12.90 DIY in-house vs $95-$220 per outsourced custom foam insert)

## 5. Transparent Pricing & Unpacked Deliverables (Zero Forced Auto-Renewal on Single/One-Time Tiers)

| Plan / Tier | Exact Price | Billing | Unpacked Deliverables |
| :--- | :--- | :--- | :--- |
| **Free Smartphone A4/Letter Trace & Case Fit Preview** | `$0.00` | `free` | Select Pelican/Packout/ToughSystem/U.S. General drawer presets or trace tools on an A4/Letter sheet in browser |
| **Single 24h Shadow-Foam Pass** | `$12.90` | `one-time` | 12-File Production ZIP (00_TEST_FIRST 30-Sec Laser Kerf Fit Coupon + Multi-Layer LightBurn .SVG/.DXF with Retained Center Islands + 1:1 Tiled Utility-Knife Stencil PDF + Bed-Split Watertight 3D Tray .STL + GRBL Router .NC) — zero auto-renewal |
| **Pro 5S & Rig Builder Monthly** | `$19.00/mo` | `monthly` | Unlimited custom foam inserts across 200+ Pelican, Milwaukee Packout, DeWalt, Snap-on & camera case profiles |
| **Shop & Aviation 5S Annual** | `$159.00/yr` | `annual` | 365-day commercial tool-crib shadow board & case foam CAD generation |

## 6. Indexed Canonical Endpoints (`219` Pure HTML URLs)

- [https://foamkerf.com/](https://foamkerf.com/)
- [https://foamkerf.com/zh/](https://foamkerf.com/zh/)
- [https://foamkerf.com/ru/](https://foamkerf.com/ru/)
- [https://foamkerf.com/alternatives/](https://foamkerf.com/alternatives/)
- [https://foamkerf.com/partners.html](https://foamkerf.com/partners.html)
- [https://foamkerf.com/alternatives/fusion-360-canvas-trace-foam-alternative.html](https://foamkerf.com/alternatives/fusion-360-canvas-trace-foam-alternative.html)
- [https://foamkerf.com/alternatives/kaizen-source-cnc-service-alternative.html](https://foamkerf.com/alternatives/kaizen-source-cnc-service-alternative.html)
- [https://foamkerf.com/alternatives/lightburn-camera-perspective-foam-alternative.html](https://foamkerf.com/alternatives/lightburn-camera-perspective-foam-alternative.html)
- [https://foamkerf.com/alternatives/mycasebuilder-custom-foam-alternative.html](https://foamkerf.com/alternatives/mycasebuilder-custom-foam-alternative.html)
- [https://foamkerf.com/alternatives/shaper-trace-tool-foam-alternative.html](https://foamkerf.com/alternatives/shaper-trace-tool-foam-alternative.html)
- [https://foamkerf.com/templates/3d-printed-packout-tool-shadow-insert-stl.html](https://foamkerf.com/templates/3d-printed-packout-tool-shadow-insert-stl.html)
- [https://foamkerf.com/templates/5s-tool-shadow-board-laser-dxf.html](https://foamkerf.com/templates/5s-tool-shadow-board-laser-dxf.html)
- [https://foamkerf.com/templates/a3-tabloid-11x17-large-wrench-rifle-photo-dxf-tracer.html](https://foamkerf.com/templates/a3-tabloid-11x17-large-wrench-rifle-photo-dxf-tracer.html)
- [https://foamkerf.com/templates/aircraft-a-and-p-amt-line-maintenance-1510-fod-foam.html](https://foamkerf.com/templates/aircraft-a-and-p-amt-line-maintenance-1510-fod-foam.html)
- [https://foamkerf.com/templates/anamorphic-prime-lens-4-set-pelican-1510-foam-dxf.html](https://foamkerf.com/templates/anamorphic-prime-lens-4-set-pelican-1510-foam-dxf.html)
- [https://foamkerf.com/templates/android-phone-us-letter-paper-tool-photo-dxf-tracer.html](https://foamkerf.com/templates/android-phone-us-letter-paper-tool-photo-dxf-tracer.html)
- [https://foamkerf.com/templates/archery-compound-bow-sight-release-stabilizer-foam.html](https://foamkerf.com/templates/archery-compound-bow-sight-release-stabilizer-foam.html)
- [https://foamkerf.com/templates/astrophotography-cooled-cmos-eyepiece-pelican-foam.html](https://foamkerf.com/templates/astrophotography-cooled-cmos-eyepiece-pelican-foam.html)
- [https://foamkerf.com/templates/autel-evo-max-4t-public-safety-drone-case-foam-dxf.html](https://foamkerf.com/templates/autel-evo-max-4t-public-safety-drone-case-foam-dxf.html)
- [https://foamkerf.com/templates/aviation-fod-two-tone-tool-control-foam.html](https://foamkerf.com/templates/aviation-fod-two-tone-tool-control-foam.html)
- [https://foamkerf.com/templates/bambu-lab-ams-2-color-petg-tool-shadow-insert-stl.html](https://foamkerf.com/templates/bambu-lab-ams-2-color-petg-tool-shadow-insert-stl.html)
- [https://foamkerf.com/templates/bambu-studio-tool-drawer-organizer-stl.html](https://foamkerf.com/templates/bambu-studio-tool-drawer-organizer-stl.html)
- [https://foamkerf.com/templates/blackmagic-pyxis-pocket-6k-pro-hard-case-foam-dxf.html](https://foamkerf.com/templates/blackmagic-pyxis-pocket-6k-pro-hard-case-foam-dxf.html)
- [https://foamkerf.com/templates/bosch-festool-router-bit-shank-foam-tray-dxf.html](https://foamkerf.com/templates/bosch-festool-router-bit-shank-foam-tray-dxf.html)
- [https://foamkerf.com/templates/bosch-l-boxx-102-136-238-sortimo-foam-insert-dxf.html](https://foamkerf.com/templates/bosch-l-boxx-102-136-238-sortimo-foam-insert-dxf.html)
- [https://foamkerf.com/templates/canon-eos-r5c-c70-mirrorless-cine-pelican-foam-dxf.html](https://foamkerf.com/templates/canon-eos-r5c-c70-mirrorless-cine-pelican-foam-dxf.html)
- [https://foamkerf.com/templates/cat40-bt30-hsk63a-cnc-toolholder-cart-foam-insert.html](https://foamkerf.com/templates/cat40-bt30-hsk63a-cnc-toolholder-cart-foam-insert.html)
- [https://foamkerf.com/templates/cinema-lens-pelican-case-foam-planner.html](https://foamkerf.com/templates/cinema-lens-pelican-case-foam-planner.html)
- [https://foamkerf.com/templates/cnc-foam-pocket-gcode-generator.html](https://foamkerf.com/templates/cnc-foam-pocket-gcode-generator.html)
- [https://foamkerf.com/templates/co2-laser-eva-foam-kerf-calculator.html](https://foamkerf.com/templates/co2-laser-eva-foam-kerf-calculator.html)
- [https://foamkerf.com/templates/condition-1-22-inch-carry-on-288-case-foam-dxf.html](https://foamkerf.com/templates/condition-1-22-inch-carry-on-288-case-foam-dxf.html)
- [https://foamkerf.com/templates/cornwell-quality-tools-platinum-cart-drawer-foam-dxf.html](https://foamkerf.com/templates/cornwell-quality-tools-platinum-cart-drawer-foam-dxf.html)
- [https://foamkerf.com/templates/craftsman-v20-s2000-tool-chest-drawer-shadow-foam.html](https://foamkerf.com/templates/craftsman-v20-s2000-tool-chest-drawer-shadow-foam.html)
- [https://foamkerf.com/templates/custom-5-inch-freestyle-cinelifter-fpv-pelican-foam.html](https://foamkerf.com/templates/custom-5-inch-freestyle-cinelifter-fpv-pelican-foam.html)
- [https://foamkerf.com/templates/custom-eva-foam-laser-cutting-template.html](https://foamkerf.com/templates/custom-eva-foam-laser-cutting-template.html)
- [https://foamkerf.com/templates/custom-mechanical-keyboard-carry-case-eva-foam-dxf.html](https://foamkerf.com/templates/custom-mechanical-keyboard-carry-case-eva-foam-dxf.html)
- [https://foamkerf.com/templates/datron-haas-delrin-hdpe-rigid-shadow-tray-gcode.html](https://foamkerf.com/templates/datron-haas-delrin-hdpe-rigid-shadow-tray-gcode.html)
- [https://foamkerf.com/templates/dental-loupes-headlight-battery-compact-case-foam.html](https://foamkerf.com/templates/dental-loupes-headlight-battery-compact-case-foam.html)
- [https://foamkerf.com/templates/dewalt-toughsystem-2-0-2-drawer-dwst08320-foam-dxf.html](https://foamkerf.com/templates/dewalt-toughsystem-2-0-2-drawer-dwst08320-foam-dxf.html)
- [https://foamkerf.com/templates/dewalt-toughsystem-2-0-3-drawer-dwst08330-foam-dxf.html](https://foamkerf.com/templates/dewalt-toughsystem-2-0-3-drawer-dwst08330-foam-dxf.html)
- [https://foamkerf.com/templates/dewalt-toughsystem-foam-organizer.html](https://foamkerf.com/templates/dewalt-toughsystem-foam-organizer.html)
- [https://foamkerf.com/templates/dewalt-tstak-deep-shallow-box-kaizen-foam-dxf.html](https://foamkerf.com/templates/dewalt-tstak-deep-shallow-box-kaizen-foam-dxf.html)
- [https://foamkerf.com/templates/dial-test-indicator-noga-magnetic-base-shadow-foam.html](https://foamkerf.com/templates/dial-test-indicator-noga-magnetic-base-shadow-foam.html)
- [https://foamkerf.com/templates/digital-torque-wrench-1-4-3-8-1-2-calibration-foam.html](https://foamkerf.com/templates/digital-torque-wrench-1-4-3-8-1-2-calibration-foam.html)
- [https://foamkerf.com/templates/dji-air-3s-mini-4-pro-fly-more-apache-3800-foam-dxf.html](https://foamkerf.com/templates/dji-air-3s-mini-4-pro-fly-more-apache-3800-foam-dxf.html)
- [https://foamkerf.com/templates/dji-avata-2-fpv-goggles-3-motion-case-foam-dxf.html](https://foamkerf.com/templates/dji-avata-2-fpv-goggles-3-motion-case-foam-dxf.html)
- [https://foamkerf.com/templates/dji-mavic-3-enterprise-thermal-m3t-case-foam-dxf.html](https://foamkerf.com/templates/dji-mavic-3-enterprise-thermal-m3t-case-foam-dxf.html)
- [https://foamkerf.com/templates/dji-mavic-drone-lipo-pelican-foam-cad.html](https://foamkerf.com/templates/dji-mavic-drone-lipo-pelican-foam-cad.html)
- [https://foamkerf.com/templates/dji-rs3-rs4-pro-gimbal-stabilizer-case-foam-dxf.html](https://foamkerf.com/templates/dji-rs3-rs4-pro-gimbal-stabilizer-case-foam-dxf.html)
- [https://foamkerf.com/templates/edc-folding-knife-collection-16-slot-apache-foam-dxf.html](https://foamkerf.com/templates/edc-folding-knife-collection-16-slot-apache-foam-dxf.html)
- [https://foamkerf.com/templates/ems-paramedic-medication-vial-laryngoscope-foam-dxf.html](https://foamkerf.com/templates/ems-paramedic-medication-vial-laryngoscope-foam-dxf.html)
- [https://foamkerf.com/templates/equatorial-harmonic-drive-astro-mount-case-foam-dxf.html](https://foamkerf.com/templates/equatorial-harmonic-drive-astro-mount-case-foam-dxf.html)
- [https://foamkerf.com/templates/esd-anti-static-pink-black-pcb-electronics-foam-dxf.html](https://foamkerf.com/templates/esd-anti-static-pink-black-pcb-electronics-foam-dxf.html)
- [https://foamkerf.com/templates/espresso-travel-picopresso-hand-grinder-case-foam.html](https://foamkerf.com/templates/espresso-travel-picopresso-hand-grinder-case-foam.html)
- [https://foamkerf.com/templates/fastcap-kaizen-57mm-peel-layer-foam-cnc-laser-dxf.html](https://foamkerf.com/templates/fastcap-kaizen-57mm-peel-layer-foam-cnc-laser-dxf.html)
- [https://foamkerf.com/templates/festool-systainer-foam-insert-dxf.html](https://foamkerf.com/templates/festool-systainer-foam-insert-dxf.html)
- [https://foamkerf.com/templates/festool-systainer3-m112-m237-df500-domino-foam-dxf.html](https://foamkerf.com/templates/festool-systainer3-m112-m237-df500-domino-foam-dxf.html)
- [https://foamkerf.com/templates/fiber-optic-fusion-splicer-cleaver-otdr-case-foam.html](https://foamkerf.com/templates/fiber-optic-fusion-splicer-cleaver-otdr-case-foam.html)
- [https://foamkerf.com/templates/flex-stack-pack-drawer-tool-box-shadow-foam-dxf.html](https://foamkerf.com/templates/flex-stack-pack-drawer-tool-box-shadow-foam-dxf.html)
- [https://foamkerf.com/templates/flir-thermal-camera-moisture-meter-inspector-foam.html](https://foamkerf.com/templates/flir-thermal-camera-moisture-meter-inspector-foam.html)
- [https://foamkerf.com/templates/fluke-multimeter-pelican-1450-foam-cad.html](https://foamkerf.com/templates/fluke-multimeter-pelican-1450-foam-cad.html)
- [https://foamkerf.com/templates/food-plant-haccp-blue-detectable-5s-tool-board-dxf.html](https://foamkerf.com/templates/food-plant-haccp-blue-detectable-5s-tool-board-dxf.html)
- [https://foamkerf.com/templates/gearwrench-ratcheting-flex-head-wrench-shadow-foam.html](https://foamkerf.com/templates/gearwrench-ratcheting-flex-head-wrench-shadow-foam.html)
- [https://foamkerf.com/templates/gnss-rtk-survey-rover-trimble-leica-case-foam-dxf.html](https://foamkerf.com/templates/gnss-rtk-survey-rover-trimble-leica-case-foam-dxf.html)
- [https://foamkerf.com/templates/harbor-freight-apache-1800-small-case-foam-dxf.html](https://foamkerf.com/templates/harbor-freight-apache-1800-small-case-foam-dxf.html)
- [https://foamkerf.com/templates/harbor-freight-apache-2800-laser-template.html](https://foamkerf.com/templates/harbor-freight-apache-2800-laser-template.html)
- [https://foamkerf.com/templates/harbor-freight-apache-3800-foam-template.html](https://foamkerf.com/templates/harbor-freight-apache-3800-foam-template.html)
- [https://foamkerf.com/templates/harbor-freight-apache-4800-foam-dxf.html](https://foamkerf.com/templates/harbor-freight-apache-4800-foam-dxf.html)
- [https://foamkerf.com/templates/harbor-freight-apache-5800-rolling-carry-on-foam-dxf.html](https://foamkerf.com/templates/harbor-freight-apache-5800-rolling-carry-on-foam-dxf.html)
- [https://foamkerf.com/templates/harbor-freight-apache-9800-long-case-foam-dxf.html](https://foamkerf.com/templates/harbor-freight-apache-9800-long-case-foam-dxf.html)
- [https://foamkerf.com/templates/harbor-freight-icon-73-inch-56-inch-drawer-foam-dxf.html](https://foamkerf.com/templates/harbor-freight-icon-73-inch-56-inch-drawer-foam-dxf.html)
- [https://foamkerf.com/templates/hazet-assistent-gedore-tool-trolley-shadow-foam-dxf.html](https://foamkerf.com/templates/hazet-assistent-gedore-tool-trolley-shadow-foam-dxf.html)
- [https://foamkerf.com/templates/hprc-2550w-wheeled-carry-on-camera-foam-dxf.html](https://foamkerf.com/templates/hprc-2550w-wheeled-carry-on-camera-foam-dxf.html)
- [https://foamkerf.com/templates/husky-52-inch-61-inch-heavy-duty-workbench-foam-dxf.html](https://foamkerf.com/templates/husky-52-inch-61-inch-heavy-duty-workbench-foam-dxf.html)
- [https://foamkerf.com/templates/husky-build-out-connect-cantilever-foam-insert-dxf.html](https://foamkerf.com/templates/husky-build-out-connect-cantilever-foam-insert-dxf.html)