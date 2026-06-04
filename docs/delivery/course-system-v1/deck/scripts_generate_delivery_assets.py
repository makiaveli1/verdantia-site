from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, JpegImagePlugin
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
import textwrap, re, html

BASE = Path(__file__).resolve().parent.parent
DECK = BASE / "deck"
VIS = BASE / "visual-assets"
GEN = VIS / "generated"
SLIDES_DIR = DECK / "slide-images"
PRINT = BASE / "printable"
SLIDES_DIR.mkdir(parents=True, exist_ok=True)
PRINT.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080
COL = {
    "paper": (247, 242, 232),
    "ivory": (255, 250, 240),
    "evergreen": (23, 59, 50),
    "evergreen2": (36, 89, 74),
    "sage": (223, 233, 220),
    "gold": (182, 138, 60),
    "muted": (101, 117, 109),
    "ink": (27, 36, 32),
    "coral": (156, 74, 47),
    "line": (214, 194, 154),
    "white": (255, 255, 255),
}
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

F = {
    "kicker": font(SANS_BOLD, 22),
    "title": font(SERIF, 76),
    "title_big": font(SERIF, 104),
    "subtitle": font(SERIF, 54),
    "body": font(SANS, 36),
    "body_sm": font(SANS, 28),
    "chip": font(SANS_BOLD, 28),
    "note": font(SANS, 25),
    "card_title": font(SERIF_BOLD, 37),
    "footer": font(SANS_BOLD, 17),
}

slides = [
    {"kind":"cover","title":"Practical AI\nat Work","body":"Safer, clearer ways to use AI in everyday team work.","note":"Verdantia delivery deck v0.2","image":"workshop-cover-field-guide.png"},
    {"kind":"statement","title":"The promise","body":"By the end, the team can spot sensible AI use cases, prompt with clearer context, avoid obvious risks, and review outputs before relying on them.","note":"Not magic. Better working habits."},
    {"kind":"chips","title":"What today is not","items":["Not a tool circus","Not 100 prompts","Not pasting sensitive data","Not replacing judgement"],"note":"The win is practical confidence, not theatre."},
    {"kind":"quote","title":"The better starting question","body":"What work are we improving, what data is involved, and what review is needed?","note":"Start with the work, then choose the tool."},
    {"kind":"image","title":"The adoption spine","body":"A simple route from scattered use to safe next action.","image":"workshop-cover-field-guide.png"},
    {"kind":"chips","title":"Where AI helps","items":["Drafting","Summarising","Planning","Brainstorming","Comparison","Rewriting","Analysis support","Checklists and processes"],"note":"Good for first drafts and thinking support. Bad as an unchecked authority."},
    {"kind":"warning","title":"Where AI misleads","body":"Invented facts. Stale information. Missing context. Weak sources. Confident nonsense. Privacy risk. Tone mismatch. Bias or fairness problems.","note":"AI output can look finished before it is safe."},
    {"kind":"two","title":"Tool fit by task","left_title":"Use the tool for the task","left":"Copilot for Microsoft 365 context. ChatGPT, Claude and Gemini for drafting, synthesis and planning. Search-like tools for web research with source checking. Internal tools for sensitive data.","right_title":"Keep review human","right":"Tool choice follows task, data and risk. AI can draft the route; your team still owns the decision."},
    {"kind":"process","title":"Prompting that survives real work","items":["Role","Task","Context","Constraints","Format","Review"],"note":"Useful AI output usually starts with useful instructions."},
    {"kind":"two","title":"Weak prompt → working prompt","left_title":"Weak","left":"Write an email about the new process.","right_title":"Working","right":"Define the audience, goal, constraints, tone, format, and what must be confirmed before sending."},
    {"kind":"image","title":"Review before use","body":"Accuracy, context, privacy, impact, owner.","image":"review-before-use-table.png"},
    {"kind":"image","title":"Data boundaries","body":"Use synthetic, anonymised, approved, or public examples. Keep private material out of unapproved tools.","image":"safe-data-boundaries.png"},
    {"kind":"image","title":"Role-lane practice","body":"Admin / ops, management, sales / marketing, L&D, nonprofit / community, and customer support.","image":"role-lane-practice-map.png"},
    {"kind":"process","title":"Use-case prioritisation","items":["Value","Risk / control","Ease","Owner","Safe first test"],"note":"Good first experiments are useful, low sensitivity, reviewable, and easy to stop."},
    {"kind":"statement","title":"Your 7-day safe test","body":"One useful thing to test. What data you will not use. Who or what reviews the output. What would make you stop.","note":"Adoption starts with one safe repeatable habit."},
    {"kind":"statement","title":"After today","body":"Sponsor summary. Materials. Use-case shortlist. Risks and constraints. Recommended lightest useful next step.","note":"Briefing, role lab, adoption day, sprint, or no further work if that is the honest answer."},
]

def draw_wrapped(draw, text, xy, max_width, fnt, fill, line_gap=10):
    x,y = xy
    words = text.split()
    lines=[]; cur=""
    for word in words:
        test = (cur + " " + word).strip()
        if draw.textbbox((0,0), test, font=fnt)[2] <= max_width or not cur:
            cur = test
        else:
            lines.append(cur); cur=word
    if cur: lines.append(cur)
    for line in lines:
        draw.text((x,y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y

def rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def base_slide(n, title):
    im = Image.new("RGB", (W,H), COL["paper"])
    d = ImageDraw.Draw(im)
    rounded_rect(d, (26,26,W-26,H-26), 34, None, (221,210,190), 2)
    d.text((104,78), f"{n:02d}", font=F["kicker"], fill=COL["gold"])
    draw_wrapped(d, title, (104,122), 1420, F["title"], COL["evergreen"], 6)
    d.text((W-405,H-56), "VERDANTIA · PRACTICAL AI AT WORK", font=F["footer"], fill=COL["muted"])
    return im, d

def paste_crop(im, src_path, box):
    src = Image.open(src_path).convert("RGB")
    x1,y1,x2,y2 = box; bw=x2-x1; bh=y2-y1
    scale = max(bw/src.width, bh/src.height)
    nw,nh = int(src.width*scale), int(src.height*scale)
    src = src.resize((nw,nh), Image.Resampling.LANCZOS)
    left=(nw-bw)//2; top=(nh-bh)//2
    crop=src.crop((left,top,left+bw,top+bh))
    mask=Image.new('L',(bw,bh),0); md=ImageDraw.Draw(mask); md.rounded_rectangle((0,0,bw,bh), radius=32, fill=255)
    im.paste(crop,(x1,y1),mask)

def render_slide(n, s):
    if s["kind"] == "cover":
        im = Image.new("RGB", (W,H), COL["paper"]); d=ImageDraw.Draw(im)
        paste_crop(im, GEN/s["image"], (900,0,W,H))
        d.rectangle((0,0,1080,H), fill=COL["paper"])
        # soft diagonal cut
        d.polygon([(820,0),(1080,0),(900,H),(650,H)], fill=COL["paper"])
        rounded_rect(d, (26,26,W-26,H-26), 34, None, (221,210,190), 2)
        d.text((104,110), "VERDANTIA WORKSHOP", font=F["kicker"], fill=COL["gold"])
        draw_wrapped(d, s["title"], (104,180), 760, F["title_big"], COL["evergreen"], 4)
        draw_wrapped(d, s["body"], (112,570), 760, F["body"], COL["ink"], 10)
        d.text((112,700), s["note"], font=F["note"], fill=COL["muted"])
        d.text((W-405,H-56), "VERDANTIA · PRACTICAL AI AT WORK", font=F["footer"], fill=COL["muted"])
        return im
    im,d = base_slide(n, s["title"])
    kind=s["kind"]
    if kind in ["statement","quote"]:
        body = ("“" + s["body"] + "”") if kind=="quote" else s["body"]
        draw_wrapped(d, body, (150,360), 1540, F["subtitle"], COL["evergreen"], 16)
        d.text((150,790), s.get("note", ""), font=F["note"], fill=COL["muted"])
    elif kind == "chips":
        if len(s["items"]) <= 4:
            # For short lists, use bigger training-room cards instead of tiny pills.
            positions = [(150,360),(980,360),(150,585),(980,585)]
            for item,(x,y) in zip(s["items"], positions):
                rounded_rect(d,(x,y,x+690,y+150),26,COL["ivory"],(190,198,184),2)
                d.ellipse((x+34,y+34,x+62,y+62), fill=COL["gold"])
                draw_wrapped(d,item,(x+82,y+48),560,F["chip"],COL["evergreen"],5)
            d.text((150,820), s.get("note",""), font=F["note"], fill=COL["muted"])
        else:
            x,y=135,390
            for item in s["items"]:
                tw=d.textbbox((0,0), item, font=F["chip"])[2]+54
                if x+tw>W-135: x=135; y+=88
                rounded_rect(d,(x,y,x+tw,y+58),29,COL["ivory"],(190,198,184),2)
                d.text((x+27,y+15),item,font=F["chip"],fill=COL["evergreen"])
                x += tw+24
            d.text((135,y+110), s.get("note",""), font=F["note"], fill=COL["muted"])
    elif kind == "warning":
        rounded_rect(d,(150,345,W-150,690),26,COL["ivory"],COL["coral"],4)
        d.rectangle((150,345,168,690), fill=COL["coral"])
        draw_wrapped(d, s["body"], (205,390), 1450, F["body"], COL["ink"], 13)
        d.text((205,730), s["note"], font=F["note"], fill=COL["muted"])
    elif kind == "two":
        for idx,(x,title,body,accent) in enumerate([(150,s["left_title"],s["left"],COL["coral"]),(1010,s["right_title"],s["right"],COL["evergreen"])]):
            rounded_rect(d,(x,330,x+700,740),28,COL["ivory"],accent,3)
            d.text((x+44,375), title, font=F["card_title"], fill=COL["evergreen"])
            draw_wrapped(d, body, (x+44,455), 610, F["body_sm"], COL["ink"], 11)
    elif kind == "process":
        items=s["items"]; x0=120; y=455; gap=22; bw=(W-240-gap*(len(items)-1))/len(items)
        for i,it in enumerate(items):
            x=int(x0+i*(bw+gap)); rounded_rect(d,(x,y,x+int(bw),y+140),24,COL["ivory"],COL["evergreen"],2)
            d.ellipse((x+22,y+22,x+54,y+54), fill=COL["gold"])
            d.text((x+34,y+27), str(i+1), font=font(SANS_BOLD,16), fill=COL["evergreen"], anchor="mm")
            draw_wrapped(d,it,(x+24,y+74),int(bw)-48,F["chip"],COL["evergreen"],4)
        d.text((135,720), s.get("note",""), font=F["note"], fill=COL["muted"])
    elif kind == "image":
        paste_crop(im, GEN/s["image"], (180,310,1230,900))
        rounded_rect(d,(1320,330,W-135,840),28,COL["ivory"],COL["evergreen"],3)
        draw_wrapped(d, s["body"], (1365,385), 420, F["body_sm"], COL["ink"], 12)
    return im

# Render slide images and PDF
slide_paths=[]
for i,s in enumerate(slides,1):
    im=render_slide(i,s)
    p=SLIDES_DIR / f"slide-{i:02d}.png"
    im.save(p, quality=95)
    slide_paths.append(p)
imgs=[Image.open(p).convert("RGB") for p in slide_paths]
pdf_path=DECK / "practical-ai-at-work-v0.2.pdf"
imgs[0].save(pdf_path, save_all=True, append_images=imgs[1:], resolution=144.0)

# PPTX generation
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
blank=prs.slide_layouts[6]
for p in slide_paths:
    sl=prs.slides.add_slide(blank)
    sl.shapes.add_picture(str(p), Inches(0), Inches(0), width=prs.slide_width, height=prs.slide_height)
pptx_path=DECK / "practical-ai-at-work-v0.2.pptx"
prs.save(str(pptx_path))

# Basic markdown-to-html converter for printable PDFs
def md_to_html(md_text):
    out=[]; in_ul=False; in_ol=False
    for raw in md_text.splitlines():
        line=raw.rstrip()
        if not line:
            if in_ul: out.append('</ul>'); in_ul=False
            if in_ol: out.append('</ol>'); in_ol=False
            continue
        if line.startswith('# '): out.append(f'<h1>{html.escape(line[2:])}</h1>'); continue
        if line.startswith('## '): out.append(f'<h2>{html.escape(line[3:])}</h2>'); continue
        if line.startswith('### '): out.append(f'<h3>{html.escape(line[4:])}</h3>'); continue
        if line.startswith('- '):
            if not in_ul: out.append('<ul>'); in_ul=True
            out.append(f'<li>{html.escape(line[2:])}</li>'); continue
        m=re.match(r'^(\d+)\.\s+(.*)', line)
        if m:
            if not in_ol: out.append('<ol>'); in_ol=True
            out.append(f'<li>{html.escape(m.group(2))}</li>'); continue
        if in_ul: out.append('</ul>'); in_ul=False
        if in_ol: out.append('</ol>'); in_ol=False
        out.append(f'<p>{html.escape(line)}</p>')
    if in_ul: out.append('</ul>')
    if in_ol: out.append('</ol>')
    return '\n'.join(out)

printables = [
    'participant-quick-reference.md',
    'role-lane-prompt-cards.md',
    'flawed-output-review-exercises.md',
    'safe-data-scenarios.md',
    'facilitator-speaker-notes.md',
    'post-session-email-templates.md',
]
css = """
@page{size:A4;margin:16mm}body{font-family:Arial,Helvetica,sans-serif;color:#1b2420;line-height:1.45;background:#fffaf0}main{max-width:760px;margin:0 auto}h1,h2,h3{font-family:Georgia,serif;color:#173b32}h1{font-size:30px;border-bottom:3px solid #b68a3c;padding-bottom:8px}h2{font-size:22px;margin-top:28px}h3{font-size:17px;margin-top:20px}p,li{font-size:12.4px}li{margin:4px 0}ul,ol{padding-left:22px}code,pre{background:#f7f2e8;border:1px solid #d6c29a;border-radius:6px;padding:1px 4px}.stamp{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#65756d;margin-bottom:18px}.note{background:#f7f2e8;border-left:5px solid #b68a3c;padding:10px 12px;margin:16px 0}
"""
for name in printables:
    src=BASE/name
    if not src.exists(): continue
    body=md_to_html(src.read_text())
    doc=f'<!doctype html><html><head><meta charset="utf-8"><title>{name}</title><style>{css}</style></head><body><main><div class="stamp">Verdantia · Practical AI at Work · Generated printable</div>{body}</main></body></html>'
    out_html=PRINT/(name.replace('.md','.html'))
    out_html.write_text(doc)

print('Generated:')
for p in [pptx_path,pdf_path,*slide_paths,*sorted(PRINT.glob('*.html'))]:
    print(p)
