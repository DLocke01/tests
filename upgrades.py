from dearpygui.dearpygui import *
from Gamestate import get_state, buy_upgrade
from Constants import UPGRADES
import ui  # to call update_ui from ui.py

def render_upgrades():
    for name, info in UPGRADES.items():
        if name not in get_state()["upgrades"]:
            add_button(label=f"{name} ({info['cost']} bread)", callback=lambda sender, data, n=name: upgrade_callback(n))

def upgrade_callback(name):
    buy_upgrade(name)
    ui.update_ui()
