"""Build the block for the top of the Moodle course page (section 0).

It reads the links and dates from the `moodle:` part of ../_quarto.yml, so the
book and Moodle always point to the same places, and writes:

  course-front-page.html          the block to paste into Moodle
  course-front-page-preview.html  the same block in a page, to look at it

Run it from anywhere:  python book/moodle/make_hub.py

Paste the block into Moodle: Edit mode on > General section > Add an activity
or resource > Text and media area > in the editor's toolbar open the HTML
source view (</> or "Source code") > paste > Save. The block uses only inline
styles and standard Bootstrap classes, which Moodle keeps when it cleans the
HTML of a teacher's post.
"""
from html import escape
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
cfg = yaml.safe_load((HERE.parent / "_quarto.yml").read_text(encoding="utf-8"))["moodle"]

NAVY, TEAL, AMBER, INK, GREY = "#1F3A5F", "#2A9D8F", "#E9A23B", "#2B2B2B", "#6B6B6B"
book = cfg["book"].rstrip("/") + "/"

SESSIONS = [
    (1, "Numbers that run a business"),
    (2, "Equations"),
    (3, "Functions"),
    (4, "Money over time"),
]

missing = []


def url(key):
    value = str(cfg.get(key, ""))
    if not value or value.endswith("-ID"):
        missing.append(key)
        return None
    return value


def link(href, text, new_tab=True):
    if href is None:
        return f'<span style="color:{GREY};">{text} <em>(coming soon)</em></span>'
    target = ' target="_blank" rel="noopener"' if new_tab else ""
    return f'<a href="{escape(href)}"{target}>{text}</a>'


def card(href, title, sub, colour, new_tab=True):
    # The link sits inside the box (not around it): Moodle's HTML cleaner
    # does not allow a box inside a link.
    box = (f"border:1px solid #DCD6C8;border-left:6px solid {colour};border-radius:8px;"
           f"padding:12px 16px;margin-bottom:10px;background:#FFFFFF;")
    heading = f'<strong style="font-size:1.2em;">{title}</strong>'
    if href is None:
        top = f'<span style="color:{GREY};">{heading} <em>(coming soon)</em></span>'
    else:
        target = ' target="_blank" rel="noopener"' if new_tab else ""
        top = f'<a href="{escape(href)}"{target} style="color:{NAVY};">{heading}</a>'
    return f'<div class="col-md-4"><div style="{box}">{top}<br><span style="color:{INK};">{sub}</span></div></div>'


forum = url("forum")
rows = []
for n, title in SESSIONS:
    rows.append(
        "<tr>"
        f'<td style="padding:6px 8px;border-top:1px solid #DCD6C8;"><strong>{n}. {title}</strong>'
        f'<br><span style="color:{GREY};">{escape(str(cfg.get(f"session{n}", "")))}</span></td>'
        f'<td style="padding:6px 8px;border-top:1px solid #DCD6C8;">{link(f"{book}session-{n}/index.html", "Read")}</td>'
        f'<td style="padding:6px 8px;border-top:1px solid #DCD6C8;">{link(url(f"quiz{n}"), f"Entry quiz {n}", new_tab=False)}</td>'
        "</tr>"
    )

block = f"""<div class="ibl-hub" style="max-width:900px;">
<p style="font-size:1.1em;">Welcome to the mathematics block of IBL103. Everything you need is behind these three links. New here? Open the <strong>syllabus</strong> first.</p>
<div class="row">
{card(forum, "Forum", "Announcements and your questions", TEAL, new_tab=False)}
{card(book + "syllabus.html", "Syllabus", "Schedule, quizzes, cheat sheet, help", AMBER)}
{card(book, "Course book", "Read, watch, practise", NAVY)}
</div>
<h4 style="color:{NAVY};margin-top:14px;">Before each session</h4>
<p style="margin-bottom:6px;">Work through the session in the book, then take its entry quiz here in Moodle. Each quiz closes when its session starts.</p>
<div style="overflow-x:auto;">
<table style="border-collapse:collapse;width:100%;">
<tr><th style="text-align:left;padding:6px 8px;">Session</th><th style="text-align:left;padding:6px 8px;">Book</th><th style="text-align:left;padding:6px 8px;">Quiz</th></tr>
{chr(10).join(rows)}
</table>
</div>
<p style="margin-top:12px;color:{GREY};">Stuck or found a mistake? Post in the {link(forum, "forum", new_tab=False)}, so everyone gets the answer.</p>
</div>
"""

(HERE / "course-front-page.html").write_text(block, encoding="utf-8")
(HERE / "course-front-page-preview.html").write_text(
    "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
    "<meta name='viewport' content='width=device-width, initial-scale=1'>"
    "<title>Moodle front page preview</title>"
    "<link rel='stylesheet' href='https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css'>"
    "</head><body style='padding:24px;background:#fff;'>"
    "<p style='color:#999;'>Preview: this is roughly how the block looks inside Moodle.</p>"
    + block + "</body></html>",
    encoding="utf-8",
)

print("Wrote course-front-page.html and course-front-page-preview.html")
if missing:
    print("Still placeholders in _quarto.yml (shown as 'coming soon'):", ", ".join(sorted(set(missing))))
