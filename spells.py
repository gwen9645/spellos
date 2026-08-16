from actions import (
    brightness_up,
    brightness_down,
    volume_up,
    volume_down,
    reload_spell,
    delete_spell,
    wake_system
)


SPELLS = {
    "lumina ascend": brightness_up,
    "lumina descend": brightness_down,
    "sonorus": volume_up,
    "sonorus veil": volume_down,
    "revivify": reload_spell,
    "obliviate": delete_spell,
    "awaken": wake_system,
}


def cast_spell(spell):
    spell = spell.lower().strip()

    if spell in SPELLS:
        SPELLS[spell]()
        return True

    print(f"❌ Unknown spell: {spell}")
    return False