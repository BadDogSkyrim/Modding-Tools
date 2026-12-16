"""
Step the active object to its next shape key and show every visible mesh in that pose.

1. Clear every shape key (value 0) on the active object and on all visible meshes.
2. Make the active object's next shape key active and set it to 1.
   Basis is skipped; after the last key it wraps to the first.
3. Every other visible mesh with a key of the same name gets the same value,
   and that key becomes its active key.

Run it again to step to the next key. Set STEP = -1 to step backwards.
"""

import bpy

STEP = 1


def visible_meshes():
    return [o for o in bpy.context.view_layer.objects
            if o.type == 'MESH' and o.visible_get() and o.data.shape_keys]


def clear_keys(obj):
    for kb in obj.data.shape_keys.key_blocks:
        kb.value = 0.0


targ = bpy.context.object
if not (targ and targ.type == 'MESH' and targ.data.shape_keys
        and len(targ.data.shape_keys.key_blocks) > 1):
    raise RuntimeError("Make a mesh with shape keys the active object")

keys = targ.data.shape_keys.key_blocks
others = [o for o in visible_meshes() if o != targ]
for obj in [targ] + others:
    clear_keys(obj)

# Step through 1..n-1 (skipping Basis at 0), wrapping around.
n = len(keys)
i = targ.active_shape_key_index
i = ((i - 1 + STEP) % (n - 1)) + 1 if i > 0 else (1 if STEP > 0 else n - 1)
targ.active_shape_key_index = i
key = keys[i]
key.value = 1.0
print(f"Shape key {i}/{n - 1}: {key.name}")

for obj in others:
    j = obj.data.shape_keys.key_blocks.find(key.name)
    if j >= 0:
        obj.data.shape_keys.key_blocks[j].value = key.value
        obj.active_shape_key_index = j
    else:
        obj.active_shape_key_index = 0
