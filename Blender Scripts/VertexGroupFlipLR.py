""" VertexGroupFlipLR

Swap left and right in the active object's vertex group names:
    Blender style      Thigh.L          <-> Thigh.R
    Starfield bones    faceBone_L_Cheek <-> faceBone_R_Cheek
    camel-case sides   squintL          <-> squintR
    words              eyeLeft          <-> eyeRight
Groups with no side in their name (Chest.C, faceBone_C_Chin) are left alone.
"""

import re
import bpy

_SIDE = re.compile(
    r"\.(?P<dot>[LR])$"                        # Blender: Thigh.L
    r"|(?<![A-Za-z0-9])(?P<pre>[LR])(?=_)"     # Starfield bones: faceBone_L_Cheek
    r"|(?<=[a-z0-9])(?P<camel>[LR])(?=_|$)"    # Starfield keys: eyeClosedR, squintL_cheekRaiserL
    r"|(?P<word>Left|Right)")                  # gaze/jaw keys: eyeLeft, jawRight
_SWAP = {"L": "R", "R": "L", "Left": "Right", "Right": "Left"}


def flip_name(name):
    def sub(m):
        if m.group("dot"):
            return "." + _SWAP[m.group("dot")]
        return _SWAP[m.group(0)]
    return _SIDE.sub(sub, name)


def rename_all(items):
    """Rename every item to its flipped name. Two passes, so swapped pairs never collide."""
    todo = [(it, flip_name(it.name)) for it in items if flip_name(it.name) != it.name]
    for i, (it, _) in enumerate(todo):
        it.name = f"__flip_lr_{i}__"
    for it, new in todo:
        it.name = new
    return todo


v_groups = bpy.context.active_object.vertex_groups
todo = rename_all(v_groups)
print(f'done: {len(todo)} of {len(v_groups)} vertex groups renamed')
