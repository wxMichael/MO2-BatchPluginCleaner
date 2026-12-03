# Original plugin created for Skyrim by bluebuiy
# Original Mod Page: https://www.nexusmods.com/skyrimspecialedition/mods/59598
# This ver Mod Page: https://www.nexusmods.com/fallout4/mods/84962
# Modified for Fallout 4
# For mo 2.5.2+. Use at your own risk.

import operator
import re
import typing

import mobase
from PyQt6.QtCore import QAbstractItemModel, QModelIndex, Qt, pyqtSignal
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QCheckBox, QDialog, QHBoxLayout, QListView, QMessageBox, QPushButton, QVBoxLayout, QWidget

launch_options = [
	"-IKnowWhatImDoing",
	"-QuickAutoClean",
	"-autoexit",
	"-autoload",
]


class GameInfo(typing.TypedDict):
	xEditName: str
	xEditSwitch: str
	mainMasters: set[str]
	bethPlugins: set[str]


game_info: dict[str, GameInfo] = {
	"Oblivion": {
		"xEditName": "TES4Edit",
		"xEditSwitch": "-tes4",
		"mainMasters": {"Oblivion.esm"},
		"bethPlugins": {
			"Update.esm",
			"DLCBattlehornCastle.esp",
			"DLCFrostcrag.esp",
			"DLCHorseArmor.esp",
			"DLCMehrunesRazor.esp",
			"DLCOrrery.esp",
			"DLCShiveringIsles.esp",
			"DLCSpellTomes.esp",
			"DLCThievesDen.esp",
			"DLCVileLair.esp",
			"Knights.esp",
		},
	},
	"Nehrim": {
		"xEditName": "TES4Edit",
		"xEditSwitch": "-tes4",
		"mainMasters": {
			"Nehrim.esm",
			"Translation.esp",
		},
		"bethPlugins": set(),
	},
	"Fallout3": {
		"xEditName": "FO3Edit",
		"xEditSwitch": "-fo3",
		"mainMasters": {"Fallout3.esm"},
		"bethPlugins": {
			"Anchorage.esm",
			"BrokenSteel.esm",
			"PointLookout.esm",
			"ThePitt.esm",
			"Zeta.esm",
		},
	},
	"FalloutNV": {
		"xEditName": "FNVEdit",
		"xEditSwitch": "-fnv",
		"mainMasters": {"FalloutNV.esm"},
		"bethPlugins": {
			"CaravanPack.esm",
			"ClassicPack.esm",
			"DeadMoney.esm",
			"GunRunnersArsenal.esm",
			"HonestHearts.esm",
			"LonesomeRoad.esm",
			"MercenaryPack.esm",
			"OldWorldBlues.esm",
			"TribalPack.esm",
		},
	},
	"TTW": {
		"xEditName": "FNVEdit",
		"xEditSwitch": "-fnv",
		"mainMasters": {
			"Fallout3.esm",
			"FalloutNV.esm",
			"TaleofTwoWastelands.esm",
			"YUPTTW.esm",
		},
		"bethPlugins": {
			"Anchorage.esm",
			"BrokenSteel.esm",
			"ThePitt.esm",
			"PointLookout.esm",
			"Zeta.esm",
			"CaravanPack.esm",
			"ClassicPack.esm",
			"DeadMoney.esm",
			"GunRunnersArsenal.esm",
			"HonestHearts.esm",
			"LonesomeRoad.esm",
			"MercenaryPack.esm",
			"OldWorldBlues.esm",
			"TribalPack.esm",
		},
	},
	"Skyrim": {
		"xEditName": "TES5Edit",
		"xEditSwitch": "-tes5",
		"mainMasters": {"Skyrim.esm"},
		"bethPlugins": {
			"Update.esm",
			"Dawnguard.esm",
			"HearthFires.esm",
			"Dragonborn.esm",
			"HighResTexturePack01.esp",
			"HighResTexturePack02.esp",
			"HighResTexturePack03.esp",
		},
	},
	"SkyrimSE": {
		"xEditName": "SSEEdit",
		"xEditSwitch": "-sse",
		"mainMasters": {"Skyrim.esm"},
		"bethPlugins": {
			"Update.esm",
			"Dawnguard.esm",
			"HearthFires.esm",
			"Dragonborn.esm",
		},
	},
	"SkyrimVR": {
		"xEditName": "TES5VREdit",
		"xEditSwitch": "-tes5vr",
		"mainMasters": {
			"Skyrim.esm",
			"SkyrimVR.esm",
		},
		"bethPlugins": {
			"Update.esm",
			"Dawnguard.esm",
			"HearthFires.esm",
			"Dragonborn.esm",
		},
	},
	"Enderal": {
		"xEditName": "EnderalEdit",
		"xEditSwitch": "-enderal",
		"mainMasters": {
			"Skyrim.esm",
			"Enderal - Forgotten Stories.esm",
		},
		"bethPlugins": {"Update.esm"},
	},
	"EnderalSE": {
		"xEditName": "EnderalSEEdit",
		"xEditSwitch": "-enderalse",
		"mainMasters": {
			"Skyrim.esm",
			"Enderal - Forgotten Stories.esm",
			"SkyUI_SE.esp",
		},
		"bethPlugins": {
			"Update.esm",
			"Dawnguard.esm",
			"HearthFires.esm",
			"Dragonborn.esm",
		},
	},
	"Fallout4": {
		"xEditName": "FO4Edit",
		"xEditSwitch": "-fo4",
		"mainMasters": {"Fallout4.esm"},
		"bethPlugins": {
			"DLCRobot.esm",
			"DLCworkshop01.esm",
			"DLCworkshop02.esm",
			"DLCworkshop03.esm",
			"DLCCoast.esm",
			"DLCNukaWorld.esm",
			"DLCUltraHighResolution.esm",
		},
	},
	"Fallout4VR": {
		"xEditName": "FO4VREdit",
		"xEditSwitch": "-fo4vr",
		"mainMasters": {
			"Fallout4.esm",
			"Fallout4_VR.esm",
		},
		"bethPlugins": {
			"DLCRobot.esm",
			"DLCworkshop01.esm",
			"DLCworkshop02.esm",
			"DLCworkshop03.esm",
			"DLCCoast.esm",
			"DLCNukaWorld.esm",
			"DLCUltraHighResolution.esm",
		},
	},
	"Fallout76": {
		"xEditName": "FO76Edit",
		"xEditSwitch": "-fo76",
		"mainMasters": {"SeventySix.esm"},
		"bethPlugins": {"NW.esm"},
	},
	"Starfield": {
		"xEditName": "SF1Edit",
		"xEditSwitch": "-sf1",
		"mainMasters": {"Starfield.esm"},
		"bethPlugins": {
			"Constellation.esm",
			"BlueprintShips-Starfield.esm",
			"OldMars.esm",
			"SFBGS003.esm",
			"SFBGS006.esm",
			"SFBGS007.esm",
			"SFBGS008.esm",
		},
	},
}

cc_pattern = re.compile(r"cc\w{6}[0-9]{3}-")


class PluginSelectionLine(QWidget):
	enableChange = pyqtSignal(bool, str)  # ty: ignore[missing-argument]

	def __init__(self, pluginName: str, parent: QWidget | None = None) -> None:  # ruff: ignore[invalid-argument-name]
		super().__init__(parent)  # ty: ignore[invalid-argument-type]
		self.__pluginName = pluginName
		self.__checkbox = QCheckBox(pluginName, self)
		self.__checkbox.stateChanged.connect(self.__checkbox_change)

		layout = QVBoxLayout(self)
		layout.addWidget(self.__checkbox)

	def __checkbox_change(self, state: Qt.CheckState) -> None:  # ruff: ignore[unused-method-argument]
		self.enableChange.emit(self.__checkbox.isChecked(), self.__pluginName)

	def setState(self, state: bool) -> None:  # ruff: ignore[boolean-type-hint-positional-argument, invalid-function-name]
		if state:
			self.__checkbox.setCheckState(2)  # ty: ignore[invalid-argument-type]
		else:
			self.__checkbox.setCheckState(0)  # ty: ignore[invalid-argument-type]


class PluginListModel(QAbstractItemModel):
	def __init__(self, parent: QWidget | None = None) -> None:
		super().__init__(parent)
		self.__data: list[tuple[bool, str, int]] = []

	def flags(self, index: QModelIndex) -> Qt.ItemFlag:
		if index.isValid():
			return Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsUserCheckable
		return None  # ty: ignore[invalid-explicit-return]

	def index(self, row: int, column: int, parent: QModelIndex | None = None) -> QModelIndex:  # ruff: ignore[unused-method-argument]
		if column == 0:
			return self.createIndex(row, column, self.__data[row][1])
		return QModelIndex()

	def parent(self, child: QModelIndex) -> QModelIndex:  # ruff: ignore[unused-method-argument]  # ty: ignore[incompatible-method-override]
		return QModelIndex()

	def rowCount(self, parent: QModelIndex | None = None) -> int:  # ruff: ignore[unused-method-argument, invalid-function-name]
		return len(self.__data)

	def columnCount(self, parent: QModelIndex | None = None) -> int:  # ruff: ignore[unused-method-argument, invalid-function-name]
		return 1

	def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.EditRole) -> Qt.CheckState | str | None:
		row = index.row()
		if role == Qt.ItemDataRole.CheckStateRole:
			if self.__data[row][0]:
				return Qt.CheckState.Checked
			return Qt.CheckState.Unchecked

		if role in {Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole}:
			return self.__data[row][1]
		return None

	def setData(self, index: QModelIndex, value: object, role: int = Qt.ItemDataRole.CheckStateRole) -> bool:  # ruff: ignore[invalid-function-name]
		if role == Qt.ItemDataRole.CheckStateRole and index.isValid():
			in_state = None
			# Comment from bluebuiy:
			# I have no idea how these are supposed to be referenced. Qt.CheckState.Checked and Qt.CheckState.Unchecked are not working.
			if value == 2:
				in_state = True
			elif value == 0:
				in_state = False

			if in_state is not None:
				self.__data[index.row()] = (in_state, self.__data[index.row()][1], self.__data[index.row()][2])
				self.dataChanged.emit(index, index, [role])

			return True
		return False

	def add_plugin(self, plugin_name: str, priority: int, *, state: bool) -> None:
		self.__data.append((state, plugin_name, priority))

	def get_enabled_plugins(self) -> set[str]:
		ret = set()
		for item in self.__data:
			if item[0]:
				ret.add(item[1])
		return ret

	def deselect_all(self) -> None:
		self.beginResetModel()
		for i, val in enumerate(self.__data):
			self.__data[i] = (False, val[1], val[2])
		self.endResetModel()

	def select_all(self) -> None:
		self.beginResetModel()
		for i, val in enumerate(self.__data):
			self.__data[i] = (True, val[1], val[2])
		self.endResetModel()

	def sort_data(self, key: typing.Callable) -> None:
		self.beginResetModel()
		self.__data.sort(key=key)
		self.endResetModel()


class PluginSelectWindow(QDialog):
	startAction = pyqtSignal()  # ty: ignore[missing-argument]
	cancelAction = pyqtSignal()  # ty: ignore[missing-argument]

	def __init__(self, parent: QWidget | None = None) -> None:
		super().__init__(parent)
		self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowContextHelpButtonHint)
		self.setWindowTitle("Batch Plugin Cleaner")
		self.resize(400, 600)
		self.__listModel = PluginListModel()
		self.__layout = QHBoxLayout()
		self.__listView = QListView()
		self.__listView.setModel(self.__listModel)

		select_all_button = QPushButton("Select All")
		select_none_button = QPushButton("Select None")
		start_button = QPushButton("Clean")

		self.__layout.addWidget(self.__listView)

		button_holder = QWidget()
		button_layout = QVBoxLayout(button_holder)

		button_layout.addWidget(select_all_button)
		button_layout.addWidget(select_none_button)
		button_layout.addWidget(start_button)

		self.__layout.addWidget(button_holder)

		self.setLayout(self.__layout)

		select_all_button.clicked.connect(self.__select_all)
		select_none_button.clicked.connect(self.__select_none)
		start_button.clicked.connect(self.__start_pressed)

	def add_plugin(self, plugin_name: str, priority: int, *, default_state: bool) -> None:
		self.__listModel.add_plugin(plugin_name, priority, state=default_state)

	def get_plugin_list(self) -> set[str]:
		return self.__listModel.get_enabled_plugins()

	def sort_plugins(self, key: typing.Callable) -> None:
		self.__listModel.sort_data(key)

	def __start_pressed(self) -> None:
		self.startAction.emit()

	def __select_none(self) -> None:
		self.__listModel.deselect_all()

	def __select_all(self) -> None:
		self.__listModel.select_all()


class CleanerPlugin(mobase.IPluginTool):
	def __init__(self) -> None:
		super().__init__()
		self.__canceled = False

	def init(self, organizer: mobase.IOrganizer) -> bool:
		self.__organizer = organizer
		return True

	def name(self) -> str:
		return "Batch Plugin Cleaner"

	def author(self) -> str:
		return "bluebuiy & wxMichael"

	def displayName(self) -> str:  # ruff: ignore[invalid-function-name]
		return "Clean Plugins"

	def description(self) -> str:
		return f"Clean all plugins with one button. Requres {game_info[self.__organizer.managedGame().gameShortName()]['xEditName']}."

	def version(self) -> mobase.VersionInfo:
		return mobase.VersionInfo(1, 1, 0)

	def isActive(self) -> mobase.MoVariant:  # ruff: ignore[invalid-function-name]
		return self.__organizer.pluginSetting(self.name(), "enabled")

	def tooltip(self) -> str:
		return "Clean all plugins at once"

	def settings(self) -> list[mobase.PluginSetting]:
		return [
			mobase.PluginSetting("enabled", "Enable this plugin", default_value=True),
			mobase.PluginSetting("clean_cc", "Clean Creation Club plugins", default_value=True),
			mobase.PluginSetting("clean_beth", "Clean base game plugins", default_value=False),
			mobase.PluginSetting("clean_else", "Clean mod plugins", default_value=True),
			mobase.PluginSetting(
				"sort_by_priority", "If plugins should be ordered by priority instead of alphabetically", default_value=True
			),
			mobase.PluginSetting(
				"explicit_data_path",
				"If the data directory should be explicitly provided.  May need to be enabled if you get errors from xEdit.",
				default_value=False,
			),
			mobase.PluginSetting(
				"explicit_ini_path",
				"If the ini path should be explicitly provided.  May need to be enabled if you get errors from xEdit.",
				default_value=False,
			),
			mobase.PluginSetting("exe_name_xedit", "Invoke xEdit as xEdit, not a game-specific name such as FO4Edit.", default_value=False),
		]

	def icon(self) -> QIcon:
		return QIcon()

	def setParentWidget(self, parent: QWidget) -> None:  # ruff: ignore[invalid-function-name]
		self.__parentWidget = parent

	def display(self) -> None:
		self.__dialog = PluginSelectWindow(self.__parentWidget)
		self.__dialog.startAction.connect(self.__start)

		plugin_list = self.__organizer.pluginList()
		plugin_names = list(plugin_list.pluginNames())
		# Exclude main masters because they should not be cleaned.
		for master in game_info[self.__organizer.managedGame().gameShortName()]["mainMasters"]:
			if master in plugin_names:
				plugin_names.remove(master)

		clean_cc = self.__organizer.pluginSetting(self.name(), "clean_cc")
		clean_beth = self.__organizer.pluginSetting(self.name(), "clean_beth")
		clean_else = self.__organizer.pluginSetting(self.name(), "clean_else")
		for plugin in plugin_names:
			plugin_default_state = False

			if plugin_list.state(plugin) == mobase.PluginState.ACTIVE:
				is_cc = cc_pattern.match(plugin) is not None
				is_beth = plugin in game_info[self.__organizer.managedGame().gameShortName()]["bethPlugins"]
				if (clean_cc and is_cc) or (clean_beth and is_beth):
					plugin_default_state = True
				if not is_beth and not is_cc and clean_else:
					plugin_default_state = True

			self.__dialog.add_plugin(plugin, plugin_list.priority(plugin), default_state=plugin_default_state)

		if self.__organizer.pluginSetting(self.name(), "sort_by_priority"):
			self.__dialog.sort_plugins(key=operator.itemgetter(2))
		else:
			self.__dialog.sort_plugins(key=operator.itemgetter(1))

		self.__dialog.open()

	def __start(self) -> None:
		self.run_clean(self.__dialog.get_plugin_list())

	def run_clean(self, plugins: set[str]) -> None:
		failed: list[str] = []
		xedit_executable_name = (
			"xEdit"
			if self.__organizer.pluginSetting(self.name(), "exe_name_xedit")
			else game_info[self.__organizer.managedGame().gameShortName()]["xEditName"]
		)
		clean_count = 0
		plugin_names = list(plugins)
		# Sort the plugins so they are cleaned by priority
		plugin_names.sort(key=lambda plugin_name: 0 - self.__organizer.pluginList().priority(plugin_name))
		for plugin in plugin_names:
			if self.__canceled:
				self.__canceled = False
				break

			args = list(launch_options)

			if self.__organizer.pluginSetting(self.name(), "explicit_data_path"):
				args.append(f'-D:"{self.__organizer.managedGame().dataDirectory().absolutePath()}"')

			if self.__organizer.pluginSetting(self.name(), "explicit_ini_path"):
				args.append(
					f'-I:"{self.__organizer.managedGame().documentsDirectory().path()}/{self.__organizer.managedGame().iniFiles()[0]}"'
				)

			args.extend((
				game_info[self.__organizer.managedGame().gameShortName()]["xEditSwitch"],
				f'"{plugin}"',
			))

			exe = self.__organizer.startApplication(xedit_executable_name, args)
			if exe == mobase.INVALID_HANDLE_VALUE:
				QMessageBox.critical(
					self.__parentWidget,
					"Failed to start xEdit",
					f'Make sure xEdit is registered as an executable (Ctrl+E) with the name "{xedit_executable_name}"',
				)
				return

			wait_result, exit_code = self.__organizer.waitForApplication(exe, refresh=False)
			if not wait_result:
				self.__canceled = True
			elif exit_code != 0:
				failed.append(plugin)
			else:
				clean_count += 1

		if failed:
			QMessageBox.critical(self.__parentWidget, "Failed to clean some plugins!", "\n".join(failed))
		elif clean_count > 0:
			QMessageBox.information(self.__parentWidget, "Clean successful", f"Successfully cleaned {clean_count} plugins")


def createPlugin() -> mobase.IPluginTool:  # ruff: ignore[invalid-function-name]
	return CleanerPlugin()
