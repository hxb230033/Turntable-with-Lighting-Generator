import importlib


from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui
import maya.cmds as cmds

import lighting
importlib.reload(lighting)
from lighting import Lights, HDRI

import turntable
importlib.reload(turntable)
from turntable import Turntable


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)

class TurntableGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.lighting_generator = Lights()
        self.turntable = Turntable()
        self.setWindowTitle("Lit Turntable")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)
        self.create_layout()
        self.create_connections()
    
    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)

    def _form_ui(self):
        self.form_lay = QtWidgets.QFormLayout()

        self.HDRI_cmbbox = QtWidgets.QComboBox()
        self.HDRI_cmbbox.addItems([f for f in HDRI])
        self.HDRI_cmbbox.setCurrentText(self.lighting_generator.photo)
        self.form_lay.addRow("Select HDRI", self.HDRI_cmbbox)
        self.main_lay.addLayout(self.form_lay)

        self.exposure_dspnbx = QtWidgets.QDoubleSpinBox()
        self.exposure_dspnbx.setRange(0.0, 15.0)
        self.exposure_dspnbx.setSingleStep(0.25)
        self.exposure_dspnbx.setValue(self.lighting_generator.fill_exposure)
        self.form_lay.addRow("HDRI fill light exposure", self.exposure_dspnbx)

        self.frames_num_spnbx = QtWidgets.QSpinBox()
        self.frames_num_spnbx.setRange(25, 500)
        self.frames_num_spnbx.setValue(self.turntable.frame_total)
        self.form_lay.addRow("number of frames", self.frames_num_spnbx)


    def create_connections(self):
        self.create_btn.clicked.connect(self.create)


    @QtCore.Slot()
    def create(self):
        selected = cmds.ls(selection=True)
        generate = self.lighting_generator
        generate.photo = self.HDRI_cmbbox.currentText()
        generate.fill_exposure = self.exposure_dspnbx.value()
        generate.create()
    
        if selected:
            turntable = Turntable()
            turntable.selection = selected[0]
            turntable.animate_selection()

gui = TurntableGUI()
gui.show()