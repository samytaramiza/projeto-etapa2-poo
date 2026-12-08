
import sys

from PySide6.QtWidgets import QApplication

from modelo.rede import Rede
from interface.janela_principal import JanelaPrincipal


def main():

    app = QApplication(sys.argv)

    rede = Rede()

    janela = JanelaPrincipal(rede)
    janela.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
