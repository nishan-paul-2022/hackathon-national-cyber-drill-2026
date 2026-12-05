# 🔬 Reverse Engineering — "Scattered Image"

> 🟠 **Difficulty:** Medium · 🏷️ `ghidra` `objdump` `pe` `cpp` `stb_image` `splitmix64` `fisher-yates` `python`
>
> 🏆 Reverse Engineering challenge from the **National Cyber Drill 2026**
> (BGD e-GOV CIRT). Flag format: `NCD2026{...}`.

## Scenario

Someone scrambled an image file (`scrambled.jpg`). There is an executable
(`Scattered Image.exe`) that is supposed to fix it — but it is **not running
properly**. Your objective is to reverse-engineer the executable, work out how it
un-scrambles the image, and recover the original.

The flag is written inside the original (un-scrambled) image.

## Provided

- `scrambled.jpg` — a `721x277` RGB JPEG whose pixels have been shuffled.
- `Scattered Image.exe` — a 64-bit Windows console program (PE32+, MinGW/g++,
  built on top of `stb_image` / `stb_image_write`). It prompts for a file path,
  loads it, and is meant to write `solved.jpg` — but the output is never saved.

## Task

1. Analyse `Scattered Image.exe` and find the routines that scramble / fix the
   image (`scrambleJpegPixels`, `fixJpegPixels`, `buildPermutation`).
2. Identify the pixel permutation: the PRNG, its seed, and how the permutation
   is built and applied.
3. Spot why the executable "does not run properly" (the fix routine computes the
   un-scrambled buffer but never writes it out).
4. Re-implement the inverse permutation yourself, un-scramble `scrambled.jpg`,
   and read the flag off the recovered image.

**Flag:** the text shown in the recovered image → `NCD2026{...}`
