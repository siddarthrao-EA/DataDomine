"""
DataDomine — YouTube Intro / Outro (Manim Community Edition) — v3
Black background, matching the Economist Films end-card treatment:
  red circle mark + red wordmark block + spaced-caps line + black canvas.

Banner/profile picture stay on the cream/white treatment (unchanged) —
this black version is specifically for the video intro/outro.

Font: Playfair Display (same as banner/logo — install via Font Book first).

Render:
    manim -qh datadomine_intro_outro_v3.py DataDomineIntro
    manim -qh datadomine_intro_outro_v3.py DataDomineOutro
"""

from manim import *

BLACK   = "#0A0A0A"   # true black reads harsh on camera; slightly lifted
DEEPRED = "#8C1D18"   # same oxblood as the logo/banner — brand consistency
WHITE   = "#FFFFFF"
GREY    = "#B8B0A8"   # muted warm grey for secondary text

FONT = "Playfair Display"


def dd_mark(radius=0.9):
    """Red circle with white 'DD' — matches profile_picture.png."""
    circle = Circle(radius=radius, color=DEEPRED, fill_color=DEEPRED,
                     fill_opacity=1, stroke_width=0)
    letters = Text("DD", font=FONT, weight=BOLD, color=WHITE,
                    font_size=int(radius * 46))
    letters.move_to(circle.get_center())
    return VGroup(circle, letters)


def wordmark_block(width=5.6, height=1.3, font_size=52):
    """Red rectangle containing the white 'DataDomine' wordmark —
    same device as the Economist's red 'The Economist' block."""
    block = Rectangle(width=width, height=height, color=DEEPRED,
                       fill_color=DEEPRED, fill_opacity=1, stroke_width=0)
    text = Text("DataDomine", font=FONT, weight=BOLD, color=WHITE,
                 font_size=font_size)
    text.move_to(block.get_center())
    return VGroup(block, text)


def spaced_caps(s, font_size=20, color=WHITE):
    """Letter-spaced caps line, like the 'F I L M S' treatment."""
    spaced = "  ".join(list(s.upper()))
    return Text(spaced, font=FONT, color=color, font_size=font_size)


class DataDomineIntro(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        mark = dd_mark(radius=0.85)
        block = wordmark_block()

        mark.move_to(LEFT * 3.4)
        block.next_to(mark, RIGHT, buff=0.7)

        group = VGroup(mark, block)
        group.move_to(ORIGIN).shift(UP * 0.3)

        tagline = spaced_caps("Production-Ready. By Design.", font_size=20,
                               color=GREY)
        tagline.next_to(group, DOWN, buff=0.6)

        self.play(GrowFromCenter(mark), run_time=0.7)
        self.play(FadeIn(block, scale=0.92), run_time=0.7)
        self.play(FadeIn(tagline, shift=UP * 0.15), run_time=0.6)
        self.wait(1.2)
        # Total runtime ≈ 4.5s


class DataDomineOutro(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        mark = dd_mark(radius=0.6)
        block = wordmark_block(width=4.2, height=0.95, font_size=38)

        mark.move_to(LEFT * 2.6)
        block.next_to(mark, RIGHT, buff=0.5)
        header = VGroup(mark, block)
        header.move_to(UP * 2.1)

        self.play(GrowFromCenter(mark), FadeIn(block, scale=0.92),
                   run_time=0.8)

        cta = Text("Subscribe for weekly architecture field notes",
                    font=FONT, color=WHITE, font_size=32)
        cta.move_to(UP * 0.5)

        url = Text("datadomine.com", font=FONT, weight=BOLD, color=DEEPRED,
                    font_size=42)
        url.next_to(cta, DOWN, buff=0.55)

        social = spaced_caps("LinkedIn · X · Substack", font_size=18,
                              color=GREY)
        social.next_to(url, DOWN, buff=0.6)

        self.play(FadeIn(cta, shift=UP * 0.1), run_time=0.7)
        self.play(FadeIn(url, scale=1.08), run_time=0.6)
        self.play(FadeIn(social), run_time=0.5)
        self.wait(1.5)
        # Total runtime ≈ 6.5s
