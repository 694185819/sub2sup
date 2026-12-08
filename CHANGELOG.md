# Changelog

## v1.7.2 (2026-12-09)

- Corrected the export button layout from side-by-side to a vertical stack:
  "导出设置…" on top and "导出为 SUP…" below, using a compact half-height
  style so the pair stays close to the original toolbar footprint.
- The "每次设置" switch remains beside the stacked pair.

## v1.7.1 (2026-12-09)

- Split the export toolbar button into two equal-width buttons:
  "导出设置…" and "导出为 SUP…". The settings dialog has a visible toolbar
  entry again while one-click export remains available.
- Added a "每次设置" switch beside the two buttons (persisted). When enabled,
  both the button and `Ctrl+E` open the export settings dialog; when disabled,
  they use the one-click export path.
- This addresses the missing settings entry introduced by the v1.7.0
  one-click export change.

## v1.7.0 (2026-12-09)

- The subtitle list now supports plain left-button drag selection: press on a
  row and drag up/down to select a contiguous range, without Ctrl/Shift.
  Ctrl/Shift multi-selection is still available.
- Added a scrollable "Activity log" panel at the bottom right. It records file
  loading, removals/restores, image edits, batch edits, merges, undo, and every
  export with its self-check summary.
- Export is now one-click by default: it writes next to the source (using
  `_1`, `_2` when needed) and shows progress in the status bar instead of
  opening a setup dialog. Advanced settings remain under
  "File → Export settings…" (`Ctrl+Shift+E`).
- Added "File → Open output folder after export" (persisted). Export itself
  no longer shows a result popup.

## v1.6.1 (2026-12-09)

- Fixed batch absolute-position operations using the reference image's
  post-operation origin instead of its origin when the batch started. This
  affected batch crop/erase in "Same absolute screen area" mode when the
  reference image came before other selected images.

## v1.6.0 (2026-12-09)

- Batch image editing: select multiple rows before opening "Edit image…".
  The editor shows a checklist of the selected segments (with thumbnails and
  times). Batch crop/erase applies the same operation to every checked image,
  with relative-within-image or absolute-screen position modes. Includes
  "Batch reset to original" and one-level "Undo last batch".
- Batch panel and current image are independent: an image can be checked for
  batching while the large preview remains the reference for the selection.
- The existing single-segment crop/erase/undo/reset behaviour is unchanged.

## v1.5.0 (2026-12-09)

- Merge consecutive duplicate segments: select two or more adjacent rows and
  right-click → "Merge selected (keep first)". The start/end times are merged,
  the first bitmap is kept, and the rest are marked removed; Undo restores both
  the timing and the removed rows. The Edit menu and `Ctrl+M` also work.
- Export now uses the timing shown in the list for every segment, so merged
  time ranges are honoured even when the kept segment has no bitmap edit.
- Added a visible "Check for updates" toolbar button. The update dialog now
  verifies the downloaded exe and, when running the single-file build,
  automatically replaces and restarts without a second confirmation.

## v1.4.0 (2026-12-09)

- New per-segment bitmap editor (VobSub, text and PGS input):
  - drag a selection and crop to the body text, preserving the original
    on-screen position;
  - erase watermarks/credits by making the selection transparent;
  - fit/100%/200%/400% zoom, numeric selection coordinates, undo and
    "reset to original image";
  - edited segments are marked with `*`; preview, thumbnail and export use
    the edited bitmap; edits are re-quantized with a compact palette.
- Core bitmap-edit self-test added to `tests/run_all.py`.

## v1.3.2 (2026-11-29)

- PGS composition-state parsing now uses the top two bits of the PCS state
  byte. Object and palette caches are retained across Normal, Acquisition
  Point and Epoch Continue display sets, and cleared only at Epoch Start
  (following the FFmpeg/libse semantics). This improves streams whose later
  display sets reference objects/palettes from earlier ones.
- Object data is snapshotted per display set, so a later fragment update cannot
  retroactively change an earlier subtitle.
- Test scripts force UTF-8 stdout; the Windows GitHub Actions console no
  longer fails on Chinese test output (PYTHONIOENCODING is also set in CI).

## v1.3.1 (2026-11-29)

- PGS input now snapshots the active palette per display set, so palette-update
  animations use the palette that belongs to each frame.
- Added PGS palette-id tracking; single-object PGS with palette index 255 is
  composed through RGBA instead of producing an empty bitmap.
- Fixed clipping of PGS objects that extend past the frame edge.
- `write_sup` accepts generators and streams one item at a time (one-item
  lookahead for clears); GUI/CLI exports no longer hold every 4K bitmap in RAM.
- Fixed CLI decode progress when `--limit` is used.
- Removed machine-specific external-tool paths; auto-detection scans
  `<drive>:\ass-sup` and remembers manual paths.
- VSFilter advanced render now requires a `*Mod*.dll` VSFilterMod build and
  reports missing AviSynth/components clearly.
- Fixed duplicate translation key, unused imports/variables; Ruff `F/B/E9`
  clean; added `ruff.toml`, Windows GitHub Actions tests, `tests/run_all.py`,
  this changelog and `--version`.

## v1.3.0

- PGS `.sup` input: preview, delete, re-export.
- Optional VSFilter advanced renderer via easyavs2bdnxml + VSFilterMod +
  AviSynth; handles drawings, move/t animation, rotation and karaoke.
- `demo/demo.sup`, `tests/sup_selftest.py`, CLI `--vsrender`.

## v1.2.1

- SRT/VTT/MicroDVD automatic line wrapping.
- ASS letter spacing, rectangular `\clip`/`\iclip`, `\blur`/`\be`.
- `tests/text_selftest.py`.

## v1.2.0

- Text subtitle support: ASS/SSA/SRT/WebVTT/MicroDVD.
- 4K native text rendering and HDR brightness presets.

## v1.1.2

- Automatic GitHub update check, download, replace-and-restart.

## v1.1.1

- Drag-and-drop files into the application window.

## v1.1.0

- UHD HDR profile, HDR brightness presets, experimental 4K PGS.

## v1.0.x

- VobSub `.idx/.sub` to PGS, preview/delete/export, bilingual UI.
