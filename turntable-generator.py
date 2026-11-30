import maya.cmds as cmds


class Turntable():

    def __init__(self):
        # save a selected object or group to be rotated
        self.selection = None
        self.frame_start = 1
        self.frame_total = 360

    def animate_selection(self):
        # center pivot of selection
        # animate selection to turn 360 degrees
        final_frame = self.frame_total - 1
        cmds.playbackOptions(minTime=self.frame_start, maxTime=final_frame,
            animationStartTime=self.frame_start, animationEndTime=final_frame)
        cmds.setKeyframe(self.selection, attribute="rotateY", time=self.frame_start, value=0)
        cmds.setKeyframe(self.selection, attribute="rotateY", time=final_frame+1, value=359)
        cmds.keyTangent(self.selection, attribute="rotateY", inTangentType="linear", outTangentType="linear")

selected = cmds.ls(selection=True)
if selected:
    turntable = Turntable()
    turntable.selection = selected[0]
    turntable.animate_selection()