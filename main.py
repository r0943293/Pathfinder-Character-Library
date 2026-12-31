import settings
from pathfinder_library.database.db import create_tables
from pathfinder_library.ui.menu import show_menu


def main():
    create_tables(settings.db_path)
    show_menu(settings.db_path)


if __name__ == "__main__":
    main()