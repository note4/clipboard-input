
import re
from PySide6.QtWidgets import (
QMainWindow,QWidget,QVBoxLayout,QLineEdit,QTreeWidget,
QTreeWidgetItem
)
from core.config_manager import ConfigManager
from core.search import match
from core.sender import send_text
from ui.variable_dialog import VariableDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QuickInput V2")
        self.resize(420,700)

        self.cfg = ConfigManager()
        self.data = self.cfg.load()

        c = QWidget()
        self.setCentralWidget(c)

        lay = QVBoxLayout(c)

        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索(支持拼音)...")
        self.search.textChanged.connect(self.refresh)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabel("快捷内容")
        self.tree.itemDoubleClicked.connect(self.use_item)

        lay.addWidget(self.search)
        lay.addWidget(self.tree)

        self.refresh()

    def refresh(self):
        self.tree.clear()
        kw = self.search.text()

        for cat, items in self.data.items():
            root = QTreeWidgetItem([cat])

            for txt in items:
                if match(kw, txt):
                    root.addChild(QTreeWidgetItem([txt]))

            self.tree.addTopLevelItem(root)

    def use_item(self, item):
        if item.childCount():
            return

        text = item.text(0)

        if re.search(r"{.*?}", text):
            dlg = VariableDialog(text)
            if dlg.exec():
                text = dlg.result_text()

        send_text(text)
