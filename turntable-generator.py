import maya.cmds as cmds


class Turntable():

    def __init__(self):
        # save a selected object or group to be rotated
        self.selection = None
        self.frame_start = 1
        self.frame_total = 120

    def animate_selection():
        # center pivot of selection
        # animate selection to turn 360 degrees
        final_frame = self.frame_total - 1
        cmds.setKeyframe(self.selection, attribute="rotateY", time=self.frame_start, value=0)
        cmds.setKeyframe(self.selection, attribute="rotateY", time=final_frame, value=360)

