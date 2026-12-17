# Build APK using only an Android phone

This project includes a GitHub Actions workflow at `.github/workflows/android-apk.yml`.

1. Sign in to GitHub in your phone browser and create a **new public or private repository**.
2. Upload the *contents* of this project folder to the repository (not just the ZIP file). Keep the `.github/workflows/android-apk.yml` file and its folders in the same paths.
3. Open the repository's **Actions** tab. Select **Build AttendPro APK** and tap **Run workflow** if it has not started automatically.
4. Wait for the workflow to finish successfully.
5. Open the completed workflow run, scroll to **Artifacts**, and download `AttendPro-LCD-2.0-debug-apk`.
6. Extract the downloaded artifact ZIP on your phone. Inside it is `app-debug.apk`.
7. Tap the APK to install. Android may ask you to allow installs from your browser or file manager; only allow this for the APK you built from your own repository.

This produces a debug APK for testing, not a Play Store release. The GitHub account must be signed in, and GitHub Actions must be enabled for the repository.
