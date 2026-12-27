# Ruined City: Solo Hardcore Survival

A solo hardcore first-person survival game built in Unreal Engine 5.9 for the Ultimate AI Game Hackathon. Sneak, fight, and reload your way through a ruined city where noise, ammunition, traps, and line of sight matter.

![Ruined City cover](docs/cover.png)

## Game overview

**Ruined City** is a native Unreal Engine C++ conversion of a hardcore ruined-city survival prototype. The player moves alone through a hostile city, manages noise and ammunition, avoids or exploits environmental traps, completes a gated objective chain, and escapes while zombies react to sight, sound, and combat.

The project is intentionally systems-driven rather than a simple visual mockup. It includes procedural city layout generation, zombie behavior, noise propagation, trap triggers, objectives, checkpoints, HUD feedback, first-person weapon handling, visible skeletal hands, and synchronized rifle reload animation.

## Current gameplay features

- Solo first-person survival gameplay.
- Procedurally assembled ruined-city districts.
- Zombie enemies with sight, hearing, investigation, chase, and attack behavior.
- Noise-aware stealth: walking, sprinting, firing, glass, alarms, and explosions can attract enemies.
- Hardcore traps and environmental hazards.
- Objective chain, checkpoints, HUD guidance, and escape flow.
- Counter-Strike-style first-person viewmodel with visible hands and rifle.
- Authored skeletal rifle/arms reload animation with synchronized magazine motion.
- Natural skin-toned first-person hands using the weapon pack's authored skin texture.
- Armed player-body shadow while preserving the clean first-person camera view.
- Procedural/game audio support and flashlight/footstep feedback.

## Controls

| Input | Action |
| --- | --- |
| WASD | Move |
| Mouse | Look |
| Left mouse | Fire |
| Right mouse | Aim |
| R | Reload |
| Shift | Sprint |
| Space | Jump |
| E | Interact / disarm |
| F | Flashlight |
| Esc | Pause / menu |

## Technology

- Unreal Engine 5.9
- C++ gameplay modules
- Enhanced Input
- Unreal skeletal mesh and animation systems
- Python editor automation for asset import/validation
- Procedural layout generation
- Git LFS for large Unreal assets
- AI-assisted development and iteration workflow

## Repository layout

```text
Config/                 Project and input configuration
Content/                Maps, meshes, animations, materials, audio, game data
Content/Python/         Editor automation/import scripts
Plugins/SoldierKit/     Small runtime plugin used by the project
Source/                 C++ gameplay code
docs/                   Hackathon, design, asset, and process documentation
MyProject.uproject      Unreal project file
```

Generated/local-only directories such as `Binaries/`, `Intermediate/`, `Saved/`, `DerivedDataCache/`, and `Staging/` are intentionally excluded.

## Requirements

- Windows
- Unreal Engine 5.9
- Visual Studio with the Unreal Engine C++ workload
- Git LFS

## Clone and build

```powershell
git clone https://github.com/Zrald1/gameps5.git
cd gameps5
git lfs pull
```

Set `UE_ROOT` if Unreal Engine is not installed in the default location used by the helper scripts:

```powershell
set UE_ROOT=C:\Program Files\Epic Games\UE_5.9
build_editor.cmd
```

Then run the game in editor-game mode:

```powershell
run_game.cmd
```

You can also open `MyProject.uproject` in Unreal Engine 5.9 and build the `MyProjectEditor` target normally.

## Hackathon submission material

See [HACKATHON.md](HACKATHON.md) for a ready-to-paste project title, short description, long description, technology list, and demo checklist for the Ultimate AI Game Hackathon.

## Asset and license notes

Original gameplay code and original documentation in this repository are provided under the Apache-2.0 license in [LICENSE](LICENSE).

Third-party assets remain governed by their own licenses and terms. Notable sources include Epic Games Unreal Engine template/mannequin content, the Kuptchi Retro/PSX Weapon Pack, and the additional asset sources recorded in [docs/ASSETS.md](docs/ASSETS.md). This repository is a game project/hackathon prototype, not a standalone asset pack; do not extract and redistribute third-party assets separately.

## Status

This is a playable hackathon prototype. It is not a packaged shipping build. The current verified state includes the solo gameplay path, FPSPack first-person viewmodel, skin-toned hands, and synchronized rifle reload.
