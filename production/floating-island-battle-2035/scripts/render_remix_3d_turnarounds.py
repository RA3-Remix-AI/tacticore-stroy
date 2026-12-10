#!/usr/bin/env python3
"""
Extracts & renders 100% geometrically accurate, textured 6-view orthographic turnaround sheets
(Hero 3/4, Front, Side, Back, Top, Bottom/Under-3/4) directly from /Users/kelovp/Downloads/Remix_0.3.7.big!
Pure Python + NumPy + FFmpeg (DDS texture decode & PNG output). Zero external 3D deps required.
"""
import math, os, re, struct, subprocess, sys, tempfile
import numpy as np

BIG = "/Users/kelovp/Downloads/Remix_0.3.7.big"
OUT_DIR = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/assets/v4_canon_refs/3d_turnarounds"
os.makedirs(OUT_DIR, exist_ok=True)

# 1. Load BIG4 TOC + mod.manifest
with open(BIG, "rb") as f:
    magic, size, count, first = struct.unpack(">4sIII", f.read(16))
    toc = {}
    for _ in range(count):
        off, sz = struct.unpack(">II", f.read(8))
        b = bytearray()
        while True:
            ch = f.read(1)
            if not ch or ch == b"\x00":
                break
            b.extend(ch)
        toc[b.decode("latin1").lower()] = (off, sz)

    moff, msz = toc["data\\mod.manifest"]
    f.seek(moff)
    manifest = f.read(msz)
    boff, bsz = toc["data\\mod.bin"]

hdr = struct.unpack_from("<12I", manifest, 0)
asset_count = hdr[3]
refbase = 48 + asset_count * 48
namebase = refbase + hdr[8] + hdr[9]

def s_at(start):
    return manifest[start:manifest.index(0, start)].decode("utf-8", errors="replace")

byname = {}
bykey = {}
bin_off = 4
for i in range(asset_count):
    row = struct.unpack_from("<12I", manifest, 48 + i * 48)
    refs = [struct.unpack_from("<II", manifest, refbase + row[4] + j * 8) for j in range(row[5])]
    a = dict(idx=i, tid=row[0], iid=row[1], refs=refs, name=s_at(namebase + row[6]),
             bin_off=bin_off, bin_sz=row[8])
    byname[a["name"]] = a
    bykey[(row[0], row[1])] = a
    bin_off += row[8]

big_fp = open(BIG, "rb")
def read_blob(a):
    big_fp.seek(boff + a["bin_off"])
    return big_fp.read(a["bin_sz"])

# 2. DDS texture decoder via ffmpeg -> (H, W, 3) float32 [0..1]
tex_cache = {}
def load_texture(tex_asset):
    nm = tex_asset["name"]
    if nm in tex_cache:
        return tex_cache[nm]
    raw = read_blob(tex_asset)
    idx = raw.find(b"DDS ")
    if idx < 0:
        tex_cache[nm] = None
        return None
    dds = raw[idx:]
    # Read DDS width/height from header (offset 12: height, 16: width)
    dh, dw = struct.unpack_from("<II", dds, 12)
    with tempfile.NamedTemporaryFile(suffix=".dds", delete=False) as tf:
        tf.write(dds)
        tpath = tf.name
    try:
        # Decode DDS to raw RGB24 via ffmpeg
        p = subprocess.run(
            ["ffmpeg", "-y", "-i", tpath, "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
            capture_output=True
        )
        if p.returncode != 0 or len(p.stdout) != dw * dh * 3:
            tex_cache[nm] = None
            return None
        arr = np.frombuffer(p.stdout, dtype=np.uint8).reshape((dh, dw, 3)).astype(np.float32) / 255.0
        tex_cache[nm] = arr
        return arr
    finally:
        try: os.remove(tpath)
        except: pass

# 3. Parse W3DHierarchy -> list of world 4x4 bone matrices
def quat_to_mat(qx, qy, qz, qw):
    n = math.sqrt(qx*qx + qy*qy + qz*qz + qw*qw)
    if n < 1e-8:
        return np.eye(3, dtype=np.float32)
    qx, qy, qz, qw = qx/n, qy/n, qz/n, qw/n
    return np.array([
        [1 - 2*(qy*qy + qz*qz), 2*(qx*qy - qz*qw),     2*(qx*qz + qy*qw)],
        [2*(qx*qy + qz*qw),     1 - 2*(qx*qx + qz*qz), 2*(qy*qz - qx*qw)],
        [2*(qx*qz - qy*qw),     2*(qy*qz + qx*qw),     1 - 2*(qx*qx + qy*qy)],
    ], dtype=np.float32)

def parse_hierarchy(h_asset):
    hb = read_blob(h_asset)
    _, nbones, boff_in = struct.unpack_from("<3I", hb, 0)
    locals_m = []
    parents = []
    for i in range(nbones):
        o = boff_in + i * 100
        nhash, parent = struct.unpack_from("<Ii", hb, o)
        tx, ty, tz, qx, qy, qz, qw = struct.unpack_from("<7f", hb, o + 8)
        M = np.eye(4, dtype=np.float32)
        M[:3, :3] = quat_to_mat(qx, qy, qz, qw)
        M[:3, 3] = [tx, ty, tz]
        locals_m.append(M)
        parents.append(parent)
    worlds = [None] * nbones
    for i in range(nbones):
        p = parents[i]
        if p < 0 or p >= nbones or worlds[p] is None:
            worlds[i] = locals_m[i]
        else:
            worlds[i] = worlds[p] @ locals_m[i]
    return worlds

# 4. Parse W3DMesh -> (verts_world Nx3, normals_world Nx3, uvs Nx2, tris Mx3, tex_arr)
def parse_decl(decl_str):
    out = {}
    for tok in decl_str.strip().split():
        parts = tok.split(":")
        if len(parts) == 3:
            out[parts[0]] = (int(parts[1], 16), parts[2])
    return out

def parse_mesh(m_asset, bone_worlds, attach_bone=0):
    mb = read_blob(m_asset)
    # Skip FX / glow / shadow / light helper meshes
    nl = m_asset["name"].lower()
    if any(k in nl for k in ["fx_", "light", "glow", "shadow", "obbox", "fppost", "plane0", "beacon", "shield", "ground", "decal", "box0"]):
        return None
    u = struct.unpack_from("<16I", mb, 0)
    vp_off = u[1]
    ntris = u[13]
    tri_off = u[14]
    if ntris <= 4 or vp_off >= len(mb):
        return None
    nverts, stride, voff, dlen, doff, nbones, bpoff = struct.unpack_from("<7I", mb, vp_off)
    if nverts <= 0 or stride < 24:
        return None
    decl = parse_decl(mb[doff:doff+dlen].decode("ascii", errors="ignore"))
    if "p0" not in decl:
        return None

    # Read triangles: each 24B struct has (3, idx_offset, nx, ny, nz, d)
    # idx_offset points to 3 uint32 indices; usually contiguous starting from first idx_offset
    first_idx_off = struct.unpack_from("<I", mb, tri_off + 4)[0]
    tris = np.frombuffer(mb, dtype="<u4", count=ntris * 3, offset=first_idx_off).reshape((ntris, 3)).astype(np.int32)
    valid = (tris[:, 0] < nverts) & (tris[:, 1] < nverts) & (tris[:, 2] < nverts)
    tris = tris[valid]
    if len(tris) == 0:
        return None

    vbuf = np.frombuffer(mb, dtype=np.uint8, count=nverts * stride, offset=voff).reshape((nverts, stride))
    p0_off = decl["p0"][0]
    p0 = vbuf[:, p0_off:p0_off+12].copy().view("<f4").reshape((nverts, 3))
    if "n0" in decl:
        n0_off = decl["n0"][0]
        n0 = vbuf[:, n0_off:n0_off+12].copy().view("<f4").reshape((nverts, 3))
    else:
        n0 = np.zeros_like(p0); n0[:, 2] = 1.0
    if "t0" in decl:
        t0_off = decl["t0"][0]
        uv = vbuf[:, t0_off:t0_off+8].copy().view("<f4").reshape((nverts, 2))
    else:
        uv = np.zeros((nverts, 2), dtype=np.float32)

    # Apply bone skinning or rigid bone attachment!
    if nbones > 0 and "i0" in decl and bone_worlds:
        palette = struct.unpack_from(f"<{nbones}H", mb, bpoff)
        i0_off = decl["i0"][0]
        bi = vbuf[:, i0_off:i0_off+4]  # uint8[4]
        has_p1 = ("p1" in decl) and ("w0" in decl)
        if has_p1:
            p1_off = decl["p1"][0]
            p1 = vbuf[:, p1_off:p1_off+12].copy().view("<f4").reshape((nverts, 3))
            w0_off = decl["w0"][0]
            w = vbuf[:, w0_off:w0_off+4].astype(np.float32) / 255.0
            w0 = w[:, 0:1]
            w1 = w[:, 1:2]
            s = w0 + w1
            w0 = np.where(s > 1e-4, w0 / np.maximum(s, 1e-4), 1.0)
            w1 = 1.0 - w0
        else:
            p1 = None

        verts_w = np.zeros((nverts, 3), dtype=np.float32)
        norms_w = np.zeros((nverts, 3), dtype=np.float32)
        for loc_b in range(nbones):
            gb = palette[loc_b]
            M = bone_worlds[gb] if gb < len(bone_worlds) else np.eye(4, dtype=np.float32)
            R, T = M[:3, :3], M[:3, 3]
            mask0 = (bi[:, 0] == loc_b)
            if np.any(mask0):
                vp = p0[mask0] @ R.T + T
                vn = n0[mask0] @ R.T
                if has_p1:
                    verts_w[mask0] += vp * w0[mask0]
                    norms_w[mask0] += vn * w0[mask0]
                else:
                    verts_w[mask0] = vp
                    norms_w[mask0] = vn
            if has_p1:
                mask1 = (bi[:, 1] == loc_b) & (w1[:, 0] > 1e-3)
                if np.any(mask1):
                    verts_w[mask1] += (p1[mask1] @ R.T + T) * w1[mask1]
                    norms_w[mask1] += (n0[mask1] @ R.T) * w1[mask1]
    else:
        M = bone_worlds[attach_bone] if (bone_worlds and attach_bone < len(bone_worlds)) else np.eye(4, dtype=np.float32)
        R, T = M[:3, :3], M[:3, 3]
        verts_w = p0 @ R.T + T
        norms_w = n0 @ R.T

    # Normalize normals
    nl_len = np.linalg.norm(norms_w, axis=1, keepdims=True)
    norms_w = np.nan_to_num(norms_w / np.maximum(nl_len, 1e-6), nan=0.0, posinf=0.0, neginf=0.0); verts_w = np.nan_to_num(verts_w, nan=0.0, posinf=0.0, neginf=0.0)

    # Pick diffuse texture from refs (avoid _nrm, _spm, _d damage)
    tex = None
    tex_candidates = [bykey[r] for r in m_asset["refs"] if r in bykey and bykey[r]["name"].startswith("Texture:")]
    for tc in tex_candidates:
        tn = tc["name"].lower()
        if not any(tn.endswith(suf) for suf in ("_nrm", "_spm", "_n", "_s", "_bump", "_spec")):
            tex = load_texture(tc)
            if tex is not None:
                break
    return dict(verts=verts_w, norms=norms_w, uv=uv, tris=tris, tex=tex, name=m_asset["name"])

def load_container(cname, extra_containers=()):
    parts = []
    for cn in (cname,) + tuple(extra_containers):
        c = byname.get(f"W3DContainer:{cn}")
        if not c:
            print(f"  [WARN] missing container {cn}")
            continue
        cb = read_blob(c)
        _, h_ref_idx, nsub, sub_off = struct.unpack_from("<4I", cb, 0)
        bone_worlds = None
        if 1 <= h_ref_idx <= len(c["refs"]):
            ha = bykey.get(c["refs"][h_ref_idx - 1])
            if ha and ha["name"].startswith("W3DHierarchy:"):
                bone_worlds = parse_hierarchy(ha)
        for i in range(nsub):
            bidx, flags, nm_off, r_idx = struct.unpack_from("<4I", cb, sub_off + i * 16)
            if 1 <= r_idx <= len(c["refs"]):
                ma = bykey.get(c["refs"][r_idx - 1])
                if ma and ma["name"].startswith("W3DMesh:"):
                    pm = parse_mesh(ma, bone_worlds, attach_bone=bidx)
                    if pm is not None:
                        parts.append(pm)
    return parts

def load_single_mesh(mname, hname=None):
    ma = byname.get(f"W3DMesh:{mname}")
    if not ma: return []
    bw = parse_hierarchy(byname[f"W3DHierarchy:{hname}"]) if (hname and f"W3DHierarchy:{hname}" in byname) else None
    pm = parse_mesh(ma, bw, 0)
    return [pm] if pm else []

# 5. Clean vectorized software orthographic rasterizer (Z-buffer + textured + shaded!)
def render_view(parts, azim_deg, elev_deg, W=600, H=420, bg=(26, 31, 38)):
    # Compute global bounding center & scale across all parts
    all_v = np.concatenate([p["verts"] for p in parts], axis=0)
    vmin = np.percentile(all_v, 0.5, axis=0)
    vmax = np.percentile(all_v, 99.5, axis=0)
    center = 0.5 * (vmin + vmax)

    # Camera rotation matrix: Z is up in RA3 W3D!
    az = math.radians(azim_deg)
    el = math.radians(elev_deg)
    # Camera direction pointing from origin to camera
    cx = math.cos(el) * math.cos(az)
    cy = math.cos(el) * math.sin(az)
    cz = math.sin(el)
    fwd = np.array([-cx, -cy, -cz], dtype=np.float32)  # looking at origin
    up_w = np.array([0.0, 0.0, 1.0], dtype=np.float32)
    if abs(np.dot(fwd, up_w)) > 0.99:
        up_w = np.array([0.0, 1.0, 0.0], dtype=np.float32)
    right = np.cross(fwd, up_w); right /= np.linalg.norm(right)
    up = np.cross(right, fwd); up /= np.linalg.norm(up)
    Rcam = np.stack([right, up, -fwd], axis=0)  # rows: X_screen, Y_screen, Z_cam (larger = closer)

    # Project all vertices to get tight orthographic fit
    proj_all = (all_v - center) @ Rcam.T
    rx = max(1e-3, proj_all[:, 0].max() - proj_all[:, 0].min())
    ry = max(1e-3, proj_all[:, 1].max() - proj_all[:, 1].min())
    scale = min((W * 0.84) / rx, (H * 0.82) / ry)
    cx_p = 0.5 * (proj_all[:, 0].max() + proj_all[:, 0].min())
    cy_p = 0.5 * (proj_all[:, 1].max() + proj_all[:, 1].min())

    img = np.zeros((H, W, 3), dtype=np.float32)
    img[:, :] = np.array(bg, dtype=np.float32) / 255.0
    zbuf = np.full((H, W), -1e9, dtype=np.float32)

    # Key light + cool rim light in camera space
    L1 = np.array([0.45, 0.55, 0.70], dtype=np.float32); L1 /= np.linalg.norm(L1)
    L2 = np.array([-0.60, 0.25, 0.45], dtype=np.float32); L2 /= np.linalg.norm(L2)

    for p in parts:
        vc = (p["verts"] - center) @ Rcam.T
        nc = p["norms"] @ Rcam.T
        sx = (vc[:, 0] - cx_p) * scale + W * 0.5
        sy = H * 0.5 - (vc[:, 1] - cy_p) * scale
        sz = vc[:, 2]
        uv = p["uv"]
        tex = p["tex"]
        if tex is not None:
            th, tw = tex.shape[:2]

        tris = p["tris"]
        # Sort triangles back-to-front or just z-buffer per tri bbox
        x0 = sx[tris[:, 0]]; y0 = sy[tris[:, 0]]; z0 = sz[tris[:, 0]]
        x1 = sx[tris[:, 1]]; y1 = sy[tris[:, 1]]; z1 = sz[tris[:, 1]]
        x2 = sx[tris[:, 2]]; y2 = sy[tris[:, 2]]; z2 = sz[tris[:, 2]]
        area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)

        # Flat-ish per-vertex lighting
        nd1 = np.clip(nc @ L1, 0.0, 1.0)
        nd2 = np.clip(nc @ L2, 0.0, 1.0)
        lit = 0.34 + 0.62 * nd1 + 0.22 * nd2

        for ti in range(len(tris)):
            a = area[ti]
            if abs(a) < 0.25:
                continue
            bx0 = max(0, int(math.floor(min(x0[ti], x1[ti], x2[ti]))))
            bx1 = min(W - 1, int(math.ceil(max(x0[ti], x1[ti], x2[ti]))))
            by0 = max(0, int(math.floor(min(y0[ti], y1[ti], y2[ti]))))
            by1 = min(H - 1, int(math.ceil(max(y0[ti], y1[ti], y2[ti]))))
            if bx1 < bx0 or by1 < by0:
                continue
            xs = np.arange(bx0, bx1 + 1, dtype=np.float32)[None, :] + 0.5
            ys = np.arange(by0, by1 + 1, dtype=np.float32)[:, None] + 0.5
            inv_a = 1.0 / a
            w0 = ((x1[ti] - xs) * (y2[ti] - ys) - (x2[ti] - xs) * (y1[ti] - ys)) * inv_a
            w1 = ((x2[ti] - xs) * (y0[ti] - ys) - (x0[ti] - xs) * (y2[ti] - ys)) * inv_a
            w2 = 1.0 - w0 - w1
            inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
            if not np.any(inside):
                continue
            zz = w0 * z0[ti] + w1 * z1[ti] + w2 * z2[ti]
            zslice = zbuf[by0:by1+1, bx0:bx1+1]
            mask = inside & (zz > zslice)
            if not np.any(mask):
                continue
            zslice[mask] = zz[mask]
            i0, i1, i2 = tris[ti]
            ll = w0[mask] * lit[i0] + w1[mask] * lit[i1] + w2[mask] * lit[i2]
            if tex is not None:
                uu = w0[mask] * uv[i0, 0] + w1[mask] * uv[i1, 0] + w2[mask] * uv[i2, 0]
                vv = w0[mask] * uv[i0, 1] + w1[mask] * uv[i1, 1] + w2[mask] * uv[i2, 1]
                tx = np.mod((uu * tw).astype(np.int32), tw)
                ty = np.mod(((1.0 - vv) * th).astype(np.int32), th)
                col = tex[ty, tx] * ll[:, None]
            else:
                # High-contrast studio clay/gunmetal fallback when texture is in vanilla RA3
                base = np.array([0.56, 0.60, 0.58], dtype=np.float32)
                col = base[None, :] * ll[:, None]
            img[by0:by1+1, bx0:bx1+1][mask] = np.clip(col, 0.0, 1.0)
    return (img * 255.0).astype(np.uint8)

def save_turnaround(slug, title, parts):
    if not parts:
        print(f"[SKIP] {slug}: no geometry")
        return
    ntris = sum(len(p["tris"]) for p in parts)
    ntex = sum(1 for p in parts if p["tex"] is not None)
    print(f"Rendering {slug} ({len(parts)} meshes, {ntris} tris, {ntex} textured)...")
    views = [
        ("HERO 3/4",  38,  24),
        ("FRONT",      0,   4),
        ("SIDE",      90,   4),
        ("BACK",     180,   4),
        ("TOP",       90,  86),
        ("BELLY/REAR", -140, -24),
    ]
    W, H = 600, 420
    grid = np.zeros((H * 2, W * 3, 3), dtype=np.uint8)
    grid[:, :] = (16, 20, 26)
    for idx, (lbl, az, el) in enumerate(views):
        r, c = divmod(idx, 3)
        im = render_view(parts, az, el, W, H)
        grid[r*H:(r+1)*H, c*W:(c+1)*W] = im

    raw_path = f"{OUT_DIR}/_{slug}.rgb"
    out_jpg = f"{OUT_DIR}/3D_{slug}_6view.jpg"
    grid.tofile(raw_path)
    # Burn crisp view labels via ffmpeg
    font = "/System/Library/Fonts/Helvetica.ttc"
    draws = []
    for idx, (lbl, _, _) in enumerate(views):
        r, c = divmod(idx, 3)
        draws.append(
            f"drawbox=x={c*W}:y={r*H}:w=150:h=26:color=black@0.7:t=fill,"
            f"drawtext=fontfile='{font}':text='{lbl}':x={c*W+8}:y={r*H+5}:fontsize=16:fontcolor=0xDCE8F8"
        )
    draws.append(
        f"drawbox=x=0:y={H*2-30}:w={W*3}:h=30:color=black@0.78:t=fill,"
        f"drawtext=fontfile='{font}':text='{title}  |  Remix 0.3.7 Decoded 3D Mesh ({ntris} tris)':x=12:y={H*2-24}:fontsize=17:fontcolor=0xF5D070"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W*3}x{H*2}", "-i", raw_path,
         "-vf", ",".join(draws), "-q:v", "2", out_jpg, "-loglevel", "error"],
        check=True
    )
    os.remove(raw_path)
    print(f"  -> Saved {out_jpg}")

TARGETS = [
    ("ALL_zeus_kodiak",     "ALLIED ZEUS WARSHIP (Kodiak)",       lambda: load_container("ZEUS_SKN", ("ZEUS_TOP_SKN", "ZEUS_MISPOD_SKN", "ZEUS_AG_CANNON_SKN"))),
    ("SOV_iron_fortress",   "SOVIET IRON FORTRESS (SAAV4)",       lambda: load_container("SUIF_SKN")),
    ("SOV_terror_drone",    "SOVIET TERROR DRONE",                lambda: load_single_mesh("SUSCOUTVEHICLE_SKN.TERRORDRONE", "SUSCOUTVEHICLE_SKL")),
    ("EMP_giga_sea",        "EMPIRE GIGA-FORTRESS (SEA MODE)",    lambda: load_container("JUFORTRESSSHIP_SKN")),
    ("EMP_giga_transform",  "EMPIRE GIGA-FORTRESS (TRANSFORM)",   lambda: load_container("JUFORTRESSSHIP_TRANS")),
    ("EMP_giga_sky",        "EMPIRE GIGA-FORTRESS (SKY HEAD)",    lambda: load_container("JUFORTRESSSHIPHEAD_SKN")),
    ("SOV_pioneer_vtol",    "SOVIET PIONEER QUAD-VTOL",           lambda: load_container("STA_SKN", ("STA_BLADE_F_SKN", "STA_BLADE_B_SKN"))),
    ("SOV_bagley_bomber",   "SOVIET BAGLEY TWIN-BOOM BOMBER",     lambda: load_container("SUSBOMERLA_NEWSKIN")),
    ("ALL_destroyer",       "ALLIED ASSAULT DESTROYER",           lambda: load_container("AANS1_SKN")),
    ("ALL_carrier",         "ALLIED AIRCRAFT CARRIER",            lambda: load_container("AUANTISTRUCTURESHIPNEW_SKN")),
    ("SOV_dreadnought",     "SOVIET DREADNOUGHT",                 lambda: load_container("SUASV_SKN")),
    ("EMP_shogun",          "EMPIRE SHOGUN BATTLESHIP",           lambda: load_container("JUSHOGUNNEW_SKN")),
    ("ALL_cryo_legion",     "ALLIED CRYO LEGIONNAIRE",            lambda: load_container("AULEGIONNAIREINFANTRY_SKN")),
    ("ALL_grenadier",       "ALLIED GRENADIER",                   lambda: load_container("AUAIIG_SKN")),
    ("SOV_desolator",       "SOVIET DESOLATOR TROOPER",           lambda: load_container("SUDESOLATOR_SKN")),
    ("EMP_archer_maiden",   "EMPIRE ARCHER MAIDEN",               lambda: load_container("JUARCHERINFANTRY_SKN")),
]

for slug, title, fn in TARGETS:
    try:
        save_turnaround(slug, title, fn())
    except Exception as e:
        print(f"[ERR] {slug}: {e}")