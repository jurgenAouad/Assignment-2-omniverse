# create_multiple_animations.py

import os
from pxr import Usd, UsdGeom, Sdf
#initiate paths
ASSIGN1_USDA_DIR = "C:/Users/test/Documents/Assignment1/usda"
ANIM_FILE        = os.path.join(ASSIGN1_USDA_DIR, "animated_robot.usda")
OUT_FILE         = os.path.join(ASSIGN1_USDA_DIR, "multiple_animations.usda")
os.makedirs(ASSIGN1_USDA_DIR, exist_ok=True)

# new stage and set frames
stage = Usd.Stage.CreateNew(OUT_FILE)
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(192)

# Root xform
root = UsdGeom.Xform.Define(stage, "/MultiAnim")
stage.SetDefaultPrim(root.GetPrim())

# method to instance
def add_instance(name, layerOffset=None, translate=(0,0,0)):
    inst = UsdGeom.Xform.Define(stage, f"/MultiAnim/{name}")
    inst.AddTranslateOp().Set(translate)
    refs = inst.GetPrim().GetReferences()
    if layerOffset:
        refs.AddReference(
            ANIM_FILE,
            "/Robot",
            Sdf.LayerOffset(**layerOffset)
        )
    else:
        refs.AddReference(
            ANIM_FILE,
            "/Robot"
        )



# Original playback
add_instance("Original",
             layerOffset=None,
             translate=(0.0, 0.0, 0.0))

# Shifted by +48 frames
add_instance("Shifted",
             layerOffset={"offset": 48},
             translate=(5.0, 0.0, 0.0))

# Half-speed playback 
add_instance("HalfSpeed",
             layerOffset={"scale": 2.0},
             translate=(10.0, 0.0, 0.0))


stage.GetRootLayer().Save()
