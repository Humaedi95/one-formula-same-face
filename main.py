"""One Formula, Same Face: a reusable AI image recipe."""

import os

ENTRY = """ONE FORMULA,SAME FACE—copy LOCKs verbatim,swap slots only.
FACE Mara Venn,32: long-oval,high cheekbones,narrow jaw; deep-set almond hazel eyes,1-eye gap; straight thick low brows; narrow nose,upturned tip; thin upper/full lower lip,left smirk; warm-olive porous skin,freckles; black center-part,sharp hairline,widow's peak; mole under right eye,scar in left brow tail.
STYLE+LIGHT: 35mm film,muted teal/amber,soft grain; key left 45° 3200K,cool 5600K rim right,deep shadow; no beauty filter/plastic skin/extra fingers/drift.
TEMPLATE [FACE]+[STYLE+LIGHT]+{scene=rainy alley}{pose=chin level}{wardrobe=rust trench}{camera=85mm close-up}; new face: swap features once,keep light exact.
SCENES 1 Alley:mole/scar,teal/amber,key left. 2 Desert diner:almond eyes/peak,coat off,rim right. 3 Snow roof:narrow jaw/freckles,scarf on,same grain.
CHECK eyes/gap same? mole/scar sides? 5 fingers/hand? key left,rim right? no palette creep? pores/grain,not plastic? Fail=regenerate,never edit LOCK."""


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    # Prefer the gate path /output/entry.txt; fall back to ./output/entry.txt
    # only when /output cannot be created or written.
    try:
        write_entry("/output")
    except OSError:
        write_entry("output")


if __name__ == "__main__":
    main()
