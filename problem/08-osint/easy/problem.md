# 🕵️ OSINT — Easy: "Say Cheese"

> 🟢 **Difficulty:** Easy · 🏷️ `exiftool` `metadata` `exif`

## Scenario

A field operative posted a photo. The picture itself is boring teal — but
cameras and editors stamp all sorts of hidden metadata into image files. Dig
through the EXIF and you'll find what was left behind.

## Provided

- `photo.jpg` — the posted image

## Task

1. Read all metadata embedded in the image.
2. Find the field that contains the flag (and notice the GPS + author leftovers too).

**Flag:** the value hidden in the metadata (`NCD2026{...}`)
