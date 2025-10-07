from dearpygui.dearpygui import *
from Constants import DUCK_BASE_SIZE, DUCK_CLICK_SCALE

def shrink_duck():
    set_item_width("duck_image", int(DUCK_BASE_SIZE * DUCK_CLICK_SCALE))
    set_item_height("duck_image", int(DUCK_BASE_SIZE * DUCK_CLICK_SCALE))
    set_frame_callback(get_frame_count() + 10, reset_duck_size)

def reset_duck_size():
    set_item_width("duck_image", DUCK_BASE_SIZE)
    set_item_height("duck_image", DUCK_BASE_SIZE)
