"""Assemble a vector before/after review PDF and a new-style contact sheet."""

from pathlib import Path

from PIL import Image
import pymupdf as pdf


ROOT = Path(__file__).resolve().parent
CURRENT = ROOT.parent / "RMPF-Orion_Seven_Day_Holdout_Review/figure"
FONT_PATHS = Path("C:/Windows/Fonts")
INK = (.13, .16, .21)
MUTED = (.31, .37, .45)
ACCENT = (.17, .36, .57)
RULE = (.83, .86, .89)
FIGURES = [
    (8, "One-step forecasts", "tsg_word/fig08_one_step.pdf", "fig08_one_step",
     "Thin plot borders and a common time axis across the three sectors."),
    (9, "Weather correlations", "experiments/weather_correlation.pdf", "fig09_weather_correlation",
     "A common zero-centered scale with labeled positive and negative bars."),
    (10, "Local forecast errors", "experiments/recent_forecast_errors.pdf", "fig10_local_error",
     "Observed and forecast load above the signed error for each sector."),
    (11, "Two-week rolling case", "experiments/two_week_rolling_case.pdf", "fig11_two_week_rolling",
     "Fourteen observed and forecast dates per sector, with a divider between forecast windows."),
]


def set_fonts(page):
    page.insert_font(fontname="TNR", fontfile=str(FONT_PATHS / "times.ttf"))
    page.insert_font(fontname="TNRBold", fontfile=str(FONT_PATHS / "timesbd.ttf"))


def add_chart(page, path, center, top, scale):
    with pdf.open(path) as source:
        rect = source[0].rect
        width = rect.width * scale
        page.show_pdf_page(pdf.Rect(center-width/2, top, center+width/2, top+rect.height*scale), source, 0)


def save_comparison():
    with pdf.open() as review:
        for number, title, current, revised, note in FIGURES:
            page = review.new_page(width=1100, height=456)
            set_fonts(page)
            page.insert_text((32, 34), f"Figure {number}. {title}", color=INK, fontname="TNRBold", fontsize=22)
            page.insert_text((32, 54), note, color=MUTED, fontname="TNR", fontsize=12)
            page.draw_line((32, 65), (1068, 65), color=RULE, width=.65)
            page.insert_text((32, 88), "Current manuscript", color=MUTED, fontname="TNRBold", fontsize=13)
            page.insert_text((564, 88), "Nature Communications style", color=ACCENT, fontname="TNRBold", fontsize=13)
            page.draw_line((550, 77), (550, 428), color=RULE, width=.65)
            scale = 1.27 if number == 8 else .95
            add_chart(page, CURRENT / current, 278, 97, scale)
            add_chart(page, ROOT / "figures" / f"{revised}.pdf", 825, 97, scale)
        review.save(ROOT / "before_after.pdf", deflate=True)


def save_contact_sheet():
    with pdf.open() as preview:
        page = preview.new_page(width=1080, height=746)
        set_fonts(page)
        page.insert_text((30, 41), "RMPF-Orion | Experiment figure preview", color=INK,
                         fontname="TNRBold", fontsize=24)
        page.draw_line((30, 56), (1050, 56), color=RULE, width=.7)
        for i, (number, title, _, revised, _) in enumerate(FIGURES):
            left, top = 30 + i % 2 * 522, 84 + i // 2 * 315
            page.insert_text((left, top), f"Fig. {number}   {title}", color=ACCENT,
                             fontname="TNRBold", fontsize=15)
            page.draw_line((left, top+9), (left+497, top+9), color=RULE, width=.6)
            chart_scale = 1.05 if number == 8 else .95
            add_chart(page, ROOT / "figures" / f"{revised}.pdf", left+249, top+14, chart_scale)
        pixmap = page.get_pixmap(matrix=pdf.Matrix(1.65, 1.65), alpha=False)
        Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples).save(ROOT / "preview.png")


if __name__ == "__main__":
    save_comparison()
    save_contact_sheet()
