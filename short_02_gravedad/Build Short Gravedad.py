"""Short 02 (9:16): '¿Y si la gravedad en tu cuarto cayera a la mitad cada 10 s?'

Listo para ejecutar en GitHub Actions (CPU headless) con render_short_github.yml
o en Google Colab:
  - Reutiliza assets/toon_utils.py, assets/build_koi.py y assets/build_bedroom.py
  - Reutiliza helpers de pose/render de episodio_01/build_episode.py
  - Anade 4 objetos flotantes estilizados (libros, cubo, pelota) que suben
    junto a Koi cuando baja la gravedad y caen de golpe al final
  - Resolucion vertical 1080x1920 (9:16), 12 fps renderizados (403 frames, 33.51 s)
  - Modo preview = 1 fotograma clave por plano (10 PNG en frames_preview/)
  - Modo full    = reanudable (no borra PNG ya renderizados)

Uso:
  blender --background --python build_short_gravedad.py -- --mode preview --samples 2
  blender --background --python build_short_gravedad.py -- --mode full --samples 2
"""
import bpy
import math
import os
import sys
import time
import importlib.util
from mathutils import Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
ASSETS_DIR = os.path.join(PROJECT_DIR, "assets")
EP1_DIR = os.path.join(PROJECT_DIR, "episodio_01")
for d in (ASSETS_DIR, EP1_DIR):
    if d not in sys.path:
        sys.path.insert(0, d)

import toon_utils as tu
import build_koi
import build_bedroom


def _load_ep1_helpers():
    spec = importlib.util.spec_from_file_location(
        "ep1_helpers", os.path.join(EP1_DIR, "build_episode.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ep1 = _load_ep1_helpers()

argv = sys.argv
if "--" in argv:
    argv = argv[argv.index("--") + 1:]
else:
    argv = []


def get_arg(name, default=None):
    if name in argv:
        idx = argv.index(name)
        if idx + 1 < len(argv):
            return argv[idx + 1]
    return default


MODE = get_arg("--mode", "preview")
SAMPLES = int(get_arg("--samples", "2"))
OUT_DIR = os.path.join(SCRIPT_DIR, "frames_preview" if MODE == "preview" else "frames")
BLEND_PATH = os.path.join(SCRIPT_DIR, "short_02_gravedad.blend")
STATS_PATH = os.path.join(SCRIPT_DIR, "render_stats.txt")
os.makedirs(OUT_DIR, exist_ok=True)

if MODE != "full":
    for fn in os.listdir(OUT_DIR):
        if fn.lower().endswith(".png"):
            try:
                os.remove(os.path.join(OUT_DIR, fn))
            except OSError:
                pass

FPS_RENDER = 12
VOICE_SECONDS = 33.51  # short_02_gravedad_voz_y_sfx.wav
TOTAL_FRAMES = int(math.ceil(VOICE_SECONDS * FPS_RENDER))  # 403
RES_W, RES_H = 1080, 1920

KOI_BASE = Vector((-1.72, 1.56, 0.08))
EXPRS_KOI = ("normal", "feliz", "enojado", "sorprendido", "triste", "molesto")

# (shot_id, t_ini_s, t_fin_s, expr, cam_preset, label)
SHOTS = [
    (1,   0.00,  3.60, "sorprendido", "medium_vert",  "Gancho: gravedad 50%"),
    (2,   3.60,  8.60, "normal",      "wide_vert",    "Tierra: 9.8 m/s2"),
    (3,   8.60, 11.40, "sorprendido", "low_feet",     "Segundo 10: pies despegan"),
    (4,  11.40, 14.80, "sorprendido", "medium_float", "Flotando despacio"),
    (5,  14.80, 18.20, "sorprendido", "wide_float",   "Segundo 20: objetos suben"),
    (6,  18.20, 20.80, "sorprendido", "high_tilt",    "Subiendo hacia el techo"),
    (7,  20.80, 24.40, "sorprendido", "face_up",      "Segundo 30: no bajas"),
    (8,  24.40, 27.60, "enojado",     "medium_high",  "No empujes el techo"),
    (9,  27.60, 31.20, "sorprendido", "face_extreme", "Segundo 40: tension"),
    (10, 31.20, 33.51, "sorprendido", "slam_wide",    "Gravedad vuelve de golpe"),
]


def shot_at_frame(frame_idx):
    t = (frame_idx - 1) / FPS_RENDER
    for s in SHOTS:
        if s[1] <= t < s[2]:
            return s
    return SHOTS[-1]


def set_koi_expr(name):
    for n in EXPRS_KOI:
        col = bpy.data.collections.get(f"Expr_{n}")
        if col:
            hide = (n != name)
            col.hide_render = hide
            col.hide_viewport = hide


def build_floating_props():
    """Crea 4 props estilizados con contorno toon cerca de Koi."""
    col = tu.ensure_collection("FloatingProps")
    out_mat = tu.get_outline_material("FP_Outline", "#14152E")
    specs = [
        ("FP_BookRed",   "box",    Vector((-2.32, 1.38, 0.22)), (0.28, 0.20, 0.06), "#C92822"),
        ("FP_BookBlue",  "box",    Vector((-1.15, 1.48, 0.20)), (0.26, 0.19, 0.07), "#2E5EAA"),
        ("FP_LampBall",  "sphere", Vector((-1.05, 1.82, 0.26)), (0.14, 0.14, 0.14), "#F5BD38"),
        ("FP_CubeTeal",  "box",    Vector((-2.20, 1.86, 0.24)), (0.18, 0.18, 0.18), "#2EA89E"),
    ]
    props = []
    for name, kind, base_pos, sz, hex_col in specs:
        rgba = tu.srgb_to_linear(hex_col)
        mat = tu.make_toon_material(f"{name}_Mat", rgba)
        if kind == "box":
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=base_pos)
            obj = bpy.context.active_object
            obj.scale = sz
        else:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=sz[0], location=base_pos)
            obj = bpy.context.active_object
            tu.shade_smooth(obj)
        obj.name = name
        tu.move_to_collection(obj, col)
        tu.assign_toon_and_outline(obj, mat, thickness=0.010, outline_mat=out_mat)
        props.append((obj, base_pos))
    return props


def apply_neutral_pose(arm):
    ep1.reset_pose(arm)
    ep1.set_bone_world_rot(arm, "UpperArm.R", rx=-8, ry=14, rz=0)
    ep1.set_bone_world_rot(arm, "Forearm.R", rx=-16, ry=6, rz=0)
    ep1.set_bone_world_rot(arm, "UpperArm.L", rx=6, ry=-14, rz=0)
    ep1.set_bone_world_rot(arm, "Forearm.L", rx=-12, ry=0, rz=0)


def apply_float_pose(arm, t_sec, amount=1.0):
    sway = math.sin(t_sec * 1.9) * 14.0 * amount
    ep1.reset_pose(arm)
    ep1.set_bone_world_rot(arm, "UpperArm.R", rx=-38 * amount + sway, ry=28 * amount, rz=0)
    ep1.set_bone_world_rot(arm, "Forearm.R", rx=-22 * amount, ry=10 * amount, rz=0)
    ep1.set_bone_world_rot(arm, "UpperArm.L", rx=-30 * amount - sway, ry=-26 * amount, rz=0)
    ep1.set_bone_world_rot(arm, "Forearm.L", rx=-18 * amount, ry=-10 * amount, rz=0)
    ep1.set_bone_world_rot(arm, "Thigh.L", rx=18 * amount + sway * 0.5, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "Thigh.R", rx=-14 * amount - sway * 0.5, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "Head", rx=10 * amount, ry=0, rz=sway * 0.35)


def apply_slam_pose(arm):
    ep1.reset_pose(arm)
    ep1.set_bone_world_rot(arm, "Spine", rx=22, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "UpperArm.R", rx=-20, ry=42, rz=0)
    ep1.set_bone_world_rot(arm, "UpperArm.L", rx=-20, ry=-42, rz=0)
    ep1.set_bone_world_rot(arm, "Thigh.L", rx=-30, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "Thigh.R", rx=-30, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "Shin.L", rx=42, ry=0, rz=0)
    ep1.set_bone_world_rot(arm, "Shin.R", rx=42, ry=0, rz=0)


def apply_camera(cam, preset, koi_z, lt):
    kx, ky = KOI_BASE.x, KOI_BASE.y
    presets = {
        "medium_vert": (Vector((kx + 0.14, ky - 2.60, 1.24 + koi_z * 0.35)), Vector((kx, ky, 1.05 + koi_z * 0.6)), 32.0),
        "wide_vert": (Vector((kx + 0.55, ky - 3.30, 1.38)), Vector((kx, ky + 0.2, 1.00)), 26.0),
        "low_feet": (Vector((kx + 0.25, ky - 2.10, 0.42)), Vector((kx, ky, 0.55 + koi_z)), 30.0),
        "medium_float": (Vector((kx - 0.18, ky - 2.75, 1.35 + koi_z * 0.55)), Vector((kx, ky, 1.08 + koi_z)), 30.0),
        "wide_float": (Vector((kx + 0.62, ky - 3.45, 1.48 + koi_z * 0.4)), Vector((kx, ky + 0.1, 1.15 + koi_z * 0.85)), 25.0),
        "high_tilt": (Vector((kx + 0.10, ky - 2.65, 0.90)), Vector((kx, ky, 1.35 + koi_z)), 26.0),
        "face_up": (Vector((kx + 0.08, ky - 1.55, 1.28 + koi_z)), Vector((kx, ky, 1.38 + koi_z)), 42.0),
        "medium_high": (Vector((kx - 0.28, ky - 2.35, 1.65 + koi_z * 0.6)), Vector((kx, ky, 1.20 + koi_z)), 30.0),
        "face_extreme": (Vector((kx + 0.04, ky - 1.15, 1.42 + koi_z)), Vector((kx, ky, 1.40 + koi_z)), 50.0),
        "slam_wide": (Vector((kx + 0.40, ky - 3.10, 1.20)), Vector((kx, ky, 0.82)), 27.0),
    }
    pos, tgt, lens = presets[preset]
    drift = min(1.0, max(0.0, lt / 3.2))
    cam.location = pos.lerp(tgt, 0.04 * drift)
    cam.data.lens = lens
    cam.data.clip_start = 0.1
    cam.data.clip_end = 100.0
    tu.aim_at(cam, tgt)


def apply_frame_state(frame_idx, arm, props, cam):
    shot_id, t_ini, t_fin, expr, preset, _ = shot_at_frame(frame_idx)
    t = (frame_idx - 1) / FPS_RENDER
    lt = max(0.0, t - t_ini)
    dur = max(0.01, t_fin - t_ini)
    prog = min(1.0, lt / dur)

    set_koi_expr(expr)

    # Altura base de flotacion de Koi y de los 4 objetos
    koi_lift = 0.0
    prop_lift = 0.0
    koi_rot = (0.0, 0.0, 0.0)

    if shot_id == 1:
        koi_lift = 0.28 + 0.12 * math.sin(t * 2.2)
        prop_lift = 0.22
        apply_float_pose(arm, t, 0.7)
    elif shot_id == 2:
        koi_lift = 0.0
        prop_lift = 0.0
        apply_neutral_pose(arm)
    elif shot_id == 3:
        koi_lift = 0.28 * prog
        prop_lift = 0.08 * prog
        apply_float_pose(arm, t, 0.45 * prog)
    elif shot_id == 4:
        koi_lift = 0.28 + 0.36 * prog
        prop_lift = 0.18 + 0.24 * prog
        koi_rot = (math.radians(-6.0 * prog), math.radians(4.0 * prog), 0.0)
        apply_float_pose(arm, t, 0.85)
    elif shot_id == 5:
        koi_lift = 0.64 + 0.22 * prog
        prop_lift = 0.45 + 0.55 * prog
        koi_rot = (math.radians(-10.0), math.radians(6.0 * math.sin(t)), 0.0)
        apply_float_pose(arm, t, 1.0)
    elif shot_id == 6:
        koi_lift = 0.86 + 0.28 * prog
        prop_lift = 0.95 + 0.32 * prog
        koi_rot = (math.radians(-14.0), math.radians(8.0 * math.sin(t * 1.2)), math.radians(8.0 * prog))
        apply_float_pose(arm, t, 1.0)
    elif shot_id in (7, 8, 9):
        koi_lift = 1.12 + 0.05 * math.sin(t * 2.0)
        prop_lift = 1.15 + 0.06 * math.cos(t * 1.7)
        koi_rot = (math.radians(-12.0), math.radians(5.0 * math.sin(t)), math.radians(6.0))
        apply_float_pose(arm, t, 0.95)
    elif shot_id == 10:
        # Caida de golpe en los primeros 0.55 s del plano final
        drop = min(1.0, lt / 0.55)
        ease = drop * drop
        koi_lift = 1.12 * (1.0 - ease)
        prop_lift = 1.15 * (1.0 - ease)
        if drop >= 1.0:
            apply_slam_pose(arm)
        else:
            apply_float_pose(arm, t, 1.0 - 0.5 * drop)

    arm.location = KOI_BASE + Vector((0.0, 0.0, koi_lift))
    arm.rotation_euler = koi_rot

    for idx, (obj, base_pos) in enumerate(props):
        bob = 0.06 * math.sin(t * 2.1 + idx * 1.3) * (1.0 if prop_lift > 0.05 else 0.0)
        obj.location = base_pos + Vector((0.0, 0.0, prop_lift + bob))
        if prop_lift > 0.05:
            obj.rotation_euler = (
                0.35 * prop_lift + idx * 0.25,
                0.28 * prop_lift * math.sin(t + idx),
                0.42 * prop_lift,
            )
        else:
            obj.rotation_euler = (0.0, 0.0, 0.0)

    apply_camera(cam, preset, koi_lift, lt)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    build_bedroom.build_bedroom()
    arm = build_koi.build_koi(default_expr="normal")
    props = build_floating_props()

    cam_data = bpy.data.cameras.new("Short2Cam")
    cam = bpy.data.objects.new("Short2Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam

    ep1.setup_eevee(scene, width=RES_W, height=RES_H, samples=SAMPLES)
    scene.render.resolution_x = RES_W
    scene.render.resolution_y = RES_H
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS_RENDER
    scene.frame_start = 1
    scene.frame_end = TOTAL_FRAMES

    try:
        if hasattr(scene.eevee, "use_denoising"):
            scene.eevee.use_denoising = True
    except Exception:
        pass

    if MODE == "preview":
        frames_to_render = []
        for s in SHOTS:
            mid_sec = (s[1] + s[2]) / 2.0
            if s[0] == 10:
                mid_sec = s[1] + 0.85
            f_idx = max(1, min(TOTAL_FRAMES, int(mid_sec * FPS_RENDER) + 1))
            frames_to_render.append((f_idx, s[0]))
    else:
        frames_to_render = [
            (f, shot_at_frame(f)[0])
            for f in range(1, TOTAL_FRAMES + 1)
            if not os.path.exists(os.path.join(OUT_DIR, f"{f:04d}.png"))
        ]
        print(f"RESUME_CHECK: quedan {len(frames_to_render)} de {TOTAL_FRAMES} frames", flush=True)

    times = []
    for idx, (f, sid) in enumerate(frames_to_render):
        scene.frame_set(f)
        apply_frame_state(f, arm, props, cam)
        if MODE == "preview":
            out_path = os.path.join(OUT_DIR, f"shot{sid:02d}_f{f:04d}.png")
        else:
            out_path = os.path.join(OUT_DIR, f"{f:04d}.png")
        scene.render.filepath = out_path
        t0 = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        dt = time.perf_counter() - t0
        times.append(dt)
        print(f"RENDERED_FRAME {f:04d} shot={sid:02d}: {dt:.2f}s", flush=True)
        if idx == 0:
            bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
            print(f"SAVED_SHORT: {BLEND_PATH}", flush=True)

    avg = sum(times) / len(times) if times else 0.0
    with open(STATS_PATH, "w", encoding="utf-8") as fh:
        fh.write(f"Mode: {MODE}\nResolution: {RES_W}x{RES_H}\n")
        fh.write(f"Samples: {SAMPLES}\nFPS_Render: {FPS_RENDER}\n")
        fh.write(f"Frames: {len(times)}\nTotal_s: {sum(times):.2f}\nAvg_s: {avg:.2f}\n")
        fh.write(f"Voice_seconds: {VOICE_SECONDS}\nTotal_frames_full: {TOTAL_FRAMES}\n")
    print(f"DONE_SUMMARY: mode={MODE} frames={len(times)} avg={avg:.2f}s", flush=True)


if __name__ == "__main__":
    main()