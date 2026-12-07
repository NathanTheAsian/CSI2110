"""Generate self-contained LaTeX drafts, compile them, and assemble booklets.

Requirements: Python, pypdf, a working pdflatex installation (standard packages).
Run: python lectures/practice/source/build.py
The .tex files in exams/ and answers/ can also be edited and compiled directly.
Re-running this generator replaces those files from bank.py.
"""
from pathlib import Path
import concurrent.futures
import html
import json
import re
import shutil
import subprocess
import sys

from pypdf import PdfReader, PdfWriter
from bank import EXAMS

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parents[1]
TMP = ROOT / 'tmp' / 'practice-exams'
LATEX = TMP / 'latex'

def escape(text):
    special = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
               '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}',
               '^': r'\textasciicircum{}', '<': r'\textless{}', '>': r'\textgreater{}'}
    return ''.join(special.get(c, c) for c in text)

def inline(text):
    """Render the bank's plain mathematical notation as native LaTeX math."""
    text = re.sub(r',(?=\S)', ', ', text)
    protected = []
    def save(tex):
        protected.append(tex)
        return f'ZZTOKEN{len(protected)-1}ZZ'
    text = re.sub(r'\b([A-Za-z0-9]+)\^(\([^()\n]+\)|-?\d+|[A-Za-z])',
                  lambda m: save(r'\(' + m[1] + '^{' + m[2].strip('()') + r'}\)'), text)
    for token, latex in [('Theta', r'\Theta'), ('Omega', r'\Omega'), ('INF', r'\infty'),
                         ('alpha', r'\alpha'), ('delta', r'\delta')]:
        text = re.sub(r'\b' + token + r'\b', lambda m: save(r'\(' + latex + r'\)'), text)
    for token, latex in [('<=', r'\le'), ('>=', r'\ge'), ('->', r'\to'), ('!=', r'\ne')]:
        text = text.replace(token, save(r'\(' + latex + r'\)'))
    text = escape(text)
    text = re.sub(r'ZZTOKEN(\d+)ZZ', lambda m: protected[int(m[1])], text)
    text = re.sub(r'^\(([a-z])\) \[(\d+)\]',
                  lambda m: r'\textbf{(' + m[1] + ') [' + m[2] + ']}', text)
    return text

def body(text):
    parts = text.split('```')
    result = []
    for i, part in enumerate(parts):
        if i % 2:
            result.append(r'\begin{lstlisting}' + '\n' + part.strip('\n') + '\n' + r'\end{lstlisting}')
        else:
            for paragraph in part.strip().split('\n\n'):
                if not paragraph.strip(): continue
                # Preserve short separately listed subparts and table-like answer lines.
                lines = paragraph.strip().splitlines()
                result.append('\\par\n'.join(inline(line) for line in lines))
                result.append(r'\par')
    return '\n'.join(result)

PREAMBLE = r'''\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=0.7in,headheight=15pt,headsep=18pt,footskip=25pt]{geometry}
\usepackage{amsmath,amssymb,xcolor,listings,fancyhdr,needspace}
\usepackage[hidelinks]{hyperref}
\definecolor{ink}{HTML}{18344D}
\definecolor{soft}{HTML}{F4F6F8}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\setlength{\emergencystretch}{2em}
\lstset{basicstyle=\ttfamily\small,columns=fullflexible,keepspaces=true,
  showstringspaces=false,breaklines=true,frame=single,framerule=0.25pt,
  rulecolor=\color{gray!35},backgroundcolor=\color{soft},
  xleftmargin=5pt,xrightmargin=5pt,aboveskip=6pt,belowskip=6pt,
  framesep=5pt,tabsize=4}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textsf{CSI 2110 / PRACTICE}}
\fancyhead[R]{\small\textsf{SHORTTITLE}}
\fancyfoot[L]{\footnotesize Unofficial practice material based on the supplied lecture slides}
\fancyfoot[R]{\footnotesize\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\hypersetup{pdftitle={PDFTITLE},pdfauthor={CSI 2110 practice materials}}
\begin{document}
'''

def latex_document(exam, answers=False):
    par = r'\par' + '\n'
    short = exam['title'].split(' - ')[0]
    kind = 'Worked answer key' if answers else 'Practice exam'
    tex = PREAMBLE.replace('SHORTTITLE', escape(short + (' / ANSWERS' if answers else '')))
    tex = tex.replace('PDFTITLE', escape(exam['title']+' - '+kind))
    total = sum(q['marks'] for q in exam['questions'])
    tex += r'{\Large\bfseries\color{ink} ' + escape(exam['title']) + '}' + par
    tex += r'{\large ' + kind + '}' + par
    tex += r'\textbf{' + f'{total} marks' + r'} \quad Suggested time: ' + str(exam['minutes']) + ' minutes' + par
    if answers:
        tex += 'Marking guide: award credit for equivalent correct methods. Follow-through credit is appropriate for a consistent trace after a minor arithmetic error.' + par
        tex += r'{\small Source: \texttt{\detokenize{' + exam['source'] + '}}. References below use one-based PDF page numbers.}' + par
    else:
        tex += r'Name: \hrulefill \quad Date: \rule{1.0in}{0.4pt}\par'+'\n'
        tex += 'Attempt closed-book first. Answer every question, show intermediate steps, and justify complexity bounds. Use extra paper where needed. Logs are base 2 unless stated otherwise; array indices start at 0.' + par
    if exam['conventions']:
        tex += r'{\small\textbf{Conventions.} ' + inline(exam['conventions']) + '}' + par
    tex += r'\medskip\hrule\medskip'+'\n'
    for i, question in enumerate(exam['questions'], 1):
        if not answers and i > 1 and i % 2 == 1:
            tex += r'\newpage'+'\n'
        tex += r'\Needspace{6\baselineskip}'+'\n'
        if answers:
            tex += r'\begin{minipage}{\linewidth}'+'\n'
        tex += r'\phantomsection\addcontentsline{toc}{subsection}{' + f'Q{i}: ' + escape(question['title']) + '}\n'
        tex += r'{\bfseries\color{ink} ' + f'Q{i}. ' + escape(question['title']) + r'}\hfill\textbf{[' + str(question['marks']) + ' marks]}' + par
        tex += body(question['answer' if answers else 'prompt'])+'\n'
        if answers:
            tex += r'{\footnotesize\color{gray} Review: source PDF pp. ' + inline(question['refs']) + '.}' + par
            tex += r'\end{minipage}\par\medskip'+'\n'
        else:
            tex += r'\vspace{0.45in}\vfill'+'\n'
    return tex + r'\end{document}'+'\n'

def compile_one(path):
    build = LATEX / path.stem
    build.mkdir(parents=True, exist_ok=True)
    args = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error',
            '-output-directory='+str(build), str(path)]
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, errors='replace')
    (build/'compiler-output.txt').write_text(result.stdout+'\n'+result.stderr, encoding='utf-8')
    if result.returncode:
        return {'file':path.name,'ok':False,'error':result.stdout[-2500:]+'\n'+result.stderr[-1000:]}
    pdf = build / (path.stem+'.pdf')
    if not pdf.is_file(): return {'file':path.name,'ok':False,'error':'Compiler produced no PDF'}
    dest = path.with_suffix('.pdf')
    shutil.copy2(pdf,dest)
    log=(build/(path.stem+'.log')).read_text(encoding='utf-8',errors='replace')
    issues=[line for line in log.splitlines() if any(x in line for x in ['Overfull','Missing character','LaTeX Error'])]
    return {'file':dest.name,'ok':True,'pages':len(PdfReader(dest).pages),'layout_warnings':issues}

def combine(folder, name, suffix):
    writer=PdfWriter()
    for exam in EXAMS:
        path=OUT/folder/(exam['slug']+suffix+'.pdf')
        writer.append(str(path), outline_item=exam['title'], import_outline=False)
    writer.add_metadata({'/Title':name.replace('-',' ').removesuffix('.pdf'),'/Author':'CSI 2110 practice materials'})
    with (OUT/name).open('wb') as f: writer.write(f)

def index(results):
    rows=[]
    for exam in EXAMS:
        slug=exam['slug']; total=sum(q['marks'] for q in exam['questions'])
        rows.append(f'<tr><td>{html.escape(exam["title"])}</td><td>{total}</td><td>{exam["minutes"]} min</td>'
          f'<td><a href="exams/{slug}-exam.pdf">Exam PDF</a> &middot; <a href="exams/{slug}-exam.tex">LaTeX</a></td>'
          f'<td><a href="answers/{slug}-answers.pdf">Answer PDF</a> &middot; <a href="answers/{slug}-answers.tex">LaTeX</a></td></tr>')
    (OUT/'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSI 2110 practice exams</title><style>body{font:16px/1.55 system-ui,sans-serif;color:#19334a;max-width:1150px;margin:48px auto;padding:0 24px}h1{line-height:1.2}a{color:#145a8a}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:12px 10px;text-align:left;border-bottom:1px solid #dae0e5}th{background:#edf2f6} .box{background:#edf2f6;padding:20px;border-radius:8px;margin:24px 0} .muted{color:#526477}</style>
<h1>CSI 2110 practice exams</h1><p>16 exams, 130 questions, and separate worked answer keys. Every exam and key has an editable, self-contained LaTeX source.</p>
<div class="box"><a href="all-practice-exams.pdf"><strong>All exams - printable booklet</strong></a> &nbsp; | &nbsp; <a href="all-answer-keys.pdf"><strong>All answer keys</strong></a></div>
<p>Attempt each lecture exam in its suggested time, then mark it with the separate key. The wrap-up is a 100-mark, two-hour cumulative final. Use extra paper for longer solutions.</p>
<p class="muted">Based on the decks in ../slides. Lecture 06 was not supplied, so no standalone lecture 06 exam was invented. BST/map review appears where covered by AVL and wrap-up slides. Source page references in each answer key use PDF page numbers.</p>
<table><thead><tr><th>Lecture</th><th>Marks</th><th>Time</th><th>Practice exam</th><th>Worked answers</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table>
<p>Compile any .tex file with <code>pdflatex -interaction=nonstopmode -halt-on-error filename.tex</code>. The files require standard LaTeX packages and no external images. To regenerate the complete set from the editable question bank, see source/build.py. Rebuilding replaces generated .tex files, so preserve any direct edits first.</p>
<p class="muted">Original practice questions, not an official exam or a prediction of exam contents. Existing lecture files were left intact.</p></html>''',encoding='utf-8')
    (OUT/'README.txt').write_text('''CSI 2110 - Lecture practice exams

Open index.html for links to all exams and separate answer keys.
all-practice-exams.pdf and all-answer-keys.pdf are bookmarked booklets.
exams/ and answers/ contain individual PDFs and self-contained editable LaTeX.

Coverage: all 16 supplied slide decks: lectures 00-05, 07-15, and wrap-up.
Lecture 06 is absent from lectures/slides; no standalone exam is invented.
15 lecture exams have 8 questions and 50 marks each.
The wrap-up has 10 questions and 100 marks, with a suggested 120-minute limit.
130 questions overall. Answer keys include worked traces and partial-credit guides.

Sources: local lecture slides, with one-based PDF page references in each key.
Original question instances were written for this set. No current course logistics
are assessed. The structure is compatible with the closed-book, trace/analysis
style of the sample exams in the workspace.

Compile one .tex file using pdflatex. No external figures or shared preamble needed.
To regenerate everything: python lectures/practice/source/build.py
Requires pdflatex and Python with pypdf. Regeneration overwrites generated .tex
files from source/bank.py; preserve any direct edits before rebuilding.
''',encoding='utf-8')
    (OUT/'source'/'build-report.json').write_text(json.dumps(results,indent=2),encoding='utf-8')

def main():
    assert len(EXAMS)==16
    paths=[]
    for exam in EXAMS:
        assert sum(q['marks'] for q in exam['questions'])==(100 if exam['slug'].startswith('wrap') else 50)
        for answers in [False,True]:
            folder='answers' if answers else 'exams'
            suffix='-answers.tex' if answers else '-exam.tex'
            path=OUT/folder/(exam['slug']+suffix)
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(latex_document(exam,answers),encoding='utf-8')
            paths.append(path)
    # Compile once sequentially to initialize MiKTeX before other independent builds.
    results=[compile_one(paths[0])]
    print(json.dumps(results[-1]),flush=True)
    if not results[-1]['ok']: return 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for result in pool.map(compile_one,paths[1:]):
            results.append(result); print(json.dumps(result),flush=True)
    if not all(r['ok'] for r in results): return 1
    combine('exams','all-practice-exams.pdf','-exam')
    combine('answers','all-answer-keys.pdf','-answers')
    index(results)
    print('Completed:',len(results),'individual PDFs and 2 combined booklets.',flush=True)
    return 0

if __name__=='__main__': sys.exit(main())
