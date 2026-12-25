"""The freedesktop.org icon set in the same style.

SAME says which emoji already is the icon a name asks for; the other names are drawn in icons/*.py with @icon("name").
ICONS maps every name to its key: an emoji key, or the icon's own name.
"""
from emoji import REGISTRY, key

from .spec import SPEC

DRAWN = {}


def icon(*names):
    def deco(fn):
        for n in names:
            if n in DRAWN:
                raise ValueError(f"{n} is drawn twice")
            DRAWN[n] = fn
        return fn
    return deco


SAME = {k: v for k, v in (line.split() for line in """
    document-open 📂
    document-print 🖨️
    edit-clear 🧹
    edit-cut ✂️
    edit-delete ❌
    edit-find 🔍
    edit-paste 📋
    edit-redo ↪️
    edit-undo ↩️
    find-location 📍
    go-down ⬇️
    go-home 🏠
    go-next ➡️
    go-previous ⬅️
    go-up ⬆️
    help-about ℹ️
    help-contents 📖
    help-faq ❓
    insert-image 🖼️
    insert-link 🔗
    insert-object 🧩
    list-add ➕
    list-remove ➖
    media-eject ⏏️
    media-playback-pause ⏸️
    media-playback-start ▶️
    media-playback-stop ⏹️
    media-record ⏺️
    media-seek-backward ⏪
    media-seek-forward ⏩
    media-skip-backward ⏮️
    media-skip-forward ⏭️
    process-stop 🛑
    system-search 🔎
    view-refresh 🔄

    accessories-character-map 🔣
    accessories-screenshot-tool 📸
    accessories-text-editor 📝
    help-browser 🛟
    multimedia-volume-control 🎚️
    preferences-desktop-accessibility ♿
    preferences-desktop-keyboard ⌨️
    preferences-desktop-locale 🌐
    preferences-desktop-multimedia 🎧
    preferences-desktop-theme 🖌️
    preferences-desktop-wallpaper 🏞️
    system-file-manager 🗄️

    applications-accessories 🧰
    applications-engineering 📐
    applications-games 🎮
    applications-graphics 🎨
    applications-internet 🌍
    applications-multimedia 🎬
    applications-office 💼
    applications-other 🗂️
    applications-science 🔬
    applications-system ⚙️
    applications-utilities 🛠️
    preferences-desktop 🎛️
    preferences-desktop-peripherals 🖱️
    preferences-desktop-personal 👤
    preferences-other 🔧
    preferences-system ⚙️
    preferences-system-network 🛜
    system-help 🛟

    audio-input-microphone 🎤
    battery 🔋
    camera-photo 📷
    camera-video 📹
    computer 🖥️
    input-gaming 🎮
    input-keyboard ⌨️
    input-mouse 🖱️
    media-floppy 💾
    media-optical 💿
    media-tape 📼
    network-wireless 🛜
    phone 📱
    printer 🖨️

    emblem-default ✅
    emblem-documents 📄
    emblem-downloads 📥
    emblem-favorite ⭐
    emblem-important ❗
    emblem-mail ✉️
    emblem-photos 📷
    emblem-readonly 🔒
    emblem-synchronized 🔃
    emblem-system ⚙️
    emblem-unreadable ⛔

    audio-x-generic 🎵
    image-x-generic 🖼️
    package-x-generic 📦
    text-x-generic 📄
    video-x-generic 🎞️
    x-office-address-book 📇
    x-office-calendar 📅

    folder 📁
    start-here 🫨
    user-bookmarks 🔖

    appointment-soon ⏰
    audio-volume-high 🔊
    audio-volume-medium 🔉
    audio-volume-low 🔈
    audio-volume-muted 🔇
    battery-low 🪫
    dialog-error ⛔
    dialog-information ℹ️
    dialog-password 🔑
    dialog-question ❓
    dialog-warning ⚠️
    folder-open 📂
    mail-attachment 📎
    mail-unread ✉️
    media-playlist-repeat 🔁
    media-playlist-shuffle 🔀
    sync-synchronizing 🔃
    user-trash-full 🗑️
    weather-clear ☀️
    weather-clear-night 🌙
    weather-few-clouds ⛅
    weather-fog 🌫️
    weather-overcast ☁️
    weather-severe-alert 🌪️
    weather-showers 🌧️
    weather-showers-scattered 🌦️
    weather-snow 🌨️
    weather-storm ⛈️

    face-angel 😇
    face-angry 😠
    face-cool 😎
    face-crying 😢
    face-devilish 😈
    face-embarrassed 😳
    face-kiss 😘
    face-laugh 😆
    face-monkey 🐵
    face-plain 😐
    face-raspberry 😛
    face-sad 🙁
    face-sick 🤢
    face-smile 🙂
    face-smile-big 😃
    face-smirk 😏
    face-surprise 😮
    face-tired 😫
    face-uncertain 😕
    face-wink 😉
    face-worried 😟
""".splitlines() if line.strip())}

FRAMES = 8                                      # of the process-working spinner, drawn as process-working-0 ...

from . import actions, desktop, state           # noqa: E402,F401  (they register themselves)

FLAGS = {"flag-" + "".join(chr(int(c, 16) - 0x1F1E6 + 97) for c in k.split("-")): k for k in REGISTRY
         if len(k.split("-")) == 2 and all(0x1F1E6 <= int(c, 16) <= 0x1F1FF for c in k.split("-"))}
CONTEXTS = {**SPEC, "intl": ("International", sorted(FLAGS))}
ICONS = {**{n: key(e) for n, e in SAME.items()}, **{n: n for n in DRAWN if not n.startswith("process-working")}, **FLAGS}


def check():
    """Problems with the tables, as text; empty when every name of the specification has exactly one picture."""
    names = {n for _, ns in SPEC.values() for n in ns} - {"process-working"}
    return ([f"no icon: {n}" for n in sorted(names - set(ICONS))] + [f"not in the specification: {n}" for n in sorted({*SAME, *DRAWN} - names)
             if not n.startswith("process-working")] + [f"both drawn and borrowed: {n}" for n in sorted(set(SAME) & set(DRAWN))]
            + [f"no such emoji: {n} {SAME[n]}" for n in SAME if key(SAME[n]) not in REGISTRY])
