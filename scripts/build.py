
#!/usr/bin/env python3
"""Typeset a finished paper. Text only - generates no content.
Usage: python3 build.py t67 [t68 ...]"""
import json, re, os, sys
from weasyprint import HTML

SUBJECTS = [("physics", "PHYSICS"), ("chemistry", "CHEMISTRY"), ("botany", "BOTANY"), ("zoology", "ZOOLOGY")]
RANK = {"Hard": 0, "Medium": 0, "Assertion-Reason": 1, "Statement-Based": 2}

def wc(t): return len(re.sub(r"<[^>]+>", "", t).split())

CSS = """
@page { size: A4; margin: 15mm 13mm 16mm 13mm;
  @top-left { content: "NEET (UG) Master Mock Series \\2014  Test Paper __TN__"; font-family:"DejaVu Sans"; font-size:7.4pt; color:#5a6472; }
  @top-right { content: string(section); font-family:"DejaVu Sans"; font-size:7.4pt; color:#5a6472; }
  @bottom-center { content: counter(page); font-family:"DejaVu Sans"; font-size:8pt; color:#33404f; } }
@page cover { margin:12mm 13mm 12mm 13mm; @top-left{content:""} @top-right{content:""} @bottom-center{content:""} }
html { font-family:"DejaVu Serif","DejaVu Sans",serif; font-size:9.1pt; color:#10161d; line-height:1.34; }
body { margin:0; } .cover { page: cover; }
.cover-rule { border-top:2.6pt solid #12355b; margin-bottom:2pt; }
.cover-rule2 { border-top:0.8pt solid #12355b; margin-top:2pt; margin-bottom:10pt; }
.org { text-align:center; font-family:"DejaVu Sans"; font-size:8.4pt; letter-spacing:1.6pt; color:#12355b; text-transform:uppercase; }
h1 { text-align:center; font-family:"DejaVu Sans"; font-size:17pt; margin:6pt 0 2pt; color:#0d2a49; }
.sub { text-align:center; font-family:"DejaVu Sans"; font-size:9.4pt; color:#33404f; margin-bottom:2pt; }
.testno { text-align:center; font-family:"DejaVu Sans"; font-size:12.4pt; font-weight:bold; color:#0d2a49; margin:6pt 0 8pt; }
table { border-collapse:collapse; width:100%; }
.meta td { border:0.7pt solid #7b8794; padding:5pt 6pt; font-size:8.6pt; height:15pt; }
.meta .lbl { background:#eef2f7; font-family:"DejaVu Sans"; font-size:7.6pt; color:#33404f; width:15%; }
.small-h { font-family:"DejaVu Sans"; font-size:8.2pt; font-weight:bold; letter-spacing:.8pt; text-transform:uppercase; color:#0d2a49; margin:9pt 0 3pt; }
.marks td,.marks th,.spec td,.spec th { border:0.7pt solid #7b8794; padding:3.4pt 5pt; font-size:8.3pt; }
.marks th,.spec th { background:#12355b; color:#fff; font-family:"DejaVu Sans"; font-size:7.6pt; }
.spec td.n { text-align:center; }
ol.instr { margin:2pt 0 0 0; padding-left:14pt; font-size:8.35pt; line-height:1.3; }
ol.instr li { margin-bottom:2.6pt; }
.section { break-before:page; }
.sechead { string-set: section content(); font-family:"DejaVu Sans"; font-size:10.4pt; font-weight:bold; letter-spacing:1.2pt; color:#fff; background:#12355b; padding:4.6pt 7pt; margin:0 0 8pt; text-transform:uppercase; }
.subhead { font-family:"DejaVu Sans"; font-size:9pt; font-weight:bold; letter-spacing:1pt; color:#12355b; border-bottom:0.9pt solid #12355b; padding-bottom:2pt; margin:9pt 0 7pt; }
.subhead.first { margin-top:0; }
.q { break-inside:avoid; margin:0 0 7.4pt; }
.q .qh { font-family:"DejaVu Sans"; font-weight:bold; font-size:9pt; }
.q .stem { display:inline; }
.opts { margin:2.6pt 0 0 12pt; } .opts.two { column-count:2; column-gap:12pt; }
.opt { break-inside:avoid; font-size:8.85pt; margin-bottom:1.4pt; }
.opt .num { font-family:"DejaVu Sans"; font-size:8.4pt; color:#33404f; }
.fig { text-align:center; margin:4pt 0 3pt; } .fig svg { max-width:74%; height:auto; }
.key td { border:0.55pt solid #8b96a3; padding:2.6pt 1pt; text-align:center; font-size:7.9pt; font-family:"DejaVu Sans"; }
.key tr:nth-child(even) td { background:#eef2f7; }
.key .qn { color:#55616f; font-size:7.2pt; } .key .an { font-weight:bold; color:#0d2a49; }
.sol { break-inside:avoid; margin-bottom:7.6pt; font-size:8.75pt; }
.sol .sh { font-family:"DejaVu Sans"; font-size:8.3pt; color:#0d2a49; background:#eef2f7; border-left:2.2pt solid #12355b; padding:2.4pt 5pt; margin-bottom:3pt; }
.sol .sh .ch { color:#33404f; } .sol .body { text-align:justify; }
.note { font-size:7.9pt; color:#55616f; font-family:"DejaVu Sans"; }
"""

def strip_selfnum(opts):
    out = []
    for n, o in enumerate(opts, 1):
        out.append(re.sub(r'^\s*\(%d\)\s*' % n, '', o))
    return out

def options_html(opts):
    opts = strip_selfnum(opts)
    cls = "opts two" if max(wc(o) for o in opts) <= 7 else "opts one"
    return f'<div class="{cls}">' + "".join(
        f'<div class="opt"><span class="num">({n})</span> {o}</div>' for n, o in enumerate(opts, 1)) + "</div>"

def fig_html(svg):
    if not svg: return ""
    s = svg if "xmlns" in svg else svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
    return f'<div class="fig">{s}</div>'

def build(TEST):
    TNUM = int(TEST[1:])
    questions = []
    for f, name in SUBJECTS:
        block = json.load(open(f"/scratch/work/{TEST}_{f}.json"))
        for j, q in enumerate(block):
            q["subject"] = name; q["_ord"] = j
        block.sort(key=lambda q: (RANK.get(q["mode"], 0), q["_ord"]))
        questions.extend(block)
    for i, q in enumerate(questions, 1): q["pid"] = i

    modes = {}
    for q in questions: modes[q["mode"]] = modes.get(q["mode"], 0) + 1
    subj = {}
    for q in questions: subj[q["subject"]] = subj.get(q["subject"], 0) + 1
    total = len(questions)
    spec_rows = "".join(
        f'<tr><td>{s.title()}</td><td class="n">{subj[s]}</td><td class="n">{subj[s]*4}</td>'
        f'<td class="n">{sum(1 for q in questions if q["subject"]==s and q["mode"]=="Hard")}</td>'
        f'<td class="n">{sum(1 for q in questions if q["subject"]==s and q["mode"]=="Medium")}</td>'
        f'<td class="n">{sum(1 for q in questions if q["subject"]==s and q["mode"]=="Assertion-Reason")}</td>'
        f'<td class="n">{sum(1 for q in questions if q["subject"]==s and q["mode"]=="Statement-Based")}</td></tr>'
        for s in ["PHYSICS", "CHEMISTRY", "BOTANY", "ZOOLOGY"])

    cover = f"""
<div class="cover">
  <div class="cover-rule"></div><div class="cover-rule2"></div>
  <div class="org">All India Master Mock Series &nbsp;&middot;&nbsp; National Eligibility cum Entrance Test (UG)</div>
  <h1>NEET (UG) FULL SYLLABUS MOCK EXAMINATION</h1>
  <div class="sub">Class XI + Class XII &nbsp;&middot;&nbsp; Complete NCERT Syllabus &nbsp;&middot;&nbsp; NTA Pattern</div>
  <div class="testno">TEST PAPER __TN__</div>
  <table class="meta">
    <tr><td class="lbl">Candidate&rsquo;s Name</td><td colspan="3"></td></tr>
    <tr><td class="lbl">Roll Number</td><td></td><td class="lbl">Centre Code</td><td></td></tr>
    <tr><td class="lbl">Question Paper Code</td><td>MMS&ndash;NEET&ndash;__TN__&ndash;FS</td><td class="lbl">Signature of Candidate</td><td></td></tr>
  </table>
  <div class="small-h">Examination Details</div>
  <table class="marks">
    <tr><th>Duration</th><th>Total Questions</th><th>Maximum Marks</th><th>Marking Scheme</th></tr>
    <tr><td style="text-align:center">180 minutes</td><td style="text-align:center">{total}</td><td style="text-align:center">{total*4}</td>
        <td style="text-align:center">+4 correct &nbsp;|&nbsp; &minus;1 incorrect &nbsp;|&nbsp; 0 unattempted</td></tr>
  </table>
  <div class="small-h">Table of Specifications</div>
  <table class="spec">
    <tr><th>Subject</th><th>Questions</th><th>Marks</th><th>Hard</th><th>Medium</th><th>Assertion&ndash;Reason</th><th>Statement Based</th></tr>
    {spec_rows}
    <tr><td><b>Total</b></td><td class="n"><b>{total}</b></td><td class="n"><b>{total*4}</b></td>
        <td class="n"><b>{modes.get('Hard',0)}</b></td><td class="n"><b>{modes.get('Medium',0)}</b></td>
        <td class="n"><b>{modes.get('Assertion-Reason',0)}</b></td><td class="n"><b>{modes.get('Statement-Based',0)}</b></td></tr>
  </table>
  <div class="small-h">General Instructions to Candidates</div>
  <ol class="instr">
    <li>This paper contains {total} questions in four parts, in the order Physics, Chemistry, Botany, Zoology. All questions are compulsory.</li>
    <li>Each question carries 4 marks. One mark is deducted for every incorrect response. No marks are awarded or deducted for an unattempted question.</li>
    <li>Every question has four options numbered (1), (2), (3) and (4), of which exactly one is correct. Darken only one bubble per question on the answer sheet.</li>
    <li>Within each subject the first questions are analytical or application problems, the next are Assertion&ndash;Reason items and the last are Statement&ndash;Based items.</li>
    <li>Assertion&ndash;Reason items must be answered using the four choices printed with those questions: both true and R explains A; both true but R does not explain A; A true, R false; A false, R true.</li>
    <li>Diagrams are drawn to scale only where a scale is stated. Read every label on a figure before choosing an option.</li>
    <li>Use of calculators, log tables, mobile phones or any electronic device is strictly prohibited. Rough work must be done only in the space provided.</li>
    <li>The Answer Key begins on a fresh page after the last question; the detailed solutions follow the key.</li>
    <li>Unless stated otherwise assume g = 9.8 m s<sup>&minus;2</sup>, R = 8.314 J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>, N<sub>A</sub> = 6.022 &times; 10<sup>23</sup> mol<sup>&minus;1</sup>, h = 6.63 &times; 10<sup>&minus;34</sup> J s and c = 3 &times; 10<sup>8</sup> m s<sup>&minus;1</sup>.</li>
    <li>Work steadily: the paper is designed so that accuracy, not speed alone, decides the score.</li>
  </ol>
</div>"""

    parts = ['<div class="section"><div class="sechead">Section I &mdash; Question Paper</div>']
    first = True
    for f, name in SUBJECTS:
        qs = [q for q in questions if q["subject"] == name]
        cls = "subhead first" if first else "subhead"; first = False
        parts.append(f'<div class="{cls}">PART {name} &nbsp;&middot;&nbsp; Q.{qs[0]["pid"]}&ndash;Q.{qs[-1]["pid"]}</div>')
        for q in qs:
            parts.append(f'<div class="q"><span class="qh">Q.{q["pid"]}</span> <span class="stem">{q["stem"]}</span>'
                         f'{fig_html(q["figure_svg"])}{options_html(q["options"])}</div>')
    parts.append("</div>")

    parts.append('<div class="section"><div class="sechead">Section II &mdash; Answer Key</div>')
    rows = []
    for r in range(0, len(questions), 10):
        chunk = questions[r:r+10]
        cells = "".join(f'<td><span class="qn">{q["pid"]}</span><br><span class="an">({q["answer"]})</span></td>' for q in chunk)
        rows.append("<tr>" + cells + "<td></td>" * (10 - len(chunk)) + "</tr>")
    parts.append('<table class="key">' + "".join(rows) + "</table>")
    parts.append('<p class="note" style="margin-top:8pt">Key order follows the paper. '
                 'The detailed reasoning for every entry appears in Section III.</p></div>')

    parts.append('<div class="section"><div class="sechead">Section III &mdash; Detailed Solutions</div>')
    for f, name in SUBJECTS:
        qs = [q for q in questions if q["subject"] == name]
        parts.append(f'<div class="subhead">PART {name}</div>')
        for q in qs:
            parts.append(f'<div class="sol"><div class="sh"><b>Solution Q.{q["pid"]}</b> &nbsp;|&nbsp; '
                         f'<span class="ch">{q["chapter"]}</span> &nbsp;|&nbsp; {q["mode"]} &nbsp;|&nbsp; '
                         f'<b>Correct Option: ({q["answer"]})</b></div><div class="body">{q["solution"]}</div></div>')
    parts.append("</div>")

    doc = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>NEET UG Master Mock Test Paper __TN__</title>"
           f"<style>{CSS}</style></head><body>{cover}{''.join(parts)}</body></html>").replace("__TN__", f"{TNUM:02d}")
    out = f"/scratch/work/NEET_UG_Master_Mock_Test_{TNUM:02d}.pdf"
    HTML(string=doc, base_url="/scratch/work").write_pdf(out)
    print("built", out, os.path.getsize(out))

for t in sys.argv[1:]:
    build(t)

