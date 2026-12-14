[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/nguyenhuong74/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/nguyenhuong74/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

# Lock the Character, Lock the Look

A stdlib-only Python program that writes one reusable AI video formula
(993 characters) for keeping an original animated character recognizable
across scenes, shots, expressions and poses, with a steady voice, clean
sound and a polished finish.

## Entry text

> LOCK THE LOOK. Anchor:[NAME]=Pip,3-heads,round face,teal bob+star clip,mustard hoodie,red shoes.1)REF SHEET:front/side/back/¾+6 exprs,white bg→hero;paste anchors verbatim:face/hair/outfit/palette-hex/proportions;never recolor.2)SHOT:'[NAME+anchors],[action+expr],[WS/MS/CU,lens,move],[place+props],[light dir/temp],cel' Neg:extra fingers,morph face,outfit change,text.3)CONTINUITY:fixed seed;hero+last-frame refs(.7-.85);LoRA/adapter if supported(15-25 crops,wt.8);lock wardrobe/props/bg palette;5s shots from last frame;match-cut eyeline/action.4)SOUND:1 voice(age/pitch/accent/pace;bright child 150wpm),same preset;TTS first,≤12 words/line,.3s pauses;lip-sync to TTS;ambience-28dB,music-18dB ducked under dialogue,SFX on action,voice-14LUFS.5)QC:reject drift/hands/flicker;inpaint/regen seed+1;deflicker;interp.24→48 pans only;upscale2× last;H.2641080p24 CRF16,AAC320k.FIX:drift→↑ref/LoRA,↓motion;outfit swap→anchors+neg;mushy mouth→shorter lines;flicker→lock light;voice wobble→same preset.

## Run

```sh
python3 main.py
```

This validates the entry text and writes it (plus a trailing newline) to
`/output/entry.txt`, creating `/output` if needed.

## Validation

`validate()` in `main.py` enforces the gate before writing: the text must be
1–1000 characters, non-blank, and contain no control characters (other than
newline). It raises `ValueError` otherwise, so an invalid entry is never
written.
