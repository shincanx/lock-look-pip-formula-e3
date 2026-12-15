import os

TEXT = """LOCK-LOOK - Pip,9: round face,3 left-cheek freckles,copper bob,teal bow(#0E7C7B),mustard overalls(#E3A008),red sneakers,head:body 1:3.5.
1 SHEET: front/side/back/3-4+6 expressions+walk,flat light;approve 1 hero;LoRA/adapter on 20 crops(512px,caption PipAnchor) or hero as ref each shot.
2 SHOT: [PipAnchor verbatim]+[one action]+[35mm,eye-level,push-in]+[window light]+[flat 2D,no grain] NEG:extra fingers,wardrobe/hair change,photoreal,blur,text.
3 CONTINUITY: same seed family,ref 0.75-0.85,locked outfit/prop/bg plates;5s shots,last frame=next first,match eyeline/direction;check freckles+bow each cut.
4 SOUND: one saved TTS/clone voice(bright child,pitch+2st),all lines first,-16LUFS,2.5 words/s,0.4s pauses;viseme lip-sync,shift 80ms steps;room tone,music ducked -12dB,SFX on action beats.
5 FINISH: frame-step faces/hands,inpaint drift,deflicker,interpolate 24fps,upscale 2x 1080x1920,H.264 12Mbps.
FIX: drift>raise ref;flicker>lower motion;lip-off>re-time;colour>match hero."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
