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

## OBB recovery findings

A separate OBB workflow completed successfully (run [51140145395](https://github.com/pls455/Les/actions/runs/51140145395)). AssetRipper returned HTTP 200 for the raw OBB and each extracted Unity data/resource candidate, and the exported output contains **17,006 files**.

- The export inventory contains **20 scene files**, but they are two copies of the same ten scene names: `level1.unity` through `level10.unity`. One set came from importing the raw OBB and the other from importing `data.unity3d`; these are not 20 distinct scenes.
- The OBB export also contains 2,272 PNGs, 2,172 .asset files, 1,512 materials, 998 OGG audio files, 626 prefabs, 480 animations and additional Unity asset types.
- The quick model counter found zero standalone FBX/OBJ/GLTF/GLB/BLEND files. This does **not** mean there are no 3D models: Unity models may be represented as .asset files and embedded serialized assets.
- The OBB scenes are named `level1`–`level10`, while the APK Build Settings reference `MenuNew`, `City`, `Garage`, `RagdollParty`, `TrainFacility`, `ZombieSurvival`, `NewTerrainRamps`, `Island`, `CarSoccer` and `LACEditor`. No one-to-one mapping has been established yet. These level scenes may be downloadable game maps or separately loaded content, so they must be inspected before being renamed or wired into Build Settings.

OBB artifact: [Les-OBB-Assets-Recovery](https://github.com/pls455/Les/actions/runs/51140145395/artifacts/17579574845) (about 3.95 GB; retention through 2027-01-21).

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
5. Inspect the ten unique OBB level scenes and their serialized references; determine whether they correspond to missing build scenes or are separately loaded maps. Merge OBB assets only after GUID/path collision checks.
6. Reconstruct missing scene links and validate the first menu-to-gameplay flow before attempting an Android build.

## Current status

- [x] APK unpacked and Unity assets exported.
- [x] IL2CPP metadata and native binary extracted.
- [x] Cpp2IL metadata recovery completed.
- [x] Rodroid method-body recovery completed.
- [x] Readable C# exports generated.
- [ ] Unity Editor import and compile validation.
- [x] OBB extraction and AssetRipper export completed (17,006 files; ten unique level scenes).\n- [ ] Identify/map OBB level scenes to the APK build scenes and safely merge their dependencies.
- [ ] Playable Android build.
