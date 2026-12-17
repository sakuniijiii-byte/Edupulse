"""Check widget installation and RemoteViews-compatible resources without an SDK.

Run: python3 scripts/test-android-widget.py
"""
import pathlib
import re
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "native-widget/src/main"
ANDROID = "{http://schemas.android.com/apk/res/android}"
ALLOWED_VIEWS = {"LinearLayout", "RelativeLayout", "FrameLayout", "TextView", "ImageView", "ProgressBar", "Button", "ImageButton", "Chronometer", "AnalogClock", "ViewFlipper", "GridLayout", "StackView", "AdapterViewFlipper", "ListView", "GridView"}


class WidgetTest(unittest.TestCase):
    def test_install_twice_and_resources(self):
        with tempfile.TemporaryDirectory() as tmp:
            app = pathlib.Path(tmp) / "android/app/src/main"
            app.mkdir(parents=True)
            (app / "AndroidManifest.xml").write_text(
                '<manifest xmlns:android="http://schemas.android.com/apk/res/android">'
                '<application android:label="EduPulse"></application></manifest>'
            )
            styles = app / "res/values/styles.xml"
            styles.parent.mkdir(parents=True)
            styles.write_text('<resources><style name="AppTheme"/><style name="WidgetChip">'
                              '<item name="android:layout_height">99dp</item></style></resources>')
            for _ in range(2):
                subprocess.run(["node", str(ROOT / "scripts/setup-android-widget.mjs")],
                               cwd=tmp, check=True, capture_output=True)

            manifest = ET.parse(app / "AndroidManifest.xml").getroot()
            receivers = [r for r in manifest.iter("receiver")
                         if r.get(ANDROID + "name") == "cc.edupulse.app.EduPulseDailyWidget"]
            self.assertEqual(len(receivers), 1)
            self.assertEqual(receivers[0].get(ANDROID + "exported"), "true")
            self.assertEqual(receivers[0].find("meta-data").get(ANDROID + "resource"),
                             "@xml/edupulse_daily_widget_info")
            self.assertEqual(len(list(manifest.iter("style"))), 0)

            merged = ET.parse(styles).getroot()
            self.assertEqual([s.get("name") for s in merged.iter("style")],
                             ["AppTheme", "WidgetChip", "WidgetDay"])
            self.assertNotIn("99dp", styles.read_text())
            for file in SOURCE.rglob("*"):
                if file.is_file():
                    installed = app / file.relative_to(SOURCE)
                    self.assertTrue(installed.is_file(), file.name)
                    if file.name != "styles.xml":
                        self.assertEqual(installed.read_bytes(), file.read_bytes())
                    if file.suffix == ".xml":
                        ET.parse(installed)
            self.check_layout(app)

    def check_layout(self, app):
        layout = ET.parse(app / "res/layout/edupulse_daily_widget.xml").getroot()
        self.assertEqual(layout.tag, "LinearLayout")
        self.assertTrue(all(view.tag in ALLOWED_VIEWS for view in layout.iter()))
        ids = {view.get(ANDROID + "id").removeprefix("@+id/")
               for view in layout.iter() if view.get(ANDROID + "id")}
        self.assertEqual(len(ids), sum(bool(view.get(ANDROID + "id")) for view in layout.iter()))
        java = (app / "java/cc/edupulse/app/EduPulseDailyWidget.java").read_text()
        for identifier in re.findall(r"R\.id\.(\w+)", java):
            self.assertIn(identifier, ids)
        for prefix in ["lecture", "day"]:
            for i in range(1, 7) if prefix == "lecture" else range(7):
                self.assertIn(f"{prefix}_{i}", ids)
        drawables = {f.stem for f in (app / "res/drawable").glob("*.xml")}
        for drawable in re.findall(r"R\.drawable\.(\w+)", java):
            self.assertIn(drawable, drawables)
        for view in layout.iter():
            for attr in [ANDROID + "background"]:
                if view.get(attr, "").startswith("@drawable/"):
                    self.assertIn(view.get(attr).split("/")[1], drawables)
        info = ET.parse(app / "res/xml/edupulse_daily_widget_info.xml").getroot()
        self.assertEqual(info.get(ANDROID + "initialLayout"), "@layout/edupulse_daily_widget")
        self.assertEqual(info.get(ANDROID + "widgetCategory"), "home_screen")
        self.assertLessEqual(int(info.get(ANDROID + "minHeight").removesuffix("dp")), 300)


if __name__ == "__main__":
    unittest.main()
