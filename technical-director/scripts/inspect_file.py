#!/usr/bin/env python3
"""Inspect a creative file and print the technical facts that matter.

Usage:
    python3 inspect_file.py FILE [FILE ...] [--loudness]

Supports:
    video/audio  (ffprobe; --loudness adds integrated LUFS and true peak via ffmpeg)
    images       (Pillow: size, mode, bit depth, DPI, ICC profile, alpha, print size)
    PDF          (pypdf: pages, page boxes and bleed, fonts embedded, output intent;
                  uses pdffonts if available)
    STL / OBJ    (pure Python: bounding box, triangle count, open edges)

Only reads files; never modifies them. Missing tools are reported, not fatal.
"""
import json
import os
import shutil
import struct
import subprocess
import sys

VIDEO_AUDIO = {".mp4", ".mov", ".mxf", ".mkv", ".avi", ".m4v", ".webm", ".mts",
               ".m2ts", ".wav", ".mp3", ".aac", ".m4a", ".flac", ".aif", ".aiff",
               ".ogg", ".opus", ".braw", ".r3d", ".gif"}
IMAGES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".bmp", ".psd",
          ".heic", ".avif", ".exr", ".dpx"}
MM_PER_PT = 25.4 / 72


def section(title):
    print(f"\n== {title}")


def run(cmd, timeout=600):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, "", str(e)


# ---------------------------------------------------------------- video/audio
def fps(rate):
    try:
        n, d = rate.split("/")
        return round(int(n) / int(d), 3) if int(d) else None
    except (ValueError, AttributeError):
        return None


def inspect_av(path, loudness):
    if not shutil.which("ffprobe"):
        print("ffprobe not available: ask the user for MediaInfo output instead.")
        return
    code, out, err = run(["ffprobe", "-v", "error", "-print_format", "json",
                          "-show_format", "-show_streams", path])
    if code:
        print("ffprobe failed:", err.strip()[:300])
        return
    data = json.loads(out)
    fmt = data.get("format", {})
    dur = float(fmt.get("duration", 0) or 0)
    br = int(fmt.get("bit_rate", 0) or 0)
    print(f"container: {fmt.get('format_long_name')} | duration: {dur:.2f} s"
          f" | overall bitrate: {br/1e6:.2f} Mb/s")
    for s in data.get("streams", []):
        t = s.get("codec_type")
        if t == "video":
            r_fps, avg_fps = fps(s.get("r_frame_rate")), fps(s.get("avg_frame_rate"))
            vfr = r_fps and avg_fps and abs(r_fps - avg_fps) > 0.01
            print(f"video: {s.get('codec_name')} ({s.get('profile')}) "
                  f"{s.get('width')}x{s.get('height')} | fps: {avg_fps}"
                  f"{'  <-- possible variable frame rate (r=' + str(r_fps) + ')' if vfr else ''}")
            print(f"  pixel format: {s.get('pix_fmt')} | bits: "
                  f"{s.get('bits_per_raw_sample', '?')} | field order: {s.get('field_order', '?')}")
            print(f"  color: range={s.get('color_range', '?')} primaries={s.get('color_primaries', '?')}"
                  f" transfer={s.get('color_transfer', '?')} matrix={s.get('color_space', '?')}")
            sar = s.get("sample_aspect_ratio")
            if sar and sar not in ("1:1", "0:1"):
                print(f"  non-square pixels: SAR {sar}, DAR {s.get('display_aspect_ratio')}")
            rot = [sd.get("rotation") for sd in s.get("side_data_list", []) if "rotation" in sd]
            if rot:
                print(f"  rotation metadata: {rot[0]} degrees")
            if s.get("tags", {}).get("timecode"):
                print(f"  timecode: {s['tags']['timecode']}")
        elif t == "audio":
            print(f"audio: {s.get('codec_name')} | {s.get('sample_rate')} Hz | "
                  f"{s.get('channels')} ch ({s.get('channel_layout', '?')}) | "
                  f"bits: {s.get('bits_per_raw_sample') or s.get('bits_per_sample') or '?'}"
                  f" | bitrate: {int(s.get('bit_rate', 0) or 0)/1000:.0f} kb/s")
        elif t:
            print(f"{t}: {s.get('codec_name')}")
    if loudness:
        has_audio = any(s.get("codec_type") == "audio" for s in data.get("streams", []))
        if not has_audio:
            print("loudness: no audio stream")
        elif not shutil.which("ffmpeg"):
            print("loudness: ffmpeg not available")
        else:
            code, out, err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path,
                                  "-map", "0:a:0", "-af", "ebur128=peak=true",
                                  "-f", "null", "-"], timeout=1800)
            summary = err[err.rfind("Summary:"):] if "Summary:" in err else ""
            vals = {}
            for line in summary.splitlines():
                line = line.strip()
                for key in ("I:", "LRA:", "Peak:"):
                    if line.startswith(key):
                        vals[key] = line.split(":", 1)[1].strip()
            print(f"loudness: integrated {vals.get('I:', '?')} | true peak "
                  f"{vals.get('Peak:', '?')} | loudness range {vals.get('LRA:', '?')}")


# ---------------------------------------------------------------------- image
def inspect_image(path):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow not available.")
        return
    try:
        im = Image.open(path)
    except Exception as e:  # noqa: BLE001
        print(f"cannot open with Pillow ({e}); try ffprobe or ask for the app's info panel.")
        return
    w, h = im.size
    print(f"format: {im.format} | size: {w}x{h} px ({w*h/1e6:.1f} MP) | mode: {im.mode}")
    bits = {"1": 1, "L": 8, "P": 8, "RGB": 8, "RGBA": 8, "CMYK": 8, "LA": 8,
            "I;16": 16, "I;16B": 16, "I": 32, "F": 32}.get(im.mode)
    if im.info.get("bits"):
        bits = im.info["bits"]
    print(f"bits per channel: {bits or '?'} | alpha: {'yes' if 'A' in im.mode or 'transparency' in im.info else 'no'}"
          f" | frames: {getattr(im, 'n_frames', 1)}")
    dpi = im.info.get("dpi")
    if dpi and dpi[0]:
        x = float(dpi[0])
        print(f"dpi tag: {x:.0f} -> print size at that dpi: {w/x*25.4:.0f} x {h/x*25.4:.0f} mm")
    else:
        print("dpi tag: none (only matters for print; pixels decide quality)")
    for target in (300, 150):
        print(f"  at {target} ppi this prints at most {w/target*25.4:.0f} x {h/target*25.4:.0f} mm")
    icc = im.info.get("icc_profile")
    if icc:
        desc = "embedded (name unreadable)"
        try:
            from PIL import ImageCms
            import io
            prof = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            desc = ImageCms.getProfileDescription(prof).strip()
        except Exception:  # noqa: BLE001
            pass
        print(f"ICC profile: {desc}")
    else:
        print("ICC profile: none (apps will usually assume sRGB)")


# ------------------------------------------------------------------------ PDF
def inspect_pdf(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        PdfReader = None
    if PdfReader:
        try:
            r = PdfReader(path)
        except Exception as e:  # noqa: BLE001
            print("pypdf could not read it:", e)
            r = None
        if r:
            print(f"pages: {len(r.pages)} | PDF version: {r.pdf_header}")
            root = r.trailer["/Root"]
            intents = root.get("/OutputIntents")
            if intents:
                for oi in intents:
                    oi = oi.get_object()
                    print(f"output intent: {oi.get('/S')} {oi.get('/OutputConditionIdentifier', '')}"
                          f" {oi.get('/Info', '')}")
            else:
                print("output intent: none (not a PDF/X file)")
            seen = set()
            for i, p in enumerate(r.pages[:50], 1):
                boxes = {}
                for name in ("/MediaBox", "/TrimBox", "/BleedBox"):
                    b = p.get(name)
                    if b is not None:
                        boxes[name] = [float(v) for v in b]
                key = json.dumps(boxes, sort_keys=True)
                if key in seen:
                    continue
                seen.add(key)
                mb = boxes.get("/MediaBox")
                tb = boxes.get("/TrimBox")
                bb = boxes.get("/BleedBox")
                size = lambda b: f"{(b[2]-b[0])*MM_PER_PT:.1f} x {(b[3]-b[1])*MM_PER_PT:.1f} mm"
                line = f"page {i}: media {size(mb)}" if mb else f"page {i}:"
                if tb:
                    line += f" | trim {size(tb)}"
                    ref = bb or mb
                    if ref:
                        bleed = min(tb[0]-ref[0], tb[1]-ref[1], ref[2]-tb[2], ref[3]-tb[3]) * MM_PER_PT
                        line += f" | bleed ~{bleed:.1f} mm"
                else:
                    line += " | no TrimBox (bleed cannot be measured; maybe exported without bleed)"
                print(line)
            if len(r.pages) > 50:
                print("(page boxes checked on the first 50 pages)")
    if shutil.which("pdffonts"):
        code, out, err = run(["pdffonts", path])
        lines = out.strip().splitlines()[2:]
        not_emb = [l for l in lines if len(l.split()) > 4 and l.split()[-5] == "no"]
        print(f"fonts: {len(lines)} found, {len(not_emb)} NOT embedded")
        for l in not_emb[:10]:
            print("  not embedded:", l.split()[0])
    else:
        print("fonts: pdffonts not available; check in Acrobat > Document Properties > Fonts")
    if shutil.which("pdfimages"):
        code, out, err = run(["pdfimages", "-list", path])
        rows = out.strip().splitlines()[2:]
        low, colors = [], {}
        for l in rows:
            c = l.split()
            if len(c) >= 14:
                try:
                    ppi = min(int(c[12]), int(c[13]))
                except ValueError:
                    continue
                colors[c[5]] = colors.get(c[5], 0) + 1
                if ppi < 300:
                    low.append((c[0], ppi, c[3], c[4]))
        print(f"images: {len(rows)} | color spaces: {colors or 'none'}")
        for page, ppi, w, h in low[:10]:
            print(f"  page {page}: image {w}x{h} px at ~{ppi} ppi effective (below 300)")
    print("note: ink coverage and overprint need a real preflight (Acrobat Preflight / Output Preview).")


# ----------------------------------------------------------------------- mesh
def read_stl(path):
    with open(path, "rb") as f:
        data = f.read()
    tris = []
    if len(data) >= 84:
        n = struct.unpack("<I", data[80:84])[0]
        if 84 + n * 50 == len(data):
            for i in range(n):
                o = 84 + i * 50 + 12
                v = struct.unpack("<9f", data[o:o+36])
                tris.append((v[0:3], v[3:6], v[6:9]))
            return tris
    verts = []
    for line in data.decode("utf-8", "ignore").splitlines():
        p = line.split()
        if p[:1] == ["vertex"]:
            verts.append(tuple(float(x) for x in p[1:4]))
            if len(verts) == 3:
                tris.append(tuple(verts))
                verts = []
    return tris


def read_obj(path):
    vs, tris = [], []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            p = line.split()
            if not p:
                continue
            if p[0] == "v":
                vs.append(tuple(float(x) for x in p[1:4]))
            elif p[0] == "f":
                idx = [int(x.split("/")[0]) for x in p[1:]]
                idx = [i - 1 if i > 0 else len(vs) + i for i in idx]
                for k in range(1, len(idx) - 1):
                    tris.append((vs[idx[0]], vs[idx[k]], vs[idx[k+1]]))
    return tris


def inspect_mesh(path, ext):
    tris = read_stl(path) if ext == ".stl" else read_obj(path)
    if not tris:
        print("no triangles read")
        return
    xs = [v[0] for t in tris for v in t]
    ys = [v[1] for t in tris for v in t]
    zs = [v[2] for t in tris for v in t]
    dx, dy, dz = max(xs)-min(xs), max(ys)-min(ys), max(zs)-min(zs)
    print(f"triangles: {len(tris)}")
    print(f"bounding box (file units): {dx:.4g} x {dy:.4g} x {dz:.4g}")
    print(f"  read as mm: {dx:.1f} x {dy:.1f} x {dz:.1f} mm | if the units were meters: "
          f"{dx*1000:.1f} x {dy*1000:.1f} x {dz*1000:.1f} mm | inches: {dx*25.4:.1f} x {dy*25.4:.1f} x {dz*25.4:.1f} mm")
    edges = {}
    rnd = lambda v: tuple(round(c, 5) for c in v)
    for t in tris:
        a, b, c = rnd(t[0]), rnd(t[1]), rnd(t[2])
        for e in ((a, b), (b, c), (c, a)):
            k = tuple(sorted(e))
            edges[k] = edges.get(k, 0) + 1
    open_e = sum(1 for n in edges.values() if n == 1)
    nonman = sum(1 for n in edges.values() if n > 2)
    print(f"open edges: {open_e} | non-manifold edges (>2 faces): {nonman}"
          f"{'  -> mesh looks watertight' if not open_e and not nonman else '  -> needs repair before printing'}")


# ----------------------------------------------------------------------- main
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    loudness = "--loudness" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(1)
    for path in args:
        section(os.path.basename(path))
        if not os.path.isfile(path):
            print("not found")
            continue
        print(f"size on disk: {os.path.getsize(path)/1e6:.2f} MB")
        ext = os.path.splitext(path)[1].lower()
        if ext == ".pdf":
            inspect_pdf(path)
        elif ext in (".stl", ".obj"):
            inspect_mesh(path, ext)
        elif ext in IMAGES:
            inspect_image(path)
        elif ext in VIDEO_AUDIO:
            inspect_av(path, loudness)
        else:
            print("unknown type: trying ffprobe")
            inspect_av(path, loudness)


if __name__ == "__main__":
    main()
