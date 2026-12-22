# Run recovery on GitHub

The APK is not committed to Git history. The workflow downloads it directly from Google Drive at run time, then processes it on a temporary Windows GitHub Actions runner.

## Start the IL2CPP recovery

1. Open the repository: https://github.com/pls455/Les
2. Open **Actions**.
3. Select **Recover Unity IL2CPP from APK**.
4. Press **Run workflow**.
5. Keep the default Drive file ID and select **arm64-v8a**.
6. Start the run and wait for it to finish.
7. Open the completed run and download the **Les-IL2CPP-Recovery** artifact.

The workflow creates a metadata inventory, then attempts an IL2CPP dump with AndnixSH/Il2CppDumper. The expected outputs include dump.cs, DummyDll, script.json, il2cpp.h and related metadata, depending on the dumper result.

## Important limitations

- The Google Drive file must be shared as **Anyone with the link** so the runner can download it.
- This workflow is currently for IL2CPP metadata recovery. It does not yet export the full Unity asset/project from the APK.
- Dummy DLLs restore types and signatures, not original C# method bodies.
- Exported Unity assets, scenes, prefabs, materials and textures require a separate AssetRipper pass.
- GitHub Actions artifacts are temporary downloads (30-day retention in this workflow); they are not automatically committed to the repository.
- The workflow has been added but has not yet been dispatched from the connected GitHub integration.
