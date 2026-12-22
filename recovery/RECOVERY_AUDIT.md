# Les APK recovery audit

Audit date: 2026-12-22  
Source artifact: `Les-Unity-Assets-Recovery` from GitHub Actions run [51137731377](https://github.com/pls455/Les/actions/runs/51137731377).

## Result

The APK recovery produced a Unity project export and three distinct C# representations. This is a meaningful recovery, but it is not yet a verified, directly playable restoration.

## Unity project export

- AssetRipper exported 961 files.
- Exported project root: `UnityProject/ExportedProject/`.
- Unity editor version recorded in `ProjectSettings/ProjectVersion.txt`: **6000.3.18f1**.
- `Packages/manifest.json` exists.
- ProjectSettings files exist, including build settings, input, graphics, physics, quality and tag settings.
- 426 C# scripts were exported under `Assets/Scripts/Assembly-CSharp/`.
- Only one actual scene asset was recovered: `Assets/Scenes/BeforeMenu.unity`.
- Build settings reference 11 scenes, but 10 of those scene files are absent from this export. The missing scene names are MenuNew, City, Garage, RagdollParty, TrainFacility, ZombieSurvival, NewTerrainRamps, Island, CarSoccer and LACEditor.

## Recovered C# representations

| Output | C# files | Notes |
|---|---:|---|
| AssetRipper script export | 426 | Useful first-pass script representation |
| Cpp2IL + ILSpy | 427 | Includes an Assembly-CSharp project; some methods are stubs or incomplete |
| Rodroid + ILSpy | 428 | Largest recovered gameplay representation; 37.8 MB of C# source |

Rodroid's own log reports **5,747 recovered Assembly-CSharp method bodies** and **6 fallback stubs**. It generated a `dump.cs` and dummy assemblies. The decompiled C# is reconstructed from native IL2CPP machine code; it is not the original authored C# and may contain inaccurate types, control flow or expressions.

Key gameplay classes found in the export include `PlayerControl`, `PlayerHealth`, `NpcZombie`, `PlayerWeapon`, `CarControl`, `DownloadMaps`, `MapCrypto` and `CustomNetworkManager`.

## Main blockers

1. Most original scenes and their serialized object references are not present in the APK export. The scene list in build settings does not mean those scenes were recovered.
2. Unity Editor has not yet imported this export or validated it for missing scripts, broken references, package issues or compile errors.
3. Decompiled gameplay code needs compilation and runtime testing. The Rodroid output should be treated as the strongest candidate for method-body recovery, not as guaranteed source equivalence.
4. A hard-coded map-encryption key-like constant was found in the recovered code. It is intentionally not reproduced in this report; verify whether it is still active and rotate it if it protects live data.

## Recommended next sequence

1. Preserve the current artifact unchanged as the recovery baseline.
2. Open `UnityProject/ExportedProject/` in Unity **6000.3.18f1** and capture the complete Console output.
3. Resolve missing packages and compile errors without overwriting the raw recovered source.
4. Compare Rodroid and AssetRipper versions of the gameplay scripts, keeping Rodroid output as a separate recovery branch.
5. Recover missing scene/map content from the OBB, AssetBundles, StreamingAssets or other original distribution files.
6. Reconstruct missing scene links and validate the first menu-to-gameplay flow before attempting an Android build.

## Current status

- [x] APK unpacked and Unity assets exported.
- [x] IL2CPP metadata and native binary extracted.
- [x] Cpp2IL metadata recovery completed.
- [x] Rodroid method-body recovery completed.
- [x] Readable C# exports generated.
- [ ] Unity Editor import and compile validation.
- [ ] Missing scene and map recovery.
- [ ] Playable Android build.
