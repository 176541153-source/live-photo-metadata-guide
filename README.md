# Apple Live Photo Metadata & Import Reference

A lightweight reference and Python CLI helper for inspecting paired **JPG + MOV** Apple Live Photo files before importing them into Apple Photos on macOS or iPhone.

If you want to convert an MP4, MOV, or GIF directly into a paired Live Photo ZIP in your browser without uploading files to a server, use the free browser tool at **[Clips to Live](https://www.clipsto.live/)**.

## How a Live Photo Pair Works

An Apple Live Photo consists of two files linked by a shared **Content Identifier** UUID:

1. **Still image (`.jpg` / `.heic`)** — stores the cover frame with Apple MakerNote tag `17` (`ContentIdentifier`).
2. **Motion clip (`.mov`)** — stores up to ~3 seconds of H.264/HEVC video + audio with QuickTime metadata key `com.apple.quicktime.content.identifier` matching the still image UUID.

When both files share the same identifier and are imported together, Apple Photos pairs them into a single Live Photo.

## Quick Verification Script

Run the included zero-dependency Python 3 script to check whether a `.jpg` and `.mov` pair contain matching Live Photo asset identifiers:

```bash
python3 check_live_photo_pair.py sample.jpg sample.mov
```

## Importing Paired Files into Apple Photos

| Platform | Steps | Notes |
|---|---|---|
| **macOS Photos** | Unzip the pair -> open **Photos** -> top menu **File → Import...** -> select **both** the `.jpg` and `.mov` together -> **Review for Import** | Check the **Imports** sidebar view to confirm the Live badge and motion playback. |
| **iPhone / iOS** | Unzip in **Files**, transfer via AirDrop from Mac Photos, or sync through iCloud Photos | Safari's share sheet saves individual files rather than auto-pairing; importing through Photos preserves pairing reliably. |

## Related Browser Tools & Step-by-Step Guides

- **[Video to Live Photo Converter](https://www.clipsto.live/)** — Convert MP4 or MOV clips up to 3 seconds into paired JPG + MOV files locally in your browser.
- **[How to Turn a Live Photo Into an Instagram Reel](https://www.clipsto.live/guides/live-photo-to-instagram-reel)** — Export as video, check 9:16 framing, cover frame, and audio before posting.
- **[How to Post a Live Photo to Instagram Stories](https://www.clipsto.live/guides/live-photo-to-instagram-story)** — Share Live Photo motion clips cleanly in Stories.
- **[How to Export a Live Photo as a Video on Mac](https://www.clipsto.live/guides/export-live-photo-as-video)** — Keep the original motion clip and sound intact.
- **[Save a Live Photo as MP4](https://www.clipsto.live/guides/save-live-photo-as-mp4)** — Produce standard H.264 MP4 output for cross-platform sharing.

## License

MIT
