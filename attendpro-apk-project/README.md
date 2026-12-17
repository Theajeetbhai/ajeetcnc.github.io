# AttendPro LCD 2.0 — Upgraded Android Studio Project

Responsive offline-first attendance app wrapped in Android WebView.

## Features
- LCD-inspired dashboard and mobile responsive layout
- Employee records and hourly rate
- Present, Absent, Half Day and Leave statuses
- Manual attendance and check-in/check-out hour tracking
- Monthly reports and estimated hourly payroll
- CSV export; JSON backup and restore
- Local device storage; no account or server required

## Build APK
1. Install Android Studio and Android SDK Platform 35.
2. Open this folder in Android Studio and allow Gradle sync.
3. Choose **Build > Build Bundle(s) / APK(s) > Build APK(s)**.
4. Find the debug APK at `app/build/outputs/apk/debug/app-debug.apk`.

## Limitations
This is a source project, not a compiled APK. Gradle/Android SDK build tools are required. Admin/Employee is a display-mode selector, not secure authentication. Data is local to the app and can be lost if app storage is cleared or the app is uninstalled. Export JSON backups regularly. Salary is an estimate from recorded hours multiplied by hourly rate, not a full payroll engine.
