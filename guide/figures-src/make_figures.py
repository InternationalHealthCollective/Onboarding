"""Builds the guide's figures as SVG files in ../images/figures/.

Run:  python make_figures.py
Every figure shares one style: white card, GitHub-like colours, system font.
Colour meaning across all figures:
  blue   = main (the official version)        green  = your branch / your work
  purple = a teammate's work, or a merge      red    = a problem (conflict)
"""
import html
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", "figures")

INK, MUTED, BORDER, SURF, WHITE = "#1f2328", "#59636e", "#d1d9e0", "#f6f8fa", "#ffffff"
BLUE, GREEN, PURPLE, RED, GREY = "#0969da", "#1a7f37", "#8250df", "#cf222e", "#818b98"
BLUE_BG, GREEN_BG, PURPLE_BG, RED_BG = "#ddf4ff", "#dafbe1", "#fbefff", "#ffebe9"
FONT = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, Menlo, monospace"
COLORS = {"ink": INK, "muted": MUTED, "blue": BLUE, "green": GREEN, "purple": PURPLE, "red": RED, "grey": GREY}


def esc(s):
    return html.escape(s, quote=True)


class Fig:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.parts = w, h, title, []

    def add(self, *xs):
        self.parts.extend(xs)

    def svg(self):
        markers = "".join(
            f'<marker id="ah-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
            for n, c in COLORS.items())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{esc(self.title)}" font-family="{FONT}">'
                f'<title>{esc(self.title)}</title><defs>{markers}</defs>'
                f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="12" fill="{WHITE}" '
                f'stroke="{BORDER}"/>' + "".join(self.parts) + "</svg>\n")

    def save(self, name):
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(self.svg())


# ---------- primitives ----------
def T(x, y, s, size=13, fill=INK, w=400, a="middle", mono=False):
    fam = f' font-family="{MONO}"' if mono else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" '
            f'text-anchor="{a}"{fam}>{esc(s)}</text>')


def R(x, y, w, h, r=8, fill=WHITE, stroke=BORDER, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d}/>')


def L(x1, y1, x2, y2, c, w=4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" '
            f'stroke-linecap="round"{d}/>')


def P(d, c, w=4, fill="none", dash=None, arrow=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#ah-{arrow})"' if arrow else ""
    return (f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" '
            f'stroke-linejoin="round"{da}{m}/>')


def A(x1, y1, x2, y2, cname, w=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COLORS[cname]}" stroke-width="{w}" '
            f'stroke-linecap="round" marker-end="url(#ah-{cname})"{d}/>')


def dot(x, y, c, r=8, filled=False):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c if filled else WHITE}" stroke="{c}" stroke-width="3"/>'


def fork_path(x1, y_main, x2, y_branch):
    """Smooth curve from a point on one line to a point on another."""
    xm = (x1 + x2) / 2
    return f"M{x1},{y_main} C{xm},{y_main} {xm},{y_branch} {x2},{y_branch}"


def pill(x, y, s, fg, bg, size=12, anchor="start", border=None, w=600):
    width = len(s) * size * 0.6 + 20
    h = size + 10
    x0 = x - width / 2 if anchor == "middle" else x
    st = border or bg
    return (R(x0, y, width, h, h / 2, bg, st) +
            T(x0 + width / 2, y + h / 2 + size * 0.36, s, size, fg, w))


# ---------- icons ----------
def cloud(cx, cy, s=1.0):
    d = "M-45,25 h90 a25,25 0 0 0 5,-49 a32,32 0 0 0 -60,-10 a22,22 0 0 0 -35,22 a19,19 0 0 0 0,37 z"
    return (f'<path transform="translate({cx - 4 * s},{cy + 13 * s}) scale({s})" d="{d}" fill="{SURF}" '
            f'stroke="{GREY}" stroke-width="{2 / s}"/>')


def laptop(cx, cy, s=1.0):
    return (f'<g transform="translate({cx},{cy}) scale({s})">'
            f'<rect x="-46" y="-34" width="92" height="60" rx="5" fill="{WHITE}" stroke="{INK}" '
            f'stroke-width="{2 / s}"/>'
            f'<rect x="-40" y="-28" width="80" height="48" rx="2" fill="{SURF}"/>'
            f'<path d="M-60,28 h120 l-7,8 h-106 z" fill="#e6eaef" stroke="{INK}" stroke-width="{2 / s}" '
            f'stroke-linejoin="round"/></g>')


def folder(x0, y0, w, h, c=BLUE, bg=BLUE_BG):
    tab = w * 0.32
    d = (f"M{x0},{y0 + 6} a6,6 0 0 1 6,-6 h{tab} l8,8 h{w - 20 - tab} a6,6 0 0 1 6,6 "
         f"v{h - 20} a6,6 0 0 1 -6,6 h{-(w - 12)} a6,6 0 0 1 -6,-6 z")
    return f'<path d="{d}" fill="{bg}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'


def doc(cx, cy, w=56, h=72, hl=None):
    x0, y0, f = cx - w / 2, cy - h / 2, min(14, w * 0.3)
    out = [f'<path d="M{x0},{y0} h{w - f} l{f},{f} v{h - f} h{-w} z" fill="{WHITE}" stroke="{GREY}" '
           f'stroke-width="2" stroke-linejoin="round"/>',
           f'<path d="M{x0 + w - f},{y0} v{f} h{f}" fill="{SURF}" stroke="{GREY}" stroke-width="2" '
           f'stroke-linejoin="round"/>']
    lh = max(3, h * 0.055)
    for i, frac in enumerate((0.32, 0.48, 0.64, 0.80)):
        ly = y0 + h * frac
        lw = (w - 18) * (0.6 if i == 3 else 1)
        if hl == i:
            out.append(R(x0 + 4, ly - lh * 1.2, w - 8, lh * 3.4, 2, GREEN_BG, GREEN_BG))
            out.append(R(x0 + 9, ly, lw, lh, lh / 2, GREEN, GREEN))
        else:
            out.append(R(x0 + 9, ly, lw, lh, lh / 2, BORDER, BORDER))
    return "".join(out)


def avatar(cx, cy, r=16, c=BLUE, bg=BLUE_BG):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" stroke="{c}" stroke-width="1.5"/>'
            f'<circle cx="{cx}" cy="{cy - r * 0.25}" r="{r * 0.33}" fill="{c}"/>'
            f'<path d="M{cx - r * 0.6},{cy + r * 0.62} a{r * 0.6},{r * 0.5} 0 0 1 {r * 1.2},0 z" fill="{c}"/>')


def computer_and_github(f, left_label="Your computer", right_label="GitHub (online)"):
    """Standard layout used by clone/push/pull/fetch/remote: computer left, GitHub right."""
    f.add(laptop(150, 105, 1.25), T(150, 190, left_label, 13, INK, 600),
          cloud(570, 105, 1.3), T(570, 190, right_label, 13, INK, 600))


def mini_history(cx, cy, colors, r=5, gap=24, line=GREEN):
    n = len(colors)
    x0 = cx - gap * (n - 1) / 2
    out = [L(x0 - 10, cy, x0 + gap * (n - 1) + 10, cy, line, 3)]
    out += [dot(x0 + i * gap, cy, c, r, True) for i, c in enumerate(colors)]
    return "".join(out)


# ---------- word-bank figures ----------
def fig_repository():
    f = Fig(720, 240, "A repository: one project's folder plus the full history of its changes")
    f.add(folder(40, 48, 220, 156), T(150, 96, "after-visit-summary", 14, BLUE, 600))
    for x, lab in ((88, "README"), (150, "HANDOFF"), (212, "code")):
        f.add(doc(x, 145, 34, 44), T(x, 186, lab, 11, MUTED))
    f.add(L(272, 128, 318, 128, GREY, 2, "4 5"))
    f.add(T(330, 66, "History", 15, INK, 600, "start"),
          T(330, 88, "Every saved change: what changed, who, and when", 12, MUTED, 400, "start"),
          L(330, 128, 695, 128, BLUE, 4))
    for i, (x, day, msg) in enumerate(((365, "Mon", "Start project"), (460, "Tue", "Add form"),
                                       (555, "Wed", "Fix typo"), (650, "Today", "Add Spanish"))):
        f.add(dot(x, 128, BLUE, 8, i == 3), T(x, 160, day, 12, INK, 600), T(x, 178, msg, 12, MUTED))
    f.save("repository")


def fig_organization():
    f = Fig(720, 250, "The IHC organization: one shared space holding a repository for each project")
    f.add(R(24, 24, 672, 202, 12, SURF, BORDER),
          T(48, 58, "InternationalHealthCollective", 16, INK, 600, "start"),
          T(48, 80, "The IHC organization: one shared space for all IHC projects", 12, MUTED, 400, "start"))
    repos = ["Triage form", "AVS", "Password", "PQI", "CAR report", "Timesheet", "Onboarding"]
    for i, name in enumerate(repos):
        x0 = 48 + i * 90
        c, bg = (GREEN, GREEN_BG) if name == "Onboarding" else (BLUE, BLUE_BG)
        f.add(folder(x0, 104, 72, 54, c, bg), T(x0 + 36, 180, name, 12, INK, 500))
    f.add(T(48 + 6 * 90 + 36, 198, "start here", 11, GREEN, 600))
    f.save("organization")


def fig_clone():
    f = Fig(720, 240, "Clone: download a full copy of a repository from GitHub to your computer")
    computer_and_github(f)
    f.add(folder(126, 87, 48, 34), folder(546, 98, 48, 34))
    f.add(A(468, 110, 258, 110, "green", 3), T(362, 98, "clone", 15, GREEN, 700),
          T(362, 132, "a full copy, with its history", 12, MUTED))
    f.add(T(360, 224, "The copy stays linked to GitHub, so you can send and receive changes later.", 12, MUTED))
    f.save("clone")


def fig_commit():
    f = Fig(720, 250, "Commit: save a snapshot of your change, with a short message, into the history")
    f.add(doc(80, 110, 60, 78), T(80, 170, "Before", 12, MUTED), A(116, 110, 148, 110, "muted", 2),
          doc(190, 110, 60, 78, hl=2), T(190, 170, "After", 12, MUTED))
    f.add(A(230, 110, 352, 110, "green", 3), T(291, 98, "commit", 14, GREEN, 700),
          T(291, 132, "save a snapshot", 12, MUTED))
    f.add(T(372, 72, "Project history", 12, MUTED, 400, "start"), L(372, 110, 700, 110, BLUE, 4))
    for x in (400, 480, 560):
        f.add(dot(x, 110, BLUE))
    f.add(dot(650, 110, GREEN, 10, True), L(650, 122, 650, 146, GREY, 1.5),
          R(470, 146, 230, 82, 8, WHITE, BORDER),
          T(486, 172, "Add Spanish footer text", 13, INK, 600, "start"),
          T(486, 193, "by jdoe-ihc · 6 Dec 2026", 12, MUTED, 400, "start"),
          T(486, 213, "ID 7895d7a", 11, MUTED, 400, "start", mono=True))
    f.save("commit")


def fig_branch():
    f = Fig(720, 230, "Branch: your own line of work that splits off from main")
    f.add(pill(40, 42, "main", BLUE, BLUE_BG, 12),
          L(40, 86, 690, 86, BLUE, 4),
          T(520, 70, "main stays unchanged while you work", 12, MUTED))
    for x in (90, 190, 290):
        f.add(dot(x, 86, BLUE))
    f.add(P(fork_path(290, 86, 380, 160), GREEN), L(380, 160, 640, 160, GREEN, 4))
    for x in (430, 520, 610):
        f.add(dot(x, 160, GREEN))
    f.add(pill(520, 182, "your branch: fix/avs-footer", GREEN, GREEN_BG, 12, "middle"))
    f.save("branch")


def fig_main():
    f = Fig(720, 230, "main: the official version, which finished work joins after review")
    f.add(pill(40, 36, "main", BLUE, BLUE_BG, 12),
          T(104, 52, "the official version everyone uses", 13, MUTED, 400, "start"))
    branches = ((90, 250, GREEN, (165, 200)), (250, 420, PURPLE, (320, 355)), (420, 600, GREEN, (490, 530)))
    for a, b, c, dots in branches:
        d = (f"M{a},92 C{a + 25},92 {a + 25},160 {a + 50},160 L{b - 50},160 "
             f"C{b - 25},160 {b - 25},92 {b},92")
        f.add(P(d, c, 3.5))
        for x in dots:
            f.add(dot(x, 160, c, 7))
    f.add(L(40, 92, 690, 92, BLUE, 5))
    for x in (90, 250, 420, 600):
        f.add(dot(x, 92, BLUE, 8, True))
    f.add(T(360, 206, "Each branch joins main only after a teammate reviews it.", 12, MUTED))
    f.save("main")


def fig_push():
    f = Fig(720, 240, "Push: send your new commits from your computer up to GitHub")
    computer_and_github(f)
    f.add(mini_history(150, 100, [GREEN] * 3), mini_history(570, 112, [GREEN] * 3))
    f.add(A(258, 110, 468, 110, "green", 3), T(362, 98, "push", 15, GREEN, 700),
          T(362, 132, "send your new commits up", 12, MUTED))
    f.add(T(360, 224, "Until you push, your saved work exists only on your computer.", 12, MUTED))
    f.save("push")


def fig_pull():
    f = Fig(720, 240, "Pull: bring new commits from GitHub down to your computer")
    computer_and_github(f)
    f.add(mini_history(150, 100, [BLUE, PURPLE, PURPLE], line=BLUE),
          mini_history(570, 112, [BLUE, PURPLE, PURPLE], line=BLUE))
    f.add(A(468, 110, 258, 110, "blue", 3), T(362, 98, "pull", 15, BLUE, 700),
          T(362, 132, "bring teammates' new work down", 12, MUTED))
    f.add(T(360, 224, "Pull before you start work, so you have everyone's latest changes.", 12, MUTED))
    f.save("pull")


def fig_fetch():
    f = Fig(720, 240, "Fetch: check GitHub for new commits without changing your files")
    computer_and_github(f)
    f.add(folder(126, 87, 48, 34),
          f'<circle cx="176" cy="86" r="11" fill="{PURPLE}"/>', T(176, 91, "2", 13, WHITE, 700),
          mini_history(570, 112, [BLUE, PURPLE, PURPLE], line=BLUE))
    f.add(A(468, 110, 258, 110, "grey", 3, "7 6"), T(362, 98, "fetch", 15, INK, 700),
          T(362, 132, "only checks what's new", 12, MUTED))
    f.add(T(360, 224, "Fetch only looks. Your files don't change until you pull.", 12, MUTED))
    f.save("fetch")


def fig_remote():
    f = Fig(720, 240, "origin: your computer's name for the GitHub copy of the project")
    computer_and_github(f)
    f.add(folder(126, 87, 48, 34), folder(546, 98, 48, 34))
    f.add(A(258, 90, 468, 90, "green", 2.5), T(362, 80, "push", 12, GREEN, 700),
          A(468, 130, 258, 130, "blue", 2.5), T(362, 150, "pull", 12, BLUE, 700),
          pill(362, 99, "origin", INK, SURF, 13, "middle", BORDER))
    f.add(T(360, 224, "“origin” is your computer's nickname for the GitHub copy of the project.",
            12, MUTED))
    f.save("remote")


def fig_pull_request():
    f = Fig(720, 260, "Pull request: a request, with a review, for your branch to join main")
    f.add(pill(30, 40, "main", BLUE, BLUE_BG, 12), L(30, 84, 300, 84, BLUE, 4))
    f.add(P(fork_path(80, 84, 140, 150), GREEN), L(140, 150, 232, 150, GREEN, 4),
          dot(80, 84, BLUE), dot(165, 150, GREEN), dot(215, 150, GREEN))
    f.add(P("M246,150 C276,150 282,118 282,96", PURPLE, 2.5, dash="5 5", arrow="purple"))
    f.add(T(160, 196, "Your branch asks", 12, MUTED), T(160, 213, "to join main", 12, MUTED))
    f.add(R(330, 26, 364, 210, 10, WHITE, BORDER),
          T(350, 60, "Add Spanish footer text", 16, INK, 600, "start"), T(552, 60, "#13", 16, MUTED, 400, "start"),
          pill(350, 74, "Open", WHITE, GREEN, 12),
          T(412, 90, "jdoe-ihc wants to merge into main", 12, MUTED, 400, "start"),
          L(331, 112, 693, 112, BORDER, 1),
          T(350, 138, "Reviewer", 12, MUTED, 600, "start"),
          avatar(366, 170, 14, PURPLE, PURPLE_BG),
          T(390, 166, "teammate", 13, INK, 600, "start"),
          T(390, 184, "review requested", 12, MUTED, 400, "start"),
          pill(548, 150, "Approve", WHITE, GREEN, 13),
          pill(548, 186, "Request changes", INK, SURF, 13, border=BORDER))
    f.save("pull-request")


def fig_merge():
    f = Fig(720, 230, "Merge: the branch's changes become part of main")
    f.add(pill(40, 36, "main", BLUE, BLUE_BG, 12))
    f.add(P("M150,82 C190,82 190,150 230,150 L420,150 C460,150 460,82 500,82", GREEN))
    f.add(L(40, 82, 690, 82, BLUE, 4))
    f.add(dot(150, 82, BLUE), dot(280, 150, GREEN), dot(350, 150, GREEN),
          dot(500, 82, PURPLE, 10, True), dot(610, 82, BLUE),
          T(500, 58, "merged", 13, PURPLE, 700))
    f.add(T(360, 200, "After approval, the branch's changes become part of main. Then the branch is deleted.",
            12, MUTED))
    f.save("merge")


def fig_conflict():
    f = Fig(720, 280, "Merge conflict: two people changed the same line, so a person chooses the result")
    f.add(R(24, 30, 250, 92, 10, WHITE, GREEN, 1.5), T(42, 56, "Your version", 13, GREEN, 700, "start"),
          T(42, 82, "Welcome! Start with", 13, INK, 400, "start"), T(42, 102, "the README.", 13, INK, 400, "start"))
    f.add(R(24, 138, 250, 92, 10, WHITE, PURPLE, 1.5), T(42, 164, "Teammate's version", 13, PURPLE, 700, "start"),
          T(42, 190, "Welcome. Read", 13, INK, 400, "start"),
          T(42, 210, "CONTRIBUTING.md first.", 13, INK, 400, "start"))
    f.add(A(282, 80, 336, 116, "red", 2), A(282, 184, 336, 148, "red", 2))
    f.add(f'<path d="M370,100 L400,152 L340,152 z" fill="{RED_BG}" stroke="{RED}" stroke-width="2" '
          f'stroke-linejoin="round"/>', T(370, 146, "!", 22, RED, 700),
          T(370, 178, "Same line,", 12, RED, 600), T(370, 194, "two different edits", 12, RED, 600))
    f.add(A(408, 130, 452, 130, "muted", 2))
    f.add(R(460, 70, 236, 120, 10, WHITE, GREEN, 2),
          T(478, 96, "You choose the final text", 13, INK, 700, "start"),
          T(478, 124, "Welcome! Start with the", 13, INK, 400, "start"),
          T(478, 144, "README, then read", 13, INK, 400, "start"),
          T(478, 164, "CONTRIBUTING.md.", 13, INK, 400, "start"))
    f.add(T(360, 264, "Git can't tell which edit is right, so it asks a person to decide.", 12, MUTED))
    f.save("conflict")


def fig_issue():
    f = Fig(720, 240, "Issue: a to-do item or problem report attached to a repository")
    f.add(R(110, 22, 500, 196, 10, WHITE, BORDER),
          f'<circle cx="140" cy="58" r="9" fill="none" stroke="{GREEN}" stroke-width="2"/>'
          f'<circle cx="140" cy="58" r="2.5" fill="{GREEN}"/>',
          T(160, 64, "Add Spanish wording to AVS footer", 16, INK, 600, "start"),
          T(458, 64, "#12", 16, MUTED, 400, "start"),
          pill(160, 78, "Open", WHITE, GREEN, 12),
          T(160, 130, "Patients asked for the visit summary footer in Spanish.", 13, INK, 400, "start"),
          L(111, 154, 609, 154, BORDER, 1),
          T(132, 190, "Assignee", 12, MUTED, 600, "start"), avatar(212, 185, 11),
          T(230, 190, "jdoe-ihc", 13, INK, 600, "start"),
          T(340, 190, "Label", 12, MUTED, 600, "start"), pill(384, 175, "enhancement", BLUE, BLUE_BG, 12))
    f.save("issue")


def fig_fork():
    f = Fig(720, 250, "Fork: your own copy of a repository on GitHub, used to suggest changes back")
    f.add(cloud(170, 105, 1.3), folder(146, 98, 48, 34), T(170, 190, "IHC's repository", 13, INK, 600),
          T(170, 208, "InternationalHealthCollective/Onboarding", 11, MUTED))
    f.add(cloud(550, 105, 1.3), folder(526, 98, 48, 34, GREEN, GREEN_BG),
          T(550, 190, "Your copy (fork)", 13, INK, 600), T(550, 208, "jdoe-ihc/Onboarding", 11, MUTED))
    f.add(A(278, 90, 442, 90, "green", 2.5), T(360, 80, "fork: make a copy", 12, GREEN, 700),
          A(442, 130, 278, 130, "purple", 2.5, "6 5"), T(360, 150, "pull request", 12, PURPLE, 700))
    f.add(T(360, 236, "Use a fork when you can't change the original repository directly.", 12, MUTED))
    f.save("fork")


# ---------- big figures ----------
def chip(cx, cy, n, title, sub, color=BLUE):
    return (R(cx - 82, cy - 30, 164, 60, 10, WHITE, BORDER) +
            f'<circle cx="{cx - 58}" cy="{cy}" r="12" fill="{color}"/>' + T(cx - 58, cy + 5, n, 13, WHITE, 700) +
            T(cx - 38, cy - 3, title, 13, INK, 600, "start") + T(cx - 38, cy + 15, sub, 11, MUTED, 400, "start"))


def fig_overview():
    f = Fig(960, 430, "How Git and GitHub fit together")
    f.add(R(20, 20, 920, 192, 12, SURF, BORDER), T(44, 52, "GitHub (online)", 15, INK, 700, "start"),
          T(44, 72, "the shared copy", 12, MUTED, 400, "start"),
          R(20, 250, 920, 160, 12, SURF, BORDER), T(44, 282, "Your computer", 15, INK, 700, "start"),
          T(44, 302, "your own copy", 12, MUTED, 400, "start"))
    # GitHub band: main + branch + pull request
    f.add(P("M420,100 C470,100 470,165 520,165 L690,165 C740,165 740,100 790,100", GREEN),
          L(160, 100, 920, 100, BLUE, 4), T(150, 105, "main", 13, BLUE, 700, "end"))
    for x in (210, 310, 420, 880):
        f.add(dot(x, 100, BLUE))
    f.add(dot(600, 165, GREEN), dot(690, 165, GREEN), dot(790, 100, PURPLE, 10, True),
          T(560, 192, "your branch", 12, GREEN, 600),
          pill(790, 60, "Pull request, review, merge", PURPLE, PURPLE_BG, 12, "middle"))
    # computer band
    f.add(folder(186, 336, 48, 36), T(210, 392, "project files", 11, MUTED),
          chip(340, 356, "1", "Edit files", "in any editor"),
          chip(520, 356, "2", "Pick changes", "git add"),
          chip(700, 356, "3", "Save a snapshot", "git commit", GREEN))
    f.add(A(424, 356, 434, 356, "muted", 2), A(604, 356, 614, 356, "muted", 2))
    # arrows between bands
    f.add(A(210, 112, 210, 326, "blue", 2.5), T(222, 236, "clone / pull", 12, BLUE, 700, "start"),
          A(690, 324, 690, 177, "green", 2.5), T(700, 236, "push", 12, GREEN, 700, "start"))
    f.save("overview")


def fig_workflow():
    f = Fig(960, 210, "The five steps of every change")
    steps = [("1", "Issue", "Write down", "the task", GREEN),
             ("2", "Branch + commit", "Make the change on", "your own branch", GREEN),
             ("3", "Pull request", "Ask for the change", "to join main", GREEN),
             ("4", "Review", "A teammate", "checks it", BLUE),
             ("5", "Merge", "It becomes part", "of main", PURPLE)]
    for i, (n, title, d1, d2, c) in enumerate(steps):
        x, y = 24 + i * 186, 34
        f.add(R(x, y, 164, 140, 10, WHITE, BORDER),
              f'<circle cx="{x + 28}" cy="{y + 30}" r="15" fill="{c}"/>', T(x + 28, y + 35, n, 14, WHITE, 700),
              T(x + 16, y + 76, title, 15, INK, 700, "start"),
              T(x + 16, y + 102, d1, 12, MUTED, 400, "start"), T(x + 16, y + 120, d2, 12, MUTED, 400, "start"))
        if i < 4:
            f.add(A(x + 168, y + 70, x + 182, y + 70, "muted", 2))
    f.save("workflow")


def browser(cx, cy, w=92, h=62):
    x0, y0 = cx - w / 2, cy - h / 2
    return (R(x0, y0, w, h, 6, WHITE, INK, 2) + L(x0 + 1, y0 + 14, x0 + w - 1, y0 + 14, INK, 1.5) +
            "".join(f'<circle cx="{x0 + 10 + i * 9}" cy="{y0 + 7}" r="2.5" fill="{GREY}"/>' for i in range(3)) +
            R(x0 + 10, y0 + 24, w - 20, 6, 3, BORDER, BORDER) + R(x0 + 10, y0 + 36, w - 34, 6, 3, BORDER, BORDER) +
            R(x0 + 10, y0 + 48, w - 44, 6, 3, GREEN, GREEN))


def fig_tools():
    f = Fig(960, 400, "Pick a tool: the website needs nothing installed; RStudio, VS Code and the terminal work on "
                      "your computer and send work to GitHub. Pull requests, reviews and merges always happen on "
                      "the website.")
    f.add(R(24, 24, 912, 96, 12, SURF, BORDER), cloud(88, 68, 0.62),
          T(150, 62, "GitHub (online)", 16, INK, 700, "start"),
          T(150, 86, "Always done on the website, whatever tool you use:", 12, MUTED, 400, "start"))
    x = 520
    for lab, c, bg in (("Issue", BLUE, BLUE_BG), ("Pull request", PURPLE, PURPLE_BG),
                       ("Review", PURPLE, PURPLE_BG), ("Merge", PURPLE, PURPLE_BG)):
        f.add(pill(x, 60, lab, c, bg, 13, border=c))
        x += len(lab) * 13 * 0.6 + 20 + 14
    cards = (("Website", "On github.com, in the browser", "Needs: nothing", "Best for: small edits,",
              "uploading files, reviewing", GREEN),
             ("RStudio", "Git tab in the top-right pane", "Needs: Git + RStudio", "Best for: R projects",
              "(analyses, dashboards)", BLUE),
             ("VS Code", "Source Control panel", "Needs: Git + VS Code", "Best for: Apps Script,",
              "websites, any code", BLUE),
             ("Terminal", "Type git commands", "Needs: Git", "Best for: any project;",
              "every step is possible", BLUE))
    for i, (title, sub, needs, b1, b2, c) in enumerate(cards):
        x0 = 24 + i * 233
        cx = x0 + 106
        f.add(R(x0, 186, 213, 190, 10, WHITE, c, 2 if i == 0 else 1.5))
        if i == 0:
            f.add(browser(cx, 228))
            f.add(L(cx, 122, cx, 184, GREEN, 3, "2 6"), T(cx + 10, 158, "works inside GitHub", 12, GREEN, 600,
                                                          "start"))
        else:
            f.add(laptop(cx, 228, 0.62))
            f.add(A(cx - 14, 184, cx - 14, 126, "green", 2.5), A(cx + 14, 124, cx + 14, 182, "blue", 2.5),
                  T(cx - 22, 158, "push", 12, GREEN, 600, "end"), T(cx + 22, 158, "pull", 12, BLUE, 600, "start"))
        f.add(T(cx, 286, title, 16, INK, 700), T(cx, 307, sub, 12, MUTED),
              T(cx, 333, needs, 12, c, 600), T(cx, 353, b1, 12, MUTED), T(cx, 369, b2, 12, MUTED))
    f.save("tools")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for fn in (fig_repository, fig_organization, fig_clone, fig_commit, fig_branch, fig_main, fig_push,
               fig_pull, fig_fetch, fig_remote, fig_pull_request, fig_merge, fig_conflict, fig_issue, fig_fork,
               fig_overview, fig_workflow, fig_tools):
        fn()
    print("wrote", len(os.listdir(OUT)), "figures to", os.path.normpath(OUT))
