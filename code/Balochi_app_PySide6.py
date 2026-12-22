import sys
import json
import math
import random
import unicodedata
import multiprocessing
from pathlib import Path

from playsound import playsound
from PySide6.QtCore import Qt, QTimer, QRectF, QPointF, QSize
from PySide6.QtGui import (
    QPixmap, QColor, QPainter, QPainterPath, QPen, QPolygonF, QIcon, QFont,
)
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QFrame, QLabel, QPushButton, QLineEdit, QProgressBar, QGraphicsDropShadowEffect,
    QSizePolicy,
)


# ============================================================
#               MODULE-LEVEL AUDIO HELPER
# ============================================================
def _play_audio_process(file_path):
    try:
        playsound(file_path)
    except Exception as e:
        print(f"Audio error: {e}")


# ============================================================
#                     OOP SECTION  (unchanged)
# ============================================================

class Alphabet:

    def __init__(self, name, sound, picture, words):
        self.name = name
        self.sound = sound
        self.picture = picture
        self.words = words

    def show_information(self):
        return {
            "name": self.name,
            "sound": self.sound,
            "picture": self.picture,
            "words": self.words
        }


class Vowel(Alphabet):
    pass


class Consonant(Alphabet):
    pass


class Diagraph(Alphabet):
    pass


# ---------------------- VOWEL OBJECTS -----------------------
a = Vowel("A", "A sound", "Picture/a.jpg", ["Anár"])
aa = Vowel("Á", "Á sound", "Picture/aa.jpg", ["Ázmán"])
e = Vowel("E", "E sound", "Picture/e.jpg", ["Estár"])
ee = Vowel("É", "É sound", "Picture/ee.jpg", ["Ésherk"])
i = Vowel("I", "I sound", "Picture/i.jpg", ["Inch"])
o = Vowel("O", "O sound", "Picture/o.jpg", ["Ostád"])
oo = Vowel("Ó", "Ó sound", "Picture/oo.jpg", ["Óhnág"])
u = Vowel("U", "U sound", "Picture/u.jpg", ["Ud"])

# --------------------- CONSONANT OBJECTS --------------------
b = Consonant("B", "B sound", "Picture/b.jpg", ["Báli"])
d = Consonant("D", "D sound", "Picture/d.jpg", ["Dast"])
g = Consonant("G", "G sound", "Picture/g.jpg", ["Gósh"])
h = Consonant("H", "H sound", "Picture/h.jpg", ["Hayk"])
j = Consonant("J", "J sound", "Picture/j.jpg", ["Jig"])
k = Consonant("K", "K sound", "Picture/k.jpg", ["Kóndh"])
l = Consonant("L", "L sound", "Picture/l.jpg", ["Lonth"])
m = Consonant("M", "M sound", "Picture/m.jpg", ["Móz"])
n = Consonant("N", "N sound", "Picture/n.jpg", ["Nibag"])
p = Consonant("P", "P sound", "Picture/p.jpg", ["Poll"])
r = Consonant("R", "R sound", "Picture/r.jpg", ["Róch"])
s = Consonant("S", "S sound", "Picture/s.jpg", ["Seng"])
t = Consonant("T", "T sound", "Picture/t.jpg", ["Ták"])
w = Consonant("W", "W sound", "Picture/w.jpg", ["Wád"])
y = Consonant("Y", "Y sound", "Picture/y.jpg", ["Yakk"])
z = Consonant("Z", "Z sound", "Picture/z.jpg", ["Zer"])

# ---------------------- DIAGRAPH OBJECTS --------------------
ch = Diagraph("Ch", "Ch sound", "Picture/ch.jpg", ["Chamm"])
dh = Diagraph("Dh", "Dh sound", "Picture/dh.jpg", ["Dhál"])
sh = Diagraph("Sh", "Sh sound", "Picture/sh.jpg", ["Shir"])
th = Diagraph("Th", "Th sound", "Picture/th.jpg", ["Thásin"])
zh = Diagraph("Zh", "Zh sound", "Picture/zh.jpg", ["Zháng"])

# ------------------- COLLECTIONS OF OBJECTS -----------------
vowels = [a, aa, e, ee, i, o, oo, u]
short_vowels = [a, e, o]
long_vowels = [aa, i, ee, o, oo, u]

consonants = [b, d, g, h, j, k, l, m, n, p, r, s, t, w, y, z]
diagraphs = [ch, dh, sh, th, zh]

all_alphabets = [
    a, aa, b, ch, d, dh, e, ee, g, h, i, j, k, l, m,
    n, o, oo, p, r, s, sh, t, th, u, w, y, z, zh
]

FONT = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial"


def _norm(text):
    """Lower-case and strip accents so 'Á' can be found by typing 'a'."""
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn").lower()


# ============================================================
#      VECTOR ICONS (drawn with QPainter, always crisp)
# ============================================================
def make_pixmap(name, color="#FFFFFF", px=20):
    """Draws a small icon at 4x resolution so it stays sharp on any screen."""
    ratio = 4
    pm = QPixmap(px * ratio, px * ratio)
    pm.fill(Qt.transparent)
    pm.setDevicePixelRatio(ratio)

    col = QColor(color)
    pen = QPen(col, 6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)

    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.scale(px / 64, px / 64)          # draw in a 64 x 64 space
    p.setPen(Qt.NoPen)
    p.setBrush(col)

    if name == "moon":
        shape = QPainterPath()
        shape.addEllipse(QRectF(10, 8, 46, 46))
        cut = QPainterPath()
        cut.addEllipse(QRectF(26, 2, 46, 46))
        p.drawPath(shape.subtracted(cut))
    elif name == "sun":
        p.drawEllipse(QPointF(32, 32), 12, 12)
        p.setPen(pen)
        for step in range(8):
            ang = math.radians(step * 45)
            p.drawLine(QPointF(32 + math.cos(ang) * 20, 32 + math.sin(ang) * 20),
                       QPointF(32 + math.cos(ang) * 28, 32 + math.sin(ang) * 28))
    elif name == "search":
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(QRectF(8, 8, 34, 34))
        p.drawLine(QPointF(38, 38), QPointF(56, 56))
    elif name in ("star", "star_outline"):
        pts = []
        for step in range(10):
            ang = math.radians(-90 + step * 36)
            rad = 29 if step % 2 == 0 else 12
            pts.append(QPointF(32 + rad * math.cos(ang), 34 + rad * math.sin(ang)))
        if name == "star_outline":
            p.setPen(QPen(col, 5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            p.setBrush(Qt.NoBrush)
        p.drawPolygon(QPolygonF(pts))
    elif name == "quiz":
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawEllipse(QRectF(6, 6, 52, 52))
        font = QFont("Segoe UI")
        font.setBold(True)
        font.setPixelSize(36)
        p.setFont(font)
        p.drawText(QRectF(6, 6, 52, 52), Qt.AlignCenter, "?")
    elif name == "speaker":
        p.drawPolygon(QPolygonF([QPointF(8, 24), QPointF(20, 24), QPointF(34, 12),
                                 QPointF(34, 52), QPointF(20, 40), QPointF(8, 40)]))
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawArc(QRectF(26, 20, 18, 24), -60 * 16, 120 * 16)
        p.drawArc(QRectF(24, 10, 32, 44), -60 * 16, 120 * 16)
    elif name == "stop":
        p.drawRoundedRect(QRectF(14, 14, 36, 36), 6, 6)
    elif name == "music":
        p.drawEllipse(QRectF(8, 42, 18, 13))
        p.drawEllipse(QRectF(36, 36, 18, 13))
        p.setPen(QPen(col, 5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.drawLine(QPointF(24, 48), QPointF(24, 12))
        p.drawLine(QPointF(52, 42), QPointF(52, 8))
        p.drawLine(QPointF(24, 12), QPointF(52, 8))
    elif name == "play":
        p.drawPolygon(QPolygonF([QPointF(20, 10), QPointF(20, 54), QPointF(54, 32)]))
    elif name == "check":
        p.setPen(QPen(col, 8, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.setBrush(Qt.NoBrush)
        p.drawPolyline(QPolygonF([QPointF(12, 34), QPointF(26, 48), QPointF(52, 16)]))
    elif name == "book":
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(QRectF(8, 12, 48, 40), 6, 6)
        p.drawLine(QPointF(32, 12), QPointF(32, 52))
        p.drawLine(QPointF(15, 24), QPointF(26, 24))
        p.drawLine(QPointF(38, 24), QPointF(49, 24))
        p.drawLine(QPointF(15, 34), QPointF(26, 34))
        p.drawLine(QPointF(38, 34), QPointF(49, 34))
    p.end()
    return pm


# ============================================================
#      CARD WIDGET (rounded, optional colored top accent)
# ============================================================
class Card(QFrame):
    def __init__(self, bg, border, accent=None, radius=18):
        super().__init__()
        self._bg = QColor(bg)
        self._border = QColor(border)
        self._accent = QColor(accent) if accent else None
        self._radius = radius

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        rect = QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5)
        path = QPainterPath()
        path.addRoundedRect(rect, self._radius, self._radius)
        painter.fillPath(path, self._bg)
        if self._accent is not None:
            painter.save()
            painter.setClipPath(path)
            painter.fillRect(QRectF(rect.left(), rect.top(), rect.width(), 8), self._accent)
            painter.restore()
        painter.setPen(QPen(self._border, 1))
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)
        painter.end()


# ============================================================
#                        GUI CLASS
# ============================================================

class AlphabetApp(QMainWindow):

    def __init__(self):
        super().__init__()

        # Window settings
        self.setWindowTitle("Balóchi Bongéji")
        self.resize(1100, 820)
        self.setMinimumSize(900, 700)

        # Theme definitions
        self.current_theme_mode = "Light"
        self._init_themes()

        # App State
        self.current_category = []
        self.current_category_name = ""
        self.current_index = 0
        self.current_image = None
        self.rhythm_active = False
        self.full_audio_active = False
        self.audio_process = None
        self.rhythm_index = 0
        self.current_view_state = "loading"

        # Saved progress (viewed / learned / favorites)
        self.progress_file = Path(__file__).resolve().parent / "progress.json"
        self._load_progress()

        # Quiz state
        self.quiz_questions = []
        self.quiz_pos = 0
        self.quiz_score = 0
        self.quiz_options = []
        self.quiz_chosen = None

        # Timers (replace tkinter's root.after and the monitor thread)
        self.rhythm_timer = QTimer(self)
        self.rhythm_timer.setSingleShot(True)
        self.rhythm_timer.timeout.connect(self._rhythm_step)
        self.audio_timer = QTimer(self)
        self.audio_timer.setInterval(400)
        self.audio_timer.timeout.connect(self._check_full_audio)

        self.main_container = QWidget()
        self.main_container.setObjectName("root")
        self.root_layout = QVBoxLayout(self.main_container)
        self.root_layout.setContentsMargins(0, 0, 0, 0)
        self.root_layout.setSpacing(0)
        self.setCentralWidget(self.main_container)
        self.apply_background()

        # Start with App Loading / Welcome Screen
        self.show_loading_screen()

    # --------------------------------------------------------
    # THEMES
    # --------------------------------------------------------
    def _init_themes(self):
        if self.current_theme_mode == "Light":
            self.background = "#F8FAFC"
            self.white = "#FFFFFF"
            self.dark = "#1E293B"
            self.text = "#0F172A"
            self.card_bg = "#FFFFFF"
            self.card_sub_bg = "#F1F5F9"
            self.border = "#E2E8F0"
            self.header_subtext = "#64748B"
        else:  # Dark Theme
            self.background = "#0B0F19"
            self.white = "#1E293B"
            self.dark = "#020617"
            self.text = "#F8FAFC"
            self.card_bg = "#1E293B"
            self.card_sub_bg = "#0B0F19"
            self.border = "#334155"
            self.header_subtext = "#94A3B8"

        # Vibrant Educational App Accent Colors & Category Stroke Colors
        self.blue = "#2563EB"       # Vowels Accent
        self.blue_dark = "#1D4ED8"
        self.green = "#16A34A"      # Consonants Accent
        self.green_dark = "#15803D"
        self.orange = "#F97316"     # Diagraphs Accent
        self.orange_dark = "#C2410C"
        self.purple = "#8B5CF6"
        self.purple_dark = "#7C3AED"
        self.teal = "#06B6D4"
        self.teal_dark = "#0891B2"
        self.red = "#EF4444"
        self.red_dark = "#DC2626"
        self.grey = "#64748B"
        self.grey_dark = "#475569"

        self.light_blue = "#EEF2FF" if self.current_theme_mode == "Light" else "#1E1B4B"
        self.light_green = "#ECFDF5" if self.current_theme_mode == "Light" else "#064E3B"
        self.light_orange = "#FFF7ED" if self.current_theme_mode == "Light" else "#451A03"
        self.light_purple = "#F5F3FF" if self.current_theme_mode == "Light" else "#3B0764"
        self.light_teal = "#ECFEFF" if self.current_theme_mode == "Light" else "#042F2E"
        self.light_red = "#FEF2F2" if self.current_theme_mode == "Light" else "#4C0519"

    def apply_background(self):
        self.main_container.setStyleSheet(f"QWidget#root{{background:{self.background};}}")

    def toggle_theme(self):
        self.current_theme_mode = "Dark" if self.current_theme_mode == "Light" else "Light"
        self._init_themes()
        self.apply_background()

        state = getattr(self, "current_view_state", None)
        if state == "loading":
            self.show_loading_screen()
        elif state == "home":
            self.show_home()
        elif state == "category":
            self.show_category(self.current_category, self.current_category_name)
        elif state == "alphabet":
            self.show_alphabet(self.current_index)
        elif state == "quiz":
            self.show_quiz_question(autoplay=False)
        elif state == "quiz_result":
            self.show_quiz_result()
        else:
            self.show_home()

    # --------------------------------------------------------
    # PROGRESS - saved next to this script as progress.json
    # --------------------------------------------------------
    def _load_progress(self):
        self.viewed, self.learned, self.favorites = set(), set(), set()
        valid = {x.name for x in all_alphabets}
        try:
            if self.progress_file.exists():
                data = json.loads(self.progress_file.read_text(encoding="utf-8"))
                self.viewed = set(data.get("viewed", [])) & valid
                self.learned = set(data.get("learned", [])) & valid
                self.favorites = set(data.get("favorites", [])) & valid
        except Exception as ex:
            print(f"Could not read progress: {ex}")

    def _save_progress(self):
        try:
            self.progress_file.write_text(json.dumps({
                "viewed": sorted(self.viewed),
                "learned": sorted(self.learned),
                "favorites": sorted(self.favorites),
            }, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as ex:
            print(f"Could not save progress: {ex}")

    def _mark_viewed(self, alphabet):
        if alphabet.name not in self.viewed:
            self.viewed.add(alphabet.name)
            self._save_progress()

    def toggle_favorite(self, alphabet):
        self.favorites.symmetric_difference_update({alphabet.name})
        self._save_progress()
        self.show_alphabet(self.current_index)

    def toggle_learned(self, alphabet):
        self.learned.symmetric_difference_update({alphabet.name})
        self._save_progress()
        self.show_alphabet(self.current_index)

    # --------------------------------------------------------
    # UI HELPERS
    # --------------------------------------------------------
    def clear_screen(self):
        while self.root_layout.count():
            item = self.root_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

    def make_label(self, text, size=11, bold=False, color=None, bg="transparent",
                   padx=0, pady=0, radius=0, align=None, wrap=False):
        label = QLabel(text)
        weight = "bold" if bold else "normal"
        label.setStyleSheet(
            f"background:{bg};color:{color or self.text};font-family:{FONT};"
            f"font-size:{size}pt;font-weight:{weight};padding:{pady}px {padx}px;"
            f"border-radius:{radius}px;border:none;"
        )
        if align is not None:
            label.setAlignment(align)
        label.setWordWrap(wrap)
        # never let a layout squeeze the label below the height its text needs
        label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        return label

    def make_icon_label(self, name, color, px):
        label = QLabel()
        label.setPixmap(make_pixmap(name, color, px))
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("background:transparent;border:none;")
        return label

    def _add_shadow(self, widget):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(26)
        effect.setOffset(0, 5)
        effect.setColor(QColor(0, 0, 0, 38 if self.current_theme_mode == "Light" else 140))
        widget.setGraphicsEffect(effect)

    def make_card(self, radius=18, shadow=True, accent=None):
        card = Card(self.card_bg, self.border, accent, radius)
        if shadow:
            self._add_shadow(card)
        return card

    def make_box(self, bg, radius=12):
        box = QFrame()
        box.setObjectName("box")
        box.setStyleSheet(f"QFrame#box{{background:{bg};border:none;border-radius:{radius}px;}}")
        return box

    def create_button(self, text, command, bg, hover, fg="white", width=None, icon=None):
        button = QPushButton(text)
        button.setCursor(Qt.PointingHandCursor)
        button.setStyleSheet(
            f"QPushButton{{background:{bg};color:{fg};border:none;border-radius:11px;"
            f"padding:8px 18px;font-family:{FONT};font-size:11pt;font-weight:bold;}}"
            f"QPushButton:hover{{background:{hover};}}"
        )
        if icon:
            button.setIcon(QIcon(make_pixmap(icon, fg, 20)))
            button.setIconSize(QSize(20, 20))
        button.setMinimumHeight(42)
        # keep the button's full height; never squeeze it
        button.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        if width:
            button.setMinimumWidth(width * 10)
        button.clicked.connect(lambda checked=False: command())
        return button

    def add_theme_toggle_btn(self):
        if self.current_theme_mode == "Light":
            return self.create_button("Tahári", self.toggle_theme, self.purple, self.purple_dark, icon="moon")
        return self.create_button("Róshnái", self.toggle_theme, self.purple, self.purple_dark, icon="sun")

    def make_header(self, height):
        header = QFrame()
        header.setObjectName("header")
        header.setFixedHeight(height)
        header.setStyleSheet(f"QFrame#header{{background:{self.dark};border:none;}}")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(30, 0, 30, 0)
        layout.setSpacing(10)
        return header, layout

    def make_progress(self, value, total, color):
        bar = QProgressBar()
        bar.setRange(0, max(total, 1))
        bar.setValue(value)
        bar.setTextVisible(False)
        bar.setFixedHeight(10)
        bar.setStyleSheet(
            f"QProgressBar{{background:{self.border};border:none;border-radius:5px;}}"
            f"QProgressBar::chunk{{background:{color};border-radius:5px;}}"
        )
        return bar

    def get_alphabet_category_label(self, alphabet):
        if alphabet in short_vowels:
            return "Gwandhén Kassháb (Short Vowel)"
        elif alphabet in long_vowels:
            return "Drájen Kassháb (Long Vowel)"
        elif alphabet in vowels:
            return "Kassháb (Vowel)"
        elif alphabet in consonants:
            return "Jwánáb (Consonant)"
        elif alphabet in diagraphs:
            return "Jotkáb (Diagraph)"
        else:
            return "Balóchia Áb"

    def get_category_stroke_color(self, alphabet):
        if alphabet in diagraphs:
            return self.orange
        elif alphabet in vowels:
            return self.blue
        elif alphabet in consonants:
            return self.green
        else:
            return self.border

    # ========================================================
    # PROFESSIONAL CENTERED OPENING SCREEN
    # ========================================================
    def show_loading_screen(self):
        self.current_view_state = "loading"
        self.clear_screen()

        top_bar = QWidget()
        tl = QHBoxLayout(top_bar)
        tl.setContentsMargins(40, 20, 40, 0)
        tl.addStretch()
        tl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(top_bar)

        self.root_layout.addStretch()

        center = QWidget()
        center.setMaximumWidth(950)
        cl = QVBoxLayout(center)
        cl.setContentsMargins(60, 0, 60, 0)
        cl.setSpacing(8)

        cl.addWidget(self.make_icon_label("book", self.blue, 64))
        cl.addWidget(self.make_label("BALÓCHI BONGÉJI", 26, True, align=Qt.AlignCenter))

        para_card = self.make_card()
        pl = QVBoxLayout(para_card)
        pl.setContentsMargins(30, 24, 30, 26)
        pl.setSpacing(10)
        pl.addWidget(self.make_label("Pa Zobánéá Sharterén Syáhag", 13, True, self.blue, align=Qt.AlignCenter))

        paragraph_text = (
            "Pa zobánéá sharterén syáhag hamá ent ke labzáni tawárá gishénit. "
            "É hesábá becháray pa Balóchiá drostán sharterén syáhag Látini ent.\n\n"
            "Har zobánzántá ke Balóchi zobánay sará kár kotag, áiá hamé gapp jatag "
            "ke pa Balóchiá Látini syahag sharter ent. Yakkéá ham nagoshtag ke Arabi syáhag sharter ent.\n\n"
            "May tahá, bezán Balóchiay nebeshtah kanók o wánókáni tahá ham bázéné é gappá zánt "
            "bale wahdé Arabi syáhagay yalah dayag o Látiniay ziragay gapp kayt godhá má delá porr kot nakanén.\n"
            "May delá wadh wadhén tors yá jost pád kayt."
        )
        pl.addWidget(self.make_label(paragraph_text, 11, color=self.header_subtext,
                                     align=Qt.AlignCenter, wrap=True))
        cl.addSpacing(8)
        cl.addWidget(para_card)
        cl.addSpacing(12)

        start_btn = self.create_button("Darbarag Bendát Kan", self.show_home, self.blue, self.blue_dark, icon="play")
        cl.addWidget(start_btn, alignment=Qt.AlignHCenter)

        self.root_layout.addWidget(center, alignment=Qt.AlignHCenter)
        self.root_layout.addStretch()

    # ========================================================
    # HOME
    # ========================================================
    def show_home(self):
        self.stop_all_audio()
        self.current_view_state = "home"
        self.clear_screen()

        header, hl = self.make_header(95)
        hl.addWidget(self.make_label("BALÓCHI BONGÉJI", 26, True, "white"))
        hl.addStretch()
        hl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(header)

        content = QWidget()
        vl = QVBoxLayout(content)
        vl.setContentsMargins(45, 16, 45, 20)
        vl.setSpacing(6)

        vl.addWidget(self.make_label("Dargéj Balóchiá Ábáná", 20, True))
        vl.addWidget(self.make_label(
            "Balóchiá Ábáni, tawár ó mesáláni shóházagay háterá yak Dróshomay gechén bikan.",
            11, color=self.header_subtext))

        # search / jump + favorites + quiz row
        tools = QHBoxLayout()
        tools.setSpacing(10)
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Jump to a letter or word (e.g. Sh, Ostád)")
        self.search_input.addAction(QIcon(make_pixmap("search", self.grey, 18)), QLineEdit.LeadingPosition)
        self.search_input.setFixedSize(340, 42)
        self.search_input.setStyleSheet(
            f"QLineEdit{{background:{self.card_bg};color:{self.text};border:1px solid {self.border};"
            f"border-radius:11px;padding:0 12px;font-family:{FONT};font-size:11pt;}}"
            f"QLineEdit:focus{{border:2px solid {self.blue};}}"
        )
        self.search_input.returnPressed.connect(self.search_letter)
        tools.addWidget(self.search_input)
        tools.addWidget(self.create_button("Go", self.search_letter, self.blue, self.blue_dark))
        tools.addStretch()
        tools.addWidget(self.create_button(f"Favorites ({len(self.favorites)})", self.show_favorites,
                                           self.orange, self.orange_dark, icon="star"))
        tools.addWidget(self.create_button("Quiz", self.start_quiz, self.teal, self.teal_dark, icon="quiz"))
        vl.addLayout(tools)

        self.search_msg = self.make_label("", 10, color=self.red)
        self.search_msg.setVisible(False)
        vl.addWidget(self.search_msg)

        # overall progress
        total = len(all_alphabets)
        vl.addSpacing(6)
        vl.addWidget(self.make_label(
            f"Letters viewed {len(self.viewed)} / {total}     Learned {len(self.learned)} / {total}",
            10, True, self.header_subtext))
        vl.addWidget(self.make_progress(len(self.viewed), total, self.green))
        vl.addSpacing(10)

        cards = QGridLayout()
        cards.setSpacing(20)
        for col in range(3):
            cards.setColumnStretch(col, 1)
        for row in range(2):
            cards.setRowStretch(row, 1)

        def make_card(r_, c_, title, letters, count, color, light_c, cmd):
            card = self.make_card(accent=color)
            card.setMinimumHeight(200)
            # Ignored width = every column gets exactly the same width
            card.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)
            self.create_card_layout(card, title, letters, count, color, light_c, cmd)
            cards.addWidget(card, r_, c_)

        make_card(0, 0, "Balóchia Áb", "A Á B Ch D Dh...", f"{len(all_alphabets)} alphabets", self.purple, self.light_purple, lambda: self.show_category(all_alphabets, "Balóchia Áb"))
        make_card(0, 1, "Kassháb", "A Á E É I O Ó U", f"{len(vowels)} alphabets", self.blue, self.light_blue, lambda: self.show_category(vowels, "Kassháb"))
        make_card(0, 2, "Jwánáb", "B D G H J K L M...", f"{len(consonants)} alphabets", self.green, self.light_green, lambda: self.show_category(consonants, "Jwánáb"))
        make_card(1, 0, "Gwandhén Kassháb", "A E O", f"{len(short_vowels)} alphabets", self.teal, self.light_teal, lambda: self.show_category(short_vowels, "Gwandhén Kassháb"))
        make_card(1, 1, "Drájen Kassháb", "Á  É U Ó", f"{len(long_vowels)} alphabets", self.red, self.light_red, lambda: self.show_category(long_vowels, "Drájen Kassháb"))
        make_card(1, 2, "Jotkáb", "Ch Dh Sh Th Zh", f"{len(diagraphs)} alphabets", self.orange, self.light_orange, lambda: self.show_category(diagraphs, "Jotkáb"))

        vl.addLayout(cards, 1)
        self.root_layout.addWidget(content, 1)

    def create_card_layout(self, card, title, letters, count, color, light_color, command):
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 24, 20, 18)   # 24 top = clear of the 8px accent bar
        layout.setSpacing(8)

        layout.addWidget(self.make_label(title, 15, True, align=Qt.AlignCenter))
        layout.addWidget(self.make_label(letters, 11, True, color, light_color,
                                         padx=10, pady=9, radius=10, align=Qt.AlignCenter))
        layout.addWidget(self.make_label(count, 10, color=self.header_subtext, align=Qt.AlignCenter))
        layout.addStretch()
        layout.addWidget(self.create_button("Dargéj →", command, color, color, width=12),
                         alignment=Qt.AlignHCenter)

    # --------------------------------------------------------
    # search and favorites
    # --------------------------------------------------------
    def _show_search_message(self, text):
        self.search_msg.setText(text)
        self.search_msg.setVisible(True)

    def search_letter(self):
        query = self.search_input.text().strip()
        if not query:
            return
        raw, norm = query.lower(), _norm(query)

        found = None
        for idx, alpha in enumerate(all_alphabets):          # exact letter (accent-aware)
            if alpha.name.lower() == raw:
                found = idx
                break
        if found is None:
            for idx, alpha in enumerate(all_alphabets):      # exact letter (accent-free)
                if _norm(alpha.name) == norm:
                    found = idx
                    break
        if found is None:
            for idx, alpha in enumerate(all_alphabets):      # example word starts with
                if any(_norm(wd).startswith(norm) for wd in alpha.words):
                    found = idx
                    break
        if found is None:
            for idx, alpha in enumerate(all_alphabets):      # example word contains
                if any(norm in _norm(wd) for wd in alpha.words):
                    found = idx
                    break

        if found is None:
            self._show_search_message(f"No letter or word matches “{query}”.")
            return
        self.current_category = all_alphabets
        self.current_category_name = "Balóchia Áb"
        self.show_alphabet(found)

    def show_favorites(self):
        letters = [x for x in all_alphabets if x.name in self.favorites]
        if not letters:
            self._show_search_message("No favorites yet. Open a letter and tap Favorite.")
            return
        self.show_category(letters, "Favorites")

    # ========================================================
    # CATEGORY
    # ========================================================
    def show_category(self, category, category_name):
        self.current_category = category
        self.current_category_name = category_name
        self.current_view_state = "category"
        self.clear_screen()

        header, hl = self.make_header(90)
        hl.addWidget(self.create_button("← Poshtá Byá", self.show_home, "#334155", "#475569"))
        hl.addSpacing(5)
        hl.addWidget(self.make_label(category_name, 20, True, "white"))
        hl.addStretch()

        if category_name == "Balóchia Áb":
            # Yakk yakká Goshedár (Rhythm) Button with Stop Toggle
            if self.rhythm_active:
                hl.addWidget(self.create_button("Tawáran Band kan", self.play_rhythm,
                                                self.red, self.red_dark, icon="stop"))
            else:
                hl.addWidget(self.create_button("Yakk yakká Goshedár", self.play_rhythm,
                                                self.blue, self.blue_dark, icon="music"))

            # Sarjámen Tawáran Góshdár (Full Audio) Button with Stop Toggle
            if self.full_audio_active:
                hl.addWidget(self.create_button("Sarjámenen Tawará Band Kan", self.play_full_audio,
                                                self.red, self.red_dark, icon="stop"))
            else:
                hl.addWidget(self.create_button("Sarjámen Tawáran Góshdár", self.play_full_audio,
                                                self.green, self.green_dark, icon="speaker"))

        hl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(header)

        content = QWidget()
        vl = QVBoxLayout(content)
        vl.setContentsMargins(50, 26, 50, 30)
        vl.setSpacing(8)

        vl.addWidget(self.make_label("Yakk áb é Gechén kan", 12))

        # progress for this category
        seen = sum(1 for x in category if x.name in self.viewed)
        vl.addWidget(self.make_label(f"Viewed {seen} / {len(category)}      ✓ learned   ★ favorite",
                                     10, True, self.header_subtext))
        vl.addWidget(self.make_progress(seen, len(category), self.blue))
        vl.addSpacing(8)

        grid = QGridLayout()
        grid.setSpacing(14)
        columns = 6 if len(category) > 16 else 5
        rows = (len(category) + columns - 1) // columns
        for column in range(columns):
            grid.setColumnStretch(column, 1)
        for row in range(rows):
            grid.setRowStretch(row, 1)

        for index, alphabet in enumerate(category):
            stroke_col = self.get_category_stroke_color(alphabet)
            marks = []
            if alphabet.name in self.learned:
                marks.append("✓")
            if alphabet.name in self.favorites:
                marks.append("★")
            text = alphabet.name + (f"\n{' '.join(marks)}" if marks else "")

            button = QPushButton(text)
            button.setCursor(Qt.PointingHandCursor)
            # Ignored in both directions = every cell is exactly the same size
            button.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
            button.setMinimumHeight(72)
            button.setStyleSheet(
                f"QPushButton{{background:{self.card_bg};color:{self.text};border:2px solid {stroke_col};"
                f"border-radius:16px;font-family:{FONT};font-size:18pt;font-weight:bold;}}"
                f"QPushButton:hover{{background:{self.blue};color:white;border-color:{self.blue};}}"
            )
            button.clicked.connect(lambda checked=False, idx=index: self.show_alphabet(idx))
            grid.addWidget(button, index // columns, index % columns)

        vl.addLayout(grid, 1)
        self.root_layout.addWidget(content, 1)

    # ========================================================
    # SINGLE ALPHABET
    # ========================================================
    def show_alphabet(self, index):
        self.current_index = index
        alphabet = self.current_category[index]
        self.current_view_state = "alphabet"
        self.clear_screen()
        self._mark_viewed(alphabet)

        header, hl = self.make_header(80)
        hl.addWidget(self.create_button(
            "← Posht Byá",
            lambda: self.show_category(self.current_category, self.current_category_name),
            "#334155", "#475569"))
        hl.addStretch()
        hl.addWidget(self.make_label(self.current_category_name, 12, color=self.header_subtext))
        hl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(header)

        content = QWidget()
        grid = QGridLayout(content)
        grid.setContentsMargins(45, 26, 45, 16)
        grid.setHorizontalSpacing(24)
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        grid.setRowStretch(0, 1)

        # ---- picture card
        self.picture_card = self.make_card()
        self.picture_card.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)
        pl = QVBoxLayout(self.picture_card)
        pl.setContentsMargins(25, 20, 25, 25)
        pl.addWidget(self.make_label("Aks", 10, True, align=Qt.AlignCenter))

        picture_area = QFrame()
        picture_area.setObjectName("box")
        picture_area.setStyleSheet(
            f"QFrame#box{{background:{self.card_sub_bg};border:1px solid {self.border};border-radius:14px;}}")
        area_layout = QVBoxLayout(picture_area)
        area_layout.setContentsMargins(10, 10, 10, 10)
        self.display_picture(picture_area, alphabet)
        pl.addWidget(picture_area, 1)
        grid.addWidget(self.picture_card, 0, 0)

        # ---- info card
        self.info_card = self.make_card()
        self.info_card.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding)
        il = QVBoxLayout(self.info_card)
        il.setContentsMargins(25, 18, 25, 20)
        il.setSpacing(8)

        self.alphabet_label = self.make_label(alphabet.name, 54, True, self.blue, align=Qt.AlignCenter)
        il.addWidget(self.alphabet_label)

        cat_tag = self.get_alphabet_category_label(alphabet)
        il.addWidget(self.make_label(cat_tag, 9, True, self.blue, self.light_blue,
                                     padx=10, pady=4, radius=8), alignment=Qt.AlignHCenter)

        sound_box = self.make_box(self.light_blue)
        sl = QVBoxLayout(sound_box)
        sl.setContentsMargins(10, 8, 10, 8)
        sl.setSpacing(2)
        sl.addWidget(self.make_label("Tawár", 10, True, self.blue, align=Qt.AlignCenter))
        sl.addWidget(self.make_label(alphabet.sound, 11, align=Qt.AlignCenter))
        il.addSpacing(4)
        il.addWidget(sound_box)

        il.addSpacing(4)
        il.addWidget(self.make_label("Labzáni Mesál", 10, True, align=Qt.AlignCenter))
        for word in alphabet.words:
            il.addWidget(self.make_label(word, 12, bg=self.card_sub_bg, padx=15, pady=10,
                                         radius=10, align=Qt.AlignCenter))

        il.addStretch()
        il.addWidget(self.create_button("Tawárá Goshdár", lambda: self.play_letter_sound(alphabet),
                                        self.blue, self.blue_dark, icon="speaker"),
                     alignment=Qt.AlignHCenter)

        # favorite + learned toggles
        actions = QHBoxLayout()
        actions.setSpacing(10)
        actions.addStretch()
        is_fav = alphabet.name in self.favorites
        is_learned = alphabet.name in self.learned
        actions.addWidget(self.create_button(
            "Favorited" if is_fav else "Favorite",
            lambda: self.toggle_favorite(alphabet),
            self.orange if is_fav else self.grey,
            self.orange_dark if is_fav else self.grey_dark,
            icon="star" if is_fav else "star_outline"))
        actions.addWidget(self.create_button(
            "Learned" if is_learned else "Mark as learned",
            lambda: self.toggle_learned(alphabet),
            self.green if is_learned else self.grey,
            self.green_dark if is_learned else self.grey_dark,
            icon="check"))
        actions.addStretch()
        il.addLayout(actions)

        grid.addWidget(self.info_card, 0, 1)
        self.root_layout.addWidget(content, 1)

        # ---- navigation
        navigation = QWidget()
        nl = QHBoxLayout(navigation)
        nl.setContentsMargins(45, 0, 45, 22)
        nl.addWidget(self.create_button("← Pesari", self.previous_alphabet, "#475569", "#334155"))
        nl.addStretch()
        nl.addWidget(self.make_label(f"{self.current_index + 1} / {len(self.current_category)}", 11, True))
        nl.addStretch()
        nl.addWidget(self.create_button("Dommé →", self.next_alphabet, self.blue, self.blue_dark))
        self.root_layout.addWidget(navigation)

    def display_picture(self, parent, alphabet):
        script_dir = Path(__file__).resolve().parent
        picture_path = script_dir / alphabet.picture

        if picture_path.exists():
            try:
                pixmap = QPixmap(str(picture_path))
                if pixmap.isNull():
                    raise ValueError("unsupported or corrupt image")
                self.current_image = pixmap.scaled(320, 320, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                image = QLabel()
                image.setPixmap(self.current_image)
                image.setAlignment(Qt.AlignCenter)
                image.setStyleSheet("background:transparent;border:none;")
                parent.layout().addWidget(image, 1)
            except Exception as ex:
                print(f"Failed to process image: {ex}")
                self.picture_placeholder(parent, alphabet)
        else:
            self.picture_placeholder(parent, alphabet)

    def picture_placeholder(self, parent, alphabet):
        lay = parent.layout()
        lay.addStretch()
        lay.addWidget(self.make_label(alphabet.name, 80, True, self.header_subtext, align=Qt.AlignCenter))
        lay.addWidget(self.make_label("Picture will be added here", 10, color=self.header_subtext,
                                      align=Qt.AlignCenter))
        lay.addStretch()

    # ========================================================
    # QUIZ: hear a sound, pick the letter
    # ========================================================
    def _letter_audio_path(self, alphabet):
        script_dir = Path(__file__).resolve().parent
        return script_dir / "Audio" / f"{Path(alphabet.picture).stem}.mp3"

    def start_quiz(self):
        self.stop_all_audio()
        self.quiz_questions = random.sample(all_alphabets, min(10, len(all_alphabets)))
        self.quiz_pos = 0
        self.quiz_score = 0
        self._prepare_quiz_options()
        self.show_quiz_question()

    def _prepare_quiz_options(self):
        correct = self.quiz_questions[self.quiz_pos]
        wrong = random.sample([x for x in all_alphabets if x is not correct], 3)
        self.quiz_options = wrong + [correct]
        random.shuffle(self.quiz_options)
        self.quiz_chosen = None

    def show_quiz_question(self, autoplay=True):
        self.current_view_state = "quiz"
        self.clear_screen()
        correct = self.quiz_questions[self.quiz_pos]

        header, hl = self.make_header(80)
        hl.addWidget(self.create_button("← Posht Byá", self.show_home, "#334155", "#475569"))
        hl.addWidget(self.make_label("Quiz", 20, True, "white"))
        hl.addStretch()
        hl.addWidget(self.make_label(f"Question {self.quiz_pos + 1} / {len(self.quiz_questions)}      "
                                     f"Score {self.quiz_score}", 12, color=self.header_subtext))
        hl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(header)

        content = QWidget()
        cl = QVBoxLayout(content)
        cl.setContentsMargins(45, 30, 45, 30)

        card = self.make_card()
        card.setMaximumWidth(780)
        ql = QVBoxLayout(card)
        ql.setContentsMargins(40, 30, 40, 30)
        ql.setSpacing(14)

        ql.addWidget(self.make_label("Which letter makes this sound?", 16, True, align=Qt.AlignCenter))
        ql.addWidget(self.make_progress(self.quiz_pos + (1 if self.quiz_chosen is not None else 0),
                                        len(self.quiz_questions), self.teal))
        ql.addWidget(self.create_button("Play sound", lambda: self.play_letter_sound(correct),
                                        self.blue, self.blue_dark, icon="speaker"),
                     alignment=Qt.AlignHCenter)

        if not self._letter_audio_path(correct).exists():
            word = correct.words[0]
            hidden = "_" * len(correct.name) + word[len(correct.name):]
            ql.addWidget(self.make_label(f"Audio file missing, so here is a hint: {hidden}", 11,
                                         color=self.header_subtext, align=Qt.AlignCenter, wrap=True))

        options = QGridLayout()
        options.setSpacing(14)
        options.setColumnStretch(0, 1)
        options.setColumnStretch(1, 1)
        for pos, option in enumerate(self.quiz_options):
            bg, fg, border = self.card_sub_bg, self.text, self.border
            if self.quiz_chosen is not None:
                if option is correct:
                    bg, fg, border = self.green, "white", self.green
                elif option is self.quiz_chosen:
                    bg, fg, border = self.red, "white", self.red
            btn = QPushButton(option.name)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setMinimumHeight(90)
            btn.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
            hover = bg if self.quiz_chosen is not None else self.light_blue
            btn.setStyleSheet(
                f"QPushButton{{background:{bg};color:{fg};border:2px solid {border};border-radius:16px;"
                f"font-family:{FONT};font-size:26pt;font-weight:bold;}}"
                f"QPushButton:hover{{background:{hover};}}"
            )
            btn.clicked.connect(lambda checked=False, opt=option: self.answer_quiz(opt))
            options.addWidget(btn, pos // 2, pos % 2)
        ql.addLayout(options)

        if self.quiz_chosen is not None:
            if self.quiz_chosen is correct:
                ql.addWidget(self.make_label("✓ Correct!", 14, True, self.green, align=Qt.AlignCenter))
            else:
                ql.addWidget(self.make_label(f"✗ It was “{correct.name}”  ({correct.words[0]})", 14, True,
                                             self.red, align=Qt.AlignCenter))
            last = self.quiz_pos >= len(self.quiz_questions) - 1
            ql.addWidget(self.create_button("Finish" if last else "Dommé →", self.next_quiz_question,
                                            self.blue, self.blue_dark), alignment=Qt.AlignHCenter)

        cl.addWidget(card, alignment=Qt.AlignHCenter)
        cl.addStretch()
        self.root_layout.addWidget(content, 1)

        if autoplay and self.quiz_chosen is None:
            QTimer.singleShot(120, lambda: self.play_letter_sound(correct))

    def answer_quiz(self, choice):
        if self.quiz_chosen is not None:
            return
        self.quiz_chosen = choice
        if choice is self.quiz_questions[self.quiz_pos]:
            self.quiz_score += 1
        self.show_quiz_question(autoplay=False)

    def next_quiz_question(self):
        self.stop_audio_process()
        self.quiz_pos += 1
        if self.quiz_pos >= len(self.quiz_questions):
            self.show_quiz_result()
        else:
            self._prepare_quiz_options()
            self.show_quiz_question()

    def show_quiz_result(self):
        self.current_view_state = "quiz_result"
        self.clear_screen()
        total = len(self.quiz_questions)

        header, hl = self.make_header(80)
        hl.addWidget(self.make_label("Quiz", 20, True, "white"))
        hl.addStretch()
        hl.addWidget(self.add_theme_toggle_btn())
        self.root_layout.addWidget(header)

        content = QWidget()
        cl = QVBoxLayout(content)
        cl.setContentsMargins(45, 50, 45, 30)

        card = self.make_card()
        card.setMaximumWidth(620)
        rl = QVBoxLayout(card)
        rl.setContentsMargins(40, 35, 40, 35)
        rl.setSpacing(14)

        if self.quiz_score == total:
            message = "Perfect score!"
        elif self.quiz_score >= total * 0.7:
            message = "Great job!"
        else:
            message = "Keep practicing. Review the letters and try again."

        rl.addWidget(self.make_icon_label("star", self.orange, 64))
        rl.addWidget(self.make_label(f"Score: {self.quiz_score} / {total}", 26, True, self.blue,
                                     align=Qt.AlignCenter))
        rl.addWidget(self.make_label(message, 13, color=self.header_subtext, align=Qt.AlignCenter, wrap=True))
        rl.addSpacing(8)
        buttons = QHBoxLayout()
        buttons.setSpacing(10)
        buttons.addStretch()
        buttons.addWidget(self.create_button("Play again", self.start_quiz, self.teal, self.teal_dark))
        buttons.addWidget(self.create_button("Home", self.show_home, self.blue, self.blue_dark))
        buttons.addStretch()
        rl.addLayout(buttons)

        cl.addWidget(card, alignment=Qt.AlignHCenter)
        cl.addStretch()
        self.root_layout.addWidget(content, 1)

    # ========================================================
    # AUDIO SYSTEM & STOP CONTROLS  (same logic as before)
    # ========================================================
    def stop_audio_process(self):
        """Terminates active audio process without resetting rhythm state."""
        if self.audio_process and self.audio_process.is_alive():
            try:
                self.audio_process.terminate()
                self.audio_process.join()
            except Exception:
                pass
        self.audio_process = None

    def stop_all_audio(self):
        """Terminates active audio and fully resets rhythm and full audio states."""
        self.stop_audio_process()
        self.rhythm_timer.stop()
        self.audio_timer.stop()
        self.full_audio_active = False
        self.rhythm_active = False

    def play_letter_sound(self, alphabet):
        self.stop_audio_process()
        audio_mp3 = self._letter_audio_path(alphabet)
        base_filename = Path(alphabet.picture).stem

        if audio_mp3.exists():
            try:
                self.audio_process = multiprocessing.Process(target=_play_audio_process, args=(str(audio_mp3),))
                self.audio_process.start()
                print(f"Playing audio: {audio_mp3.name}")
            except Exception as ex:
                print(f"Audio playback error: {ex}")
        else:
            print(f"Audio missing! Please add: {base_filename}.mp3 inside your Audio folder.")

    def play_full_audio(self):
        if self.full_audio_active:
            self.stop_all_audio()
            if self.current_category:
                self.show_category(self.current_category, self.current_category_name)
            return

        script_dir = Path(__file__).resolve().parent
        full_audio_path = script_dir / "Audio" / "full_rhythm.mp3"

        if full_audio_path.exists():
            self.stop_all_audio()
            self.full_audio_active = True
            if self.current_category:
                self.show_category(self.current_category, self.current_category_name)

            self.audio_process = multiprocessing.Process(target=_play_audio_process, args=(str(full_audio_path),))
            self.audio_process.start()
            self.audio_timer.start()   # replaces the old monitor thread
            print("Playing Full Rhythm Audio: full_rhythm.mp3")
        else:
            print("Full audio missing! Please save your complete recording as 'full_rhythm.mp3' inside your Audio folder.")

    def _check_full_audio(self):
        """Runs every 400 ms while the full recording plays; refreshes the button when it ends."""
        if self.audio_process is not None and self.audio_process.is_alive():
            return
        self.audio_timer.stop()
        if self.full_audio_active:
            self.full_audio_active = False
            if self.current_category_name == "Balóchia Áb":
                self.show_category(self.current_category, self.current_category_name)

    def play_rhythm(self):
        if self.rhythm_active:
            self.stop_all_audio()
            if self.current_category:
                self.show_category(self.current_category, self.current_category_name)
            return

        self.stop_all_audio()
        self.rhythm_active = True
        self.rhythm_index = 0
        if self.current_category:
            self.show_category(self.current_category, self.current_category_name)
        self._rhythm_step()

    def _rhythm_step(self):
        if not self.rhythm_active or self.rhythm_index >= len(self.current_category):
            self.stop_all_audio()
            if self.current_category:
                self.show_category(self.current_category, self.current_category_name)
            return

        self.show_alphabet(self.rhythm_index)
        self.rhythm_active = True  # Ensure rhythm stays active across steps

        current_alphabet = self.current_category[self.rhythm_index]
        self.play_letter_sound(current_alphabet)

        self.rhythm_index += 1
        self.rhythm_timer.start(2500)

    def next_alphabet(self):
        self.stop_all_audio()
        if self.current_index < len(self.current_category) - 1:
            self.current_index += 1
            self.show_alphabet(self.current_index)

    def previous_alphabet(self):
        self.stop_all_audio()
        if self.current_index > 0:
            self.current_index -= 1
            self.show_alphabet(self.current_index)

    def closeEvent(self, event):
        self.stop_all_audio()
        super().closeEvent(event)


# ============================================================
#                    START PROGRAM
# ============================================================

if __name__ == "__main__":
    multiprocessing.freeze_support()
    qt_app = QApplication(sys.argv)
    window = AlphabetApp()
    window.show()
    sys.exit(qt_app.exec())
