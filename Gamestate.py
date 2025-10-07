import Constants

state = {}

def init_game_state():
    global state
    state = {
        "clicks": 0,
        "ducks": 1,
        "bread": 0,
        "upgrades": [],
    }

def get_state():
    return state

def add_click():
    state["clicks"] += 1
    state["bread"] += state["ducks"]

def buy_upgrade(name):
    upgrade = Constants.UPGRADES[name]
    if state["bread"] >= upgrade["cost"]:
        state["bread"] -= upgrade["cost"]
        state["upgrades"].append(name)
        if name == "better_breadcrumbs":
            state["ducks"] += 1
