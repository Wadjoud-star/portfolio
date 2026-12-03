#!/usr/bin/env python3
"""Génère assets/cv-ziadath-yessoufou.pdf — mise en forme du CV (texte inchangé)."""
from pathlib import Path

from fpdf import FPDF

OUT = Path(__file__).resolve().parent.parent / "assets" / "cv-ziadath-yessoufou.pdf"
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_ITALIC = "/System/Library/Fonts/Supplemental/Arial Italic.ttf"

ACCENT = (30, 58, 95)  # bleu foncé type Canva
TEXT = (17, 24, 39)
MUTED = (55, 65, 81)
LIGHT = (107, 114, 128)
RULE = (209, 213, 219)


class CV(FPDF):
    def __init__(self):
        super().__init__(format="A4", unit="mm")
        self.set_auto_page_break(auto=False)
        self.add_font("ArialU", "", FONT)
        self.add_font("ArialU", "B", FONT_BOLD)
        self.add_font("ArialU", "I", FONT_ITALIC)
        self.set_margins(16, 14, 16)
        self.add_page()

    def h1(self, s):
        self.set_font("ArialU", "B", 22)
        self.set_text_color(*ACCENT)
        self.cell(0, 9, s, new_x="LMARGIN", new_y="NEXT")

    def role(self, s):
        self.set_font("ArialU", "", 11)
        self.set_text_color(*TEXT)
        self.cell(0, 6, s, new_x="LMARGIN", new_y="NEXT")

    def contact(self, s):
        self.set_font("ArialU", "", 9)
        self.set_text_color(*MUTED)
        self.cell(0, 5, s, new_x="LMARGIN", new_y="NEXT")

    def section(self, title):
        self.ln(3.5)
        self.set_font("ArialU", "B", 11)
        self.set_text_color(*ACCENT)
        self.cell(0, 5.5, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*RULE)
        self.set_line_width(0.35)
        y = self.get_y() + 0.4
        self.line(16, y, 194, y)
        self.set_y(y + 2.2)

    def para(self, s):
        self.set_font("ArialU", "", 9.5)
        self.set_text_color(*MUTED)
        self.multi_cell(0, 4.6, s)

    def job_title(self, s):
        self.set_font("ArialU", "B", 10)
        self.set_text_color(*TEXT)
        self.cell(0, 5, s, new_x="LMARGIN", new_y="NEXT")

    def job_dates(self, s):
        self.set_font("ArialU", "I", 9)
        self.set_text_color(*LIGHT)
        self.cell(0, 4.5, s, new_x="LMARGIN", new_y="NEXT")

    def bullet(self, s):
        self.set_font("ArialU", "", 9.3)
        self.set_text_color(*MUTED)
        x = self.l_margin
        self.set_x(x)
        self.cell(4, 4.5, "•")
        self.set_x(x + 5)
        self.multi_cell(self.epw - 5, 4.5, s)
        self.set_x(self.l_margin)

    def body(self, s):
        self.set_font("ArialU", "", 9.5)
        self.set_text_color(*MUTED)
        self.multi_cell(0, 4.6, s)


def main():
    pdf = CV()

    pdf.h1("Ziadath YESSOUFOU")
    pdf.role("Équipière Polyvalente")
    pdf.contact(
        "51 rue Jeanned'Arc, 76000Rouen · 07 44 64 71 91 · ziadathyessoufou24@gmail.com"
    )

    pdf.section("Profil")
    pdf.para(
        "Personne motivée, sérieuse et dynamique, avec une grande envie d'apprendre "
        "et de développer mes compétences dans le domaine de la restauration. Je suis "
        "prête à m'investir pleinement, à travailler en équipe et à relever de nouveaux "
        "défis. Je souhaite acquérir davantage d'expérience, apprendre de nouvelles "
        "techniques et évoluer professionnellement. Disponible et déterminée à donner "
        "le meilleur de moi-même."
    )

    pdf.section("Expériences professionnelles")

    pdf.job_title("Serveuse en intérim — Supplay Intérim, Rouen")
    pdf.job_dates("Juillet 2026 – 1er novembre 2026")
    for b in [
        "Accueil et prise de commandes en salle",
        "Service des plats et boissons dans le respect des délais",
        "Mise en place et débarrassage des tables",
        "Encaissement et respect des règles d'hygiène (HACCP)",
        "Adaptation rapide à différents établissements et équipes",
    ]:
        pdf.bullet(b)
    pdf.ln(1.5)

    pdf.job_title("Plongeuse — Fast food, Paris")
    pdf.job_dates("Décembre 2025 – janvier 2026")
    for b in [
        "Nettoyage et rangement de la vaisselle, des couverts et des ustensiles",
        "Entretien des équipements et des locaux de cuisine",
        "Respect des règles d'hygiène et de sécurité alimentaire",
    ]:
        pdf.bullet(b)
    pdf.ln(1.5)

    pdf.job_title("Équipière polyvalente — La Championne, Porto-Novo, Bénin")
    pdf.job_dates("2023 – 2024")
    for b in [
        "Accueil de la clientèle et conseils sur le menu",
        "Prise de commandes et service en salle / en terrasse",
        "Gestion de la caisse et des paiements",
        "Entretien et propreté de la salle",
    ]:
        pdf.bullet(b)

    pdf.section("Compétences")
    for b in [
        "Accueil et relation client",
        "Service en salle, terrasse et comptoir",
        "Prise de commandes, encaissement",
        "Hygiène et propreté",
        "Rapidité, rigueur, résistance au rythme soutenu",
        "Esprit d'équipe, ponctualité",
    ]:
        pdf.bullet(b)

    pdf.section("Formation")
    pdf.body(
        "Licence Administration Économique et Sociale — Université de Rouen (campus Pasteur)"
    )

    pdf.section("Langues")
    pdf.body("Français · Anglais")

    pdf.section("Centres d'intérêt")
    pdf.body("Lecture, cuisine, musique, sport, voyage")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes), y={pdf.get_y():.1f}")


if __name__ == "__main__":
    main()
