# Les

Repository for the **Les** Android game.

## Current source package

The supplied file is `LAC_2.0.1.apk` (about 94.6 MiB). Inspection shows this is a built Android APK containing Unity runtime files and IL2CPP native libraries (`libil2cpp.so`, `libunity.so`) plus compiled DEX files.

## Verified recovery status (2026-12-22)

A recovery run exported a Unity project folder, project settings, package manifest, one scene, and 426 C# script files. Cpp2IL and Rodroid also produced separate decompiled C# representations. Rodroid reports 5,747 recovered method bodies and 6 fallback stubs.

This is substantial recovery progress, but it is not the original Unity source project and is not yet confirmed to compile or run. Only `BeforeMenu.unity` was recovered as a scene asset, while the exported build settings reference 11 scenes. Unity Editor import, compile validation, missing-scene recovery and runtime testing remain outstanding.

See [the detailed recovery audit](recovery/RECOVERY_AUDIT.md) and the [successful GitHub Actions artifact](https://github.com/pls455/Les/actions/runs/51137731377/artifacts/17582460994).


## Repository layout (planned)

- `android/` — Android build artifacts
- `extracted/` — inspected APK contents, where redistribution is permitted
- `docs/` — technical notes and recovery findings
- `README.md` — project overview and status


## Recovery automation

A GitHub Actions workflow is available to run IL2CPP metadata recovery from the APK: see [recovery/GITHUB_ACTIONS_GUIDE.md](recovery/GITHUB_ACTIONS_GUIDE.md). The workflow downloads the APK from its public Google Drive link at run time and stores results as a downloadable Actions artifact; it does not commit the APK or generated binaries to Git history.
