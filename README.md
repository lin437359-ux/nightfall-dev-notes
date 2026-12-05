# Music & Ghost Assets

Audio and "ghost shadow" visual assets collected from the Unity game project **夜尽之前 (Before the Night Ends)**, packaged for reuse and archiving.

> 中文说明见 [`先看这里.txt`](先看这里.txt)。完整清单（用途、尺寸、时长、SHA256）见 [`素材清单.csv`](素材清单.csv)。

## Contents

```
01_音乐/ (Music)
├── 01_制作的三段试听曲/    3 script-synthesized 30s preview tracks (WAV)
└── 02_游戏使用与历史曲目/  4 OGG tracks used in-game + 1 user-provided WAV
02_鬼影/ (Ghost Shadow)
├── Pose_00..02.png          3 AI-generated 1024×1536 RGBA ghost poses
├── *.png.meta               original Unity importer settings
└── ShadowGhost.mat          ghost material
03_制作与来源记录/ (Production & Provenance)
├── build_player_music.py    synthesizer script for the 3 preview tracks
├── RenderedGhostBillboard.cs ghost billboard renderer
├── ShiftInteractionSounds.cs runtime sound synthesis (incl. TensionBed)
├── audio_build_report.json
└── AUDIO_SOURCES.md
素材试听与预览.html          local preview page (open in a browser)
```

## Notes

- **Files are kept byte-for-byte**: original filenames, original audio (no re-encoding), original alpha channel (no redraw).
- The three `Player_01..03` tracks are 30-second previews synthesized by Python; the generator script was written with AI assistance. They are **not** direct output of a music-generation model.
- `Player_04_UserMusic.wav` is user-provided and is the room player's default track.
- The five `MUS_*.ogg` tracks already existed in the project; no record of their author or generation method was found, so they are **not** claimed to be AI-generated.
- The ghost poses are AI-generated textures, randomly picked by `RenderedGhostBillboard.cs` and billboarded toward the player. To move them back into Unity, drop the folder into `Assets/Resources/GhostShadow`.
- Not included: menus, ending art, models, and other sound effects (alarms, chewing). Old Blender-rendered `GhostSpirit/Frame_*.png` frames are historical and were deliberately excluded.

## License

No license is attached yet — treat as all rights reserved until one is added.
