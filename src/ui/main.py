from shared import *
from shared_gui import *
from info import *

from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout,
    QMainWindow,
    QStyleFactory,
    QMenu,
    QWidget,
    QListWidget,
    QGroupBox,
    QComboBox,
    QStackedWidget,
    QLabel,
    QCheckBox,
    QLineEdit
)
from PySide6.QtGui import (
    QAction,
    QActionGroup
)


class UIMain(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(project_name)
        self.setFixedWidth(600)
        self.setFixedHeight(520)

        self._menubar = self.menuBar()
        self._statusbar = self.statusBar()

        self.menuSettings = QMenu("Settings")
        self.menuSettingsThemes = self.menuSettings.addMenu("Themes")
        self.menuSettingsThemesGroup = QActionGroup(self.menuSettingsThemes)
        self.menuSettingsThemesGroup.setExclusive(True)
        for theme in QStyleFactory.keys():
            action = QAction(theme)
            action.setCheckable(True)
            action.triggered.connect(lambda checked=False, t=theme: self.setTheme(t))
            self.menuSettingsThemesGroup.addAction(action)
            self.menuSettingsThemes.addAction(action)
        self.menuHelp = QMenu("Help")
        self.actionHelpAbout = self.menuHelp.addAction("About", self.about)
        self.actionHelpAbout.setShortcut("+".join(["F1"]))
        self.actionHelpAboutQt = self.menuHelp.addAction("About Qt", SCM.app.aboutQt)
        self.actionHelpAboutQt.setShortcut("+".join(["Alt", "F1"]))

        self.maps: list[dict] = []
        self.listMaps = QListWidget()

        self.comboMapType = QComboBox()
        self.comboMapType.currentIndexChanged.connect(self.onComboMapTypeChanged)
        self.comboMapType.addItems(["Singular", "Multiple (maplist)"])
        self.checkAddSingularMapnames = QCheckBox("Use mapnames from paths")
        self.checkAddSingularMapnames.checkStateChanged.connect(self.onCheckAddSingularMapnamesChanged)
        self.checkAddSingularMapnames.setChecked(True)

        self.lineAddSingularInputPath = QLineEdit()
        self.lineAddSingularOutputPath = QLineEdit()
        self.lineAddSingularInputMapname = QLineEdit()
        self.lineAddSingularOutputMapname = QLineEdit()
        self.groupAdd = QGroupBox("Add map(s)")
        self.groupAddSingularInputPath = QGroupBox("Input BSP:")
        self.groupAddSingularInputPathLayout = QVBoxLayout()
        self.groupAddSingularInputPathLayout.addWidget(self.lineAddSingularInputPath)
        self.groupAddSingularInputPath.setLayout(self.groupAddSingularInputPathLayout)
        self.groupAddSingularOutputPath = QGroupBox("Output BSP:")
        self.groupAddSingularOutputPathLayout = QVBoxLayout()
        self.groupAddSingularOutputPathLayout.addWidget(self.lineAddSingularOutputPath)
        self.groupAddSingularOutputPath.setLayout(self.groupAddSingularOutputPathLayout)
        self.groupAddSingularInputMapname = QGroupBox("Input BSP mapname:")
        self.groupAddSingularInputMapnameLayout = QVBoxLayout()
        self.groupAddSingularInputMapnameLayout.addWidget(self.lineAddSingularInputMapname)
        self.groupAddSingularInputMapname.setLayout(self.groupAddSingularInputMapnameLayout)
        self.groupAddSingularOutputMapname = QGroupBox("Output BSP mapname:")
        self.groupAddSingularOutputMapnameLayout = QVBoxLayout()
        self.groupAddSingularOutputMapnameLayout.addWidget(self.lineAddSingularOutputMapname)
        self.groupAddSingularOutputMapname.setLayout(self.groupAddSingularOutputMapnameLayout)
        self.stackedAdd = QStackedWidget()
        self.stackedAddSingular = QWidget()
        self.stackedAddMultiple = QWidget()
        self.stackedAdd.addWidget(self.stackedAddSingular)
        self.stackedAdd.addWidget(self.stackedAddMultiple)

        self._widget = QWidget(self)
        self.setCentralWidget(self._widget)
        self._layout = QVBoxLayout(self._widget)
        self._layoutList = QHBoxLayout()
        self._layoutListButtons = QHBoxLayout()
        self._layoutAdd = QHBoxLayout()
        self._layoutAddSingular = QVBoxLayout(self.stackedAddSingular)
        self._layoutAddMultiple = QVBoxLayout(self.stackedAddMultiple)
        self._layoutGroupAdd = QVBoxLayout()
        self._layoutAddSingularPaths = QVBoxLayout()
        self._layoutAddSingularMapnames = QVBoxLayout()
        self.groupAdd.setLayout(self._layoutGroupAdd)

        self._layoutList.addWidget(self.listMaps)
        self._layoutList.setContentsMargins(0, 0, 0, 0)
        self._layoutAddSingularPaths.addWidget(self.groupAddSingularInputPath)
        self._layoutAddSingularPaths.addWidget(self.groupAddSingularOutputPath)
        self._layoutAddSingularMapnames.addWidget(self.groupAddSingularInputMapname)
        self._layoutAddSingularMapnames.addWidget(self.groupAddSingularOutputMapname)
        self._layoutAddSingularMapnames.addWidget(self.checkAddSingularMapnames)
        self._layoutAddSingular.addLayout(self._layoutAddSingularPaths)
        self._layoutAddSingular.addLayout(self._layoutAddSingularMapnames)
        self._layoutGroupAdd.addWidget(self.comboMapType)
        self._layoutGroupAdd.addWidget(self.stackedAdd)
        self._layoutAdd.addWidget(self.groupAdd)
        self._layout.addLayout(self._layoutList)
        self._layout.addLayout(self._layoutListButtons)
        self._layout.addLayout(self._layoutAdd)

        self._menubar.addMenu(self.menuSettings)
        self._menubar.addMenu(self.menuHelp)

        self.setLayout(self._layout)

        self.setTheme(force=True)
        self.updateListMaps()

    def about(self): SCM.winAbout.exec()
    def updateChecked(self):
        for action in self.menuSettingsThemes.actions():
            if action.text() == SCM.theme:
                action.setCheckable(True)
                action.setChecked(True)
            else: action.setCheckable(False)
    def setTheme(self, theme = None, force = False):
        if theme is None: theme = SCM.theme
        if SCM.theme != theme or force:
            SCM.app.setStyle(QStyleFactory.create(theme)) # type: ignore
            SCM.theme = theme
            SCM.settings.setValue(SCM.settingArg.UIMain_theme, theme)

            self.updateChecked()
    def updateListMaps(self):
        self.listMaps.clear()
        for map in self.maps:
            name = f"{map.get("input_mapname")} > {map.get("output_mapname")}"
            self.listMaps.addItem(name)

    def onComboMapTypeChanged(self):
        index = self.comboMapType.currentIndex()
        print(index)
        if index: self.stackedAdd.setCurrentIndex(index)
    def onCheckAddSingularMapnamesChanged(self):
        enabled = True
        if self.checkAddSingularMapnames.isChecked(): enabled = False

        self.lineAddSingularInputPath.setEnabled(enabled)
        self.lineAddSingularOutputPath.setEnabled(enabled)
        self.lineAddSingularInputMapname.setEnabled(enabled)
        self.lineAddSingularOutputMapname.setEnabled(enabled)