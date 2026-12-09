#!/usr/bin/env python3
"""Génère assets/cv-general-en.pdf — CV général EN (remote / AI platforms)."""
from pathlib import Path

from fpdf import FPDF

OUT = Path(__file__).resolve().parent.parent / "assets" / "cv-general-en.pdf"
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

ACCENT = (67, 56, 168)
ACCENT_DARK = (55, 48, 163)
TEXT = (17, 24, 39)
MUTED = (74, 85, 104)
LIGHT = (107, 114, 128)
RULE = (211, 211, 215)


class CV(FPDF):
    def __init__(self):
        super().__init__(format="A4", unit="mm")
        self.set_auto_page_break(auto=False)
        self.add_font("ArialU", "", FONT)
        self.add_font("ArialU", "B", FONT_BOLD)
        self.set_margins(12, 11, 12)
        self.add_page()

    def h1(self, s):
        self.set_font("ArialU", "B", 17.5)
        self.set_text_color(*TEXT)
        self.cell(0, 7.5, s, new_x="LMARGIN", new_y="NEXT")

    def role(self, s):
        self.set_font("ArialU", "B", 10.5)
        self.set_text_color(*ACCENT)
        self.cell(0, 5.5, s, new_x="LMARGIN", new_y="NEXT")

    def muted_line(self, s, size=8.2):
        self.set_font("ArialU", "", size)
        self.set_text_color(*MUTED)
        self.cell(0, 4.6, s, new_x="LMARGIN", new_y="NEXT")

    def contact(self, s):
        self.set_font("ArialU", "", 7.8)
        self.set_text_color(*ACCENT_DARK)
        self.cell(0, 4.2, s, new_x="LMARGIN", new_y="NEXT")

    def rule(self, thick=0.75):
        self.set_draw_color(*ACCENT)
        self.set_line_width(thick)
        y = self.get_y() + 1.2
        self.line(12, y, 198, y)
        self.set_y(y + 2.5)

    def thin_rule(self):
        self.set_draw_color(*RULE)
        self.set_line_width(0.2)
        y = self.get_y()
        self.line(12, y, 198, y)
        self.set_y(y + 1.8)

    def section(self, title):
        self.ln(2)
        self.set_font("ArialU", "B", 9.5)
        self.set_text_color(*ACCENT)
        self.cell(0, 4.5, title.upper(), new_x="LMARGIN", new_y="NEXT")
        self.thin_rule()

    def para(self, s):
        self.set_font("ArialU", "", 7.8)
        self.set_text_color(*MUTED)
        self.multi_cell(0, 3.9, s)

    def skill_grid(self, skills):
        col_w = 90
        gap = 6
        x0 = 12
        y0 = self.get_y()
        bottoms = []
        for i, (title, body) in enumerate(skills[:2]):
            x = x0 + i * (col_w + gap)
            self.set_xy(x, y0)
            self.set_font("ArialU", "B", 8.2)
            self.set_text_color(*TEXT)
            self.cell(col_w, 4.2, title, new_x="LMARGIN", new_y="NEXT")
            self.set_x(x)
            self.set_font("ArialU", "", 7.3)
            self.set_text_color(*MUTED)
            self.multi_cell(col_w, 3.6, body)
            bottoms.append(self.get_y())
        y1 = max(bottoms) + 1.5
        bottoms = []
        for i, (title, body) in enumerate(skills[2:]):
            x = x0 + i * (col_w + gap)
            self.set_xy(x, y1)
            self.set_font("ArialU", "B", 8.2)
            self.set_text_color(*TEXT)
            self.cell(col_w, 4.2, title, new_x="LMARGIN", new_y="NEXT")
            self.set_x(x)
            self.set_font("ArialU", "", 7.3)
            self.set_text_color(*MUTED)
            self.multi_cell(col_w, 3.6, body)
            bottoms.append(self.get_y())
        self.set_y(max(bottoms) + 0.5)
        self.set_x(12)

    def project(self, title, date, bullets, stack):
        self.set_font("ArialU", "B", 8.2)
        self.set_text_color(*TEXT)
        self.cell(152, 4.2, title)
        self.set_font("ArialU", "B", 7.2)
        self.set_text_color(*LIGHT)
        self.cell(0, 4.2, date, align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_font("ArialU", "", 7.5)
        self.set_text_color(*MUTED)
        for b in bullets:
            x = self.l_margin
            self.set_x(x)
            self.cell(3.5, 3.8, "-")
            self.set_x(x + 4.5)
            self.multi_cell(self.epw - 4.5, 3.8, b)
        self.set_x(self.l_margin)
        self.set_font("ArialU", "B", 7)
        self.set_text_color(*ACCENT)
        self.cell(0, 3.8, stack, new_x="LMARGIN", new_y="NEXT")
        self.ln(0.9)

    def labeled(self, label, body):
        self.set_font("ArialU", "B", 7.8)
        self.set_text_color(*TEXT)
        self.cell(0, 3.9, label, new_x="LMARGIN", new_y="NEXT")
        self.set_font("ArialU", "", 7.4)
        self.set_text_color(*MUTED)
        self.multi_cell(0, 3.8, body)
        self.ln(0.7)

    def job_header(self, title, date):
        self.set_font("ArialU", "B", 8.2)
        self.set_text_color(*TEXT)
        self.cell(152, 4.2, title)
        self.set_font("ArialU", "B", 7.2)
        self.set_text_color(*LIGHT)
        self.cell(0, 4.2, date, align="R", new_x="LMARGIN", new_y="NEXT")

    def company(self, s):
        self.set_font("ArialU", "B", 7.8)
        self.set_text_color(*ACCENT)
        self.cell(0, 3.8, s, new_x="LMARGIN", new_y="NEXT")

    def bullet(self, s):
        self.set_font("ArialU", "", 7.5)
        self.set_text_color(*MUTED)
        x = self.l_margin
        self.set_x(x)
        self.cell(3.5, 3.8, "-")
        self.set_x(x + 4.5)
        self.multi_cell(self.epw - 4.5, 3.8, s)
        self.set_x(self.l_margin)


def main():
    pdf = CV()
    pdf.h1("Wadjoud PHILIPPE")
    pdf.role("Software engineering student — Full stack · AI tooling · Remote-ready")
    pdf.muted_line(
        "ESIGELEC Rouen (France) · Final-year Computer Science · Available for remote work"
    )
    pdf.contact("wadjoud.philippe@groupe-esigelec.org  ·  +33 7 58 03 02 39")
    pdf.contact("Portfolio: https://wadjoud-star.github.io/portfolio/")
    pdf.contact("GitHub: https://github.com/Wadjoud-star  ·  LinkedIn: linkedin.com/in/wadjoud-philippe")
    pdf.rule()

    pdf.section("Profile")
    pdf.para(
        "Final-year engineering student in Computer Science at ESIGELEC (Rouen, France). "
        "I build web apps end to end (TypeScript / React, Python, Java, SQL, Git, Docker) "
        "and I work with generative AI daily — including wiring an LLM API into a product. "
        "I am careful with instructions: I follow rubrics, check outputs, and write clearly. "
        "Strong fit for remote AI data / evaluation / coding tasks (model rating, prompt "
        "review, code quality checks, structured writing). French native; English B2 "
        "(comfortable for written work and task guidelines)."
    )

    pdf.section("Core skills")
    pdf.skill_grid(
        [
            (
                "Coding",
                "TypeScript, JavaScript, React, Python, Java, SQL, REST APIs",
            ),
            (
                "AI / LLM",
                "Generative AI daily use, LLM APIs, critical review of outputs",
            ),
            (
                "Quality",
                "Git, Docker, testing basics, clear docs, following guidelines",
            ),
            (
                "Languages",
                "French: native  ·  English: B2 written (tasks, rubrics, reports)",
            ),
        ]
    )

    pdf.section("Selected projects")
    projects = [
        (
            "Smart CMS — LLM wired into a product",
            "2025",
            [
                "Connected a generative AI API to structure and produce content",
                "github.com/Wadjoud-star/smart-cms-ia",
            ],
            "TypeScript · Python · LLM API · Git",
        ),
        (
            "Factis — Full-stack web app",
            "2025",
            [
                "API, UI, SQL model, Docker — clear structure, evolvable tool",
                "github.com/Wadjoud-star/factis",
            ],
            "TypeScript · React · PostgreSQL · Docker · Git",
        ),
        (
            "Beniphone — Front-end product UI",
            "2025",
            [
                "User flows, REST integration, clean interface work",
                "github.com/Wadjoud-star/beniphone",
            ],
            "React · TypeScript · HTML · CSS · Git",
        ),
        (
            "Club Sport — Backend & team delivery",
            "2025",
            [
                "Java backend, SQL, tests, code reviews, Scrum sprints",
                "github.com/Wadjoud-star/Projet-S8",
            ],
            "Java · MySQL · Docker · Git · Scrum",
        ),
    ]
    for t, d, b, s in projects:
        pdf.project(t, d, b, s)

    pdf.section("Education")
    pdf.job_header("Engineering degree — Computer Science", "2024 – 2027")
    pdf.company("ESIGELEC — Rouen, France")
    pdf.para("Software engineering, web, databases, generative AI tooling, English")
    pdf.ln(0.8)
    pdf.job_header("Integrated preparatory cycle", "2022 – 2024")
    pdf.company("ESIGELEC — Cotonou, Benin")

    pdf.section("Experience")
    pdf.job_header("IT intern", "Jul – Aug 2023")
    pdf.company("PROMOPHARMA — Benin")
    pdf.bullet("Autonomy, work with non-technical stakeholders, organization")

    pdf.section("Availability & fit")
    pdf.labeled(
        "Remote",
        "Available for remote freelance / platform work (EU timezone, France)",
    )
    pdf.labeled(
        "Best suited for",
        "AI training & evaluation, coding / STEM tasks, instruction-following, "
        "structured writing, French↔English bilingual review when useful",
    )
    pdf.labeled(
        "Working style",
        "Independent, careful with guidelines, verifies AI suggestions, "
        "delivers clear written answers",
    )
    pdf.labeled(
        "Links",
        "https://wadjoud-star.github.io/portfolio/  ·  github.com/Wadjoud-star",
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes), y={pdf.get_y():.1f}")


if __name__ == "__main__":
    main()
