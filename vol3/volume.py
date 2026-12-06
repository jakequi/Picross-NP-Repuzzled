"""Picross NP Vol. 3 — addresses and settings for tools/npbuild.py (ROM offsets, HiROM: bank C0 = 0x000000).
Derived with tools/survey.py and by matching Vol. 1's blobs/frames by content (most are identical, relocated)."""

ROM_NAME = 'Picross NP Vol. 3 (Japan) (Rev 1) (NP).sfc'
ROM_CRC32 = 0x717243E7
OUT_NAME = 'Picross NP Vol. 3 (English).sfc'

# free space (0xFF in the original); Vol. 2 uses 0x080000-0x09FFFF itself
FREE = [(0x0C6600, 0x0E0000), (0x0A8280, 0x0B0000), (0x03CA20, 0x040000), (0x05DEC0, 0x060000), (0x04BA00, 0x050000)]

# engine (same code as Vol. 1 unless noted)
LZ_JSL = bytes([0x22, 0x92, 0x19, 0xC0])
VWF_TABLE, VWF_BASE_ADD = 0x050000, 0x954
KANJI_LIST = 0x002A5B
METASPRITE_TABLE = 0x0A59B0                        # moved
PUZZLE_DB, PUZZLE_SIZE_TBL, PUZZLE_BLOCK_TBL = 0x0B0000, 0x0A6B14, 0x007054
PUZZLE_DB_END = 0x0C6524

TUT_BASE = 0x011682
TUT_NEW_BASE = 0x016000
TUT_ADC_SITE = 0x010B26
C1_BANK_END = 0x020000
FEATURE_PTRS = None                                # no Special-mode landmark notes (as Vol. 2)
PRIZE_PTRS = (0x014446, 6)
SAVE_WARN_PEA = [(0, 0x3FEA), (1, 0x4049)]

HELP_BLOB = 0x027CF8
CLEAR_STAMP_CHR = 0x02598F
GFX_LAYERS = {
    'menu_bg2': (0x0292A6, 0x02598F, 4),
    'title_bg1': (0x023D75, 0x020C6B, 4),
    'cert_bg1': (0x049D5D, 0x044D1C, 4, 0x000),
    'cert_bg1b': (0x049D5D, 0x044D1C, 4, 0x800),
    'bonus_bg2a': (0x04A3CD, 0x044D1C, 4, 0x000),
    'footer_bg2': (0x04A3CD, 0x044D1C, 4, 0x800),
    'prize_bg1': (0x0443CC, 0x042C13, 4),
    'cert_tmpl': (0x04A8DB, 0x044D1C, 4),   # not edited: its tiles must not be taken by the footer labels
}
LABEL_STYLES = {
    'menu': dict(fill=1, outline=3, font='arialbd.ttf', size=12),
    'header': dict(fill=4, outline=0xB, font='arialbd.ttf', size=13, keep_rows=(13, 16), y_off=1),
    'title_small': dict(fill=0xF, outline=None, pixel=True),
    'title_big': dict(fill=1, outline=None, font='arialbd.ttf', size=14),
    'tab_green': dict(fill=5, outline=None, font='arialbd.ttf', size=8, panel=9, vertical=True),
    'tab_pink': dict(fill=5, outline=None, font='arialbd.ttf', size=8, panel=0xE, vertical=True),
    'cert': dict(fill=4, outline=None, font='arialbd.ttf', size=12, bg=3, blank=0x0BF),
    'footer': dict(fill=3, outline=6, font='arialbd.ttf', size=11),
    'card': dict(fill=3, outline=None, font='ARIALNB.TTF', size=12, bg=7, blank=0x50),
    'deadline': dict(fill=0xB, outline=7, font='arialbd.ttf', size=11, blank=0x20),
}

CERT_CHR = 0x044D1C
CERT_MAPS = {'full': 0x049D5D, 'template': 0x04A8DB}
CERT_OTHER = [(0x049D5D, 0x800), (0x04A3CD, 0x000), (0x04A3CD, 0x800)]
CERT_BLANK = 0x0BF
CREDIT_FONT_BLOB = 0x047624
CREDIT_TABLE = 0x04B0FA
CREDIT_ATTR = {'T': 1, 'N': 5}
CREDIT_CENTRE = 41
RANK_MAP_BLOB = 0x04AD1D
RANK_TABLE = 0x014FB6
CREDIT_RECLAIM = True                              # reuse replaced rank-title/credit kana tiles (issue #7)
RANK_GLYPH_LIMIT = 0x100                           # per-mode certificate uploads only font tiles < 0x100 (issue #7)
RANK_CENTRE_ON_JP = True                           # centre rank titles where the Japanese ones were (issue #7)
