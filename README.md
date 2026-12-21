# nightfall-dev-notes

Working files and notes for **夜尽之前 (Before the Night Ends)** — the dark room scene:
the audio it plays, the ghost overlay it renders, and the scripts that drive both.

Most of this is here so I stop re-deriving it every time I open the project.

## Layout

```
notes/                      things I keep looking up
├── unity-import-cheatsheet.md   audio / sprite / material import settings
└── audio-looping.md             getting a music bed to loop without a seam
scripts/
└── file_manifest.py        size + mtime + SHA256 for a folder, CSV out
01_音乐/                     the tracks: 3 short synthesized previews,
                            1 user-provided WAV, 5 in-game OGGs
02_鬼影/                     3 ghost pose PNGs (1024×1536, RGBA) + Unity .meta + .mat
03_制作与来源记录/            build script for the previews, billboard renderer,
                            runtime sound synthesis, audio build report
04_面板与机械件/              4 sci-fi panel / part images, renamed and catalogued
├── Panel_01_Orbs.jpg           3 coloured orb valves (gold / teal / purple)
├── Panel_02_Gauge.jpg          3 round buttons + linear gauge strip
├── Module_01_GlowSlot.jpg      vertical module with a cyan glowing slot
├── Part_01_Actuator.png        metal T-shaped actuator, RGBA with alpha
└── README.md                   per-image notes
素材试听与预览.html           open in a browser to audition everything
素材清单.csv                  per-file purpose, dimensions, duration, SHA256
先看这里.txt                  short Chinese guide to the folders
```

## Quick notes

- The three `Player_01..03` WAVs are 30-second previews rendered by `build_player_music.py`
  (Python synthesis, script written with AI assistance). Not model output.
- The five `MUS_*.ogg` clips predate this folder; no author or generation record was kept,
  so they are treated as unknown-provenance and not assumed to be generated.
- Ghost poses go back into Unity at `Assets/Resources/GhostShadow`; `RenderedGhostBillboard.cs`
  picks one at random and faces it at the player.
- The four panel/part images in `04_面板与机械件/` were provided by the user; how they were
  made is not recorded. They were only renamed and moved into the folder — no recompression
  or cropping. Three are JPEG on white backgrounds; only `Part_01_Actuator.png` has alpha.
- `scripts/file_manifest.py` is what I use before/after re-packaging a folder — diff the two
  CSVs and anything that moved or got re-encoded shows up immediately.

## License

Nothing here is licensed for reuse yet; treat as all rights reserved.
