#!/usr/bin/env python3
"""
FoamKerf Precision Studio (foamkerf.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.foamkerf"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "calculate_foam_laser_thermal_kerf_offset",
        "description": "Compute recommended inward negative-kerf path compensation (mm) for laser-cutting closed-cell XLPE/Kaizen or high-density EVA shadow foam.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "foam_material": {"type": "string", "enum": ["xlpe_kaizen_2lb", "eva_high_density_45kg", "pe_pelican_plank"]},
                "foam_thickness_mm": {"type": "number", "default": 25.0},
                "laser_type": {"type": "string", "enum": ["diode_20w_40w", "co2_50w_100w"], "default": "co2_50w_100w"},
                "fit_preference": {"type": "string", "enum": ["snug_press_fit", "easy_finger_lift"], "default": "snug_press_fit"}
            },
            "required": ["foam_material"]
        }
    },
    {
        "name": "calculate_tall_tool_camera_parallax_shrink",
        "description": "Compute radial perspective parallax oversize error (mm) when photographing a tall cylindrical lens or power tool resting on an A4/US-Letter fiducial sheet.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "camera_height_mm": {"type": "number", "default": 750.0},
                "tool_top_plane_height_mm": {"type": "number"},
                "measured_apparent_width_mm": {"type": "number"}
            },
            "required": ["tool_top_plane_height_mm", "measured_apparent_width_mm"]
        }
    },
    {
        "name": "get_foamkerf_pricing_and_endpoints",
        "description": "Return verified December 2026 FoamKerf Precision Studio pricing tiers, 12-file DXF/SVG/STL/PDF/NC deliverables, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

def handle_tool(name, args):
    if name == "calculate_foam_laser_thermal_kerf_offset":
        mat = args["foam_material"]
        thk = float(args.get("foam_thickness_mm", 25.0))
        las = args.get("laser_type", "co2_50w_100w")
        fit = args.get("fit_preference", "snug_press_fit")
        base = 0.28 if mat == "xlpe_kaizen_2lb" else (0.18 if mat == "eva_high_density_45kg" else 0.34)
        if las == "diode_20w_40w":
            base += 0.06
        base += max(0.0, (thk - 20.0) * 0.004)
        inward_offset = round(-(base + (0.15 if fit == "snug_press_fit" else -0.05)), 3)
        return {
            "foam_material": mat,
            "recommended_inward_path_offset_mm": inward_offset,
            "verification_step": "Cut included 00_TEST_FIRST 30-second kerf fit coupon on scrap before cutting full case sheet",
            "studio_url": "https://foamkerf.com/?utm_source=mcp_server"
        }
    if name == "calculate_tall_tool_camera_parallax_shrink":
        hc = max(200.0, float(args.get("camera_height_mm", 750.0)))
        ho = float(args["tool_top_plane_height_mm"])
        w_app = float(args["measured_apparent_width_mm"])
        true_w = round(w_app * max(0.5, (hc - ho) / hc), 2)
        return {
            "apparent_paper_plane_width_mm": w_app,
            "parallax_corrected_true_width_mm": true_w,
            "oversize_error_prevented_mm": round(w_app - true_w, 2),
            "studio_url": "https://foamkerf.com/"
        }
    if name == "get_foamkerf_pricing_and_endpoints":
        return {
            "studio": "https://foamkerf.com/",
            "case_library_count": "200+",
            "pricing_manifest": "https://foamkerf.com/pricing.md",
            "decision_matrix": "https://foamkerf.com/alternatives/lightburn-manual-trace-and-etsy-static-dxf-vs-foamkerf-homography.md",
            "tiers_usd": {"free_homography_preview": 0.0, "single_24h_pass_one_time": 12.90, "pro_monthly": 19.00, "shop_5s_annual": 159.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
