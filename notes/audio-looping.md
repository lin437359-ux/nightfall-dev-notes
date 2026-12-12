# Audio looping notes

Working notes on making short music beds loop without an audible seam in Unity.

## Where the seam comes from

- Encoders pad the start/end of a compressed clip with silence. Vorbis is usually fine, but
  MP3 adds 26–50 ms of padding that cannot be trimmed at runtime.
- Sample rate mismatch between two clips (44.1 kHz vs 48 kHz) forces a resample that can
  shift the loop point by a fraction of a frame.

## What works

1. Render the loop so the tail decays into the head — bounce one extra bar of the intro at
   the end, then cut on a zero crossing.
2. Import as OGG with `Load Type = Streaming`, set the loop on the `AudioSource`.
3. If the seam is still audible, place two sources and crossfade the last 100 ms by hand:

```csharp
// Rough crossfade, both sources on the same clip, offset by length.
float t = Time.time % clip.length;
a.time = t;
b.time = (t + clip.length - fade) % clip.length;
b.volume = Mathf.Clamp01((clip.length - t) / fade);
```

## Things that did not work

- `AudioSource.loop` on a Streaming clip with `Preload Audio Data` off: the first loop
  sometimes starts with a gap while the stream re-opens.
- Trimming silence in Audacity and re-encoding: the re-encode re-adds padding, so the seam
  comes back at a slightly different place.
- Pitch-shifting a loop to match a second track: the loop point drifts, because the pitch
  shift changes effective length.
