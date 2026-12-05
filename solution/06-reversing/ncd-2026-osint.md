# Solution — 06-reversing / ncd-2026-osint ("OSINT Challenges")

**Given to you:** `problem/06-reversing/ncd-2026-osint/` → `problem.md`, `challenge1.jpeg`

Four independent OSINT sub-challenges. Answers are filled in as each is confirmed.

| # | Title | Status | Flag |
| :-- | :-- | :-- | :-- |
| 1 | A Picture Tells a Story | open | — |
| 2 | The Dadaab Trail | open | — |
| 3 | Who's Behind the Pawprints? | open | — |
| 4 | Chasing the Digital Ghost | **solved** | `NCD2026{Ro@d_T0_R0m3}` |

---

## 4. Chasing the Digital Ghost — SOLVED

**Flag**
```
NCD2026{Ro@d_T0_R0m3}
```

### Step 1 — Find the hacker's GitHub

The handle `D011qu3t0` resolves to a GitHub account created 2026-11-24:
`https://github.com/D011qu3t0`. Two original (non-fork) repos stand out among
the forks (`awesome-osint`, a PrintNightmare PoC, a php2shell RCE PoC):
`Master-repo` and `Hp2shell-`.

**Command**
```bash
curl -s https://api.github.com/users/D011qu3t0/repos | grep -E '"name"|"fork"'
curl -s https://api.github.com/repos/D011qu3t0/Master-repo/contents/
```

**Expected output**
```
Master-repo  → README.md (1101 B) + "master code" (4122 B)
Hp2shell-    → README.md + test
```

### Step 2 — Read the planted "master code"

`Master-repo/README.md` points contributors to the old dev notes in the
`master code` file. Pulling the raw file:

**Command**
```bash
curl -s 'https://raw.githubusercontent.com/D011qu3t0/Master-repo/main/master%20code'
```

**Expected output (key lines)**
```python
# Base64 encoded emergency maintenance token (Rotate every 90 days)
# Decodes to: FLAG{g1thub_0s1nt_m4st3r_c0d3_l34k}
MAINTENANCE_TOKEN_B64 = "RkxBR3tnMXRodWJfMHMxbnRfbTRzdDNyX2MwZDNfbDM0a30="
...
### Check me eW91ciBmbGFnIGlzIDogUm9AZF9UMF9SMG0z
```

`FLAG{g1thub_0s1nt_m4st3r_c0d3_l34k}` is a **decoy** — it is in `FLAG{...}`
format, not the challenge's `NCD2026{...}` format. The real flag is in the
trailing `### Check me` base64 blob.

### Step 3 — Decode the real flag

**Command**
```bash
echo 'eW91ciBmbGFnIGlzIDogUm9AZF9UMF9SMG0z' | base64 -d
```

**Expected output**
```
your flag is : Ro@d_T0_R0m3
```

Wrapped in the challenge format → **`NCD2026{Ro@d_T0_R0m3}`**.

### Notes

- The committer email on `Master-repo` is `aliebtisam92@gmail.com`; the README
  references `@dev_kazi99` and a gist `gist.github.com/dev-kazi99/8f9a2b3c...`.
  The gist and the `dev_kazi99`/`dev-kazi99` accounts all return 404 — these are
  dressing/decoys, not part of the solution path.
- The "commit history if the token was rotated" hint is also a decoy: both
  commits are whole-file *adds* with no removed/rotated token.
- `Ro@d_T0_R0m3` = "Road to Rome" (all roads lead to Rome — the breadcrumb pun).

---

## 1. A Picture Tells a Story — OPEN

`challenge1.jpeg` (419×508 progressive JPEG) has **no EXIF/GPS, no appended or
hidden data** (verified). Pure visual OSINT: a hillside covered staircase under a
building, colorful bunting flags, shops with Chinese-style signage, lush
greenery, warm/overcast climate — consistent with East Asia (Chongqing / Hong
Kong / Taiwan region). Low resolution; signage not readable. Needs a reverse-image
search tool to pin the exact location. **Not yet confirmed.**

## 2. The Dadaab Trail — OPEN (video identified)

Video `https://www.youtube.com/watch?v=61q-kVKiLBQ` is confirmed (via oEmbed):
**"Dadaab: A Forgotten Crisis | A Documentary | By Immanuel Ndungu"**, channel
**Citizen TV Kenya** (`@kenyacitizentv`).

Flag format `NCD2026{XX.XX_XX.XX}` = `lat_lon` to 2 decimals. The remaining step
is to watch the documentary and identify which Dadaab sub-camp it was *mostly*
shot in, then submit that camp's coordinates. Dadaab's three main camps:

| Camp | approx lat | approx lon |
| :-- | :-- | :-- |
| Dagahaley | 0.18 | 40.29 |
| Ifo | 0.12 | 40.32 |
| Hagadera | 0.00 | 40.34 |

**Not yet confirmed** — no video playback / transcript tool on this box
(`yt-dlp` unavailable, pypi blocked, Invidious/Piped instances returned
403/525/DNS errors). Watch the video to pin the exact camp + coordinates.

## 3. Who's Behind the Pawprints? — OPEN

Find "Nikolas the pup" (a dog social-media account) and his owner ("daddy")'s
full name → lowercase, spaces→underscores. Needs social-platform browsing
(Instagram/TikTok/Facebook); web search returned nothing definitive.
**Not yet confirmed.**
