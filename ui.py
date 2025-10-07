from dearpygui.dearpygui import *
from Gamestate import get_state, add_click
from visuals import shrink_duck
from upgrades import render_upgrades
from Constants import DUCK_IMAGE_PATH, DUCK_BASE_SIZE

def setup_ui():
    with window(label="Pet a Duck Clicker", width=400, height=600):
        add_text("Click the duck to earn bread!")
        add_image("duck_image", DUCK_IMAGE_PATH, width=DUCK_BASE_SIZE, height=DUCK_BASE_SIZE)
        add_button(label="Pet Duck", callback=on_duck_click)
        add_text("Bread: 0", tag="bread_counter")
        add_text("Ducks: 1", tag="duck_counter")
        render_upgrades()

def on_duck_click():
    add_click()
    shrink_duck()
    update_ui()

def update_ui():
    state = get_state()
    set_value("bread_counter", f"Bread: {state['bread']}")
    set_value("duck_counter", f"Ducks: {state['ducks']}")
