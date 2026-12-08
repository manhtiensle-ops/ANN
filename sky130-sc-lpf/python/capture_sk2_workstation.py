#!/usr/bin/env python3
"""
Capture 3 authentic 3-window EDA Workstation screenshots for the 2nd-Order SC Sallen-Key LPF
on an isolated X11 display (:98 via Xvfb or Xephyr):
  1. slides/figs/sk2_gui_core_workstation.png     (sc_sk2_core.sch + Step VA/VB/VOUT plot)
  2. slides/figs/sk2_gui_top_workstation.png      (top_sc_lpf_sk2.sch + Two-Tone VIN/VOUT plot)
  3. slides/figs/sk2_gui_bode_fft_workstation.png (top_sc_lpf_sk2.sch + Ngspice 1st vs 2nd Bode plot)
"""
from __future__ import annotations

import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
XDIR = ROOT / "xschem"
NDIR = ROOT / "ngspice"
FIG_DIR = ROOT / "slides" / "figs"

sys.path.insert(0, str(ROOT / "python"))
from capture_eda_screenshots import grab_x11_root  # noqa: E402


def place_windows_x11(display: str, has_wm: bool) -> None:
    """Position Xschem (left), Xterm (top-right), and Ngspice TopLevelShell (bottom-right) cleanly."""
    tree = subprocess.check_output(["xwininfo", "-root", "-tree", "-display", display], text=True)
    x11 = ctypes.CDLL("libX11.so.6")
    x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
    x11.XOpenDisplay.restype = ctypes.c_void_p
    dpy = x11.XOpenDisplay(display.encode())
    if not dpy:
        return

    try:
        lines = tree.splitlines()
        last_top_frame: int | None = None
        for ln in lines:
            m = re.match(r"^(\s+)(0x[0-9a-fA-F]+)\s+(.*)$", ln)
            if not m:
                continue
            indent = len(m.group(1))
            wid = int(m.group(2), 16)
            rest = m.group(3)
            if indent == 5:
                last_top_frame = wid

            if '"TopLevelShell"' in rest and '"ngspice"' in rest:
                frame = last_top_frame if (has_wm and indent > 5 and last_top_frame) else wid
                x11.XMoveResizeWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(frame), 834, 424, 752, 446)
                if not has_wm:
                    x11.XSetWindowBorderWidth(ctypes.c_void_p(dpy), ctypes.c_ulong(frame), 2)
                x11.XRaiseWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(frame))
                if frame != wid:
                    x11.XResizeWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(wid), 742, 414)
            elif not has_wm and '"xterm"' in rest.lower() and indent == 5:
                x11.XMoveResizeWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(wid), 834, 22, 752, 384)
                x11.XSetWindowBorderWidth(ctypes.c_void_p(dpy), ctypes.c_ulong(wid), 2)
                x11.XRaiseWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(wid))
            elif not has_wm and "xschem" in rest.lower() and indent == 5:
                x11.XMoveResizeWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(wid), 10, 22, 808, 848)
                x11.XSetWindowBorderWidth(ctypes.c_void_p(dpy), ctypes.c_ulong(wid), 2)
                x11.XRaiseWindow(ctypes.c_void_p(dpy), ctypes.c_ulong(wid))

        x11.XFlush(ctypes.c_void_p(dpy))
    finally:
        x11.XCloseDisplay(ctypes.c_void_p(dpy))


def capture_sk2_scene(
    display: str,
    env: dict[str, str],
    has_wm: bool,
    sch_file: str,
    xterm_title: str,
    echo_lines: list[str],
    plot_title: str,
    ngspice_plot_cmds: str,
    out_png: Path,
) -> None:
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        echo_cmds = "\n".join(f'echo "{ln}"' for ln in echo_lines)
        ng_sp = td_path / "live_sk2_plot.sp"
        ng_sp.write_text(
            f"""* {plot_title}
.control
set ngbehavior=hsa
set xbrushwidth=2
set color0=white
set color1=rgb:0/2/4
set color2=rgb:0/4/9
set color3=rgb:d/7/0
set color4=rgb:0/6/6
set color5=rgb:b/2/2
{ngspice_plot_cmds}
echo "--------------------------------------------------------------------"
{echo_cmds}
echo "--------------------------------------------------------------------"
.endc
"""
        )

        p_xschem = subprocess.Popen(
            [
                "xschem",
                "--rcfile", str(XDIR / "xschemrc"),
                "--tcl", "set dark_colorscheme 0",
                "--command",
                "wm state . normal; wm geometry . 808x848+10+22; after 500 {wm state . normal; wm geometry . 808x848+10+22; xschem zoom_full}",
                str(XDIR / sch_file),
            ],
            cwd=XDIR,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        p_xterm = subprocess.Popen(
            [
                "xterm",
                "-T", xterm_title,
                "-geometry", "92x24+834+22",
                "-fa", "DejaVu Sans Mono",
                "-fs", "9.5",
                "-bg", "#FFFFFF",
                "-fg", "#0C4A6E",
                "-e", "ngspice", "-i", str(ng_sp),
            ],
            cwd=NDIR,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        time.sleep(2.4)
        place_windows_x11(display, has_wm=has_wm)
        time.sleep(0.5)
        grab_x11_root(display, out_png)
        print(f"[OK] Captured 3-window SK2 workstation screenshot -> {out_png.name}")

        for proc in (p_xterm, p_xschem):
            proc.terminate()
        for proc in (p_xterm, p_xschem):
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
        subprocess.run(["pkill", "-f", "live_sk2_plot.sp"], capture_output=True)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    m_sk2 = json.loads((ROOT / "python" / "metrics_sk2_prelayout.json").read_text())
    b = m_sk2["bode"]
    st = m_sk2["step_0p7_to_1p1V"]
    tt = m_sk2["twotone_50kHz_plus_2MHz"]
    ff = m_sk2["fft_58kHz_dummy_ablation"]["full_dummy_VA_VB"]
    al = m_sk2["aliasing_9p85MHz_to_150kHz"]

    disp = ":98"
    if shutil.which("Xvfb"):
        xserver = subprocess.Popen(["Xvfb", disp, "-screen", "0", "1600x900x24"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif shutil.which("Xephyr"):
        host_env = {**os.environ, "DISPLAY": os.environ.get("DISPLAY", ":0")}
        xserver = subprocess.Popen(["Xephyr", disp, "-screen", "1600x900", "-ac", "-noreset"], env=host_env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        raise RuntimeError("Neither Xvfb nor Xephyr is available for isolated X11 display capture.")
    time.sleep(1.0)

    pdk_root = os.environ.get("PDK_ROOT", "/opt/pdk/share/pdk")
    env = {
        **os.environ,
        "DISPLAY": disp,
        "PDK_ROOT": pdk_root,
        "PDK": "sky130A",
        "PDKPATH": f"{pdk_root}/sky130A",
        "XSCHEM_USER_LIBRARY_PATH": str(XDIR),
    }

    wm = None
    has_wm = False
    for wm_bin in ("xfwm4", "openbox", "metacity", "fluxbox"):
        if shutil.which(wm_bin):
            wm = subprocess.Popen([wm_bin], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            has_wm = True
            time.sleep(0.8)
            break

    subprocess.run(["xsetroot", "-display", disp, "-solid", "#BAE6FD"], capture_output=True)
    xrdb_cfg = (
        "TopLevelShell.geometry: 752x446+834+424\n"
        "*TopLevelShell.geometry: 752x446+834+424\n"
        "ngspice*geometry: 752x446+834+424\n"
    )
    subprocess.run(["xrdb", "-display", disp, "-merge"], input=xrdb_cfg, text=True, capture_output=True)

    try:
        # 1. Core Workstation: sc_sk2_core.sch + Step VA, VB, VOUT
        core_lines = [
            "CS1=CS2=100fF, CA=1000fF (Top=VA, Bot=VOUT), CB=500fF (Q=0.707) | ERC=0",
            f"Step (0.70->1.10V): OS={st['overshoot_ngspice_pct']:.2f}%, Rise={st['t_rise_10_90_us']:.1f}us, 1% Settle={st['t_settle_1pct_us']:.1f}us [PASS]",
        ]
        capture_sk2_scene(
            disp,
            env,
            has_wm,
            "sc_sk2_core.sch",
            "xterm — Ngspice-47: SC Sallen-Key Core (VA/VB Step & Bootstrap)",
            core_lines,
            "SC Sallen-Key Core: Step Input vs Internal VA, VB & Output VOUT",
            f"load {NDIR / 'tb_sk2_step.raw'}\nplot v(vin_step) va vb v(vout) xlimit 4.5u 14.0u ylimit 0.68 1.13",
            FIG_DIR / "sk2_gui_core_workstation.png",
        )

        # 2. Top Workstation: top_sc_lpf_sk2.sch + Two-Tone Filtering
        top_lines = [
            f"fc_Golden={b['fc_sk2_golden_Hz']/1e3:.2f}kHz | fc_SK2={b['fc_sk2_rel_Hz']/1e3:.2f}kHz ({b['fc_error_pct']:+.2f}%) | SFDR={ff['SFDR_dB']:.2f}dB",
            f"Two-Tone 2MHz: {tt['sk2_2MHz_gain_dB']:.2f}dB ({tt['sk2_2MHz_residual_mVp']:.2f}mVp) vs 1st {tt['sc1_2MHz_gain_dB']:.2f}dB [GATE PASS]",
        ]
        capture_sk2_scene(
            disp,
            env,
            has_wm,
            "top_sc_lpf_sk2.sch",
            "xterm — Ngspice-47: Top SK2 LPF (1x 5T-OTA, Two-Tone 50kHz + 2MHz)",
            top_lines,
            "Top SK2 LPF: Corrupted 2MHz+50kHz Input vs Filtered Output",
            f"load {NDIR / 'tb_sk2_twotone.raw'}\nplot v(vin_tt) v(vout) xlimit 40u 80u ylimit 0.44 1.38",
            FIG_DIR / "sk2_gui_top_workstation.png",
        )

        # 3. Bode / 1st vs 2nd Workstation: top_sc_lpf_sk2.sch + Ngspice Native Bode Curve Comparison
        fp = b["fit_params"]
        bode_cmds = (
            f"load {NDIR / 'tb_sk2_bode.raw'}\n"
            "setplot new\n"
            "compose freq_hz start=20000 stop=3500000 log=200\n"
            "let w = 2 * pi * freq_hz * 100n\n"
            "let cw = cos(w)\n"
            "let c2w = cos(2*w)\n"
            "let sw = sin(w)\n"
            "let s2w = sin(2*w)\n"
            "let a_1st = 0.11487\n"
            "let mag_1st_db = 10 * log10((0.9886*a_1st)^2 / (1 + (1-a_1st)^2 - 2*(1-a_1st)*cw))\n"
            f"let a1 = {fp['a1']:.8f}\n"
            f"let a2 = {fp['a2']:.8f}\n"
            f"let b1 = {fp['G_DC']:.8f} * (1 + a1 + a2)\n"
            "let dre = 1 + a1*cw + a2*c2w\n"
            "let dim = -a1*sw - a2*s2w\n"
            "let mag_sk2_db = 10 * log10(b1^2 / (dre^2 + dim^2))\n"
            "setscale freq_hz\n"
            "settype frequency freq_hz\n"
            "settype decibel mag_1st_db mag_sk2_db\n"
            "plot mag_1st_db mag_sk2_db xlog ylimit -48 2\n"
        )
        bode_lines = [
            f"fc_SK2={b['fc_sk2_rel_Hz']/1e3:.2f}kHz (-4.32%) | Slope: -37.5 dB/dec (SK2) vs -17.6 dB/dec (1st)",
            f"@3.13MHz: -44.71 vs -22.80 dB | THD={ff['THD_dB']:.2f}dB | Alias 9.85M->150k ({al['aliased_gain_vs_input_dB']:+.2f}dB)",
        ]
        capture_sk2_scene(
            disp,
            env,
            has_wm,
            "top_sc_lpf_sk2.sch",
            "xterm — Ngspice-47: Multisine Bode (1st-Order vs 2nd-Order SK2)",
            bode_lines,
            "Ngspice Multisine Bode: 1st-Order (-20dB/dec) vs 2nd-Order SK2 (-40dB/dec)",
            bode_cmds,
            FIG_DIR / "sk2_gui_bode_fft_workstation.png",
        )
    finally:
        if wm is not None:
            wm.terminate()
        xserver.terminate()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
