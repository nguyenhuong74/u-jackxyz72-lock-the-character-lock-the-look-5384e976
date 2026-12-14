"""Write one reusable AI-video formula that locks an animated character."""

import os

ENTRY = (
    "LOCK THE LOOK. Anchor:[NAME]=Pip,3-heads,round face,teal bob+star clip,"
    "mustard hoodie,red shoes."
    "1)REF SHEET:front/side/back/¾+6 exprs,white bg→hero;paste anchors "
    "verbatim:face/hair/outfit/palette-hex/proportions;never recolor."
    "2)SHOT:'[NAME+anchors],[action+expr],[WS/MS/CU,lens,move],[place+props],"
    "[light dir/temp],cel' Neg:extra fingers,morph face,outfit change,text."
    "3)CONTINUITY:fixed seed;hero+last-frame refs(.7-.85);LoRA/adapter if "
    "supported(15-25 crops,wt.8);lock wardrobe/props/bg palette;5s shots from "
    "last frame;match-cut eyeline/action."
    "4)SOUND:1 voice(age/pitch/accent/pace;bright child 150wpm),same preset;"
    "TTS first,≤12 words/line,.3s pauses;lip-sync to TTS;ambience-28dB,"
    "music-18dB ducked under dialogue,SFX on action,voice-14LUFS."
    "5)QC:reject drift/hands/flicker;inpaint/regen seed+1;deflicker;"
    "interp.24→48 pans only;upscale2× last;H.2641080p24 CRF16,AAC320k."
    "FIX:drift→↑ref/LoRA,↓motion;outfit swap→anchors+neg;mushy mouth→shorter "
    "lines;flicker→lock light;voice wobble→same preset."
)


def validate(text):
    """Gate: 1-1000 chars, non-blank, no control chars except newline."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be blank")
    for ch in text:
        if ord(ch) < 32 and ch != "\n":
            raise ValueError("control character in entry: %r" % ch)
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
