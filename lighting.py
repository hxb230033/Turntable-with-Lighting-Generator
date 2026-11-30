import maya.cmds as cmds
import mtoa.utils as mutils


HDRI = {
    "studio":"/Users/haileybrowning/Documents/maya/HDRI/monochromestudio.exr",
    "night": "/Users/haileybrowning/Documents/maya/HDRI/nightfield.exr",
    "day": "/Users/haileybrowning/Documents/maya/HDRI/dayfield.exr",
}

class Lights():

    def __init__(self):
        self.fill_exposure = 2.0
        self.photo = "studio"

    def create(self):
        self.create_fill_lgt()

    def create_fill_lgt(self):
        for node in ("AiSkyDomeLight1", "sky"):
            if cmds.objExists(node):
                cmds.delete(node)
        
        self.filllgt_node, self.filllgt_obj = mutils.createLocator("aiSkyDomeLight", asLight=True)
        cmds.setAttr(f"{self.filllgt_node}.aiExposure", self.fill_exposure)
        cmds.setAttr(f"{self.filllgt_node}.format", 2)

        self.sky_file = cmds.shadingNode("file", asTexture=True, isColorManaged=True, name="sky")
        cmds.setAttr(f"{self.sky_file}.fileTextureName", HDRI[self.photo], type="string")
        cmds.connectAttr(f"{self.sky_file}.outColor", f"{self.filllgt_node}.color", force=True)
        cmds.setAttr(f"{self.sky_file}.colorSpace", "Raw", type="string")
        cmds.setAttr(f"{self.filllgt_node}.camera", 0)

if __name__ == "__main__":
    lgt = Lights()
    lgt.create()