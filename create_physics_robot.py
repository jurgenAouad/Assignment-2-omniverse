from pxr import Usd, UsdGeom, UsdShade, UsdPhysics, Gf

# initiate the stage
stage = Usd.Stage.CreateNew(
    "C:/Users/test/Documents/Assignment1/usda/physics_robot.usda"
)
stage.SetStartTimeCode(1)
stage.SetEndTimeCode(192)

#reference the robot + add 5 units up
robot = UsdGeom.Xform.Define(stage, "/Robot")
robot.GetPrim().GetReferences().AddReference(
    "C:/Users/test/Documents/Assignment1/usda/animated_robot.usda",
    "/Robot"
)
UsdGeom.XformCommonAPI(robot).SetTranslate((0.0, 5.0, 0.0))

#apply physics to the robot
robotPrim = robot.GetPrim()
UsdPhysics.RigidBodyAPI.Apply(robotPrim)
UsdPhysics.CollisionAPI.Apply(robotPrim)

# create plane
groundXf = UsdGeom.Xform.Define(stage, "/Ground")
UsdGeom.XformCommonAPI(groundXf).SetScale((50.0, 1.0, 50.0))
plane = UsdGeom.Mesh.Define(stage, "/Ground/plane")
plane.CreatePointsAttr([
    Gf.Vec3f(-0.5, 0.0, -0.5),
    Gf.Vec3f( 0.5, 0.0, -0.5),
    Gf.Vec3f( 0.5, 0.0,  0.5),
    Gf.Vec3f(-0.5, 0.0,  0.5),
])
plane.CreateFaceVertexCountsAttr([4])
plane.CreateFaceVertexIndicesAttr([0,1,2,3])
UsdPhysics.CollisionAPI.Apply(plane.GetPrim())


matPrim = UsdShade.Material.Define(stage, "/PhysicsMaterial").GetPrim()
matAPI = UsdPhysics.MaterialAPI.Apply(matPrim)
# set attributes
matAPI.CreateStaticFrictionAttr().Set(1.0)
matAPI.CreateDynamicFrictionAttr().Set(0.7)
matAPI.CreateRestitutionAttr().Set(0.9)

UsdShade.MaterialBindingAPI(robotPrim).Bind(UsdShade.Material(matPrim))

stage.GetRootLayer().Save()
