# Unity import cheat sheet

Short notes I keep re-looking-up when importing audio and sprites into the room scene.

## Audio (WAV / OGG)

| Setting | Music | One-shot SFX |
|---|---|---|
| Load Type | Streaming | Decompress On Load |
| Compression | Vorbis, quality 70–90 | PCM or ADPCM |
| Force To Mono | off | on for positional sounds |
| Preload Audio Data | off for long tracks | on |

- A `.meta` file next to a clip holds these settings. Copying the clip **without** its `.meta`
  makes Unity re-import with defaults, which silently resets `Load Type` and loop points.
- For seamless loops on OGG, enable `Loop` on the `AudioSource`, not on the importer; the
  importer's loop flag only matters for `AudioClip` created at build time.
- If a stinger sounds cut off, check `Load In Background` — Streaming clips can start late on
  first play. Preload the source, or cache the clip in a dictionary on scene load.

## Sprites / billboards

- Texture Type `Sprite (2D and UI)`, Compression `None` while iterating; switch to
  `High Quality` + `Compress on import` for builds.
- Keeping the alpha channel intact matters more than the colour depth for ghost overlays —
  `Generate Mip Maps` on a billboard produces halos at distance; turn it off for flat sprites.
- `Alpha Is Transparency` should be on when there is straight (non-premultiplied) alpha,
  otherwise edge pixels darken against a bright background.
- Billboard material: `Unlit/Transparent` or a custom shader that ignores lighting, otherwise
  the quad picks up scene fog and looks grey.

## Materials

- `.mat` files reference shaders by GUID. Moving the folder without the matching shader
  package turns the material pink (shader missing) — check `Assets/Resources` first.
- Duplicate `.mat` + `.mat.meta` should be kept together; dropping only the `.mat` gives a new
  GUID and breaks references from prefabs.

## Handy menu paths

- `Edit > Project Settings > Audio` — global mixer, DSP buffer size.
- `Window > Rendering > Lighting` — bake settings when a sprite is lit by mistake.
- `Assets > Import New Asset` vs drag-and-drop: the latter can pick up the wrong `.meta`
  if a same-named file already exists.
