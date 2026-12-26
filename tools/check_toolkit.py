"""Check the offline story audit. All saves and game front ends stay local."""
import tempfile

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

PIN = "523e0e49f1f8b31658f267d4bbf9733318e4a02c"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)


STORY_DIR = ROOT / "python/branching-adventure-qt"
SOURCE = "tools/game-development/branching-story/"


def run(script, story, *options):
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(script), "--story", str(story), *options],
        capture_output=True, timeout=30,
    )


@unittest.skipUnless(TOOLKIT, "local toolkit needed")
class StoryParity(unittest.TestCase):
    def test_endings(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shared = root / "audit_story.py"
            shared.write_bytes(entry("branching-story-audit", SOURCE + shared.name))
            (root / "story_engine.py").write_bytes(blob(SOURCE + "story_engine.py"))
            original = STORY_DIR / "story.json"
            data = json.loads(original.read_text(encoding="utf-8"))
            data["nodes"]["isolated"] = {"title": "End", "text": "End", "ending": "Unreachable"}
            extra = root / "extra.json"
            extra.write_text(json.dumps(data), encoding="utf-8")
            invalid = root / "invalid.json"
            invalid.write_text("{", encoding="utf-8")
            for story, code in [(original, 0), (extra, 1), (invalid, 2)]:
                with self.subTest(story=story.name):
                    native = run(STORY_DIR / "play_cli.py", story, "--audit")
                    audit = run(shared, story)
                    self.assertEqual(native.returncode, code, native.stderr)
                    self.assertEqual(audit.returncode, code, audit.stderr)
                    self.assertEqual(native.stdout, audit.stdout)
                    if code == 0:
                        print("\n".join(audit.stdout.decode("utf-8").splitlines()))


if __name__ == "__main__":
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    unittest.main(verbosity=2)
