# LAC 2.0.1 — Recovery analysis

## Confirmed build facts
- Unity version: 6000.3.18f1
- Scripting backend: IL2CPP
- Architectures: ARM64 and ARMv7
- Gameplay assembly listed by Unity: Assembly-CSharp.dll (compiled into IL2CPP; original managed DLL is not shipped as a normal assembly)
- APK size: 99,246,563 bytes
- APK SHA-256: e3b7fb41fa4bbfd422c3c2371bed4e7d8741f7ea84bf412325f6d3c77a90c023

## Key recovery files
- assets/bin/Data/Managed/Metadata/global-metadata.dat — 6,879,032 bytes
- lib/arm64-v8a/libil2cpp.so — 50,849,904 bytes
- assets/bin/Data/data.unity3d — 2,334,604 bytes
- assets/bin/Data/RuntimeInitializeOnLoads.json
- assets/bin/Data/ScriptingAssemblies.json

## Confirmed game-specific source paths
A fresh scan of the raw metadata found **763 unique `.cs` source-path strings**, of which **339** are outside the bundled Mirror and Yodo1 SDK trees. These are path references retained in metadata, not recoverable source files. A reproducible extractor is included at `recovery/extract_metadata_inventory.py` and the workflow runs it automatically.


The metadata retains original-looking source paths, including:
- Assets/Scripts/Character/PlayerControl.cs
- Assets/Scripts/Character/InventoryData.cs
- Assets/Scripts/Character/PlayerKillFeed.cs
- Assets/Scripts/Network/ServerGameManager.cs
- Assets/Scripts/NPC/Zombie/ZombieManager.cs
- Assets/Scripts/NPC/SpawnNPC.cs
- Assets/Scripts/Vehicle/PlayerDriveVehicle.cs (method/type signatures reference this class)
- Assets/Scripts/Vehicle/VehicleWayPoint.cs
- Assets/Scripts/UI/WeaponHUD.cs
- Assets/Scripts/LACEditor/EditorListMap.cs
- Assets/Scripts/LACEditor/EditorObjects.cs
- Assets/Scripts/LACEditor/SoccerTrigger.cs

## Confirmed gameplay/system evidence
Metadata strings expose class and method signatures for player health and damage, player movement/network transform, inventory, kill feed/chat, vehicle driving and damage, vehicle spawning, server game management, zombie waves/spawning, and voice chat. Mirror networking is present. This is strong evidence for reconstructing class structure and gameplay systems.

## What is not recovered yet
The original C# source code, original Unity project settings, and editor scene/prefab authoring data are not present as-is in the APK. IL2CPP decompilation can reconstruct approximate logic and signatures, not guarantee the original source text. The Unity data bundle is present but has not yet been fully unpacked into editable assets.

## Next technical steps
1. Use a metadata-aware IL2CPP dumper on the ARM64 libil2cpp.so and global-metadata.dat.
2. Extract UnityFS serialized data and recover assets/scenes/prefabs where possible.
3. Rebuild a Unity 6000.3.18f1 project skeleton and restore missing script behavior from reconstructed output.
