"""Unit tests for the automated GitHub profile updater and SVG generators."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import update_profile  # noqa: E402


SAMPLE_DATA = {
    "user": {
        "login": "na-real",
        "public_repos": 6,
        "followers": 1,
    },
    "repos": [
        {
            "name": "nexora",
            "full_name": "na-real/nexora",
            "html_url": "https://github.com/na-real/nexora",
            "fork": False,
            "language": "Python",
            "size": 155,
            "stargazers_count": 3,
            "homepage": None,
            "pushed_at": "2026-12-14T22:58:32Z",
        },
        {
            "name": "flight-price-tracker",
            "full_name": "na-real/flight-price-tracker",
            "html_url": "https://github.com/na-real/flight-price-tracker",
            "fork": False,
            "language": "Python",
            "size": 8028,
            "stargazers_count": 2,
            "homepage": "https://flight-price-tracker-30xk.onrender.com",
            "pushed_at": "2026-10-17T13:04:44Z",
        },
        {
            "name": "sysguard",
            "full_name": "na-real/sysguard",
            "html_url": "https://github.com/na-real/sysguard",
            "fork": True,
            "language": "Shell",
            "size": 127,
            "stargazers_count": 0,
            "homepage": None,
            "pushed_at": "2026-12-11T18:34:43Z",
        },
    ],
    "repo_languages": {
        "nexora": {"Python": 70000, "HTML": 20000, "CSS": 10000},
        "flight-price-tracker": {"Python": 45000, "JavaScript": 35000, "CSS": 20000},
    },
    "events": [
        {
            "type": "PushEvent",
            "repo": {"name": "na-real/nexora"},
            "created_at": "2026-12-14T22:58:32Z",
            "payload": {"size": 2},
        }
    ],
}


class TestUpdateProfile(unittest.TestCase):
    """Verify telemetry aggregation, SVG validity, and README marker updates."""

    def test_compute_language_breakdown_uses_exact_bytes_when_available(self) -> None:
        langs = update_profile.compute_language_breakdown(
            SAMPLE_DATA["repos"], SAMPLE_DATA["repo_languages"]
        )
        names = [item["name"] for item in langs]
        self.assertEqual(names[0], "Python")
        self.assertAlmostEqual(sum(item["percent"] for item in langs), 100.0, delta=0.3)

    def test_compute_language_breakdown_falls_back_when_bytes_missing(self) -> None:
        langs = update_profile.compute_language_breakdown(SAMPLE_DATA["repos"], {})
        self.assertEqual(langs[0]["name"], "Python")
        self.assertEqual(langs[0]["percent"], 100.0)

    def test_compute_language_breakdown_drops_sub_tenth_percent_tail(self) -> None:
        tiny_langs = {
            "nexora": {"Python": 100000, "Mako": 10, "Shell": 5},
        }
        langs = update_profile.compute_language_breakdown(SAMPLE_DATA["repos"][:1], tiny_langs)
        self.assertEqual([item["name"] for item in langs], ["Python"])
        self.assertEqual(langs[0]["percent"], 100.0)

    def test_render_stats_svg_produces_valid_xml_for_both_themes(self) -> None:
        stats = update_profile.compute_stats(
            SAMPLE_DATA, synced_at=datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc)
        )
        for theme in ("dark", "light"):
            svg_text = update_profile.render_stats_svg(stats, theme)
            root = ET.fromstring(svg_text)
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertIn("@na-real", svg_text)
            self.assertIn("2026-12-15 00:00 UTC", svg_text)

    def test_all_svg_assets_on_disk_are_valid_xml(self) -> None:
        assets_dir = REPO_ROOT / "assets"
        for filename in (
            "hero-dark.svg",
            "hero-light.svg",
            "stats-dark.svg",
            "stats-light.svg",
            "footer-dark.svg",
            "footer-light.svg",
        ):
            svg_path = assets_dir / filename
            self.assertTrue(svg_path.exists(), f"Missing {svg_path}")
            root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")

    def test_update_profile_rewrites_markers_and_writes_assets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            readme = tmp_path / "README.md"
            assets = tmp_path / "assets"
            readme.write_text(
                "# Header\n<!-- PROJECTS:START -->\nold\n<!-- PROJECTS:END -->\n"
                "<!-- ACTIVITY:START -->\nold\n<!-- ACTIVITY:END -->\nFooter\n",
                encoding="utf-8",
            )
            updated, _ = update_profile.update_profile(readme, assets, SAMPLE_DATA)
            self.assertIn("[**nexora**](https://github.com/na-real/nexora)", updated)
            self.assertIn("Pushed **2 commits** to [na-real/nexora]", updated)
            self.assertTrue((assets / "stats-dark.svg").exists())
            self.assertTrue((assets / "stats-light.svg").exists())


if __name__ == "__main__":
    unittest.main()
