# create_animated_robot.py

import os
from pxr import Usd, UsdGeom, Gf

#initiate paths
ROBOT_USDA = "C:/Users/test/Documents/Assignment1/usda/robot.usda"
OUT_DIR    = "C:/Users/test/Documents/Assignment1/usda"
OUT_USDA   = os.path.join(OUT_DIR, "animated_robot.usda")
os.makedirs(OUT_DIR, exist_ok=True)

# create stage
stage = Usd.Stage.CreateNew(OUT_USDA)
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(192)

#Reference robot
root = UsdGeom.Xform.Define(stage, "/Robot")
root.GetPrim().GetReferences().AddReference(ROBOT_USDA, "/Robot")
stage.SetDefaultPrim(root.GetPrim())


#base spin
baseXf = UsdGeom.Xformable(stage.GetPrimAtPath("/Robot/Base"))
baseOp = baseXf.AddRotateXYZOp(opSuffix="BaseSpin")
baseOp.Set(Gf.Vec3f(0.0, 0.0, 0.0), Usd.TimeCode(1))
baseOp.Set(Gf.Vec3f(0.0, 0.0, 360.0), Usd.TimeCode(192))

# twist up
uaXf = UsdGeom.Xformable(stage.GetPrimAtPath("/Robot/UpperArm"))
twistOp = uaXf.AddRotateXYZOp(opSuffix="UpperTwist")

twistOp.Set(Gf.Vec3f(0.0, 0.0, 0.0), Usd.TimeCode(1))
twistOp.Set(Gf.Vec3f(0.0, 0.0, 5.0), Usd.TimeCode(96))
# twist runs first 
ops = uaXf.GetOrderedXformOps()
uaXf.SetXformOpOrder([twistOp] + [op for op in ops if op != twistOp])

#scale method create
gXf = UsdGeom.Xformable(stage.GetPrimAtPath("/Robot/Gripper"))
scaleOp = gXf.AddScaleOp(opSuffix="GripScale")
#adjust scale
scaleOp.Set(Gf.Vec3f(1.0, 1.0, 1.0), Usd.TimeCode(1))
scaleOp.Set(Gf.Vec3f(2.0, 2.0, 2.0), Usd.TimeCode(96))
scaleOp.Set(Gf.Vec3f(1.0, 1.0, 1.0), Usd.TimeCode(192))

# ——————————————————————————————————
# 5) Save the animated USD
stage.GetRootLayer().Save()
print(f"✅ Wrote animated stage to:\n    {OUT_USDA}")
