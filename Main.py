from Gamestate import init_game_state
from ui import setup_ui
from dearpygui.dearpygui import start_dearpygui

def main():
    init_game_state()
    setup_ui()
    start_dearpygui()

if __name__ == "__main__":
    main()
