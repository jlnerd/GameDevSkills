#!/usr/bin/env python3
"""Offline checks for the pack: scripts, relative links and the skill lists."""
import importlib.util
import json
import re
import sys
import tempfile
import unittest
import wave
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/game-dev"
SKILLS = sorted(p.name for p in (PLUGIN / "skills").iterdir())


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, PLUGIN / "skills" / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Pack(unittest.TestCase):
    def test_every_skill_is_named_after_its_folder(self):
        for name in SKILLS:
            text = (PLUGIN / "skills" / name / "SKILL.md").read_text()
            self.assertIn(f"\nname: {name}\n", text)

    def test_relative_links_resolve(self):
        for file in PLUGIN.rglob("*.md"):
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", file.read_text()):
                self.assertTrue((file.parent / link).exists(), f"{file}: {link}")

    def test_every_skill_is_listed(self):
        for doc in ("README.md", "docs/skills/index.md"):
            text = (ROOT / doc).read_text()
            for name in SKILLS:
                self.assertIn(name, text, f"{name} missing from {doc}")
        config = (ROOT / "docs/.vitepress/config.mts").read_text()
        for name in SKILLS:
            self.assertIn(f"'{name}'", config)

    def test_manifests_agree(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        agy_plugin = json.loads((PLUGIN / "plugin.json").read_text())
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertEqual(plugin["name"], agy_plugin["name"])

    def test_every_skill_has_valid_frontmatter(self):
        for name in SKILLS:
            text = (PLUGIN / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            m = re.match(r"^---\n(.*?)\n---", text, re.S)
            self.assertIsNotNone(m, f"{name}: missing YAML frontmatter")
            self.assertRegex(m.group(1), r"(?m)^description:\s*\S+", f"{name}: missing description")

    def test_agents_config_resolves(self):
        cfg_path = ROOT / ".agents/plugins.json"
        self.assertTrue(cfg_path.is_file(), f"missing {cfg_path}")
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        for entry in cfg.get("entries", []):
            target = ROOT / entry["path"]
            self.assertTrue(target.is_dir(), f"{cfg_path}: missing path {entry['path']}")
            self.assertTrue(any((p / "plugin.json").is_file() for p in target.iterdir() if p.is_dir()),
                            f"{cfg_path}: no plugin.json under {entry['path']}")

    def test_agents_md_under_cap_if_present(self):
        agents_md = ROOT / "AGENTS.md"
        if agents_md.is_file():
            size = len(agents_md.read_bytes())
            self.assertLessEqual(size, 24000, f"AGENTS.md is {size} bytes (max 24000)")


class Sfx(unittest.TestCase):
    def test_every_preset_writes_audible_unclipped_audio(self):
        sfx = load("game-audio/scripts/sfx.py")
        with tempfile.TemporaryDirectory() as tmp:
            for name in sfx.PRESETS:
                samples = sfx.synthesize(name, seed=3)
                self.assertAlmostEqual(max(map(abs, samples)), sfx.PEAK, places=6)
                path = Path(tmp) / f"{name}.wav"
                sfx.write_wav(path, samples)
                with wave.open(str(path)) as audio:
                    self.assertEqual(audio.getnframes(), len(samples))
            self.assertEqual(sfx.synthesize("jump", 1), sfx.synthesize("jump", 1))
            self.assertNotEqual(sfx.synthesize("jump", 1), sfx.synthesize("jump", 2))


class RenderKit(unittest.TestCase):
    def test_fetch_writes_a_ledger_the_asset_check_accepts(self):
        kit = load("game-concept/scripts/render_kit.py")
        files = {"gltf": {"2k": {"gltf": {"url": "u", "include": {"textures/a.jpg": {"url": "v"}}}}}}
        kit._json = lambda url: {"authors": {"A": "All"}} if "/info/" in url else files
        kit._read = lambda url: b"x"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "cache"
            kit.fetch(out, {"models": ["crate"]})
            ledger = kit.fetch(out, {"models": ["crate"]}).read_text()
            self.assertTrue((out / "crate/textures/a.jpg").exists())
            self.assertEqual(ledger.count("CC0"), 1)

    def test_server_paths_cannot_leave_the_folder(self):
        kit = load("game-concept/scripts/render_kit.py")
        with self.assertRaises(ValueError):
            kit._inside(Path("cache"), "crate/../../secret")


class Assets(unittest.TestCase):
    def test_unlisted_and_unlicensed_assets_are_reported(self):
        assets = load("game-setup/scripts/check_assets.py")
        header = "path,source,license,author,url,notes\n"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "game").mkdir()
            (root / "art").mkdir()
            (root / "art/hero.svg").write_text("<svg/>")
            ledger = root / "game/assets.csv"
            ledger.write_text(header)
            self.assertEqual(len(assets.check(root, ["art"])), 1)
            ledger.write_text(header + "art/hero.svg,claude,CC0,,,\n")
            self.assertEqual(assets.check(root, ["art"]), [])
            ledger.write_text(header + "art/,pack,,,,\n")
            self.assertEqual(len(assets.check(root, ["art"])), 2)


if __name__ == "__main__":
    unittest.main()
