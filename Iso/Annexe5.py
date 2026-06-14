#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ISO 27001:2022 — Academic Guide & Practitioner Toolkit — Part 2
Annex A — Theme 1: Organisational Controls (5.1 - 5.37) + A.8.22 Network Segregation
Expert Edition 2025
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, ActionFlowable
)
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import Flowable
import datetime, os

# ── PALETTE ─────────────────────────────────────────────────────────────────
DEEP_NAVY    = HexColor("#0D1B2A")
NAVY         = HexColor("#1B2B4B")
INDIGO       = HexColor("#2D3E6E")
ACCENT_BLUE  = HexColor("#3A6FBF")
ACCENT_TEAL  = HexColor("#1A8C7A")
ACCENT_AMBER = HexColor("#E8943A")
ACCENT_RED   = HexColor("#C0392B")
ACCENT_GREEN = HexColor("#27AE60")
PURPLE       = HexColor("#6C3483")
LIGHT_BLUE   = HexColor("#EBF3FB")
LIGHT_TEAL   = HexColor("#E8F8F5")
LIGHT_AMBER  = HexColor("#FEF5E7")
LIGHT_RED    = HexColor("#FDEDEC")
LIGHT_GREEN  = HexColor("#EAFAF1")
LIGHT_PURPLE = HexColor("#F5EEF8")
GREY_BG      = HexColor("#F4F6F9")
GREY_LIGHT   = HexColor("#ECF0F1")
GREY_MID     = HexColor("#BDC3C7")
GREY_TEXT    = HexColor("#5D6D7E")
WHITE        = white

W, H = A4
MARGIN = 18 * mm

# ── STYLES ──────────────────────────────────────────────────────────────────
def build_styles():
    base = getSampleStyleSheet()
    def s(name, parent='Normal', **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)
    return {
        'cover_title': s('cover_title','Title', fontSize=32, textColor=WHITE, leading=40,
            fontName='Helvetica-Bold', alignment=TA_LEFT),
        'cover_sub':   s('cover_sub', fontSize=14, textColor=HexColor("#A8C4E0"), leading=20,
            fontName='Helvetica', alignment=TA_LEFT),
        'cover_meta':  s('cover_meta', fontSize=9.5, textColor=HexColor("#7FB3D3"), leading=14,
            fontName='Helvetica', alignment=TA_LEFT),
        'chapter_title': s('chapter_title', fontSize=15, textColor=NAVY, leading=20,
            fontName='Helvetica-Bold', spaceBefore=16, spaceAfter=6),
        'section_title': s('section_title', fontSize=12, textColor=ACCENT_BLUE, leading=17,
            fontName='Helvetica-Bold', spaceBefore=12, spaceAfter=5),
        'subsection_title': s('subsection_title', fontSize=10.5, textColor=INDIGO, leading=15,
            fontName='Helvetica-Bold', spaceBefore=8, spaceAfter=3),
        'body': s('body', fontSize=9, textColor=HexColor("#2C3E50"), leading=14,
            fontName='Helvetica', alignment=TA_JUSTIFY, spaceBefore=2, spaceAfter=2),
        'body_em': s('body_em', fontSize=9, textColor=NAVY, leading=14,
            fontName='Helvetica-Bold', spaceBefore=2, spaceAfter=2),
        'caption': s('caption', fontSize=7.5, textColor=GREY_TEXT, leading=10,
            fontName='Helvetica-Oblique', alignment=TA_CENTER, spaceBefore=2, spaceAfter=5),
        'table_header': s('table_header', fontSize=8, textColor=WHITE, leading=11,
            fontName='Helvetica-Bold', alignment=TA_CENTER),
        'table_cell': s('table_cell', fontSize=7.5, textColor=HexColor("#2C3E50"), leading=11,
            fontName='Helvetica', alignment=TA_LEFT),
        'table_cell_c': s('table_cell_c', fontSize=7.5, textColor=HexColor("#2C3E50"), leading=11,
            fontName='Helvetica', alignment=TA_CENTER),
        'table_cell_b': s('table_cell_b', fontSize=7.5, textColor=HexColor("#1B2B4B"), leading=11,
            fontName='Helvetica-Bold', alignment=TA_LEFT),
        'toc_main': s('toc_main', fontSize=10, textColor=DEEP_NAVY, leading=15,
            fontName='Helvetica-Bold'),
        'toc_sub': s('toc_sub', fontSize=9.5, textColor=NAVY, leading=14,
            fontName='Helvetica'),
        'footer_text': s('footer_text', fontSize=7, textColor=GREY_TEXT, leading=9,
            fontName='Helvetica', alignment=TA_CENTER),
        'callout': s('callout', fontSize=8.5, textColor=NAVY, leading=13,
            fontName='Helvetica-Oblique', alignment=TA_JUSTIFY),
        'step_label': s('step_label', fontSize=8.5, textColor=WHITE, leading=12,
            fontName='Helvetica-Bold', alignment=TA_CENTER),
    }

ST = build_styles()

# ── CUSTOM FLOWABLES ─────────────────────────────────────────────────────────
class ColorRect(Flowable):
    def __init__(self, color, height=4):
        super().__init__(); self.color=color; self.rect_h=height
    def wrap(self,w,h): self._w=w; return w,self.rect_h
    def draw(self):
        self.canv.setFillColor(self.color)
        self.canv.rect(0,0,self._w,self.rect_h,fill=1,stroke=0)

class SectionBanner(Flowable):
    def __init__(self, number, title, subtitle="", color=NAVY):
        super().__init__()
        self.number=number; self.title=title; self.subtitle=subtitle; self.color=color; self.bh=56
    def wrap(self,w,h): self._w=w; return w,self.bh
    def draw(self):
        c=self.canv
        c.setFillColor(self.color); c.roundRect(0,0,self._w,self.bh,6,fill=1,stroke=0)
        c.setFillColor(ACCENT_AMBER); c.rect(0,0,5,self.bh,fill=1,stroke=0)
        c.setFillColor(ACCENT_AMBER); c.circle(34,self.bh/2,17,fill=1,stroke=0)
        c.setFillColor(WHITE); c.setFont('Helvetica-Bold',13); c.drawCentredString(34,self.bh/2-5,str(self.number))
        c.setFillColor(WHITE); c.setFont('Helvetica-Bold',15); c.drawString(60,self.bh/2+5,self.title)
        if self.subtitle:
            c.setFillColor(HexColor("#A8C4E0")); c.setFont('Helvetica',8.5); c.drawString(60,self.bh/2-10,self.subtitle)

class ChapterBanner(Flowable):
    def __init__(self, label, title, color=ACCENT_BLUE):
        super().__init__(); self.label=label; self.title=title; self.color=color; self.bh=40
    def wrap(self,w,h): self._w=w; return w,self.bh
    def draw(self):
        c=self.canv
        c.setFillColor(self.color); c.roundRect(0,0,self._w,self.bh,5,fill=1,stroke=0)
        c.setFillColor(ACCENT_AMBER); c.rect(0,0,4,self.bh,fill=1,stroke=0)
        c.setFillColor(WHITE); c.setFont('Helvetica',7.5); c.drawString(14,self.bh-14,self.label.upper())
        c.setFont('Helvetica-Bold',12); c.drawString(14,10,self.title)

class InsightBox(Flowable):
    """Expert insight / key question box."""
    def __init__(self, label, text, color=ACCENT_BLUE, bg=None):
        super().__init__(); self.label=label; self.text=text; self.color=color
        self.bg=bg or LIGHT_BLUE; self._h=None
    def wrap(self,w,h):
        self._w=w
        chars_per_line = int(w/5.5)
        lines = max(2, len(self.text)//chars_per_line+2)
        self._h = 16 + lines*12 + 10
        return w, self._h
    def draw(self):
        c=self.canv; h=self._h
        c.setFillColor(self.bg); c.roundRect(0,0,self._w,h,5,fill=1,stroke=0)
        c.setFillColor(self.color); c.rect(0,0,4,h,fill=1,stroke=0)
        c.setFillColor(self.color); c.setFont('Helvetica-Bold',8)
        c.drawString(12,h-13,self.label)
        c.setStrokeColor(self.color); c.setLineWidth(0.4); c.line(12,h-17,self._w-8,h-17)
        c.setFillColor(HexColor("#2C3E50")); c.setFont('Helvetica-Oblique',8)
        words=self.text.split(); line=''; y=h-28; lh=12
        for word in words:
            test=(line+' '+word).strip()
            if c.stringWidth(test,'Helvetica-Oblique',8)<self._w-24: line=test
            else:
                if line: c.drawString(12,y,line); y-=lh
                line=word
        if line: c.drawString(12,y,line)

class NextPageTemplate_helper(ActionFlowable):
    def __init__(self, pt): ActionFlowable.__init__(self,('nextPageTemplate',pt))

# ── PAGE DECORATORS ──────────────────────────────────────────────────────────
def cover_page(canv, doc):
    canv.saveState()
    canv.setFillColor(DEEP_NAVY); canv.rect(0,0,W,H,fill=1,stroke=0)
    canv.setFillColor(ACCENT_TEAL); canv.rect(0,H-8,W,8,fill=1,stroke=0)
    canv.setFillColor(ACCENT_AMBER); canv.rect(0,0,6,H,fill=1,stroke=0)
    canv.setFillColor(HexColor("#162035")); canv.circle(W-30,80,145,fill=1,stroke=0)
    canv.setFillColor(HexColor("#1A2A45")); canv.circle(W-20,60,92,fill=1,stroke=0)
    sx,sy=W-100,72
    canv.setFillColor(ACCENT_TEAL); canv.roundRect(sx-42,sy-42,84,84,13,fill=1,stroke=0)
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',22); canv.drawCentredString(sx,sy-1,'ANNEX')
    canv.setFont('Helvetica',10); canv.drawCentredString(sx,sy-17,'A — 5.x')
    canv.setFillColor(INDIGO); canv.rect(0,0,W,30,fill=1,stroke=0)
    canv.setFillColor(GREY_MID); canv.setFont('Helvetica',7.5)
    canv.drawString(20,11,'Academic Guide & Practitioner Toolkit — Expert Edition 2025')
    canv.drawRightString(W-20,11,'Confidential — Professional Use Only')
    canv.restoreState()

def inner_page(canv, doc):
    canv.saveState()
    pn=canv.getPageNumber()
    canv.setFillColor(NAVY); canv.rect(0,H-22,W,22,fill=1,stroke=0)
    canv.setFillColor(ACCENT_AMBER); canv.rect(0,H-22,4,22,fill=1,stroke=0)
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',7)
    canv.drawString(12,H-14,'ISO 27001:2022 — Academic Guide & Practitioner Toolkit')
    canv.setFillColor(HexColor("#A8C4E0")); canv.setFont('Helvetica',7)
    canv.drawRightString(W-12,H-14,'Part 2: Annex A — Organisational Controls (5.1-5.37) & Network Segregation')
    canv.setFillColor(GREY_LIGHT); canv.rect(0,0,W,18,fill=1,stroke=0)
    canv.setFillColor(ACCENT_AMBER); canv.rect(0,0,4,18,fill=1,stroke=0)
    canv.setFillColor(GREY_TEXT); canv.setFont('Helvetica',6.5)
    canv.drawString(12,5.5,'Cybersecurity & Digital Operational Resilience')
    canv.drawRightString(W-12,5.5,f'Page {pn}')
    canv.restoreState()

# ── ROW HELPERS ─────────────────────────────────────────────────────────────
def req_row(ref, title, desc, color):
    row = Table([[
        Paragraph(ref, ParagraphStyle('rr', fontSize=8, fontName='Helvetica-Bold',
                   textColor=WHITE, alignment=TA_CENTER)),
        Paragraph(f'<b>{title}</b><br/>{desc}', ParagraphStyle('rd', fontSize=8,
                   fontName='Helvetica', textColor=HexColor("#2C3E50"), leading=12,
                   alignment=TA_JUSTIFY))
    ]], colWidths=[38, 422])
    row.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(0,0),color),('BACKGROUND',(1,0),(1,0),GREY_BG),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('LEFTPADDING',(0,0),(-1,-1),8),('LINEBELOW',(0,0),(-1,-1),0.5,WHITE),
    ]))
    return row

def kv_row(key, val, kcolor=ACCENT_BLUE, kwidth=140):
    row = Table([[
        Paragraph(key, ParagraphStyle('kk', fontSize=8, fontName='Helvetica-Bold', textColor=kcolor)),
        Paragraph(val, ST['body'])
    ]], colWidths=[kwidth, 460-kwidth])
    row.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LINEBELOW',(0,0),(-1,-1),0.3,GREY_LIGHT),
        ('LEFTPADDING',(1,0),(1,0),10),
    ]))
    return row

def sector_row(label, color, text):
    row = Table([[
        Paragraph(label, ParagraphStyle('sl', fontSize=8, fontName='Helvetica-Bold',
                   textColor=WHITE, alignment=TA_CENTER)),
        Paragraph(text, ParagraphStyle('sb', fontSize=7.5, fontName='Helvetica',
                   textColor=HexColor("#2C3E50"), leading=11.5, alignment=TA_JUSTIFY))
    ]], colWidths=[82, 378])
    row.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(0,0),color),('BACKGROUND',(1,0),(1,0),GREY_BG),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('LEFTPADDING',(0,0),(-1,-1),8),('LINEBELOW',(0,0),(-1,-1),0.5,WHITE),
    ]))
    return row

def steps_table(rows, colw=(66,46,96,252), color=ACCENT_TEAL, header=("STEP","TIME","TEAM","HOW TO EXECUTE")):
    data=[[Paragraph(header[0],ST['table_header']),Paragraph(header[1],ST['table_header']),
           Paragraph(header[2],ST['table_header']),Paragraph(header[3],ST['table_header'])]]
    for step,dur,team,how in rows:
        data.append([Paragraph(step,ST['step_label']),Paragraph(dur,ST['table_cell_c']),
                      Paragraph(team,ST['table_cell']),Paragraph(how,ST['table_cell'])])
    t=Table(data,colWidths=list(colw))
    style=[
        ('BACKGROUND',(0,0),(-1,0),color),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]
    for i in range(1,len(data)):
        style.append(('BACKGROUND',(0,i),(0,i),color))
        if i%2==0: style.append(('BACKGROUND',(1,i),(-1,i),GREY_BG))
    t.setStyle(TableStyle(style))
    return t

def tools_kpi_table(rows, colw=(85,150,115,110), color=NAVY,
                     header=("CONTROL","TECHNOLOGY / TOOLS","GOVERNANCE LEVER","KPI")):
    data=[[Paragraph(h,ST['table_header']) for h in header]]
    for r in rows:
        data.append([Paragraph(r[0],ST['table_cell_b']),Paragraph(r[1],ST['table_cell']),
                      Paragraph(r[2],ST['table_cell']),Paragraph(r[3],ST['table_cell'])])
    t=Table(data,colWidths=list(colw))
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),color),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    return t

def soa_row(ref,title):
    return [Paragraph(ref,ParagraphStyle('sr',fontSize=7.5,fontName='Helvetica-Bold',
                       textColor=ACCENT_BLUE,alignment=TA_CENTER)),
            Paragraph(title,ParagraphStyle('si',fontSize=7.5,fontName='Helvetica',
                       textColor=HexColor("#2C3E50"),leading=10)),
            Paragraph("[ ] Included&nbsp;&nbsp;&nbsp;[ ] Excluded",ParagraphStyle('sc',fontSize=7,
                       fontName='Helvetica',textColor=GREY_TEXT,alignment=TA_CENTER)),
            Paragraph("Justification / evidence ref:",ParagraphStyle('sj',fontSize=7,
                       fontName='Helvetica-Oblique',textColor=GREY_TEXT,leading=10))]

# ── MAIN BUILD ───────────────────────────────────────────────────────────────
def build_pdf(output_path):
    doc = BaseDocTemplate(
        output_path, pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN+10, bottomMargin=MARGIN,
        title="ISO 27001:2022 — Academic Guide & Practitioner Toolkit Part 2",
        author="Senior Cybersecurity & Digital Operational Resilience Expert",
    )
    cover_frame = Frame(0,0,W,H,id='cover')
    inner_frame = Frame(MARGIN,MARGIN+5,W-2*MARGIN,H-2*MARGIN-10,id='inner',showBoundary=0)
    doc.addPageTemplates([
        PageTemplate(id='cover',frames=[cover_frame],onPage=cover_page),
        PageTemplate(id='inner',frames=[inner_frame],onPage=inner_page),
    ])
    story=[]

    # ══════════════════════════════════════════════════════════════════
    # COVER
    # ══════════════════════════════════════════════════════════════════
    story.append(Spacer(1,75))
    story.append(Paragraph("ISO 27001:2022", ST['cover_title']))
    story.append(Spacer(1,5))
    story.append(Paragraph("Annex A Deep Dive —<br/>Organisational Controls", ST['cover_sub']))
    story.append(Spacer(1,18))
    divider=Table([['']],colWidths=[130])
    divider.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),1.5,ACCENT_AMBER)]))
    story.append(divider)
    story.append(Spacer(1,18))
    story.append(Paragraph("Part 2 — Controls 5.1 to 5.37 (37 Organisational Controls) + A.8.22 Network Segregation", ST['cover_meta']))
    story.append(Spacer(1,8))
    story.append(Paragraph("Governance · Threat Intelligence & IR · Asset Lifecycle · IAM · Supply Chain · Continuity & Privacy", ST['cover_meta']))
    story.append(Spacer(1,28))
    sectors=[("Energy",ACCENT_AMBER),("Industry",ACCENT_BLUE),("Tech",ACCENT_TEAL),("Healthcare",ACCENT_RED),("Finance",INDIGO)]
    sec_table=Table([[Paragraph(f"  {s}  ", ParagraphStyle('st',fontSize=7.5,textColor=WHITE,
                      fontName='Helvetica-Bold',alignment=TA_CENTER)) for s,_ in sectors]],colWidths=[72]*5)
    sec_table.setStyle(TableStyle(
        [('BACKGROUND',(i,0),(i,0),c) for i,(s,c) in enumerate(sectors)]+
        [('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]
    ))
    story.append(sec_table)
    story.append(Spacer(1,38))
    story.append(Paragraph("Edition 2025 · Based on 100+ ISO 27001 Implementation Missions · Senior Partner Perspective", ST['cover_meta']))
    story.append(PageBreak())
    story.append(NextPageTemplate_helper('inner'))

    # ══════════════════════════════════════════════════════════════════
    # TABLE OF CONTENTS
    # ══════════════════════════════════════════════════════════════════
    story.append(Paragraph("Table of Contents", ST['chapter_title']))
    story.append(ColorRect(ACCENT_AMBER, height=3)); story.append(Spacer(1,14))
    toc=[
        ("I.","RECAP — ANNEX A 2022 STRUCTURE","",True),
        ("II.","CHAPTER 1 — SECURITY GOVERNANCE","Controls 5.1-5.4, 5.35-5.37",True),
        ("III.","CHAPTER 2 — THREAT INTEL & INCIDENT RESPONSE","Controls 5.5-5.7, 5.23-5.28",True),
        ("IV.","CHAPTER 3 — ASSET LIFECYCLE & INFO HANDLING","Controls 5.8-5.14, 5.33",True),
        ("V.","CHAPTER 4 — ACCESS, IDENTITY & AUTHENTICATION","Controls 5.15-5.18",True),
        ("VI.","CHAPTER 5 — SUPPLIER & ICT SUPPLY CHAIN","Controls 5.19-5.22",True),
        ("VII.","CHAPTER 6 — CONTINUITY, LEGAL & PRIVACY","Controls 5.29-5.32, 5.34",True),
        ("VIII.","BONUS — A.8.22 NETWORK SEGREGATION","Cross-cutting technological control",True),
        ("IX.","SoA WORKSHEET — THEME 1 (37 CONTROLS)","Ready-to-fill Statement of Applicability",True),
    ]
    for num,title,sub,bold in toc:
        sty=ST['toc_main'] if bold else ST['toc_sub']
        sub_p=Paragraph(f"<i>{sub}</i>", ParagraphStyle('ts',fontSize=7.5,textColor=GREY_TEXT,
                        fontName='Helvetica-Oblique')) if sub else Paragraph("",sty)
        row=Table([[Paragraph(f"<b>{num}</b>" if bold else num,sty),
                    Paragraph(f"<b>{title}</b>" if bold else title,sty),sub_p]],
                  colWidths=[28,265,167])
        row.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
            ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
            ('LINEBELOW',(0,0),(-1,-1),0.3,GREY_LIGHT)]))
        story.append(row)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 0 — RECAP ANNEX A 2022
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("I","RECAP — ANNEX A 2022 STRUCTURE",
        "Where Theme 1 (Organisational Controls) fits in the 93-control framework",DEEP_NAVY))
    story.append(Spacer(1,14))
    story.append(Paragraph(
        "Annex A of ISO/IEC 27001:2022 groups <b>93 controls into 4 themes</b>. "
        "This Part 2 covers <b>Theme 1 — Organisational Controls (37 controls, A.5.1 to A.5.37)</b>, "
        "the governance and process backbone that every other control depends on, plus "
        "<b>A.8.22 Network Segregation</b> as a cross-cutting bonus because it is referenced "
        "throughout the supplier, cloud and continuity discussions below.", ST['body']))
    story.append(Spacer(1,8))
    recap_data=[
        [Paragraph("THEME",ST['table_header']),Paragraph("REF",ST['table_header']),
         Paragraph("COUNT",ST['table_header']),Paragraph("COVERAGE",ST['table_header'])],
        [Paragraph("1 — Organisational",ST['table_cell_b']),Paragraph("5.1-5.37",ST['table_cell_c']),
         Paragraph("37",ST['table_cell_c']),
         Paragraph("<b>THIS DOCUMENT.</b> Governance, threat intel & IR, asset lifecycle, IAM, supplier/supply chain, continuity, legal & privacy.",ST['table_cell'])],
        [Paragraph("2 — People",ST['table_cell_b']),Paragraph("6.1-6.8",ST['table_cell_c']),
         Paragraph("8",ST['table_cell_c']),
         Paragraph("Screening, terms of employment, awareness, disciplinary process, remote working — covered in Part 3.",ST['table_cell'])],
        [Paragraph("3 — Physical",ST['table_cell_b']),Paragraph("7.1-7.14",ST['table_cell_c']),
         Paragraph("14",ST['table_cell_c']),
         Paragraph("Perimeter security, equipment, clear desk/screen, cabling — covered in Part 3.",ST['table_cell'])],
        [Paragraph("4 — Technological",ST['table_cell_b']),Paragraph("8.1-8.34",ST['table_cell_c']),
         Paragraph("34",ST['table_cell_c']),
         Paragraph("IAM tech, malware, vulnerability mgmt, logging, crypto, secure coding — covered in Part 4. "
                   "A.8.22 (Network Segregation) is treated here as a bonus chapter.",ST['table_cell'])],
    ]
    recap_t=Table(recap_data,colWidths=[100,55,55,250])
    recap_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[LIGHT_TEAL,WHITE,WHITE,WHITE]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(recap_t)
    story.append(Paragraph("Table P2.1 — Annex A 2022 themes and Part 2 scope",ST['caption']))
    story.append(Spacer(1,8))
    story.append(InsightBox("How to Use This Toolkit",
        "For each control: (1) a requirement table explaining what the auditor expects, "
        "(2) an implementation roadmap with durations and team ownership, "
        "(3) sector-specific divergences drawn from 100+ missions across Energy, Industry, Tech, Healthcare and Finance, "
        "(4) a tools/governance/KPI table to operationalise the control, "
        "and (5) a ready-to-fill Statement of Applicability (SoA) line at the end of the document.",
        ACCENT_TEAL,LIGHT_TEAL))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 1 — SECURITY GOVERNANCE (5.1-5.4, 5.35-5.37)
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("II","CHAPTER 1 — SECURITY GOVERNANCE",
        "Policy architecture, roles, segregation of duties, oversight (5.1-5.4, 5.35-5.37)",ACCENT_BLUE))
    story.append(Spacer(1,10))
    story.append(Paragraph("1.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.1","Policies for information security",
         "Define and approve a top-level information security policy plus a set of topic-specific policies "
         "(access control, cryptography, remote working, etc.). Communicate to relevant personnel and "
         "interested parties, and review at planned intervals or upon significant change."),
        ("5.2","Information security roles and responsibilities",
         "Define and allocate IS roles and responsibilities according to organisational needs. "
         "Document who owns what (policy owner, asset owners, process owners, control owners)."),
        ("5.3","Segregation of duties",
         "Separate conflicting duties and areas of responsibility to reduce the risk of fraud, error, "
         "or bypass of controls — e.g. requesting, approving and implementing access changes must not "
         "rest with the same individual."),
        ("5.4","Management responsibilities",
         "Management must require all personnel to apply information security in accordance with the "
         "established policy and topic-specific policies — embedding security into job descriptions, "
         "objectives and performance evaluation."),
        ("5.35","Independent review of information security",
         "The organisation's approach to managing information security and its implementation "
         "(objectives, controls, policies, processes) must be reviewed independently — internal audit "
         "function or external party with no operational stake — at planned intervals or on major change."),
        ("5.36","Compliance with policies, rules and standards for information security",
         "Management must regularly review compliance with the IS policy, topic-specific policies, "
         "rules and standards — distinct from independent review, this is a continuous management-led check."),
        ("5.37","Documented operating procedures",
         "Operating procedures for information-processing facilities and IS-relevant activities must be "
         "documented, kept current, and made available to the personnel who need them."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_BLUE))
    story.append(Spacer(1,10))

    story.append(Paragraph("1.2  Building the Governance Framework — Step by Step",ST['section_title']))
    story.append(Paragraph(
        "Governance is the chapter most often <b>under-formalised</b> in organisations that already "
        "'do security' informally. The goal is to make accountability explicit and auditable without "
        "creating a bureaucratic layer that nobody reads.", ST['body']))
    story.append(Spacer(1,6))
    story.append(steps_table([
        ("Step 1\nPolicy\nArchitecture","2-3 weeks","CISO + Legal",
         "Design a 2-tier policy architecture: (1) one master Information Security Policy "
         "(2 pages, board-signed) and (2) 10-15 topic-specific policies (access control, cryptography, "
         "acceptable use, remote working, supplier security, BYOD, incident management...). "
         "Define drafting → SME review → top management approval workflow. "
         "Output: Policy hierarchy diagram + approval matrix."),
        ("Step 2\nRoles &\nRACI (5.2)","2 weeks","CISO + HR",
         "Formalise the CISO appointment (mandate, reporting line, authority). Assign asset owners "
         "(business side, not IT) and process owners. Build a RACI matrix covering all ISMS activities. "
         "Update job descriptions for security-relevant roles. "
         "Output: Signed CISO mandate + RACI matrix."),
        ("Step 3\nSoD\n(5.3)","1-2 weeks","CISO + Internal Audit",
         "Map conflicting duty pairs: access request vs approval vs provisioning; change request vs "
         "approval vs deployment; payment initiation vs validation. In small teams where full SoD is "
         "impossible, define compensating controls (peer review, enhanced logging, periodic manager review). "
         "Output: SoD matrix with identified conflicts and compensating controls."),
        ("Step 4\nMgmt Duties\n(5.4)","Ongoing","HR + Line Managers",
         "Embed IS responsibilities into onboarding packs, job descriptions and annual performance "
         "objectives for managers. Require managers to confirm their team's compliance during "
         "management review cycles. Output: Updated HR templates + manager attestations."),
        ("Step 5\nSOPs\n(5.37)","4-8 weeks","All process owners",
         "Document operating procedures for IS-relevant activities (backup, access provisioning, "
         "patching, incident handling, change management). Store in a version-controlled repository "
         "(Confluence/SharePoint/Git) linked to the ISMS document register. Output: SOP library."),
        ("Step 6\nReview &\nCompliance\n(5.35/5.36)","Ongoing\n(annual + quarterly)","Internal Audit + CISO",
         "Establish an annual independent review (internal audit or external party) of the ISMS as a whole, "
         "and a quarterly management-led compliance check against policies and standards. "
         "Output: Independent review report + quarterly compliance dashboard."),
    ],color=ACCENT_BLUE))
    story.append(Paragraph("Table P2.2 — Governance framework: 6-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("1.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "Governance is often <b>dual-hat IT/OT</b>: a single CISO with delegated OT security leads per site. "
         "SoD is critical between OT engineers (who can change setpoints) and IT security (who manages "
         "monitoring) — never the same person. Policies are split into IT policies and OT/ICS policies "
         "aligned with IEC 62443 zones."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "Governance integrates <b>export control accountability</b> (ITAR/EAR officer) alongside the CISO. "
         "SoD separates R&amp;D/engineering access from production systems. Independent review (5.35) often "
         "combines ISO 27001 internal audit with DGA/defence security audits in the same cycle."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Policies are frequently <b>'policy-as-code'</b>, version-controlled in Git, with automated "
         "compliance checks (Vanta, Drata) replacing manual quarterly reviews (5.36). "
         "CISO may report to CTO/CPO rather than CEO — auditors will probe whether this preserves "
         "sufficient independence and authority."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "Governance must include a <b>clinical safety/medical officer</b> alongside the CISO, since "
         "security decisions can impact patient care. SoD separates clinical IT (EHR access) from "
         "administrative IT. Independent review often combines ISO 27001 audit with HDS audit."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "Governance is mapped directly onto the <b>Three Lines of Defence</b> and RCSA framework. "
         "Independent review (5.35) includes both internal audit AND periodic ACPR/ECB supervisory "
         "inspections. SoD is heavily regulated — e.g. trading vs settlement, payment initiation vs validation."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("1.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.1 Policy mgmt","Confluence/SharePoint, dedicated policy mgmt tools (PolicyTech, ConvergePoint)",
         "Annual CEO/board sign-off; policy review committee","% policies reviewed within defined cycle"),
        ("5.2 Roles & RACI","HR/ITSM role mapping; RACI matrix in GRC platform",
         "CISO reporting line directly to ExCo/Board","% security roles with documented accountability"),
        ("5.3 SoD","IAM/ERP SoD analysis tools (SAP GRC, SailPoint)",
         "Quarterly SoD conflict review by Risk Committee","# unresolved SoD conflicts open >30 days"),
        ("5.35/5.36 Review","GRC compliance dashboards (OneTrust, Vanta, Drata)",
         "Internal audit programme + management review cadence","# independent reviews/year; compliance score %"),
        ("5.37 Procedures","Document management with version control (Confluence, Git)",
         "Owner-based review cadence per document criticality","% SOPs reviewed within last 12 months"),
    ]))
    story.append(Paragraph("Table P2.3 — Chapter 1: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === CHAPTER2_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 2 — THREAT INTEL, ENGAGEMENT & INCIDENT RESPONSE
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("III","CHAPTER 2 — THREAT INTEL & INCIDENT RESPONSE",
        "Contacts, intelligence, cloud security and the full IR lifecycle (5.5-5.7, 5.23-5.28)",ACCENT_TEAL))
    story.append(Spacer(1,10))
    story.append(InsightBox("Why This Chapter Matters",
        "An incident response plan that has never been tested is a hope, not a plan. "
        "This chapter turns 9 Annex A controls into a single operational capability: detect, "
        "decide, respond, learn, and preserve evidence — on-premises or in the cloud.",
        ACCENT_TEAL,LIGHT_TEAL))
    story.append(Spacer(1,8))

    story.append(Paragraph("2.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.5","Contact with authorities",
         "Establish and maintain contact with relevant authorities (law enforcement, regulators, "
         "national CERTs, data protection authorities). Document escalation procedures and keep "
         "contact details current — critical for GDPR 72h / DORA 4h-24h-72h notification timelines."),
        ("5.6","Contact with special interest groups",
         "Establish and maintain membership in security forums, ISACs and professional associations "
         "to receive threat information, best practices and support during incidents (e.g. FS-ISAC, "
         "sector CERTs, vendor security communities)."),
        ("5.7","Threat intelligence",
         "Collect and analyse information about threats to produce actionable intelligence at "
         "strategic, operational and tactical levels — feeding risk assessment, detection rules "
         "and leadership briefings."),
        ("5.23","Information security for use of cloud services",
         "Define and implement processes for acquisition, use, management and exit from cloud "
         "services in line with the organisation's IS requirements — including a documented "
         "shared-responsibility understanding per provider and service model."),
        ("5.24","Information security incident management planning and preparation",
         "Plan and prepare for incidents by defining roles, responsibilities, procedures and "
         "communication plans for different incident types, covering both on-premises and "
         "cloud scenarios."),
        ("5.25","Assessment and decision on information security events",
         "Assess security events and decide whether they should be classified as incidents, "
         "using agreed criteria — distinguishing benign anomalies from genuine threats to "
         "avoid alert fatigue."),
        ("5.26","Response to information security incidents",
         "Respond to incidents according to documented procedures — detection, containment, "
         "eradication, recovery and stakeholder communication, internal and external."),
        ("5.27","Learning from information security incidents",
         "Use knowledge gained from incidents to strengthen and improve controls — feeding "
         "directly into Clause 10 corrective action and risk register updates."),
        ("5.28","Collection of evidence",
         "Define and apply procedures for the identification, collection, acquisition and "
         "preservation of evidence related to security events, ensuring chain of custody for "
         "legal/regulatory use."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_TEAL))
    story.append(Spacer(1,10))

    story.append(Paragraph("2.2  Building IR Readiness — Step by Step",ST['section_title']))
    story.append(steps_table([
        ("Step 1\nContact\nFrameworks","2-3 weeks","CISO + Legal",
         "Build a living register of authority contacts (CNIL/data protection authority, ANSSI/national CERT, "
         "law enforcement, sector regulator) per Control 5.5, and a membership plan for relevant ISACs/CERTs "
         "per Control 5.6 (FS-ISAC for finance, sector CERTs for energy/health). "
         "Test escalation paths annually. Output: Contact register + escalation runbook."),
        ("Step 2\nThreat Intelligence\nProgramme","Ongoing\n(setup 3-4wk)","CISO + Security Engineers",
         "Define intelligence requirements per asset criticality. Subscribe to feeds (ANSSI/CERT-FR, ENISA, "
         "CISA, sector ISACs, commercial feeds). Integrate MITRE ATT&amp;CK for threat-informed detection "
         "and risk assessment. Disseminate strategic briefs to leadership, tactical IOCs to SOC. "
         "Output: TI requirements doc + feed integration into SIEM."),
        ("Step 3\nCloud Security\n(5.23)","3-4 weeks","Cloud Security + CISO",
         "For each cloud provider/service model (IaaS/PaaS/SaaS), document the shared-responsibility "
         "matrix. Deploy CSPM to detect misconfigurations. Define exit/portability requirements "
         "before contracting. Output: Cloud security policy + per-provider responsibility matrix."),
        ("Step 4\nIR Plan &\nPlaybooks (5.24)","4-6 weeks","CISO + SOC + Legal",
         "Build an incident management plan covering roles, RACI, communication templates (internal/"
         "regulator/customer), and per-incident-type playbooks (ransomware, data breach, DDoS, "
         "insider threat, cloud account compromise). Conduct a tabletop exercise. "
         "Output: IR plan + playbooks + tabletop report."),
        ("Step 5\nTriage &\nClassification (5.25)","2 weeks","SOC L1/L2",
         "Define severity criteria (P1-P4) and escalation thresholds. Use SIEM correlation to "
         "reduce false positives. Train SOC analysts on classification criteria. "
         "Output: Event classification matrix + escalation SLA."),
        ("Step 6\nResponse,\nForensics & Lessons\n(5.26-5.28)","Ongoing","SOC + CISO + Legal",
         "Execute containment/eradication/recovery per playbook. Apply forensic readiness "
         "procedures (imaging, log preservation, chain of custody) per 5.28. Conduct post-incident "
         "review within 2 weeks (5.27), feeding the corrective action register and risk register. "
         "Output: Incident reports + lessons-learned register."),
    ],color=ACCENT_TEAL))
    story.append(Paragraph("Table P2.4 — IR readiness: 6-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("2.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "Authority contacts include <b>ANSSI</b> (NIS2 essential entity reporting) and sector CERTs. "
         "Threat intelligence prioritises nation-state/ICS-specific actors (e.g. groups targeting SCADA). "
         "Incident response on OT must coordinate with safety teams — never isolate a system without "
         "assessing physical safety impact. Forensics on ICS requires specialised, non-intrusive tooling."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "Threat intelligence focuses on IP-theft APT groups (APT28, APT41) and supply-chain campaigns "
         "(SolarWinds, 3CX-style). Evidence collection (5.28) must preserve chain of custody for "
         "export-controlled data, often requiring coordination with DGA for defence programmes."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Continuous threat hunting and bug bounty programmes feed 5.7. Cloud-native forensics "
         "(volume snapshots, immutable logs) replace traditional disk imaging for 5.28. "
         "Public incident post-mortems are common practice for 5.27, supporting transparency commitments."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "Mandatory incident notification to <b>CERT Santé/ANSSI</b> and ARS. IR plans must include "
         "'keep clinical systems running' constraints — containment actions are assessed for "
         "patient-safety impact before execution. Ransomware tabletop exercises are now standard "
         "(post CHU Rouen/Villefranche)."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "DORA mandates strict incident classification and reporting timelines (initial notification "
         "within 4h of classification, intermediate within 24h, final within 1 month). "
         "Threat-led penetration testing (TIBER-EU/TLPT) validates 5.24-5.26 readiness annually. "
         "FS-ISAC membership supports 5.6."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("2.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.5/5.6 Contacts","Incident platform contact registry (TheHive, ServiceNow SecOps)",
         "Annual contact list test & validation","% contacts validated within 12 months"),
        ("5.7 Threat Intel","MISP, Recorded Future, ANSSI/CERT-FR & sector feeds",
         "CTI analyst or managed CTI service; monthly briefing to CISO","# relevant IOCs integrated into SIEM per month"),
        ("5.23 Cloud Security","CSPM (Wiz, Prisma Cloud, Microsoft Defender for Cloud)",
         "Cloud security policy + per-CSP responsibility matrix reviewed annually","% cloud assets with no critical misconfiguration"),
        ("5.24-5.26 IR","SOAR (Cortex XSOAR, TheHive), EDR (CrowdStrike, SentinelOne)",
         "IR plan approved by CISO, tested via tabletop quarterly","MTTD / MTTR (target <4h / <1h critical)"),
        ("5.27 Lessons learned","Corrective action tracker (Jira, GRC platform)",
         "Post-incident review mandatory within 2 weeks","% incidents with completed RCA"),
        ("5.28 Evidence","Velociraptor, forensic imaging, tamper-evident storage",
         "Forensic readiness procedure linked to legal counsel","% incidents with preserved chain of custody"),
    ]))
    story.append(Paragraph("Table P2.5 — Chapter 2: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === CHAPTER3_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 3 — ASSET LIFECYCLE & INFORMATION HANDLING
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("IV","CHAPTER 3 — ASSET LIFECYCLE & INFO HANDLING",
        "From project inception to disposal: assets, classification, transfer, records (5.8-5.14, 5.33)",ACCENT_AMBER))
    story.append(Spacer(1,10))

    story.append(Paragraph("3.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.8","Information security in project management",
         "Integrate information security into project management — risk assessment, security "
         "requirements and checkpoints embedded from initiation through closure, regardless of "
         "project type (software, infrastructure, organisational change)."),
        ("5.9","Inventory of information and other associated assets",
         "Develop and maintain an inventory of information and associated assets (hardware, software, "
         "services, people, intangibles) including assigned owners — the foundation of risk assessment."),
        ("5.10","Acceptable use of information and other associated assets",
         "Identify, document and implement rules for the acceptable use of information and assets, "
         "communicated to all relevant personnel and third parties."),
        ("5.11","Return of assets",
         "Personnel and other interested parties must return all organisational assets in their "
         "possession upon change or termination of employment, contract or agreement."),
        ("5.12","Classification of information",
         "Classify information according to confidentiality, integrity, availability and relevant "
         "interested-party requirements, based on legal, business and risk criteria."),
        ("5.13","Labelling of information",
         "Develop and implement procedures for information labelling consistent with the classification "
         "scheme, covering physical and digital information."),
        ("5.14","Information transfer",
         "Establish transfer rules, procedures or agreements for information transferred internally "
         "and with external parties — covering electronic, physical and verbal transfer."),
        ("5.33","Protection of records",
         "Protect records from loss, destruction, falsification, unauthorised access and release, "
         "in accordance with legal, regulatory, contractual and business requirements."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_AMBER))
    story.append(Spacer(1,10))

    story.append(Paragraph("3.2  The Asset & Information Lifecycle — Step by Step",ST['section_title']))
    story.append(Paragraph(
        "Think of every information asset as having a <b>lifecycle</b>: created or acquired, classified "
        "and labelled, used and transferred under acceptable-use rules, and eventually returned, "
        "archived or destroyed. Embedding controls at each stage — rather than as a one-off audit "
        "exercise — is what auditors look for.", ST['body']))
    story.append(Spacer(1,6))
    story.append(steps_table([
        ("Step 1\nSecurity by\nDesign (5.8)","Ongoing\nper project","PM Office + CISO",
         "Add a security checkpoint to each project-management stage gate (initiation, design, "
         "build, go-live). Use lightweight threat modelling (Microsoft TMT, STRIDE) for new systems. "
         "Output: Project security checklist embedded in PM templates."),
        ("Step 2\nAsset Inventory\n(5.9)","2-4 weeks\ninitial","Asset Owners + CISO",
         "Build/refresh the asset register: hardware, software, cloud resources, data stores, "
         "services, key third parties. Use automated discovery (CMDB, cloud asset inventory) plus "
         "manual validation for intangibles (IP, contracts). Assign a named owner per asset. "
         "Output: Asset register with owners."),
        ("Step 3\nClassify &\nLabel (5.12/5.13)","2-3 weeks\n+ ongoing","CISO + Data Owners",
         "Define 3-4 classification levels (e.g. Public, Internal, Confidential, Restricted). "
         "Map labelling rules per level (digital tags, headers/footers, watermarks, DLP policies). "
         "Train staff on applying labels at creation. Output: Classification & labelling policy "
         "+ DLP rule set."),
        ("Step 4\nAUP &\nTransfer (5.10/5.14)","1-2 weeks","CISO + Legal + HR",
         "Publish an Acceptable Use Policy covering devices, cloud storage, personal email, social "
         "media and remote work. Define approved transfer channels (encrypted email, SFTP, secure "
         "collaboration tools) and prohibit shadow-IT alternatives. "
         "Output: AUP + approved transfer channel list."),
        ("Step 5\nReturn of Assets &\nRecords (5.11/5.33)","Ongoing\n(per leaver)","HR + IT + CISO",
         "Integrate a mandatory asset-return checklist into offboarding (badges, laptops, tokens, "
         "data wipe confirmation). Define record retention schedules per data type and legal "
         "requirement, with secure storage and certified destruction at end of life. "
         "Output: Offboarding checklist + records retention schedule."),
    ],color=ACCENT_AMBER))
    story.append(Paragraph("Table P2.6 — Asset & information lifecycle: 5-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("3.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "OT asset inventories (engineering asset registers, often in dedicated OT-CMDB) are kept "
         "<b>separate from IT inventories</b> due to different lifecycles (10-30 years) and discovery "
         "methods (passive network monitoring rather than active scanning). Classification includes "
         "a 'safety-critical' tag that triggers additional change-control requirements."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "Classification schemes add an <b>export-control dimension</b> (ITAR/EAR-controlled), "
         "with CAD files and R&amp;D data under digital rights management and watermarking. "
         "Asset return is critical for contractors with access to controlled technical data."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Asset inventory is largely automated via cloud-native discovery (AWS Config, Azure "
         "Resource Graph, GCP Asset Inventory) feeding a data catalogue (Collibra, Atlan). "
         "Classification and labelling are enforced programmatically via tags that drive DLP and "
         "IAM policies — manual labelling is the exception."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "Classification includes a dedicated 'health data' tier mapped to HDS hosting requirements. "
         "Records protection (5.33) often mandates retention periods of 10-20 years for medical "
         "records under national health law — far longer than typical corporate records."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "Records retention (5.33) is driven by regulatory minimums (e.g. 5-10 years for "
         "transaction records under AML/KYC rules). Classification includes 'Material Non-Public "
         "Information' (MNPI) handling rules with strict information-barrier (Chinese wall) "
         "enforcement between business lines."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("3.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.8 Project security","Threat modelling tools (Microsoft TMT), security gates in Jira/Azure DevOps",
         "Security sign-off required at each project gate","% projects with completed security review"),
        ("5.9 Asset inventory","CMDB (ServiceNow), cloud asset discovery (Wiz, AWS Config, Azure Resource Graph)",
         "Named asset owner mandatory per asset","% assets with an identified owner"),
        ("5.10/5.11 AUP & return","MDM/UEM (Intune, Jamf), offboarding workflow (HRIS + ITSM)",
         "AUP signed at onboarding; joint HR-IT-Security offboarding sign-off","% assets returned within 24h of departure"),
        ("5.12/5.13 Classification & labelling","Microsoft Purview/AIP, DLP labelling, data catalogue (Collibra)",
         "Classification policy + mandatory training","% sensitive data correctly labelled (sampled audit)"),
        ("5.14 Information transfer","Encrypted email/SFTP, secure collaboration platforms, DLP",
         "Data transfer policy with approved-channel list","% transfers via approved channels (DLP-detected exceptions)"),
        ("5.33 Records","Records management system, encrypted archive, certified destruction service",
         "Retention schedule per legal/regulatory matrix, owner per record type","% records within retention compliance (audit sample)"),
    ]))
    story.append(Paragraph("Table P2.7 — Chapter 3: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === CHAPTER4_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 4 — ACCESS CONTROL, IDENTITY & AUTHENTICATION
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("V","CHAPTER 4 — ACCESS, IDENTITY & AUTHENTICATION",
        "Least privilege, identity lifecycle, credentials and access governance (5.15-5.18)",PURPLE))
    story.append(Spacer(1,10))
    story.append(InsightBox("Auditor's Favourite Question",
        "'Show me the access review for this system, and show me that the leaver from three months "
        "ago has been fully deprovisioned.' If you cannot answer both in under 5 minutes, "
        "this chapter is your priority.",PURPLE,LIGHT_PURPLE))
    story.append(Spacer(1,8))

    story.append(Paragraph("4.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.15","Access control",
         "Establish and implement rules to control physical and logical access to information and "
         "other associated assets, based on business and security requirements — the policy layer "
         "for least privilege."),
        ("5.16","Identity management",
         "Manage the full lifecycle of identities to ensure unique identification of individuals "
         "and systems, and appropriate assignment of access rights — onboarding, role change, "
         "offboarding."),
        ("5.17","Authentication information",
         "Allocation and management of authentication information (passwords, tokens, biometrics, "
         "certificates) must be controlled by a managed process, including guidance on proper "
         "handling by users."),
        ("5.18","Access rights",
         "Access rights to information and other assets must be provisioned, reviewed, modified "
         "and removed in accordance with the access control policy — including periodic "
         "access reviews and segregation of duties."),
    ]:
        story.append(req_row(ref,title,desc,PURPLE))
    story.append(Spacer(1,10))

    story.append(Paragraph("4.2  Building IAM Maturity — Step by Step",ST['section_title']))
    story.append(steps_table([
        ("Step 1\nAccess Control\nPolicy (5.15)","1-2 weeks","CISO + IT Architecture",
         "Document the access control policy: principle of least privilege, RBAC as the default "
         "model (ABAC for high-sensitivity/multi-tenant contexts), approval workflow for exceptions "
         "and emergency access. Output: Access control policy."),
        ("Step 2\nIdentity Lifecycle\n(5.16)","3-6 weeks","IT Ops + HR + CISO",
         "Implement a joiner-mover-leaver (JML) process integrated with HR systems. Deploy SSO/"
         "federation (SAML, OpenID Connect) for internal and partner access. Define SLAs: "
         "provisioning <48h, role-change update <24h, deprovisioning <1h for high-risk leavers. "
         "Output: JML procedure + SSO rollout."),
        ("Step 3\nAuth\nHardening (5.17)","2-4 weeks","Security Engineering",
         "Roll out MFA on all remote and privileged access (non-negotiable baseline). Migrate "
         "password storage to salted, strong hashing. Deploy a password manager / secrets vault "
         "(HashiCorp Vault, 1Password) for service accounts and end users. "
         "Output: MFA coverage report + secrets management deployment."),
        ("Step 4\nAccess Rights\nGov. (5.18)","2 weeks\n+ ongoing","Managers + CISO + Internal Audit",
         "Implement formal access request/approval workflow with audit trail. Launch quarterly "
         "User Access Reviews (UAR) for privileged and sensitive-system access, annual for "
         "standard access. Enforce SoD (link to Control 5.3). "
         "Output: UAR campaign schedule + access request workflow."),
        ("Step 5\nMonitoring &\nImprovement","Ongoing","SOC + IAM Team",
         "Feed access logs into SIEM with alerting on anomalous patterns (impossible travel, "
         "off-hours privileged access, repeated failed logins). Automate deprovisioning triggers "
         "from HR offboarding events. Output: SIEM alert rules + automated deprovisioning workflow."),
    ],color=PURPLE))
    story.append(Paragraph("Table P2.8 — IAM maturity: 5-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("4.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "IT and OT use <b>separate IAM domains</b> — OT equipment frequently cannot support modern "
         "MFA, so compensating controls (network isolation, jump hosts with MFA, physical access "
         "controls to control rooms) are used instead. Access to SCADA/HMI is tightly logged "
         "and reviewed monthly, not quarterly."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "Access to R&amp;D/engineering systems is often <b>time-boxed to project duration</b> and "
         "tied to export-control clearance levels. Periodic reviews (5.18) are aligned to "
         "project milestones rather than purely calendar-based."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Cloud IAM (Entra ID, Okta, AWS IAM) with <b>Just-In-Time (JIT) privileged access</b> "
         "(time-limited elevation) is standard. ABAC enforces multi-tenant data isolation. "
         "Access certification campaigns (5.18) are run through IGA platforms (SailPoint, Saviynt) "
         "with automated evidence collection."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "<b>'Break-glass' emergency access</b> procedures allow clinicians to override access "
         "restrictions in emergencies, with mandatory post-hoc logging and review — security must "
         "never block urgent patient care. All break-glass events are reviewed within 24-48h."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "Privileged Access Management (PAM) tooling is mandatory for all administrative accounts. "
         "Quarterly UARs are an explicit ACPR/regulatory expectation. SoD is strictly enforced "
         "between trading, settlement and reconciliation roles, with automated conflict detection "
         "in the IAM/ERP layer."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("4.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.15 Access control","RBAC/ABAC engines, ZTNA (Zscaler, Palo Alto Prisma Access)",
         "Access control policy approved by CISO, reviewed annually","% systems covered by formal access control policy"),
        ("5.16 Identity mgmt","IGA (SailPoint, Saviynt), SSO/SAML/OIDC (Okta, Microsoft Entra ID)",
         "JML SLA defined and tracked (provisioning/deprovisioning)","% accounts provisioned/deprovisioned within SLA"),
        ("5.17 Authentication","MFA (Duo, Entra MFA), secrets vault (HashiCorp Vault, 1Password)",
         "Password & MFA policy enforced technically, not just documented","% privileged accounts with MFA enabled"),
        ("5.18 Access governance","IGA access certification campaigns, SoD analytics",
         "Quarterly UAR sign-off by line managers","% UAR completed on time; # orphan/dormant accounts"),
    ]))
    story.append(Paragraph("Table P2.9 — Chapter 4: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === CHAPTER5_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 5 — SUPPLIER RELATIONSHIPS & ICT SUPPLY CHAIN
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("VI","CHAPTER 5 — SUPPLIER & ICT SUPPLY CHAIN",
        "From due diligence to offboarding: managing third-party risk (5.19-5.22)",ACCENT_RED))
    story.append(Spacer(1,10))
    story.append(InsightBox("The SolarWinds Lesson",
        "In 2020, attackers compromised SolarWinds' software build pipeline and distributed "
        "tainted updates to thousands of organisations, including government agencies. "
        "The lesson for Controls 5.19-5.22: your risk assessment must extend beyond your "
        "direct supplier to their suppliers, their build process, and their update mechanism.",
        ACCENT_RED,LIGHT_RED))
    story.append(Spacer(1,8))

    story.append(Paragraph("5.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.19","Information security in supplier relationships",
         "Define and implement processes to manage information security risks associated with "
         "the use of supplier products and services — covering cloud providers, outsourced "
         "processes, and hardware/software vendors."),
        ("5.20","Addressing information security within supplier agreements",
         "Establish and agree relevant information security requirements with each supplier "
         "based on the type of supplier relationship — embedded in contracts as enforceable clauses."),
        ("5.21","Managing information security in the ICT supply chain",
         "Define and implement processes to manage security risks associated with the ICT "
         "products and services supply chain, including sub-suppliers (Tier-2/3) and "
         "component/software provenance."),
        ("5.22","Monitoring, review and change management of supplier services",
         "Regularly monitor, review, evaluate and manage change in supplier information security "
         "practices and service delivery throughout the relationship lifecycle."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_RED))
    story.append(Spacer(1,10))

    story.append(Paragraph("5.2  TPRM Lifecycle — Step by Step",ST['section_title']))
    story.append(steps_table([
        ("Step 1\nRisk-Based\nTiering (5.19/5.21)","2-3 weeks\ninitial","CISO + Procurement",
         "Classify suppliers into Critical / High / Medium / Low tiers based on data sensitivity, "
         "operational dependency and access level. Map known sub-suppliers (Tier-2/3) for "
         "critical suppliers — request transparency on subcontracting. "
         "Output: Supplier risk register with tiers."),
        ("Step 2\nContractual\nClauses (5.20)","Ongoing\n(per contract)","Legal + CISO + Procurement",
         "Maintain a library of standard security clauses: right to audit, breach notification "
         "(timeline aligned to your own regulatory obligations), secure SDLC requirements, "
         "SBOM provision for software suppliers, data location/processing restrictions, "
         "exit/transition assistance. Output: Contract clause library."),
        ("Step 3\nOnboarding &\nAccess","1-2 weeks\nper supplier","IT Ops + CISO",
         "Provision supplier access on a least-privilege, time-boxed basis. Use dedicated "
         "network segments/VLANs for supplier connections (link to Control 8.22). "
         "Mandatory MFA and logging for all supplier access. Output: Supplier access provisioning checklist."),
        ("Step 4\nMonitoring &\nChange (5.22)","Ongoing","TPRM Analyst + CISO",
         "Annual reassessment for Critical/High suppliers (questionnaire + certification check: "
         "ISO 27001, SOC2 Type II). Continuous security ratings (BitSight, SecurityScorecard) "
         "for Critical suppliers. Require suppliers to notify material changes (subcontracting, "
         "data location, ownership). Output: Reassessment calendar + scorecard monitoring."),
        ("Step 5\nIncident &\nOffboarding","Ongoing /\nper exit","CISO + Legal + IT Ops",
         "Define joint incident response procedures with dedicated supplier contacts for "
         "Critical/High suppliers. On contract end: revoke all access within 24h, require "
         "certified data return/destruction, close the TPRM dossier with a final risk note. "
         "Output: Offboarding checklist + destruction certificates."),
    ],color=ACCENT_RED))
    story.append(Paragraph("Table P2.10 — TPRM lifecycle: 5-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("5.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "Suppliers to critical infrastructure fall under <b>NIS2 Article 21</b> oversight — "
         "expect contractual obligations to flow down. OT vendor remote access must go through "
         "dedicated jump hosts with session recording, never direct VPN into the OT network."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "Tier-1/2/3 supplier cyber assessments are mandatory for defence and aerospace "
         "programmes (often DGA-driven). Sub-suppliers handling export-controlled technical "
         "data require additional vetting under ITAR/EAR."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Software Bill of Materials (SBOM) is increasingly a contractual requirement for all "
         "software suppliers (5.21), enabling rapid identification of vulnerable dependencies "
         "(Log4Shell-style events). Continuous vendor risk scoring is the norm rather than "
         "annual questionnaires."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "Any sub-processor handling health data must be <b>HDS-certified</b> (5.20), with a "
         "GDPR Article 28 Data Processing Agreement in place. Supplier incident notification "
         "timelines must align with the organisation's own CERT Santé reporting obligations."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "DORA Chapter V requires a <b>register of information on ICT third-party providers</b> "
         "and a concentration-risk assessment, particularly for cloud providers. TLPT/TIBER-EU "
         "scope can extend to critical ICT providers, requiring their cooperation."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("5.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.19/5.21 Risk assessment","SIG Lite / CAIQ questionnaires, BitSight, SecurityScorecard",
         "Supplier risk tiering approved by Risk Committee","% critical suppliers assessed in last 12 months"),
        ("5.20 Contracts","Contract lifecycle management (Ironclad, DocuSign CLM)",
         "Standard security clause library maintained by Legal+CISO","% active contracts with current IS clauses"),
        ("5.22 Monitoring","Continuous scorecard monitoring, supplier portals",
         "Quarterly TPRM review for Critical/High suppliers","% suppliers with up-to-date risk scorecard"),
        ("Incident & offboarding","Shared IR runbooks with vendors, access revocation workflow",
         "Joint post-mortems for shared incidents; offboarding SLA","Access revocation time on contract end (target <24h)"),
    ]))
    story.append(Paragraph("Table P2.11 — Chapter 5: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === CHAPTER6_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # CHAPTER 6 — CONTINUITY, LEGAL & PRIVACY
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("VII","CHAPTER 6 — CONTINUITY, LEGAL & PRIVACY",
        "Resilience under disruption, regulatory mapping, IP and PII protection (5.29-5.32, 5.34)",ACCENT_GREEN))
    story.append(Spacer(1,10))

    story.append(Paragraph("6.1  Requirements at a Glance",ST['section_title']))
    for ref,title,desc in [
        ("5.29","Information security during disruption",
         "Plan how to maintain information security at an appropriate level during disruption "
         "— security must not be the first thing dropped when business continuity plans activate."),
        ("5.30","ICT readiness for business continuity",
         "Plan, implement, maintain and test ICT readiness based on business continuity "
         "objectives and ICT continuity requirements (RTO/RPO)."),
        ("5.31","Legal, statutory, regulatory and contractual requirements",
         "Identify, document and keep up to date legal, statutory, regulatory and contractual "
         "requirements relevant to information security, and the organisation's approach to "
         "meeting them."),
        ("5.32","Intellectual property rights",
         "Implement appropriate procedures to protect intellectual property rights, covering "
         "the organisation's own IP and respect for third-party IP (licensing compliance)."),
        ("5.34","Privacy and protection of PII",
         "Identify and meet requirements regarding the preservation of privacy and protection "
         "of Personally Identifiable Information, according to applicable laws, regulations "
         "and contractual requirements."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_GREEN))
    story.append(Spacer(1,10))

    story.append(Paragraph("6.2  Building Resilience & Compliance — Step by Step",ST['section_title']))
    story.append(steps_table([
        ("Step 1\nBIA & Continuity\nStrategy (5.29/5.30)","4-6 weeks","CISO + COO + IT Ops",
         "Conduct a Business Impact Analysis to identify critical processes and dependencies. "
         "Define RTO/RPO per system. Build an ICT continuity plan (failover, backup strategy "
         "with immutable copies). Define which security controls must remain active during "
         "disruption (e.g. access controls, logging) — security during a crisis is not optional. "
         "Output: BIA + ICT continuity plan with RTO/RPO."),
        ("Step 2\nLegal\nRegister (5.31)","3-4 weeks\n+ ongoing","Legal + DPO + CISO",
         "Inventory all applicable laws, regulations (GDPR, NIS2, DORA, sector-specific) and "
         "contractual obligations. Map each to the ISMS controls that address it. Assign an "
         "owner per regulation and a review cadence aligned to regulatory horizon-scanning. "
         "Output: Legal/regulatory compliance register."),
        ("Step 3\nIP Protection\nProgramme (5.32)","2-3 weeks","Legal + CISO + R&amp;D",
         "Identify and classify the organisation's IP assets (patents, trade secrets, source "
         "code, designs). Apply DRM/watermarking and access restrictions. Maintain NDA "
         "tracking and conduct periodic IP audits. Also track third-party licence compliance "
         "(open-source license obligations). Output: IP register + licence compliance report."),
        ("Step 4\nPrivacy Programme\n(5.34)","4-8 weeks\ninitial","DPO + CISO + Legal",
         "Build/maintain a Record of Processing Activities (ROPA). Embed privacy-by-design in "
         "project gates (link to 5.8). Conduct Data Protection Impact Assessments (DPIA) for "
         "high-risk processing. Establish a data-subject-rights request process (access, "
         "erasure, portability). Output: ROPA + DPIA register + DSR process."),
        ("Step 5\nTesting &\nAlignment","Semi-\nannual","CISO + COO + Legal",
         "Run DRP/continuity tests at least semi-annually with documented RTO/RPO results. "
         "Conduct annual privacy audits and regulatory horizon scans. Update the legal register "
         "and continuity plan after every significant organisational or regulatory change. "
         "Output: DRP test reports + updated registers."),
    ],color=ACCENT_GREEN))
    story.append(Paragraph("Table P2.12 — Resilience & compliance: 5-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("6.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "Continuity combines <b>physical and cyber resilience</b> for critical infrastructure — "
         "near-zero RTO for production-critical OT systems. NIS2 imposes specific incident "
         "reporting and resilience-testing obligations for essential entities."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "IP protection (5.32) is often the <b>top priority risk</b> — patents, CAD files and "
         "proprietary algorithms. The legal register integrates export control regimes "
         "(ITAR/EAR) alongside GDPR and sector standards (DO-178C, EN 9100)."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Continuity relies on <b>multi-region cloud failover</b> with automated DR. Privacy "
         "by design (5.34) is mandatory under GDPR/CCPA/DSA and is embedded in CI/CD pipelines "
         "via automated privacy checks."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "ICT continuity targets RTO < 4h for clinical systems (5.30). Privacy (5.34) covers "
         "health data as a <b>special category</b> under GDPR Article 9, requiring HDS hosting "
         "and heightened consent/DPIA requirements."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "DORA mandates regular ICT continuity testing including scenario-based exercises. "
         "The legal register (5.31) includes ACPR/ECB supervisory requirements, SWIFT CSP "
         "and PCI-DSS. Privacy intersects with banking secrecy obligations."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("6.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("5.29/5.30 Continuity","DR tooling (Zerto, Veeam, Azure Site Recovery), immutable backups",
         "BCP/ICT continuity plan approved by management, tested 2x/year","RTO/RPO achieved vs target during tests"),
        ("5.31 Legal register","GRC compliance module, regulatory horizon-scanning service",
         "Compliance owner assigned per regulation; annual review cycle","% applicable regulations mapped to controls"),
        ("5.32 IP protection","DRM, watermarking, code signing, OSS licence scanners",
         "NDA management process; periodic IP audits","# IP audits/year; % R&amp;D systems with access review"),
        ("5.34 Privacy","Privacy management platform (OneTrust, TrustArc)",
         "DPO function established; DPIA process mandatory for high-risk processing","% high-risk processing activities with completed DPIA"),
    ]))
    story.append(Paragraph("Table P2.13 — Chapter 6: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # === BONUS_MARKER ===
    # ══════════════════════════════════════════════════════════════════
    # BONUS — A.8.22 NETWORK SEGREGATION
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("VIII","BONUS — A.8.22 NETWORK SEGREGATION",
        "A technological control that underpins governance, supply chain and continuity decisions",NAVY))
    story.append(Spacer(1,10))
    story.append(Paragraph(
        "Although A.8.22 formally belongs to the <b>Technological Controls</b> theme (covered in "
        "Part 4), it is included here because it is referenced throughout this document: "
        "IT/OT separation (Energy), R&amp;D/production isolation (Industry), supplier network "
        "segments (Chapter 5), and cardholder-data zones (Finance) all depend on it.", ST['body']))
    story.append(Spacer(1,8))

    story.append(Paragraph("8.1  Requirement at a Glance",ST['section_title']))
    story.append(req_row("8.22","Segregation of networks",
        "Groups of information services, users and information systems must be segregated on "
        "networks based on risk — limiting the lateral movement of an attacker who compromises "
        "one segment, supporting regulatory compliance (PCI-DSS, NIS2) and operational resilience.",
        NAVY))
    story.append(Spacer(1,10))

    story.append(Paragraph("8.2  Designing a Segmented Architecture — Step by Step",ST['section_title']))
    story.append(steps_table([
        ("Step 1\nAsset & Flow\nInventory","2-3 weeks","Network Team + CISO",
         "Inventory all networked assets and document data flows between them — a prerequisite "
         "shared with Control 5.9. Identify which assets are most sensitive or critical "
         "(link to risk assessment, Clause 6.1.2). Output: Network asset & flow map."),
        ("Step 2\nSecurity\nZones","2 weeks","Network Architecture",
         "Partition the network into zones by sensitivity/function: management, servers, user "
         "workstations, guest, DMZ, OT/ICS, supplier access, cardholder-data environment. "
         "Document the purpose, allowed traffic and responsible owner per zone. "
         "Output: Zone definition document."),
        ("Step 3\nImplement\nControls","4-8 weeks","Network/Security Engineering",
         "Apply physical segmentation (separate hardware) for the highest-risk zones (OT, "
         "cardholder data) and logical segmentation (VLANs + firewalls/ACLs) elsewhere. "
         "Use micro-segmentation (software-defined networking, next-gen firewalls) for "
         "dynamic cloud/data-centre workloads. Default-deny between zones; allow only "
         "explicitly required traffic. Output: Implemented VLAN/firewall ruleset."),
        ("Step 4\nRemote Access &\nMonitoring","2-3 weeks","Security Engineering + SOC",
         "Route remote access through VPN/ZTNA restricted to specific segments, with MFA. "
         "Log and monitor every cross-segment access attempt; configure IDS/IPS alerts for "
         "anomalous boundary-crossing traffic. Output: Remote access policy + monitoring rules."),
        ("Step 5\nOngoing Review","Semi-annual","Network Team + Internal Audit",
         "Review segmentation rules against current asset inventory and risk assessment. "
         "Test with vulnerability scans/penetration tests focused on lateral movement. "
         "Update for organisational changes (M&amp;A, new applications, cloud migration). "
         "Output: Segmentation review report."),
    ],color=NAVY))
    story.append(Paragraph("Table P2.14 — Network segregation: 5-step implementation roadmap",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("8.3  Sector Divergences",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total,\nAir Liquide)",ACCENT_AMBER,
         "IT/OT segmentation is the <b>top architectural priority</b>, structured around IEC 62443 "
         "zones and conduits. Standard IT vulnerability scanners must not be run directly on OT "
         "segments — use passive monitoring instead."),
        ("Industry\n(Schneider, Airbus,\nSafran)",INDIGO,
         "R&amp;D/engineering networks are isolated from production and corporate IT, with "
         "controlled, monitored gateways for file transfer (often with content disarm & "
         "reconstruction for incoming files)."),
        ("Tech\n(Google, Amazon,\nCapgemini)",ACCENT_BLUE,
         "Micro-segmentation at the workload level (Kubernetes network policies, cloud security "
         "groups) is standard, with segmentation managed as code and continuously validated."),
        ("Healthcare\n(AP-HP, Sanofi,\nRamsay)",ACCENT_RED,
         "Dedicated zones for medical devices/IoT, clinical systems (PACS/EHR), administrative "
         "systems and guest Wi-Fi — a compromised guest network must never reach patient data "
         "or medical devices."),
        ("Finance\n(BNP, AXA,\nSociété Générale)",ACCENT_GREEN,
         "PCI-DSS requires a dedicated, tightly controlled cardholder-data environment (CDE) "
         "segment; segmentation effectiveness is validated as part of the annual PCI-DSS "
         "assessment and TLPT scope."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("8.4  Tools, Governance Levers & KPIs",ST['section_title']))
    story.append(tools_kpi_table([
        ("8.22 Network segregation","NGFW (Palo Alto, Fortinet), VLANs, micro-segmentation (Illumio, VMware NSX)",
         "Default-deny policy approved by CISO; zone ownership documented","# unauthorised cross-segment attempts detected"),
        ("Remote access","ZTNA (Zscaler, Prisma Access), VPN with MFA",
         "Remote access policy restricting scope per role","% remote sessions scoped to minimum required segment"),
        ("Review & testing","Vulnerability scanners, penetration testing (lateral movement focus)",
         "Semi-annual segmentation review by Network Team + Audit","% critical assets confirmed within dedicated segment"),
    ]))
    story.append(Paragraph("Table P2.15 — Bonus chapter: technology, governance levers and KPIs",ST['caption']))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # SoA WORKSHEET — THEME 1
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("IX","SoA WORKSHEET — THEME 1 (37 CTRLS + 8.22)",
        "Ready-to-fill Statement of Applicability lines for your certification audit",INDIGO))
    story.append(Spacer(1,10))
    story.append(InsightBox("How to Use This Worksheet",
        "For each control below, tick Included or Excluded, and record your justification and "
        "evidence reference (procedure name, system, register). Excluded controls must have a "
        "documented, risk-based justification — 'not applicable' alone will not satisfy an auditor.",
        ACCENT_AMBER,LIGHT_AMBER))
    story.append(Spacer(1,8))

    soa_controls=[
        ("Governance",[
            ("5.1","Policies for information security"),
            ("5.2","Information security roles and responsibilities"),
            ("5.3","Segregation of duties"),
            ("5.4","Management responsibilities"),
            ("5.35","Independent review of information security"),
            ("5.36","Compliance with policies, rules and standards"),
            ("5.37","Documented operating procedures"),
        ]),
        ("Threat Intel, Engagement & IR",[
            ("5.5","Contact with authorities"),
            ("5.6","Contact with special interest groups"),
            ("5.7","Threat intelligence"),
            ("5.23","Information security for use of cloud services"),
            ("5.24","IS incident management planning and preparation"),
            ("5.25","Assessment and decision on IS events"),
            ("5.26","Response to information security incidents"),
            ("5.27","Learning from information security incidents"),
            ("5.28","Collection of evidence"),
        ]),
        ("Asset Lifecycle & Information Handling",[
            ("5.8","Information security in project management"),
            ("5.9","Inventory of information and other associated assets"),
            ("5.10","Acceptable use of information and other associated assets"),
            ("5.11","Return of assets"),
            ("5.12","Classification of information"),
            ("5.13","Labelling of information"),
            ("5.14","Information transfer"),
            ("5.33","Protection of records"),
        ]),
        ("Access Control, Identity & Authentication",[
            ("5.15","Access control"),
            ("5.16","Identity management"),
            ("5.17","Authentication information"),
            ("5.18","Access rights"),
        ]),
        ("Supplier Relationships & ICT Supply Chain",[
            ("5.19","Information security in supplier relationships"),
            ("5.20","Addressing IS within supplier agreements"),
            ("5.21","Managing IS in the ICT supply chain"),
            ("5.22","Monitoring, review and change mgmt of supplier services"),
        ]),
        ("Continuity, Legal & Privacy",[
            ("5.29","Information security during disruption"),
            ("5.30","ICT readiness for business continuity"),
            ("5.31","Legal, statutory, regulatory and contractual requirements"),
            ("5.32","Intellectual property rights"),
            ("5.34","Privacy and protection of PII"),
        ]),
        ("Bonus (Technological Theme)",[
            ("8.22","Segregation of networks"),
        ]),
    ]
    for group_name, controls in soa_controls:
        story.append(Paragraph(group_name, ST['subsection_title']))
        data=[[Paragraph("REF",ST['table_header']),Paragraph("CONTROL",ST['table_header']),
               Paragraph("STATUS",ST['table_header']),Paragraph("JUSTIFICATION / EVIDENCE",ST['table_header'])]]
        for ref,title in controls:
            data.append(soa_row(ref,title))
        t=Table(data,colWidths=[42,180,90,148])
        style=[
            ('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
            ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
            ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),5),
        ]
        for i in range(1,len(data)):
            if i%2==0: style.append(('BACKGROUND',(0,i),(-1,i),GREY_BG))
        t.setStyle(TableStyle(style))
        story.append(t)
        story.append(Spacer(1,6))

    story.append(Spacer(1,8))
    story.append(HRFlowable(width="100%",thickness=1,color=ACCENT_AMBER))
    story.append(Spacer(1,8))
    story.append(Paragraph(
        "This guide constitutes Part 2 of the ISO 27001 Practitioner Series. "
        "Part 3 will cover Annex A Themes 2 & 3 (People Controls 6.1-6.8 and Physical Controls "
        "7.1-7.14), and Part 4 will cover Annex A Theme 4 (Technological Controls 8.1-8.34) "
        "in the same format: requirements, implementation roadmap, sector divergences, tools/KPIs "
        "and SoA worksheet.",
        ParagraphStyle('note',fontSize=8,fontName='Helvetica-Oblique',textColor=GREY_TEXT,
                       alignment=TA_CENTER,leading=12)))
    story.append(Spacer(1,5))
    story.append(Paragraph(
        f"Guide generated {datetime.datetime.now().strftime('%d %B %Y')} — "
        "Senior Cybersecurity & Digital Operational Resilience Expert | 100+ ISO 27001 Missions",
        ST['footer_text']))

    doc.build(story)
    print(f"PDF generated: {output_path}")

# ─── Lancement du script ──────────────────────────────────────────────────────
if __name__ == "__main__":
    dossier_script = os.path.dirname(os.path.abspath(__file__))
    dossier_pdf = os.path.join(dossier_script, "pdf")
    os.makedirs(dossier_pdf, exist_ok=True)
    output_filename = os.path.join(dossier_pdf, "Guide_ISO_27001_Part2.pdf")
    build_pdf(output_filename)
    print(f"🎉 Succès ! Le document PDF a été généré ici : '{output_filename}'")