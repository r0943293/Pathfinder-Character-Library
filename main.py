from pathfinder_library.database.db import create_tables
from pathfinder_library.ui.menu import show_menu


def main():
    db_path = "pathfinder.db"
    create_tables(db_path)
    show_menu(db_path)


if __name__ == "__main__":
    main()