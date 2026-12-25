#!/usr/bin/env python3
"""Fetch CC0 Poly Haven assets and render concept mockups with Blender (bpy).

Command line:
    render_kit.py search {models,textures,hdris} WORD
    render_kit.py fetch --out DIR [--models ID ...] [--textures ID ...] [--hdris ID ...] [--res 2k]

In a scene script: `import render_kit as kit`, then kit.reset(), kit.load(), kit.put(),
kit.ground(), kit.sky(), kit.sun(), kit.point(), kit.camera() and kit.render().
"""
import argparse
import csv
import json
import math
import sys
import urllib.request
from pathlib import Path

API = "https://api.polyhaven.com"
AGENT = "game-concept-render-kit/1.0"
MAPS = ("Diffuse", "nor_gl", "Rough")
PREVIEW = (960, 540, 24)
FINAL = (1920, 1080, 128)


def _read(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def _json(url):
    return json.loads(_read(url))


def _inside(root, relative):
    """Join a path that the server named, refusing one that leaves the folder."""
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"unsafe path from server: {relative}")
    return path


def _save(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")
        part.write_bytes(_read(url))
        part.replace(path)


def downloads(kind, asset, files, res):
    """(url, relative path) pairs for one asset, from its /files response."""
    if kind == "models":
        main = files["gltf"][res]["gltf"]
        pairs = [(main["url"], f"{asset}/{asset}.gltf")]
        pairs += [(v["url"], f"{asset}/{k}") for k, v in main.get("include", {}).items()]
        return pairs
    if kind == "textures":
        return [(files[m][res]["jpg"]["url"], f"{asset}/{m}.jpg") for m in MAPS]
    return [(files["hdri"][res]["hdr"]["url"], f"{asset}.hdr")]


def fetch(out, wanted, res="2k"):
    """Download assets and write DIR/sources.csv, rows ready for game/assets.csv."""
    out = Path(out)
    ledger = out / "sources.csv"
    rows = {}
    if ledger.exists():
        with ledger.open(newline="") as f:
            rows = {row["path"]: row for row in csv.DictReader(f)}
    for kind, assets in wanted.items():
        for asset in assets:
            pairs = downloads(kind, asset, _json(f"{API}/files/{asset}"), res)
            for url, relative in pairs:
                _save(url, _inside(out, relative))
            authors = _json(f"{API}/info/{asset}").get("authors", {})
            local = (out / asset).as_posix()
            local += ".hdr" if kind == "hdris" else "/"
            rows[local] = {
                "path": local,
                "source": "pack",
                "license": "CC0",
                "author": "; ".join(authors) or "Poly Haven",
                "url": f"https://polyhaven.com/a/{asset}",
                "notes": f"Poly Haven {res}",
            }
    out.mkdir(parents=True, exist_ok=True)
    with ledger.open("w", newline="") as f:
        writer = csv.DictWriter(f, ["path", "source", "license", "author", "url", "notes"])
        writer.writeheader()
        writer.writerows(rows.values())
    return ledger


def search(kind, word):
    return sorted(a for a in _json(f"{API}/assets?type={kind}") if word.lower() in a.lower())


# ---- Blender side. bpy is imported inside so fetching works without it. ----

def reset():
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)


def load(cache, asset):
    """Import a model and return {name: mesh}, kept out of the scene until put()."""
    import bpy
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(Path(cache) / asset / f"{asset}.gltf"))
    new = [o for o in bpy.data.objects if o not in before]
    bpy.context.view_layer.update()
    meshes = {}
    for o in new:
        if o.type == "MESH":
            world = o.matrix_world.copy()
            o.parent = None
            o.matrix_world = world
            meshes[o.name] = o
    for o in new:
        if o.type == "MESH":
            for collection in list(o.users_collection):
                collection.objects.unlink(o)
        else:
            bpy.data.objects.remove(o)
    return meshes


def put(objects, at, turn=0, scale=1, tilt=0):
    """Place a copy of objects with the middle of their base at `at`. Angles in degrees."""
    import bpy
    from mathutils import Euler, Matrix, Vector
    objects = list(objects)
    bpy.context.view_layer.update()
    points = [o.matrix_world @ Vector(c) for o in objects for c in o.bound_box]
    low = [min(p[i] for p in points) for i in range(3)]
    high = [max(p[i] for p in points) for i in range(3)]
    base = Vector(((low[0] + high[0]) / 2, (low[1] + high[1]) / 2, low[2]))
    move = (Matrix.Translation(at)
            @ Euler((math.radians(tilt), 0, math.radians(turn))).to_matrix().to_4x4()
            @ Matrix.Scale(scale, 4) @ Matrix.Translation(-base))
    copies = []
    for o in objects:
        copy = o.copy()
        bpy.context.scene.collection.objects.link(copy)
        copy.matrix_world = move @ o.matrix_world
        copies.append(copy)
    return copies


def ground(cache, texture, size=200, tile=3):
    """A flat floor, the texture repeating every `tile` metres."""
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=size)
    material = bpy.data.materials.new("ground")
    material.use_nodes = True
    bpy.context.object.data.materials.append(material)
    tree = material.node_tree
    shader = tree.nodes["Principled BSDF"]
    coords = tree.nodes.new("ShaderNodeTexCoord")
    mapping = tree.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (size / tile, size / tile, 1)
    tree.links.new(coords.outputs["UV"], mapping.inputs["Vector"])

    def image(name, data):
        node = tree.nodes.new("ShaderNodeTexImage")
        node.image = bpy.data.images.load(str(Path(cache).resolve() / texture / f"{name}.jpg"))
        if data:
            node.image.colorspace_settings.name = "Non-Color"
        tree.links.new(mapping.outputs["Vector"], node.inputs["Vector"])
        return node.outputs["Color"]

    tree.links.new(image("Diffuse", False), shader.inputs["Base Color"])
    tree.links.new(image("Rough", True), shader.inputs["Roughness"])
    normal = tree.nodes.new("ShaderNodeNormalMap")
    tree.links.new(image("nor_gl", True), normal.inputs["Color"])
    tree.links.new(normal.outputs["Normal"], shader.inputs["Normal"])


def sky(hdr, turn=0, strength=0.8):
    """Light the scene with an HDRI; `turn` moves its sun."""
    import bpy
    world = bpy.data.worlds.new("sky")
    bpy.context.scene.world = world
    world.use_nodes = True
    tree = world.node_tree
    image = tree.nodes.new("ShaderNodeTexEnvironment")
    image.image = bpy.data.images.load(str(Path(hdr).resolve()))
    coords = tree.nodes.new("ShaderNodeTexCoord")
    mapping = tree.nodes.new("ShaderNodeMapping")
    mapping.inputs["Rotation"].default_value = (0, 0, math.radians(turn))
    tree.links.new(coords.outputs["Generated"], mapping.inputs["Vector"])
    tree.links.new(mapping.outputs["Vector"], image.inputs["Vector"])
    background = tree.nodes["Background"]
    tree.links.new(image.outputs["Color"], background.inputs["Color"])
    background.inputs["Strength"].default_value = strength


def _light(kind, at, energy, color):
    import bpy
    data = bpy.data.lights.new(kind, kind)
    data.energy, data.color = energy, color
    lamp = bpy.data.objects.new(kind, data)
    bpy.context.scene.collection.objects.link(lamp)
    lamp.location = at
    return lamp


def sun(height=30, turn=0, energy=4, color=(1, 0.8, 0.6)):
    """A sun `height` degrees above the horizon."""
    lamp = _light("SUN", (0, 0, 10), energy, color)
    lamp.rotation_euler = (math.radians(90 - height), 0, math.radians(turn))
    return lamp


def point(at, energy=50, color=(1, 0.55, 0.2)):
    return _light("POINT", at, energy, color)


def camera(at, look_at, lens=30, fstop=None):
    """Aim a camera at a point; with fstop, that point is in focus."""
    import bpy
    from mathutils import Vector
    data = bpy.data.cameras.new("camera")
    data.lens = lens
    view = bpy.data.objects.new("camera", data)
    bpy.context.scene.collection.objects.link(view)
    view.location = at
    direction = Vector(look_at) - Vector(at)
    view.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    if fstop:
        data.dof.use_dof = True
        data.dof.aperture_fstop = fstop
        data.dof.focus_distance = direction.length
    bpy.context.scene.camera = view
    return view


def render(out, final=None):
    """Write a JPEG: a quick preview, or the full render with --final."""
    import bpy
    if final is None:
        final = "--final" in sys.argv
    width, height, samples = FINAL if final else PREVIEW
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 92
    scene.render.filepath = str(Path(out).resolve())
    bpy.ops.render.render(write_still=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("search")
    find.add_argument("kind", choices=["models", "textures", "hdris"])
    find.add_argument("word")
    get = commands.add_parser("fetch")
    get.add_argument("--out", required=True)
    get.add_argument("--res", default="2k")
    for kind in ("models", "textures", "hdris"):
        get.add_argument(f"--{kind}", nargs="*", default=[])
    args = parser.parse_args(argv)
    if args.command == "search":
        print("\n".join(search(args.kind, args.word)))
    else:
        print(fetch(args.out, {k: getattr(args, k) for k in ("models", "textures", "hdris")}, args.res))


if __name__ == "__main__":
    main()
