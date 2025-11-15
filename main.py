import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QSplashScreen
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap
from ui.main_window import MainWindow
from ui.login_dialog import LoginDialog
from database import DatabaseManager
from utils.config import Config

class GestionCommercialeApp(QApplication):
    def __init__(self, argv):
        super().__init__(argv)
        self.db = DatabaseManager()
        self.config = Config()
        self.current_user = None
        
        # Afficher le splash screen
        self.splash = QSplashScreen(QPixmap("resources/splash.png"))
        self.splash.show()
        
        # Initialiser la base de données
        QTimer.singleShot(1000, self.initialize)

    def initialize(self):
        """Initialiser l'application"""
        try:
            # Initialiser la base de données
            self.db.initialize_database()
            
            # Fermer le splash screen et afficher la fenêtre de connexion
            self.splash.close()
            
            # Vérifier s'il y a des utilisateurs, sinon créer l'admin par défaut
            if not self.db.has_users():
                self.db.create_default_admin()
            
            # Afficher la fenêtre de connexion
            login_dialog = LoginDialog(self.db)
            if login_dialog.exec_() == LoginDialog.Accepted:
                self.current_user = login_dialog.get_current_user()
                self.show_main_window()
            else:
                sys.exit(0)
                
        except Exception as e:
            QMessageBox.critical(None, "Erreur", f"Erreur lors de l'initialisation: {str(e)}")
            sys.exit(1)

    def show_main_window(self):
        """Afficher la fenêtre principale"""
        self.main_window = MainWindow(self.db, self.current_user, self.config)
        self.main_window.show()

def main():
    # Créer l'application
    app = GestionCommercialeApp(sys.argv)
    
    # Exécuter l'application
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()