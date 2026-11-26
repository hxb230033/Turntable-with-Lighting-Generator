import maya.cmds as cmds
import mtoa.utils as mutils

# create three lights in relation to an object at the origin
# get location of the top of selected maya object or group

# create placeholder object to connect lights to height
cylinder_obj = cmds.polyCylinder(name="cylinder", height=2, radius=1)

HDRI = {
    "studio":"/Users/haileybrowning/Documents/maya/HDRI/monochromestudio.exr",
    "night": "/Users/haileybrowning/Documents/maya/HDRI/nightfield.exr",
    "day": "/Users/haileybrowning/Documents/maya/HDRI/dayfield.exr",
}

class lights():

    def __init__(self):
        self.cylinder_height = 2
        self.key_exposure = 5.0
        self.key_color = (1, 0.9, 0.75)
        self.fill_exposure = 0.0
        self.rim_exposure = 2.0
        self.photo = "studio"


    def create(self):
        self.create_key_lgt()
        self.create_fill_lgt()
        self.create_rim_lgt()

    def create_fill_lgt(self):
        self.filllgt_node, self.filllgt_obj = mutils.createLocator("aiSkyDomeLight", asLight=True)
        cmds.setAttr(f"{self.filllgt_node}.aiExposure", self.fill_exposure)
        cmds.setAttr(f"{self.filllgt_node}.format", 2)

        self.sky_file = cmds.shadingNode("file", asTexture=True, isColorManaged=True, name="sky")
        cmds.setAttr(f"{self.sky_file}.fileTextureName", HDRI[self.photo], type="string")
        cmds.connectAttr(f"{self.sky_file}.outColor", f"{self.filllgt_node}.color", force=True)
        cmds.setAttr(f"{self.sky_file}.colorSpace", "Raw", type="string")
        cmds.setAttr(f"{self.filllgt_node}.camera", 0)

lgt = lights()
lgt.create()