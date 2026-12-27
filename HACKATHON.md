# Ultimate AI Game Hackathon submission draft

This file contains submission text that can be pasted into the Starfield Labs hackathon form.

## Project title

Ruined City: Solo Hardcore Survival

## Short description

A solo hardcore Unreal Engine 5.9 survival FPS through a ruined city, combining stealth noise systems, zombies, traps, objectives, checkpoints, and a fully animated first-person rifle reload.

## Long description

Ruined City is a native Unreal Engine 5.9 C++ survival game converted from a hardcore ruined-city prototype into a full desktop game project. The player is alone in a hostile city and must complete a chain of objectives while managing limited ammunition, sound exposure, line of sight, traps, and zombie attention. Walking, sprinting, breaking glass, firing the rifle, alarms, and explosions can all attract enemies, so every movement decision has a stealth cost.

The project is built as a systems-driven game rather than only a visual demo. It includes procedural city layout generation, zombie senses and chase behavior, noise propagation, environmental hazards, checkpoints, objective guidance, HUD feedback, first-person weapon handling, visible skeletal hands, and an authored synchronized rifle reload. The first-person viewmodel uses the Kuptchi Retro/PSX Weapon Pack with correctly aligned arms, rifle, magazine motion, and natural skin-toned hands.

AI-assisted development was used to accelerate conversion, debugging, animation validation, asset integration, and iterative polishing. The final result is a playable Windows/Unreal hackathon prototype that demonstrates how AI-assisted engineering can compress the process of turning a prototype into a native game project.

## Tracks and technologies used

- Unreal Engine 5.9
- C++
- Enhanced Input
- Procedural generation
- Skeletal mesh animation
- Python editor automation
- Git and Git LFS
- AI-assisted coding, debugging, validation, and asset integration
- Kuptchi Retro/PSX Weapon Pack
- Epic Games Unreal Engine template/mannequin content
- Additional permissively licensed asset sources documented in `docs/ASSETS.md`

## Demo checklist for the required video

The hackathon rules require an uploaded MP4/WebM video of up to 5 minutes. A strong demo structure is:

1. **0:00-0:20** — Show the title, repository, and game launching in fullscreen.
2. **0:20-0:50** — Move through the ruined city and explain the solo survival premise.
3. **0:50-1:30** — Demonstrate stealth/noise: walking, sprinting, zombie reaction, and line-of-sight escape.
4. **1:30-2:10** — Demonstrate the first-person rifle, firing, recoil, and synchronized magazine reload.
5. **2:10-2:50** — Show a trap or environmental hazard and how it can kill or be avoided.
6. **2:50-3:30** — Show objectives, HUD, checkpoint/progression, and zombie combat.
7. **3:30-4:10** — Show the armed player shadow, movement, flashlight, and city atmosphere.
8. **4:10-5:00** — Summarize the AI-assisted development workflow and repository contents.

## Repository notes for judges

- Public repository: <https://github.com/Zrald1/gameps5>
- Engine: Unreal Engine 5.9
- Platform: Windows desktop/editor-game mode
- Large Unreal assets are stored through Git LFS.
- This is a source project/prototype, not a packaged installer.
- `README.md` contains clone, build, and run instructions.

## Known submission gaps to complete manually

- Record and upload the required demo video as MP4 or WebM.
- Upload a PDF deck if the event form requests slides.
- If the form requires a live demo URL, explain that this is a native Unreal Engine Windows project and provide the public repository plus build/run instructions instead.
- Confirm final asset/license compliance before public distribution or commercial reuse.
