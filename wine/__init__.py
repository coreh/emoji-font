"""Pictures for the icons Wine is built with (shell32, user32, its control panels and programs).

ICONS maps a path in Wine's source tree to a picture: a desktop icon, an emoji, "sf:name" for a symbol, or a drawing from below.
SHELL gives icon numbers of shell32 a picture of their own where Wine repeats a general one.
"""
from icons.kit import *
from icons import DRAWN as DESKTOP

DRAWN = {}


def drawing(name):
    def deco(fn):
        DRAWN[name] = fn
        return fn
    return deco


def with_glass(name, what, s=.94):
    """Wine's own programs carry a glass of wine."""
    @drawing(name)
    def fn(c):
        base(c, DESKTOP.get(what, what) if isinstance(what, str) else what, s)
        draw(c, "🍷", .54, -.42, .56, .9)


with_glass("wine-software", "📦")
with_glass("wine-display", "video-display")
with_glass("wine-internet", "🌍")
with_glass("wine-joystick", "🕹️")
with_glass("wine-console", "utilities-terminal")
with_glass("wine-help", lambda c: sign(c, text("?", 0, 0, 1.24), "blue", shape=disc(.9)))
with_glass("wine-browser", "🧭")
with_glass("wine-notepad", "📝")
with_glass("wine-monitor", "utilities-system-monitor")
with_glass("wine-settings", "🛠️")
with_glass("wine-files", "🗄️")
with_glass("wine-mines", "💣")
with_glass("wine-tests", lambda c: Model(c, 0, 0, 0, (-6, 10, 0), 1.1).slab(CHECK, .3, "green", bevel=.08))


@drawing("registry-blocks")
def blocks(c):
    m = Gear(c, 0, 0, 0, (24, -34, 0), .86)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if (i, j, k) != (2, 2, 2):
                    m.box((i-1)*.5, (j-1)*.5, (k-1)*.5, .47, .47, .47, T("#6FA8F5") if (i+j+k) % 2 else paint("blue"), .05)
    m.box(.82, .86, .62, .47, .47, .47, paint("gold"), .05)


with_glass("wine-registry", blocks)


@drawing("wine-text")
def text_document(c):
    base(c, lambda c: page(c, [(text("A", -.26, .24, .56), "#2F6FDC"), (union(*[rbox(x, y-.04, .5, y+.04, .03) for x, y in ((.1, .22), (.1, .04), (-.5, -.16), (-.5, -.34), (-.5, -.52))]), "#98A4C6")]))
    draw(c, "🍷", .54, -.42, .56, .9)


@drawing("net-drive")
def net_drive(c):
    draw(c, lambda c: drive(c, 0), -.02, .2, .94)
    draw(c, "🌐", .4, -.42, .5, .9)


@drawing("net-drive-lost")
def net_drive_lost(c):
    net_drive(c)
    badge(c, MARKS_CROSS, "red", x=.6, y=-.62, r=.3, z=1.6)


MARKS_CROSS = union(*[rotated(rbox(-.56, -.13, .56, .13, .05), a) for a in (45, -45)])


@drawing("window")
def plain_window(c):
    window(c)


@drawing("confirm-delete")
def confirm(c):
    base(c, DESKTOP["user-trash"])
    badge(c, MARKS_CROSS, "red")


@drawing("rename")
def rename(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.03)
    m.slab(rbox(-.94, -.36, .94, .36, .1), .22, "white", bevel=.06)
    m.slab(rbox(-.94, -.36, .94, .36, .1).difference(rbox(-.85, -.27, .85, .27, .05)), .14, "lavender", z=.08, bevel=.04)
    m.slab(rbox(-.74, -.17, .14, .17, .04), .08, paint("blue"), z=.12, bevel=.03)
    m.slab(union(rbox(.31, -.62, .41, .62, .02), rbox(.19, .56, .53, .66, .03), rbox(.19, -.66, .53, -.56, .03)), .12, T(DARK), z=.2, bevel=.03)


@drawing("sleep")
def sleep(c):
    sign(c, [], "blue", shape=disc(.9))
    moon = ell(-.06, 0, .56).difference(ell(.2, .16, .46))
    Model(c, 0, 0, .15, (-7, 9, 0), 1.07).slab(moon.buffer(-.02).buffer(.02), .12, "sun", bevel=.04)


@drawing("menu")
def menu(c):
    sign(c, union(*[rbox(-.5, y-.09, .5, y+.09, .06) for y in (.34, 0, -.34)]), "blue")


@drawing("move")
def move(c):
    page_behind(c)
    arrow_out(c, RIGHT, "blue", .42, -.4, .62, 1.0)


def page_behind(c):
    draw(c, page, -.16, .06, .9)


@drawing("defragment")
def defragment(c):
    base(c, lambda c: drive(c, 0))
    m = Model(c, .5, -.46, .9, (-6, 9, 0), .46)
    for i, k in enumerate(("blue", "blue", "gold", "blue", "gold", "grey", "blue", "grey", "grey")):
        m.box((i % 3-1)*.62, (1-i//3)*.62, 0, .54, .54, .3, paint(k), .06)


@drawing("check-disk")
def check_disk(c):
    base(c, lambda c: drive(c, 0)); badge(c, TICK, "green")


TICK = CHECK


@drawing("backup")
def backup(c):
    base(c, lambda c: drive(c, 0)); badge(c, moved(DOWN, 0, 0, 1.05))


@drawing("test-page")
def fax_default(c):
    base(c, "📠"); badge(c, TICK, "green")


@drawing("fax-network")
def fax_network(c):
    base(c, "📠"); draw(c, "🌐", .48, -.44, .46, .9)


@drawing("printer-add")
def printer_add(c):
    base(c, "🖨️"); badge(c, PLUS)


@drawing("printer-network")
def printer_network(c):
    base(c, "🖨️"); draw(c, "🌐", .48, -.44, .46, .9)


@drawing("printer-file")
def printer_file(c):
    base(c, "🖨️"); draw(c, "💾", .5, -.44, .44, .9)


@drawing("library")
def library(c):
    base(c, page); draw(c, "⚙️", .46, -.44, .54, .8)


@drawing("batch")
def batch(c):
    draw(c, lambda c: window(c), -.06, .06, .94); draw(c, "⚙️", .46, -.42, .56, .7)


@drawing("folder-network-connections")
def net_folder(c):
    base(c, shut_folder, .94); draw(c, DESKTOP["network-workgroup"], .42, -.36, .56, .8)


for _i in (1, 2, 3):
    @drawing(f"page-{_i}")
    def numbered(c, n=str(_i)):
        page(c, [(text(n, 0, -.06, .9), "#2F6FDC")])


@drawing("portrait")
def portrait(c):
    page(c, [(text("A", 0, -.06, .9), "#2F6FDC")])


@drawing("landscape")
def landscape(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    ob = m.slab(rbox(-.92, -.66, .92, .66, .03), .04, "white", bevel=.01)
    m.print(ob, [(text("A", 0, 0, .8), "#2F6FDC")], (-.92, -.66, .92, .66))


@drawing("value-text")
def value_text(c):
    sign(c, text("ab", 0, 0, 1.2, 1.4), "blue")


@drawing("value-binary")
def value_binary(c):
    sign(c, union(text("01", 0, .36, .66, 1.2), text("10", 0, -.36, .66, 1.2)), "blue")


for _k in ("CD", "CD-R", "CD-RW", "DVD", "DVD-R", "DVD-RW", "DVD-RAM"):
    @drawing("disc-"+_k.lower())
    def labelled_disc(c, label=_k):
        draw(c, "💿", 0, .06)
        m = Model(c, 0, -.62, 1.4, (-6, 9, 0), 1)
        m.slab(rbox(-.8, -.27, .8, .27, .12), .16, "white", bevel=.05)
        m.slab(text(label, 0, 0, .4, 1.36), .08, paint("blue" if label[0] == "C" else "gold"), z=.1, bevel=.02)


def plus_badge(name, what, mark, color="blue"):
    drawing(name)(lambda c: (base(c, DESKTOP.get(what, what)), badge(c, mark, color)))


plus_badge("disc-erase", "💿", MARKS_CROSS, "red")
plus_badge("disk-bad", "drive-removable-media", MARKS_CROSS, "red")
plus_badge("upload", "🌍", UP)
plus_badge("picture-upload", "🖼️", UP)


@drawing("disc-burn")
def burn(c):
    base(c, "💿"); draw(c, "🔥", .5, -.4, .56, .9)


QUESTION = text("?", 0, 0, 1.3)
WARNING = text("!", 0, 0, 1.3)

plus_badge("drive-unknown", "drive-harddisk", QUESTION)
plus_badge("disc-unknown", "💿", QUESTION)
plus_badge("files-warning", "edit-copy", WARNING, "gold")
plus_badge("folder-warning", "folder", WARNING, "gold")


@drawing("disc-audio")
def audio_disc(c):
    base(c, "💿"); draw(c, "🎵", .5, -.4, .62, .9)


@drawing("globe-mouse")
def globe_and_mouse(c):
    base(c, "🌍"); draw(c, "🖱️", .5, -.42, .62, .9)


@drawing("globe-computer")
def globe_and_computer(c):
    draw(c, "🌍", -.2, .18, .8); draw(c, "🖥️", .34, -.36, .66, .9)


@drawing("globe-clock")
def globe_and_clock(c):
    base(c, "🌍"); draw(c, "🕒", .5, -.42, .54, .9)


@drawing("computer-off")
def computer_off(c):
    base(c, "computer" if "computer" in DESKTOP else "🖥️"); draw(c, DESKTOP["system-shutdown"], .54, -.44, .44, .9)


@drawing("folder-programs")
def programs(c):
    base(c, DESKTOP.get("folder", "📁"))
    m = Model(c, .44, -.4, 1.0, (0, 0, 0), .48)
    for x in (-.5, .5):
        for y in (-.5, .5):
            m.slab(moved(rbox(-.42, -.42, .42, .42, .12), x, y), .3, "blue", bevel=.08)


@drawing("page-hand")
def one_click(c):
    draw(c, lambda c: page(c, []), -.1, .06, .94); draw(c, "👆", .32, -.36, .66, .9)


@drawing("page-pointer")
def two_clicks(c):
    draw(c, lambda c: page(c, []), -.1, .06, .94)
    import sf
    draw(c, sf.drawing("cursorarrow"), .34, -.34, .62, .9)


@drawing("picture-print")
def print_photo(c):
    base(c, "🖨️"); draw(c, "🖼️", .48, -.44, .48, .9)


@drawing("search-window")
def search_window(c):
    draw(c, lambda c: window(c), -.06, .06, .94); draw(c, "🔍", .46, -.42, .56, .7)


@drawing("search-page")
def search_page(c):
    base(c, page); draw(c, "🔍", .46, -.42, .56, .8)


@drawing("search-computer")
def search_computer(c):
    base(c, "🖥️"); draw(c, "🔍", .5, -.42, .56, .9)


# ---------------------------------------------------------------- what goes where

ICONS = {k: v for k, v in (line.split() for line in """
    dlls/shell32/resources/audio.ico         audio-x-generic
    dlls/shell32/resources/blank.ico         -
    dlls/shell32/resources/control.ico       preferences-desktop
    dlls/shell32/resources/copy.ico          edit-copy
    dlls/shell32/resources/delete.ico        confirm-delete
    dlls/shell32/resources/desktop.ico       user-desktop
    dlls/shell32/resources/disk_drive.ico    media-floppy
    dlls/shell32/resources/document.ico      text-x-generic
    dlls/shell32/resources/drive.ico         drive-harddisk
    dlls/shell32/resources/eject.ico         media-eject
    dlls/shell32/resources/favorites.ico     emblem-favorite
    dlls/shell32/resources/folder.ico        folder
    dlls/shell32/resources/folder_open.ico   folder-open
    dlls/shell32/resources/help.ico          sf:questionmark.circle.fill
    dlls/shell32/resources/image.ico         image-x-generic
    dlls/shell32/resources/info.ico          sf:info.circle.fill
    dlls/shell32/resources/internet.ico      applications-internet
    dlls/shell32/resources/log_off.ico       system-log-out
    dlls/shell32/resources/menu.ico          menu
    dlls/shell32/resources/move.ico          move
    dlls/shell32/resources/mycomputer.ico    computer
    dlls/shell32/resources/mydocs.ico        folder-documents
    dlls/shell32/resources/netdrive.ico      net-drive
    dlls/shell32/resources/netdrive2.ico     net-drive-lost
    dlls/shell32/resources/network.ico       network-workgroup
    dlls/shell32/resources/optical_disc.ico  media-optical
    dlls/shell32/resources/optical_drive.ico drive-optical
    dlls/shell32/resources/play.ico          sf:play.fill
    dlls/shell32/resources/printer.ico       printer
    dlls/shell32/resources/ramdisk.ico       sf:memorychip
    dlls/shell32/resources/recent.ico        document-open-recent
    dlls/shell32/resources/rename.ico        rename
    dlls/shell32/resources/restricted.ico    dialog-error
    dlls/shell32/resources/search.ico        edit-find
    dlls/shell32/resources/security.ico      sf:lock
    dlls/shell32/resources/shield.ico        sf:shield.lefthalf.filled
    dlls/shell32/resources/shortcut.ico      overlay:emblem-symbolic-link
    dlls/shell32/resources/shut_down.ico     system-shutdown
    dlls/shell32/resources/sleep.ico         sleep
    dlls/shell32/resources/trash_file.ico    user-trash
    dlls/shell32/resources/trash_full.ico    user-trash-full
    dlls/shell32/resources/update.ico        software-update-available
    dlls/shell32/resources/users.ico         sf:person.2
    dlls/shell32/resources/video.ico         video-x-generic
    dlls/shell32/resources/window.ico        window
    dlls/user32/resources/oic_bang.ico       dialog-warning
    dlls/user32/resources/oic_hand.ico       sf:xmark.circle.fill
    dlls/user32/resources/oic_note.ico       sf:info.circle.fill
    dlls/user32/resources/oic_ques.ico       sf:questionmark.circle.fill
    dlls/user32/resources/oic_sample.ico     window
    dlls/user32/resources/oic_shield.ico     sf:shield.lefthalf.filled
    dlls/user32/resources/oic_winlogo.ico    sf:wineglass
    dlls/display.drv16/oic_hand.ico          sf:xmark.circle.fill
    dlls/comctl32/idi_tt_error_md.ico        sf:xmark.circle.fill
    dlls/comctl32/idi_tt_error_sm.ico        sf:xmark.circle.fill
    dlls/comctl32/idi_tt_info_md.ico         sf:info.circle.fill
    dlls/comctl32/idi_tt_info_sm.ico         sf:info.circle.fill
    dlls/comctl32/idi_tt_warn_md.ico         dialog-warning
    dlls/comctl32/idi_tt_warn_sm.ico         dialog-warning
    dlls/comdlg32/cdrom.ico                  media-optical
    dlls/comdlg32/floppy.ico                 media-floppy
    dlls/comdlg32/folder.ico                 folder
    dlls/comdlg32/folder2.ico                folder-open
    dlls/comdlg32/hdisk.ico                  drive-harddisk
    dlls/comdlg32/network.ico                net-drive
    dlls/comdlg32/pd32_collate.ico           pages:123123
    dlls/comdlg32/pd32_nocollate.ico         pages:112233
    dlls/comdlg32/pd32_landscape.ico         landscape
    dlls/comdlg32/pd32_portrait.ico          portrait
    dlls/appwiz.cpl/appwiz.ico               wine-software
    dlls/desk.cpl/desk.ico                   wine-display
    dlls/inetcpl.cpl/inetcpl.ico             wine-internet
    dlls/joy.cpl/joy.ico                     wine-joystick
    programs/cmd/wcmd.ico                    wine-console
    programs/hh/winhelp.ico                  wine-help
    programs/iexplore/iexplore.ico           wine-browser
    programs/msiexec/msiexec.ico             wine-software
    programs/notepad/notepad.ico             wine-notepad
    programs/regedit/bin.ico                 value-binary
    programs/regedit/computer.ico            computer
    programs/regedit/folder.ico              folder
    programs/regedit/folderopen.ico          folder-open
    programs/regedit/regedit.ico             wine-registry
    programs/regedit/string.ico              value-text
    programs/taskmgr/taskmgr.ico             wine-monitor
    programs/taskmgr/window.ico              window
    programs/taskmgr/windowsm.ico            window
    programs/winecfg/logo.ico                sf:wineglass
    programs/winecfg/winecfg.ico             wine-settings
    programs/winefile/winefile.ico           wine-files
    programs/winemine/winemine.ico           wine-mines
    programs/winetest/winetest.ico           wine-tests
    programs/winhlp32/winhelp.ico            wine-help
    programs/wordpad/wordpad.ico             wine-text
""".splitlines() if line.strip())}

LEFT_ALONE = {"dlls/comctl32/idi_dragarrow.ico": "a mark that shows where a dragged item will land, not a picture"}

SHELL = {k: v for k, v in (line.split() for line in """
    IDI_SHELL_DOCUMENT              x-office-document
    IDI_SHELL_FLOPPY                drive-removable-media
    IDI_SHELL_ENTIRE_NETWORK        sf:globe.desk
    IDI_SHELL_NETWORK               globe-mouse
    IDI_SHELL_MY_NETWORK_PLACES     globe-computer
    IDI_SHELL_FOLDER_SMALL_XP       folder-programs
    IDI_SHELL_RUN                   application-x-executable
    IDI_SHELL_FOLDER_OPEN_LARGE     overlay:emblem-shared
    IDI_SHELL_FOLDER_OPEN_SMALL     overlay:sf:clock.fill
    IDI_SHELL_MODEM_FOLDER          folder-network-connections
    IDI_SHELL_CONTROL_PANEL         folder-system
    IDI_SHELL_APP_FOLDER            folder-programs
    IDI_SHELL_PRINTERS_FOLDER       folder-print
    IDI_SHELL_FONTS_FOLDER          folder-fonts
    IDI_SHELL_MUSIC_CD              disc-audio
    IDI_SHELL_TREE                  sf:tree
    IDI_SHELL_REMOTE_FOLDER         computer
    IDI_SHELL_SEARCH_FOLDER         folder-saved-search
    IDI_SHELL_CONFIRM_SHUTDOWN      computer-off
    IDI_SHELL_UNKNOWN_DRIVE         drive-unknown
    IDI_SHELL_FILES                 edit-copy
    IDI_SHELL_FILE_SEARCH           search-page
    IDI_SHELL_SYSTEM_SEARCH         search-computer
    IDI_SHELL_PRINTERS_FOLDER_XP    folder-print
    IDI_SHELL_ADD_PRINTER           printer-add
    IDI_SHELL_REMOTE_PRINTER        printer-network
    IDI_SHELL_TO_FILE_PRINTER       printer-file
    IDI_SHELL_TRASH_FILE            user-trash-full
    IDI_SHELL_TRASH_FOLDER          user-trash-full
    IDI_SHELL_TRASH_MIXED           user-trash-full
    IDI_SHELL_FILE_OVERWRITE        files-warning
    IDI_SHELL_FOLDER_OVERWRITE      folder-warning
    IDI_SHELL_INSTALL               system-software-install
    IDI_SHELL_CONFIG_FILE           library
    IDI_SHELL_BATCH_FILE            batch
    IDI_SHELL_LIBRARY_FILE          library
    IDI_SHELL_SYSTEM_FONT           font-x-generic
    IDI_SHELL_TRUETYPE_FONT         font-x-generic
    IDI_SHELL_POSTSCRIPT_FONT       font-x-generic
    IDI_SHELL_RUN2                  application-x-executable
    IDI_SHELL_CONFIRM_DELETE        dialog-warning
    IDI_SHELL_BACKUP                backup
    IDI_SHELL_DISK_CHECK            check-disk
    IDI_SHELL_DEFRAGMENT            defragment
    IDI_SHELL_TREEVIEW              sf:list.bullet.indent
    IDI_SHELL_NETWORK_FOLDER        folder-network-connections
    IDI_SHELL_FAVORITES_FOLDER      folder-favorites
    IDI_SHELL_CHECKLIST_FOLDER      sf:checklist
    IDI_SHELL_NET_CONNECTIONS       folder-network-connections
    IDI_SHELL_NEW_WEB_FOLDER        folder-new
    IDI_SHELL_VISUAL_SETTINGS       batch
    IDI_SHELL_NEW_WEB_PAGE          text-html
    IDI_SHELL_REMOTE_CONNECTION     globe-computer
    IDI_SHELL_WINDOW_ON_MONITOR     video-display
    IDI_SHELL_DESKTOP_ON_MONITOR    user-desktop
    IDI_SHELL_WINDOW_WITH_SIDEBAR   sf:sidebar.left
    IDI_SHELL_MAXIMIZED_WINDOW      window
    IDI_SHELL_FLOATING_WINDOWS      sf:rectangle.on.rectangle
    IDI_SHELL_ONE_CLICK_OPEN        page-hand
    IDI_SHELL_TWO_CLICK_OPEN        page-pointer
    IDI_SHELL_WEB_FOLDERS           folder-remote
    IDI_SHELL_PASSWORDS             sf:key
    IDI_SHELL_FAX                   sf:faxmachine
    IDI_SHELL_DEFAULT_FAX           test-page
    IDI_SHELL_DEFAULT_NETWORK_FAX   fax-network
    IDI_SHELL_NETWORK_FAX           fax-network
    IDI_SHELL_DEFAULT_FOLDER        folder-system
    IDI_SHELL_DVD                   disc-dvd
    IDI_SHELL_DOCUMENTS             edit-copy
    IDI_SHELL_IMAGE_FILE            camera-photo
    IDI_SHELL_MUSIC_CD_95           disc-audio
    IDI_SHELL_CARD_READER           media-flash
    IDI_SHELL_DOWNLOAD              overlay:emblem-downloads
    IDI_SHELL_DOWNLOAD_EMBLEM       overlay:emblem-downloads
    IDI_SHELL_REMOVABLE_DISK        drive-removable-media
    IDI_SHELL_BAD_REMOVABLE_DISK    disk-bad
    IDI_SHELL_MY_PICTURES           folder-pictures
    IDI_SHELL_MY_MUSIC              folder-music
    IDI_SHELL_MY_VIDEOS             folder-videos
    IDI_SHELL_MSN                   🦋
    IDI_SHELL_DELETE                edit-delete
    IDI_SHELL_UPLOAD                upload
    IDI_SHELL_INTERNET_RADIO        sf:radio
    IDI_SHELL_UPLOAD_PHOTO          picture-upload
    IDI_SHELL_PRINT_PHOTO           picture-print
    IDI_SHELL_NEW_NETWORK_FOLDER    folder-remote
    IDI_SHELL_WRITE_DISC            disc-burn
    IDI_SHELL_DELETE_FILE           sf:text.badge.xmark
    IDI_SHELL_ERASE_DISC            disc-erase
    IDI_SHELL_TO_FOLDER             folder-drag-accept
    IDI_SHELL_BURN_DISC             disc-burn
    IDI_SHELL_SHARED_FOLDER         folder-publicshare
    IDI_SHELL_INSTALL_XP            system-software-install
    IDI_SHELL_INTERNET              globe-computer
    IDI_SHELL_WEB_CALENDAR          globe-clock
    IDI_SHELL_SEARCH_WINDOW         search-window
    IDI_SHELL_HYBRID_CD             disc-audio
    IDI_SHELL_UNKNOWN_DISC          disc-unknown
    IDI_SHELL_CD_ROM                disc-cd
    IDI_SHELL_CD_R                  disc-cd-r
    IDI_SHELL_CD_RW                 disc-cd-rw
    IDI_SHELL_DVD_RAM               disc-dvd-ram
    IDI_SHELL_DVD_R                 disc-dvd-r
    IDI_SHELL_DVD_ROM               disc-dvd
    IDI_SHELL_INTERNET_PRINTER      printer-network
    IDI_SHELL_JAZ_DRIVE             drive-removable-media
    IDI_SHELL_DVD_RW                disc-dvd-rw
    IDI_SHELL_NEW_FOLDER            folder-new
    IDI_SHELL_BURN_DISC2            disc-burn
    IDI_SHELL_APP_FOLDER_SMALL      folder-programs
    IDI_SHELL_RUN_SMALL             application-x-executable
    IDI_SHELL_SEARCH_DIRECTORY      folder-saved-search
    IDI_SHELL_WEB_BROWSER           applications-internet
""".splitlines() if line.strip())}


from .dlls import LIBRARIES                           # noqa: E402,F401  (its drawings register themselves)
from .strips import STRIPS                            # noqa: E402,F401
