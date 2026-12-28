"""python maket/ciz.py <is.json> <parça no> <parça sayısı> <çıktı klasörü>   (bulutta: bpy)
is.json: {"sahne":"gozluk","mod":"kare|video","t":[..],"yuzde":50,"ornek":32,"bas":0,"son":null}"""
import sys, json, os, time, importlib, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bpy, kit
J = json.load(open(sys.argv[1])); no, say, cik = int(sys.argv[2]), int(sys.argv[3]), os.path.abspath(sys.argv[4]); os.makedirs(cik, exist_ok=True)
kit.bos(); M = importlib.import_module(J['sahne']); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; M.kur()
r = sc.render; r.resolution_x, r.resolution_y = getattr(M, 'BOYUT', (1080, 1920)); r.resolution_percentage = J.get('yuzde', 50); r.fps = M.FPS; c = sc.cycles
c.device = 'CPU'; c.samples = J.get('ornek', 32); c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; r.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = getattr(M, 'POZLAMA', 0.)
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
if J['mod'] == 'kare': K = [round(t * M.FPS) for t in J['t']][no::say]; bulanik = J.get('bulanik', False)
else:
    n0, n1 = round(J.get('bas', 0) * M.FPS), round((J.get('son') or M.SURE) * M.FPS); K = list(range(n0 + (n1 - n0) * no // say, n0 + (n1 - n0) * (no + 1) // say)); bulanik = True
r.use_motion_blur = bulanik; r.motion_blur_shutter = .45; hep = M.S.hareketli
t0 = time.time(); don = sorted({k + d for k in K for d in ((-1, 0, 1) if bulanik else (0,))})
for k in don:
    M.kare(max(0, k / M.FPS))
    for o in hep: o.keyframe_insert('location', frame=k + 1); o.keyframe_insert('rotation_quaternion', frame=k + 1); (o.keyframe_insert('scale', frame=k + 1) if o.type == 'MESH' else None)
    if hasattr(M, 'ek_anahtar'): M.ek_anahtar(k + 1)
    M.S.kam.c.dof.keyframe_insert('focus_distance', frame=k + 1)
print('anahtar', round(time.time() - t0, 1), 'sn; kare', len(K), flush=True)
for k in K:
    t0 = time.time(); sc.frame_set(k + 1); r.filepath = os.path.join(cik, f'k{k:05d}.jpg'); bpy.ops.render.render(write_still=True); print('kare', k, round(time.time() - t0, 1), 'sn', flush=True)
