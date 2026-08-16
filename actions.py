import subprocess


def brightness_up():
    subprocess.run(["brightnessctl", "set", "+10%"])
    print("✨ Lumina Ascend — Brightness increased!")


def brightness_down():
    subprocess.run(["brightnessctl", "set", "10%-"])
    print("🌙 Lumina Descend — Brightness decreased!")


def volume_up():
    subprocess.run([
        "pactl",
        "set-sink-volume",
        "@DEFAULT_SINK@",
        "+5%"
    ])
    print("🔊 Sonorus — Volume increased!")


def volume_down():
    subprocess.run([
        "pactl",
        "set-sink-volume",
        "@DEFAULT_SINK@",
        "-5%"
    ])
    print("🔉 Sonorus Veil — Volume decreased!")


def reload_spell():
    print("♻️ Revivify — SpellOS is reloading!")


def delete_spell():
    print("🗑️ Obliviate — Delete spell activated!")


def wake_system():
    print("☀️ Awaken — SpellOS system awakened!")