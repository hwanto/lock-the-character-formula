import os

head_block = (
    "LOCK THE LOOK: fill [], reuse verbatim.\n"
    "1 SHEET: front/side/3-4,full body,6 expressions,4 poses. "
    "Anchors:[name,age/build,face/eyes,hair+hex,skin,outfit+palette hex,"
    "proportions e.g.3-heads,mark/prop]. Freeze anchors.\n"
    "2 SHOT:'[name+anchors],[action/emotion],[place/time],"
    "[camera shot/lens/move],[light],[style],seed[N],ref attached.' "
    "Negative:'new face/hair/outfit,extra fingers,warped text,morph,flicker.'\n"
    "3 HOLD: same seed+ref every shot; LoRA/adapter if supported "
    "(15-30 crops); lock wardrobe/props/bg; "
    "end-frame A=start/ref B; cut on action; match eyeline/direction.\n"
)

tail_block = (
    "4 VOICE: one profile[age/accent/pitch/pace], fixed actor/TTS; "
    "script 2.2 words/s, mark pauses; dialogue first, "
    "lip-sync to it; ambience -24dB, duck music, SFX on seen action.\n"
    "5 FINISH: edit>2x upscale>interpolate 24/30fps if smooth>"
    "denoise/deflicker; export 1920x1080/1080x1920 H.264 CRF18,-14LUFS.\n"
    "FIX drift>up ref/LoRA,shorten shot; outfit swap>repeat anchor; "
    "voice shift>reset profile; flicker>less motion."
)


def emit_entry():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(head_block + tail_block)


if __name__ == "__main__":
    emit_entry()
