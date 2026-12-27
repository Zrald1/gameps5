# Layout data schema -- Ruined City Level 1 (Stage 1, cites `stages/stage-1.md`)

C opposite
Sources (priority): `research/html-extract.md` (binding trap/objective coords) >
spec `level1_ruined_city_ai_spec.md` (grid, roles, chain, trap rules) >
measured reference HTML `level_1_ruined_city_hardcore_mode_pro_3d_edition (4).html`
(building/cover/spawn/horde placements, radii) > `PRD.md` (balance numbers).

## 0. Tile-size discrepancy (load-bearing, resolved)

- Spec + html-extract + stage-1 + PRD: 60 m tiles, world 360 x 240 m.
- Reference HTML code (`const TILE = 36`): 216 x 144 m world.
- Resolution: ALL files below use the 60 m frame. `sectorPos(c,r,fx,fz)` fractional
  args from the HTML transfer directly (`((c+fx)*60, (r+fz)*60)`); building/offset
  values in meters transfer 1:1 (they are tile-size agnostic). District centers in
  the 60 m frame match spec section 3 exactly (e.g. A2 (30,90), C2 vault (150,97.2)).

## 1. Coordinate frame + UE mapping (frozen by `stages/stage-1.md`)

- CSVs store Three.js meters: `x` east+, `z` south+, origin A1 top-left corner.
- Levelgen converts: `UE_X_cm = three_z * 100` (south+), `UE_Y_cm = three_x * 100`
  (east+), `UE_Z_cm = height_m * 100` (up). Minimap north-up = -UE_X.
- Worked examples:
  - A4 spawn three (30, 210) -> UE (X=21000, Y=3000, Z=0).
  - OBJ2 vault three (150, 97.2) -> UE (X=9720, Y=15000).
  - Trap gas B1 three (99.6, 31.2) -> UE (X=3120, Y=9960).
  - Box min/max corners convert per-corner (x/z swap, then x100).
- Yaw: CSV `yaw_deg` is the raw HTML three.js Y value in degrees; levelgen maps to
  UE rotator (verify sign on greybox before content lock).

## 2. File schemas (all CSVs: header row, comma-separated, `#` lines ignored)

### Districts.csv
`id,col,row,min_x,min_z,max_x,max_z,center_x,center_z,role`
- id: A1..F4 (col A-F = x, row 1-4 = z). 60x60 m bounds. role: short district role.

### Walls.csv
`id,district,kind,cx,cz,sx,sz,h,ymin,notes`
- Box centered (cx,cz), size (sx,sz) m, height h m from ymin (default 0).
- kind: perimeter | building | fence | bunker | barrier (1.35 m low cover, vaultable
  intent) | blastdoor (locked until OBJ4+timer) | boxcar | pillar | prop | overhead
  (ymin>0, NO ground collision: canopy, overpass deck, bunker roof).

### Roads.csv
`id,axis,center_c,width,from_c,to_c,notes`
- axis V: road strip x = center_c +/- width/2, z from_c..to_c. Axis H: swapped.
- Flat decals (y~0.02), no collision.

### Covers.csv
`id,district,cx,cz,hx,hz,r,notes`
- Cover-zone box: half-extents (hx,hz) m; r = reference HTML circle radius (4.5).
- Rule (spec section 5E): inside + crouch -> noise x0.25, zombie sight 18->5.5 m, HIDDEN (FROZEN override: measured HTML actuals; spec text said 0.15x/5 m).

### Spawns.csv
`id,role,name,cx,cz,yaw_deg,color,notes`
- role: player | companion | checkpoint_respawn. color: hex jacket (companions).

### Traps.csv
`id,type,name,district,cx,cz,r,params`
- r = trigger radius m. params: `k=v; ...` (semicolons, no commas).

### Objectives.csv
`id,label,district,cx,cz,interact_r,prereq,effect`

### Hordes.csv
`id,district,home_cx,home_cz,wander_r,count,notes`
- Home cell center + wander radius; count = zombies to populate (S2 spawner).

### Balance.csv
`key,value,unit,source,notes`
- Single source of gameplay numbers (PRD-first; source column says prd|spec|html|stage1).

## 3. Value-discrepancy log (CSV value chosen first, drift noted)

| # | Item | CSV uses | Drift |
|---|------|----------|-------|
| 1 | Tile size | 60 m (spec/extract/stage-1) | HTML code TILE=36 |
| 2 | Sprint noise | 28 m (PRD/spec) | HTML emits 24; stage-1 range 24-28 |
| 3 | Pistol noise | 90 m (PRD/spec) | HTML emits 72; stage-1 range 72-90 |
| 4 | Glass noise | 110 m (PRD/spec) | HTML emits 92; stage-1 range 92-110 |
| 5 | Vault alarm | 38 m (FROZEN section 5, measured HTML) | spec text said 35 |
| 6 | Cover mult / sight | 0.25x / 5.5 m (FROZEN section 5, measured HTML) | spec text said 0.15x / 5 m |
| 7 | Exit siren countdown | 6 s (spec) | HTML uses 4.0 s |
| 8 | Sniper exposure | 1.5 s (extract/spec) | HTML uses 1.6 s |
| 9 | Canal pulse | 2.5 s (extract/spec) | HTML period 2.6 s, hot when phase>1.7 |
| 10 | Horde cells | B3/C3/D3/E3 (spec Phase 2) | HTML spawns 25 zombies inside buildings |
| 11 | Reserve ammo | start 48, armory 60 (HTML measured) | PRD "from crates", no numbers |
| 12 | HP regen 3.5/s after 5.5 s | included, flagged html-only | PRD/spec silent |
| 13 | Checkpoint rule | fuse prereq + r6.2 (HTML) + spec teammate rule | HTML omits teammate check |

## 4. Non-CSV geometry notes for levelgen

- C4 water rect: x 131..181, z 201..219 (50x18 plane at (156,210)), kill logic in
  TRAP_ELECTRIC params. Stepping stones (2.3x2.3, h 0.48) at x = 136,143,150,157,164,
  z = 208 (from HTML loop `i=-14..14 step 7`, tile-agnostic offsets).
- Overpass stairs/ramp visuals, lamps, crates, jungle trees: decoration, S5+.

## 5. Integration resolutions + extras for S3/S4 (parent, S1 close)

- TILE frame: 60 m binding (spec/extract/stage-1); HTML TILE=36 ignored except fractional sectorPos args (transfer directly).
- Frozen wins over spec text: vault alarm 38 m, cover 0.25x, covered sight 5.5 m (measured HTML actuals; PRD.md updated).
- URCBalanceData key names rule Balance.csv (PascalCase, no header row). Extras below are NOT in Balance.csv -- promote in S3/S4 if adopted: pistol_reserve_start 48 / armory 60, pistol_fire_cd 0.24 s, interact_r 4.8 (player default updated), checkpoint_r 6.2, checkpoint_heal 100%, companion_hp 100, zombie_hp 50 (kinds 42/50/65), exit_siren 6 s, hp_regen 3.5/s after 5.5 s (HTML-ONLY -- S5 balance decision: cut or keep), hardcore pre-D2 full reset / post-D2 one respawn, win = player alive (bonus all-5).
- Native marker extents/params wiring for cover/trap/objective/horde: S2/S3/S4 (levelgen places markers; behavior classes land with their stages).
- Walls.csv has no rotation (all axis-aligned); overhead kinds ride on ymin (gen_ruined_city.py patched with _normalize + ymin).
