# Les

Repository for the **Les** Android game.

## Current source package

The supplied file is `LAC_2.0.1.apk` (about 94.6 MiB). Inspection shows this is a built Android APK containing Unity runtime files and IL2CPP native libraries (`libil2cpp.so`, `libunity.so`) plus compiled DEX files.

## Important: source recovery status

An APK is a compiled application, not the original Unity project. It does not contain the complete editable Unity source project (`Assets/`, `Packages/`, `ProjectSettings/`, original C# source, scenes and editor configuration) in its original form. The IL2CPP build can expose some packaged assets and metadata, but it cannot be reliably reconstructed into the original project or full source code.

## Next step

To make this repository a genuinely editable game project, add the original Unity project folder or a source export. If only the APK is available, the repository can instead hold a clearly labelled APK archive and any safely extracted assets, with the limitations documented.

## Repository layout (planned)

- `android/` — Android build artifacts
- `extracted/` — inspected APK contents, where redistribution is permitted
- `docs/` — technical notes and recovery findings
- `README.md` — project overview and status


## Recovery automation

A GitHub Actions workflow is available to run IL2CPP metadata recovery from the APK: see [recovery/GITHUB_ACTIONS_GUIDE.md](recovery/GITHUB_ACTIONS_GUIDE.md). The workflow downloads the APK from its public Google Drive link at run time and stores results as a downloadable Actions artifact; it does not commit the APK or generated binaries to Git history.
