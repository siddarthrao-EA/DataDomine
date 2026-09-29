from manim import *

# ==========================================
# DATADOMINE BRAND COLOR PALETTE & CONFIG
# ==========================================
COLOR_BG = "#0F172A"         # Dark Slate Background
COLOR_RED = "#E3120B"        # Economist Accent Red
COLOR_CYAN = "#06B6D4"       # Data Flow Accent
COLOR_BLUE = "#0284C7"       # Structural Accent
COLOR_CARD = "#1E293B"       # Subtle Container Card
COLOR_TEXT = "#F8FAFC"       # High-Contrast White
COLOR_SUBTEXT = "#94A3B8"    # Muted Slate

# Global Manim Configuration
config.background_color = COLOR_BG
config.frame_width = 16.0
config.frame_height = 9.0


class DataDomineIntro(Scene):
    def construct(self):
        # 1. Top Economist Red Accent Bar
        red_bar = Rectangle(
            width=16.0, height=0.15, 
            fill_color=COLOR_RED, fill_opacity=1.0, stroke_width=0
        ).to_edge(UP, buff=0)

        # 2. Main Title (Serif) & Subtitle (Monospace)
        title = Text("DataDomine", font="Georgia", font_size=54, color=COLOR_TEXT)
        tagline = Text("PRODUCTION-READY. BY DESIGN.", font="Courier New", font_size=18, color=COLOR_SUBTEXT)
        
        brand_group = VGroup(title, tagline).arrange(DOWN, buff=0.25).shift(UP * 0.5)

        # 3. Technical Grid Accent Line
        div_line = Line(LEFT * 4, RIGHT * 4, stroke_width=1.5, color=COLOR_CYAN).next_to(brand_group, DOWN, buff=0.4)
        
        # 4. Episode Title Card (Passed as Sub-header)
        episode_title = Text("FIELD NOTE #01: THE $440M SERVER FLAG", font="Georgia", font_size=22, color=COLOR_RED)
        episode_title.next_to(div_line, DOWN, buff=0.4)

        # Animations Sequence (Staggered Editorial Reveal)
        self.play(FadeIn(red_bar, shift=DOWN * 0.1), run_time=0.4)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(tagline, shift=UP * 0.1), run_time=0.5)
        self.play(Create(div_line), run_time=0.6)
        self.play(AddTextLetterByLetter(episode_title), run_time=0.8)
        self.wait(1.5)


class DataDomineOutro(Scene):
    def construct(self):
        # 1. Top Economist Red Accent Bar
        red_bar = Rectangle(
            width=16.0, height=0.15, 
            fill_color=COLOR_RED, fill_opacity=1.0, stroke_width=0
        ).to_edge(UP, buff=0)

        # 2. End Call-to-Action Card
        card = RoundedRectangle(
            corner_radius=0.1, width=11.0, height=4.5, 
            fill_color=COLOR_CARD, fill_opacity=0.8, stroke_color=COLOR_BLUE, stroke_width=1.5
        )

        header = Text("DataDomine", font="Georgia", font_size=40, color=COLOR_TEXT)
        subtext = Text("Read the full architectural breakdowns & Field Notes at", font="Georgia", font_size=18, color=COLOR_SUBTEXT)
        url = Text("datadomine.com", font="Courier New", font_size=28, color=COLOR_CYAN)

        text_group = VGroup(header, subtext, url).arrange(DOWN, buff=0.3).move_to(card.get_center())

        # 3. Render Sequence
        self.play(FadeIn(red_bar), FadeIn(card), run_time=0.6)
        self.play(Write(header), run_time=0.6)
        self.play(FadeIn(subtext), run_time=0.4)
        self.play(AddTextLetterByLetter(url), run_time=0.8)
        self.wait(2.0)