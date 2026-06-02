
import re
from PySide6.QtWidgets import QDialog,QFormLayout,QLineEdit,QDialogButtonBox

class VariableDialog(QDialog):
    def __init__(self, template):
        super().__init__()
        self.template = template
        self.edits = {}
        layout = QFormLayout(self)

        for v in set(re.findall(r"{(.*?)}", template)):
            e = QLineEdit()
            self.edits[v] = e
            layout.addRow(v, e)

        btn = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btn.accepted.connect(self.accept)
        btn.rejected.connect(self.reject)
        layout.addWidget(btn)

    def result_text(self):
        txt = self.template
        for k,e in self.edits.items():
            txt = txt.replace("{"+k+"}", e.text())
        return txt
