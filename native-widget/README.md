# Android home-screen widget

`src/main/` contains the Java provider and Android resources for the EduPulse daily checklist. `scripts/setup-android-widget.mjs` copies these into the Capacitor-generated `android/app/src/main/` and inserts the exported `AppWidgetProvider` receiver into the manifest. Do not edit the generated Android directory as the build recreates it.

The widget layout must use only launcher-supported `RemoteViews` classes. A `ScrollView` or bare `View` can compile successfully but cause the launcher to display “Problem loading widget”; the compact layout uses supported containers and widgets and fits a 4×4 cell target. The `Reset` control clears the widget's local checklist; this data is not synchronized with the web app.

Run `python3 scripts/test-android-widget.py` to validate the installer, manifest, references and view classes without the Android SDK. The APK workflow also runs this test and then compiles the Java/XML with Gradle. Neither test proves the widget works on a particular phone/launcher.

To verify on a phone: install the APK from a successful **Build EduPulse PRO Android APK** workflow run, remove the old EduPulse widget if it is on the home screen, then long-press the home screen → Widgets → EduPulse PRO → Daily checklist and add it again. Check that the 0/5 checklist appears and that a lecture chip and `+50` update their counts. APKs signed with different debug keys cannot be installed over each other: back up any app data before uninstalling the old APK if Android reports an incompatible signature. If it still shows “Problem loading widget”, record Android version, launcher name, and the `adb logcat` error mentioning `RemoteViews` or `AppWidgetHostView`.
