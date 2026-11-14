import maya.cmds as cmds
import mtoa.utils as mutils

# create three lights in relation to an object at the origin
# get location of the top of selected maya object or group

# create placeholder object to connect lights to height
cylinder_obj = cmds.polyCylinder(name="cylinder", height=2, radius=1)

class lights():

    def __init__(self):
        self.cylinder_height = 2
        self.key_exposure = 5.0
        self.key_color = (1, 0.9, 0.75)
        self.fill_exposure = 0.0
        self.rim_exposure = 2.0


    def create(self):
        self.create_key_lgt()
        self.create_fill_lgt()
        self.create_rim_lgt()

    def create_key_lgt(self):
        self.keylgt_node, self.keylgt_obj = mutils.createLocator("aiAreaLight", asLight=True)
        cmds.xform(self.keylgt_obj, translation=(0,self.cylinder_height, 2), worldSpace=True)
        cmds.setAttr(f"{self.keylgt_node}.aiExposure", self.key_exposure)
        cmds.setAttr(f"{self.keylgt_node}.color", *self.key_color, type="double3")

    def create_fill_lgt(self):
        self.filllgt_node, self.filllgt_obj = mutils.createLocator("aiSkyDomeLight", asLight=True)
        cmds.setAttr(f"{self.filllgt_node}.aiExposure", self.fill_exposure)
    # add photo file to connect to skydome, turn off visibility

    def create_rim_lgt(self):
        self.rimlgt_node, self.rimlgt_obj = mutils.createLocator("aiAreaLight", asLight=True)
        cmds.xform(self.rimlgt_obj, translation=(0,(self.cylinder_height/2), -2), worldSpace=True)
        cmds.xform(self.rimlgt_obj, rotation=(180, 0, 0), worldSpace=True)

        cmds.setAttr(f"{self.rimlgt_node}.aiExposure", self.rim_exposure)
        cmds.setAttr(f"{self.rimlgt_node}.color", *self.key_color, type="double3")

# create rim light
# create in relation to a selected object's top location OPPOSITE of key light
# set light color attribute with 3 floats
# get number (float) for light exposure

lgt = lights()
lgt.create()