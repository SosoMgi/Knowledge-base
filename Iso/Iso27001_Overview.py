#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ISO 27001:2022 — Academic Guide & Practitioner Toolkit — Part 1
Enhanced & Translated to English | Expert Edition 2025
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
        # estimate height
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
        # simple word-wrap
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
    canv.setFillColor(ACCENT_BLUE); canv.rect(0,H-8,W,8,fill=1,stroke=0)
    canv.setFillColor(ACCENT_AMBER); canv.rect(0,0,6,H,fill=1,stroke=0)
    canv.setFillColor(HexColor("#162035")); canv.circle(W-30,80,145,fill=1,stroke=0)
    canv.setFillColor(HexColor("#1A2A45")); canv.circle(W-20,60,92,fill=1,stroke=0)
    sx,sy=W-100,72
    canv.setFillColor(ACCENT_BLUE); canv.roundRect(sx-42,sy-42,84,84,13,fill=1,stroke=0)
    canv.setFillColor(WHITE); canv.setFont('Helvetica-Bold',22); canv.drawCentredString(sx,sy-1,'ISO')
    canv.setFont('Helvetica',10); canv.drawCentredString(sx,sy-17,'27001:2022')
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
    canv.drawRightString(W-12,H-14,'Part 1: Foundations, PDCA & Clauses 4–10')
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

# ── MAIN BUILD ───────────────────────────────────────────────────────────────
def build_pdf(output_path):
    doc = BaseDocTemplate(
        output_path, pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN+10, bottomMargin=MARGIN,
        title="ISO 27001:2022 — Academic Guide & Practitioner Toolkit Part 1",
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
    story.append(Paragraph("Academic Guide &<br/>Practitioner Toolkit", ST['cover_sub']))
    story.append(Spacer(1,18))
    divider=Table([['']],colWidths=[130])
    divider.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),1.5,ACCENT_AMBER)]))
    story.append(divider)
    story.append(Spacer(1,18))
    story.append(Paragraph("Part 1 — Foundations, ISO 27000 Family & Clauses 4 to 10", ST['cover_meta']))
    story.append(Spacer(1,8))
    story.append(Paragraph("Information Security · ISMS · Governance · Risk · Compliance · Operational Resilience", ST['cover_meta']))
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
        ("I.","INTRODUCTION TO ISO 27001","",True),
        ("  1.","What is ISO 27001:2022?","Definition, scope, strategic value",False),
        ("  2.","The ISO 27000 Family","Ecosystem, inter-standard relationships",False),
        ("II.","THE PDCA CYCLE — ISMS ENGINE","",True),
        ("  3.","PDCA in Theory and in Practice","Plan, Do, Check, Act — operational deployment",False),
        ("III.","ISO 27001 CLAUSES IN DEPTH","",True),
        ("  4.","Clause 4: Context of the Organisation","Internal/external issues, stakeholders, scope",False),
        ("  5.","Clause 5: Leadership","Top management, policy, roles, governance",False),
        ("  6.","Clause 6: Planning","Risk management, objectives, SoA, change planning",False),
        ("  7.","Clause 7: Support","Resources, competence, awareness, documentation",False),
        ("  8.","Clause 8: Operation","Controls deployment, outsourcing, TPRM",False),
        ("  9.","Clause 9: Performance Evaluation","KPIs, internal audit, management review",False),
        ("  10.","Clause 10: Improvement","Non-conformities, RCA, maturity model, roadmap",False),
        ("IV.","SECTOR & SIZE DEPLOYMENT GUIDE","",True),
        ("  A.","Cross-Sector Common Foundation","Shared baseline, universal controls",False),
        ("  B.","Energy (EDF, TotalEnergies, Air Liquide)","OT/ICS specificities",False),
        ("  C.","Industry (Schneider, Airbus, Safran)","IP, supply chain, IoT",False),
        ("  D.","Tech (Google, Amazon, Capgemini)","Cloud-native, DevSecOps, agility",False),
        ("  E.","Healthcare (AP-HP, Sanofi, Ramsay)","Patient data, HDS, clinical availability",False),
        ("  F.","Finance (BNP, AXA, Société Générale)","DORA, PCI-DSS, TLPT",False),
        ("  G.","Large Enterprise vs SME/Mid-Market","Scaling the ISMS",False),
        ("V.","CERTIFICATION READINESS CHECKLIST","",True),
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
    # PART I — INTRODUCTION
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("I","INTRODUCTION TO ISO 27001",
        "Definitions, scope, ecosystem and strategic value",DEEP_NAVY))
    story.append(Spacer(1,14))

    story.append(ChapterBanner("Chapter 1","What is ISO 27001:2022?",ACCENT_BLUE))
    story.append(Spacer(1,10))
    story.append(Paragraph("1.1  Definition and Scope",ST['section_title']))
    story.append(Paragraph(
        "ISO/IEC 27001:2022 is the <b>international standard for establishing, implementing, maintaining "
        "and continually improving an Information Security Management System (ISMS)</b>. "
        "Co-published by ISO and IEC, it applies to any organisation — regardless of size, sector or geography. "
        "The 2022 revision restructured Annex A from 114 controls across 14 domains into <b>93 controls across 4 themes</b>, "
        "adding 11 new controls covering cloud services, threat intelligence, data masking and secure coding. "
        "Unlike a simple technical checklist, ISO 27001 is a <b>management system standard</b> — it governs "
        "people, processes and technology through a risk-based, continually improving framework.", ST['body']))
    story.append(Spacer(1,8))

    # CIA table
    cia_data=[
        [Paragraph("PILLAR",ST['table_header']),Paragraph("DEFINITION",ST['table_header']),
         Paragraph("CONCRETE EXAMPLE",ST['table_header']),Paragraph("CONTROL DOMAIN",ST['table_header'])],
        [Paragraph("Confidentiality",ParagraphStyle('tc',fontSize=8.5,textColor=WHITE,
                    fontName='Helvetica-Bold',alignment=TA_CENTER)),
         Paragraph("Information accessible only to authorised persons.",ST['table_cell']),
         Paragraph("Patient medical record accessible only to treating physician.",ST['table_cell']),
         Paragraph("IAM, encryption, access control (A.5.15-A.8.3)",ST['table_cell'])],
        [Paragraph("Integrity",ParagraphStyle('tc',fontSize=8.5,textColor=WHITE,
                    fontName='Helvetica-Bold',alignment=TA_CENTER)),
         Paragraph("Accuracy and completeness of information preserved.",ST['table_cell']),
         Paragraph("Bank transaction non-alterable after validation.",ST['table_cell']),
         Paragraph("Change management, audit logs, digital signatures",ST['table_cell'])],
        [Paragraph("Availability",ParagraphStyle('tc',fontSize=8.5,textColor=WHITE,
                    fontName='Helvetica-Bold',alignment=TA_CENTER)),
         Paragraph("Authorised users can access information when needed.",ST['table_cell']),
         Paragraph("Industrial SCADA system available 24/7 without interruption.",ST['table_cell']),
         Paragraph("BCP/DRP, redundancy, patch management (A.5.30)",ST['table_cell'])],
    ]
    cia_t=Table(cia_data,colWidths=[95,140,140,85])
    cia_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),NAVY),
        ('BACKGROUND',(0,1),(0,1),ACCENT_BLUE),('BACKGROUND',(1,1),(-1,1),LIGHT_BLUE),
        ('BACKGROUND',(0,2),(0,2),ACCENT_TEAL),('BACKGROUND',(1,2),(-1,2),LIGHT_TEAL),
        ('BACKGROUND',(0,3),(0,3),ACCENT_AMBER),('BACKGROUND',(1,3),(-1,3),LIGHT_AMBER),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),
        ('LEFTPADDING',(0,0),(-1,-1),7),
    ]))
    story.append(cia_t)
    story.append(Paragraph("Table 1 — The CIA Triad: foundation of ISO 27001",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("1.2  What Makes ISO 27001 Different?",ST['section_title']))
    story.append(InsightBox("Expert Question",
        "What makes this ISO approach any different from existing security best practices, and why should "
        "my board care about ISMS certification rather than just buying more security tools?",
        ACCENT_BLUE, LIGHT_BLUE))
    story.append(Spacer(1,7))
    story.append(Paragraph(
        "ISO 27001 is not a technology framework — it is a <b>management discipline</b>. "
        "Three differentiators set it apart from ad-hoc security practices:", ST['body']))
    story.append(Spacer(1,5))
    diffs=[
        ("Risk-based, not compliance-based","Unlike PCI-DSS or HIPAA which mandate specific controls regardless of context, "
         "ISO 27001 requires you to identify <i>your</i> risks first, then select proportionate controls. "
         "A 50-person SaaS startup and a 50,000-employee bank can both certify — with radically different control sets."),
        ("Board-level accountability","Clause 5 places the ISMS under top management. "
         "The CEO or Board must approve the security policy and resource allocation. "
         "This shifts security from 'IT problem' to 'governance obligation'."),
        ("Externally auditable","Unlike internal frameworks (NIST CSF, CIS Controls), ISO 27001 certification "
         "is granted by accredited third-party bodies (Bureau Veritas, BSI, SGS, LRQA). "
         "It provides contractually defensible evidence of security maturity to clients, regulators and partners."),
        ("Living system, not a project","The PDCA cycle built into the standard means your ISMS must evolve "
         "with your threat landscape, business model and regulatory environment — it never becomes stale or 'done'."),
    ]
    for t,d in diffs: story.append(kv_row(t,d,ACCENT_BLUE,145))
    story.append(Spacer(1,8))

    story.append(Paragraph("1.3  Strategic Benefits and Business Case",ST['section_title']))
    ben_data=[
        [Paragraph("BENEFIT",ST['table_header']),Paragraph("CONCRETE IMPACT",ST['table_header']),
         Paragraph("WHO CARES?",ST['table_header'])],
        ["Credibility & Trust","Demonstrable proof to clients, regulators, partners that security meets global standards. Reduces due diligence questionnaire burden.","CISO, Sales, Legal"],
        ["Competitive Advantage","Certification as a bid prerequisite in enterprise contracts, government tenders and regulated sectors (banking, health, defence).","CEO, Sales, Procurement"],
        ["Regulatory Alignment","ISO 27001 maps directly to GDPR, DORA, NIS2, HDS, PCI-DSS, HIPAA — reducing redundant compliance effort by 30–50%.","CISO, DPO, Legal, CFO"],
        ["Organisational Resilience","Systematic risk management reduces incident frequency and recovery time. Ponemon Institute: certified organisations report 38% fewer breaches.","CRO, COO, Board"],
        ["Continuous Improvement Culture","PDCA embeds security improvement into operational rhythm — not as a crisis response but as business-as-usual governance.","CISO, HR, All Managers"],
        ["Cyber Insurance","ISO 27001 certification increasingly required or discounted by insurers. Can reduce premiums by 15–25%.","CFO, Risk Manager"],
    ]
    ben_t=Table(ben_data,colWidths=[110,240,110])
    ben_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),('TEXTCOLOR',(0,1),(0,-1),ACCENT_BLUE),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(ben_t)
    story.append(Paragraph("Table 2 — ISO 27001 Business Case by Stakeholder",ST['caption']))
    story.append(Spacer(1,10))

    story.append(Paragraph("1.4  Common Implementation Challenges — and Expert Solutions",ST['section_title']))
    ch_data=[[Paragraph("CHALLENGE",ST['table_header']),Paragraph("ROOT CAUSE",ST['table_header']),
              Paragraph("EXPERT SOLUTION",ST['table_header'])]]
    challenges=[
        ("IT-only perception","Security seen as technical, not business function",
         "Appoint a Business ISMS Owner (non-IT). Run kick-off workshop with HR, Legal, Finance, Operations. "
         "Link ISMS objectives to business KPIs."),
        ("Security vs usability tension","Controls designed without user input cause workarounds",
         "Apply risk-proportionate controls. Involve end users in policy design. "
         "Use SSO, password managers to improve both security and UX."),
        ("Resource constraints","Underestimated budget and headcount",
         "Start with reduced scope (one site, one product). "
         "Leverage automation tools (Vanta, Drata) to compress effort. "
         "Consider vCISO model for SMEs."),
        ("Evolving threats","Threat landscape changes faster than annual risk reviews",
         "Quarterly risk register refresh. Subscribe to ANSSI, ENISA, CISA advisories. "
         "Integrate MITRE ATT&CK for threat-informed risk assessment."),
        ("Documentation overload","Over-documenting creates unmanageable bureaucracy",
         "Document the minimum required by the standard. "
         "Use living documents in SharePoint/Confluence with version control. "
         "Audit documentation against actual practice annually."),
    ]
    for c,r,s in challenges:
        ch_data.append([Paragraph(c,ST['table_cell_b']),Paragraph(r,ST['table_cell']),Paragraph(s,ST['table_cell'])])
    ch_t=Table(ch_data,colWidths=[105,120,235])
    ch_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_RED),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,LIGHT_RED]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'TOP'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(ch_t)
    story.append(Paragraph("Table 3 — Implementation challenges and expert countermeasures",ST['caption']))
    story.append(Spacer(1,12))

    story.append(ChapterBanner("Chapter 2","The ISO 27000 Family — Complete Ecosystem",INDIGO))
    story.append(Spacer(1,10))
    story.append(Paragraph("2.1  Ecosystem Overview",ST['section_title']))
    story.append(Paragraph(
        "ISO 27001 is not an island. It sits within a <b>family of complementary standards</b>, "
        "each playing a distinct role. Understanding these relationships is essential for building "
        "a robust, efficiently auditable ISMS and avoiding costly duplication of effort.", ST['body']))
    story.append(Spacer(1,7))
    fam_data=[
        [Paragraph("STANDARD",ST['table_header']),Paragraph("ROLE",ST['table_header']),
         Paragraph("ANALOGY",ST['table_header']),Paragraph("WHEN TO USE",ST['table_header'])],
        [Paragraph("ISO 27000",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=INDIGO)),
         Paragraph("Shared vocabulary and definitions",ST['table_cell']),Paragraph("The dictionary",ST['table_cell']),
         Paragraph("Always — aligns all stakeholders on common language",ST['table_cell'])],
        [Paragraph("ISO 27001",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=ACCENT_BLUE)),
         Paragraph("Certifiable ISMS requirements — the WHAT",ST['table_cell']),Paragraph("The specification",ST['table_cell']),
         Paragraph("Foundation — every organisation implementing an ISMS",ST['table_cell'])],
        [Paragraph("ISO 27002",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=ACCENT_TEAL)),
         Paragraph("Detailed control implementation guidance — the HOW",ST['table_cell']),Paragraph("The operations manual",ST['table_cell']),
         Paragraph("During Annex A control implementation — explains each control in depth",ST['table_cell'])],
        [Paragraph("ISO 27003",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("ISMS implementation guidance",ST['table_cell']),Paragraph("The starter guide",ST['table_cell']),
         Paragraph("First-time implementers, SMEs starting their ISMS journey",ST['table_cell'])],
        [Paragraph("ISO 27004",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("Performance measurement and metrics",ST['table_cell']),Paragraph("The dashboard blueprint",ST['table_cell']),
         Paragraph("Clause 9.1 compliance — KPI design and ISMS reporting",ST['table_cell'])],
        [Paragraph("ISO 27005",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=ACCENT_AMBER)),
         Paragraph("Information security risk management methodology — the METHOD",ST['table_cell']),Paragraph("The clinical protocol",ST['table_cell']),
         Paragraph("Clause 6.1 — designing your risk assessment process",ST['table_cell'])],
        [Paragraph("ISO 27006",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("Requirements for certification bodies",ST['table_cell']),Paragraph("The auditor's rulebook",ST['table_cell']),
         Paragraph("Understanding how your certification body operates and selects auditors",ST['table_cell'])],
        [Paragraph("ISO 27017",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("Cloud security — supplementary controls",ST['table_cell']),Paragraph("The cloud extension",ST['table_cell']),
         Paragraph("Cloud service providers and cloud-intensive organisations",ST['table_cell'])],
        [Paragraph("ISO 27018",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("PII protection in public cloud",ST['table_cell']),Paragraph("The GDPR-cloud bridge",ST['table_cell']),
         Paragraph("Processors handling personal data in cloud environments",ST['table_cell'])],
        [Paragraph("ISO 27035",ParagraphStyle('n',fontSize=8,fontName='Helvetica-Bold',textColor=GREY_TEXT)),
         Paragraph("Incident management process",ST['table_cell']),Paragraph("The IR playbook",ST['table_cell']),
         Paragraph("Clause 8 and Annex A.5.24-5.28 — building your CSIRT capability",ST['table_cell'])],
    ]
    fam_t=Table(fam_data,colWidths=[72,135,90,163])
    fam_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(fam_t)
    story.append(Paragraph("Table 4 — ISO 27000 Family ecosystem and usage guidance",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("2.2  How to Orchestrate These Standards — Step-by-Step",ST['section_title']))
    orch=[
        ("Step 1 — Define context & scope","Clause 4 of ISO 27001","Align your team on the ISMS perimeter using ISO 27000 definitions."),
        ("Step 2 — Risk assessment methodology","ISO 27005","Select your risk identification, analysis and evaluation approach before starting."),
        ("Step 3 — Risk assessment execution","ISO 27001 Clause 6.1.2","Identify assets, threats, vulnerabilities and risk owners. Document in a risk register."),
        ("Step 4 — Select and justify controls","Annex A (ISO 27001) + ISO 27002","Produce your Statement of Applicability (SoA). Use ISO 27002 to understand control implementation."),
        ("Step 5 — Implement controls","ISO 27002 + ISO 27017/18 if applicable","Deploy technical, organisational, human and physical controls per SoA."),
        ("Step 6 — Measure performance","ISO 27004","Design KPIs and reporting dashboards to demonstrate ISMS effectiveness."),
        ("Step 7 — Certification audit","ISO 27006","Engage an accredited certification body for Stage 1 (documentation) and Stage 2 (implementation) audits."),
    ]
    for step,std,desc in orch:
        row=Table([[Paragraph(step,ParagraphStyle('ss',fontSize=8,fontName='Helvetica-Bold',textColor=ACCENT_BLUE)),
                    Paragraph(std,ParagraphStyle('st',fontSize=7.5,fontName='Helvetica-Oblique',textColor=INDIGO)),
                    Paragraph(desc,ST['body'])]],colWidths=[140,110,210])
        row.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
            ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
            ('LINEBELOW',(0,0),(-1,-1),0.3,GREY_LIGHT),('LEFTPADDING',(2,0),(2,0),8)]))
        story.append(row)
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # PART II — PDCA
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("II","THE PDCA CYCLE — ENGINE OF THE ISMS",
        "How it drives agility, compliance and continuous improvement",INDIGO))
    story.append(Spacer(1,14))
    story.append(ChapterBanner("Chapter 3","PDCA in Theory and in Practice",ACCENT_TEAL))
    story.append(Spacer(1,10))

    story.append(Paragraph("3.1  Why PDCA? The Agility and Compliance Question",ST['section_title']))
    story.append(InsightBox("The Core Challenge",
        "How exactly does this PDCA model help my operations team stay agile and compliant "
        "at the same time — without creating bureaucratic overhead that slows us down?",
        ACCENT_TEAL, LIGHT_TEAL))
    story.append(Spacer(1,7))
    story.append(Paragraph(
        "The PDCA cycle (Plan–Do–Check–Act), also known as the <b>Deming Wheel</b>, solves a "
        "fundamental tension in security: the need to <b>standardise without freezing</b>. "
        "Traditional 'compliance projects' create a one-time snapshot — you pass the audit, then drift. "
        "PDCA makes security a <b>living operational rhythm</b> that adapts to your business.", ST['body']))
    story.append(Spacer(1,5))
    story.append(Paragraph(
        "For an operations team, PDCA translates into quarterly governance cycles, "
        "structured incident learning loops and evidence-based resource allocation — "
        "not additional bureaucracy, but <b>replacing ad-hoc firefighting with structured improvement</b>.", ST['body']))
    story.append(Spacer(1,8))

    pdca_data=[
        [Paragraph("PHASE",ST['table_header']),Paragraph("CORE ACTIVITIES",ST['table_header']),
         Paragraph("ISO 27001 CLAUSES",ST['table_header']),
         Paragraph("COMMITTEES & OWNERS",ST['table_header']),
         Paragraph("TOOLS & OUTPUTS",ST['table_header'])],
        [Paragraph("PLAN\n(Strategise)",ParagraphStyle('ph',fontSize=8.5,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Context analysis (PESTEL, SWOT). Stakeholder requirements. Scope definition. "
                   "Risk assessment. Security policy & objectives. Risk treatment plan.",ST['table_cell']),
         Paragraph("Clauses 4, 5, 6\nContext, Leadership, Planning",ST['table_cell']),
         Paragraph("ISMS Steering Committee. CISO/vCISO. Risk Committee. Legal/DPO.",ST['table_cell']),
         Paragraph("Risk register. SoA. Security policy. RACI matrix. GRC platform.",ST['table_cell'])],
        [Paragraph("DO\n(Execute)",ParagraphStyle('ph',fontSize=8.5,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Deploy Annex A controls. Security awareness programme. "
                   "Vendor security assessments. Incident response procedures. BCP/DRP tests.",ST['table_cell']),
         Paragraph("Clauses 7, 8\nSupport, Operations",ST['table_cell']),
         Paragraph("DSO/IT Ops. Security Engineering. HR (training). Vendor Management.",ST['table_cell']),
         Paragraph("ITSM/CMDB. LMS. SIEM. EDR. IAM platform. TPRM tool.",ST['table_cell'])],
        [Paragraph("CHECK\n(Measure)",ParagraphStyle('ph',fontSize=8.5,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("KPI dashboard review. Internal audit programme. "
                   "Phishing simulations. Vulnerability scan results. Management review inputs.",ST['table_cell']),
         Paragraph("Clause 9\nPerformance Evaluation",ST['table_cell']),
         Paragraph("Internal Audit. CISO. Risk Committee. External auditors (annually).",ST['table_cell']),
         Paragraph("SIEM/SOC reports. Audit findings. KPI dashboards. Pentest reports.",ST['table_cell'])],
        [Paragraph("ACT\n(Improve)",ParagraphStyle('ph',fontSize=8.5,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Root cause analysis on non-conformities. Corrective action plans. "
                   "ISMS policy updates. Lessons learned integration. Next cycle planning.",ST['table_cell']),
         Paragraph("Clause 10\nImprovement",ST['table_cell']),
         Paragraph("CISO. Management Review Board. Risk Owner. Change Advisory Board.",ST['table_cell']),
         Paragraph("RCA reports. Updated risk register. Corrective action tracker. Board minutes.",ST['table_cell'])],
    ]
    pdca_t=Table(pdca_data,colWidths=[60,130,95,95,80])
    pdca_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),
        ('LEFTPADDING',(0,0),(-1,-1),6),
    ]
    for i,color in enumerate([ACCENT_BLUE,ACCENT_TEAL,ACCENT_AMBER,ACCENT_GREEN]):
        pdca_style.append(('BACKGROUND',(0,i+1),(0,i+1),color))
    pdca_t.setStyle(TableStyle(pdca_style))
    story.append(pdca_t)
    story.append(Paragraph("Table 5 — PDCA cycle mapped to ISO 27001: activities, committees, tools",ST['caption']))
    story.append(Spacer(1,10))

    story.append(Paragraph("3.2  Operational Governance Calendar — Making PDCA Concrete",ST['section_title']))
    story.append(Paragraph(
        "The PDCA cycle must be <b>embedded in your organisational calendar</b>, not treated as a "
        "theoretical model. Below is a recommended governance cadence that makes PDCA operational "
        "without creating excessive overhead:", ST['body']))
    story.append(Spacer(1,7))
    cal_data=[
        [Paragraph("FREQUENCY",ST['table_header']),Paragraph("FORUM / COMMITTEE",ST['table_header']),
         Paragraph("PARTICIPANTS",ST['table_header']),Paragraph("AGENDA",ST['table_header']),
         Paragraph("PDCA PHASE",ST['table_header'])],
        ["Weekly","Security Operations Meeting","CISO, SOC Lead, IT Ops","Incident review, open vulnerabilities, patch status","DO / CHECK"],
        ["Monthly","Security Steering Committee","CISO, DSI, Risk Manager, DPO","KPI dashboard, risk register update, open actions","CHECK / ACT"],
        ["Quarterly","Risk & Compliance Review","CISO, CRO, Legal, CFO (optional)","Risk appetite review, regulatory updates, TPRM status","PLAN / CHECK"],
        ["Semi-annual","Internal ISMS Audit","Internal Auditor + CISO","Clauses 4-10 compliance, Annex A control testing","CHECK"],
        ["Annual","Management Review (COMEX)","CEO/Board, CISO, CRO, CFO, Legal","ISMS performance, strategic security objectives, budget","PLAN / ACT"],
        ["Annual","External Certification Audit","Certification Body + CISO","Stage 1 (doc review) + Stage 2 (implementation audit)","CHECK / ACT"],
        ["On event","Emergency Review","CISO, impacted owners","Post-incident RCA, regulatory breach notification","ACT"],
    ]
    cal_t=Table(cal_data,colWidths=[70,120,105,135,30])
    cal_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),('TEXTCOLOR',(0,1),(0,-1),ACCENT_BLUE),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(cal_t)
    story.append(Paragraph("Table 6 — Recommended ISMS governance calendar (PDCA operational rhythm)",ST['caption']))
    story.append(Spacer(1,10))

    story.append(Paragraph("3.3  PDCA by Sector — Practical Adaptation",ST['section_title']))
    story.append(Paragraph(
        "While the PDCA structure is universal, its <b>content, frequency and emphasis</b> "
        "differ significantly by sector. Key divergences are highlighted below:", ST['body']))
    story.append(Spacer(1,6))
    sec_pdca=[
        ("Energy\n(EDF, Total, Air Liquide)",ACCENT_AMBER,
         "<b>PLAN:</b> OT/SCADA risk assessment using IEC 62443 + NIS2 threat model. Separate IT and OT risk registers. "
         "<b>DO:</b> IT/OT network segmentation, patch OT during planned maintenance windows only, 24/7 availability BCP. "
         "<b>CHECK:</b> OT-specific audits (no standard IT scanner on SCADA), industrial continuity tests. "
         "<b>ACT:</b> Lessons from incidents (NotPetya, Colonial Pipeline). Mandatory ANSSI reporting for NIS2 entities."),
        ("Industry\n(Schneider, Airbus, Safran)",INDIGO,
         "<b>PLAN:</b> IP/R&D classification, export control (ITAR/EAR) scope, supply chain threat mapping (Tier 1-3). "
         "<b>DO:</b> Secure design reviews for embedded products, DevSecOps in engineering, NDA + IS clauses in supplier contracts. "
         "<b>CHECK:</b> IoT product pentesting, supplier TPRM assessments annually, DO-178/IEC 62443 compliance gates. "
         "<b>ACT:</b> Post-incident learning from supply chain attacks (SolarWinds, 3CX model). DGA reporting for defence."),
        ("Tech\n(Google, Amazon, Capgemini)",ACCENT_BLUE,
         "<b>PLAN:</b> Cloud-native threat model, zero trust architecture, multi-tenant data isolation. "
         "<b>DO:</b> Infrastructure-as-Code security gates, SBOM generation, automated DevSecOps pipelines, bug bounty programme. "
         "<b>CHECK:</b> Continuous red team (not annual pentest), SOC 24/7 with SOAR automation, public incident post-mortems. "
         "<b>ACT:</b> Accelerated patch cycles (<24h for critical CVEs), product security advisories, transparent disclosure."),
        ("Healthcare\n(AP-HP, Sanofi, Ramsay)",ACCENT_RED,
         "<b>PLAN:</b> Patient data classification (HDS scope), clinical availability requirements (RTO<4h), medical IoT inventory. "
         "<b>DO:</b> Encrypted EHR access, emergency bypass procedures (security must not block clinical care), PACS isolation. "
         "<b>CHECK:</b> HDS audits, ransomware simulation exercises (CHU Rouen/Villefranche model), ASIP-Santé compliance checks. "
         "<b>ACT:</b> Mandatory ANSSI/CERT Santé incident reporting, post-incident clinical impact assessment."),
        ("Finance\n(BNP, AXA, Société Générale)",ACCENT_GREEN,
         "<b>PLAN:</b> DORA risk appetite formalisation, ICT concentration risk (cloud providers), RCSA integration with ISMS. "
         "<b>DO:</b> SOC 24/7 with TIBER threat model, TPRM for critical ICT providers, PCI-DSS zone controls, SWIFT CSP. "
         "<b>CHECK:</b> TLPT (TIBER-EU) annually, ACPR/ECB supervisory inspections, internal control testing (LoD 2+3). "
         "<b>ACT:</b> Regulatory breach notifications (DORA Art. 19: 4h initial, 72h intermediate), board-level cyber risk reporting."),
    ]
    for lbl,color,text in sec_pdca:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(Spacer(1,8))

    story.append(Paragraph("3.4  Large Enterprise vs SME — Scaling PDCA",ST['section_title']))
    size_data=[
        [Paragraph("DIMENSION",ST['table_header']),
         Paragraph("LARGE ENTERPRISE (>1,000 employees)",ST['table_header']),
         Paragraph("SME / MID-MARKET (<500 employees)",ST['table_header'])],
        ["PDCA Team","Dedicated CISO + GRC team (5-15 FTE) + Internal Audit","vCISO or part-time RSSI (1-2 days/week) + IT manager"],
        ["Review Frequency","Weekly ops + Monthly steering + Quarterly risk + Annual board","Monthly ops + Semi-annual review + Annual management"],
        ["Risk Assessment","Formal ISO 27005 process, dedicated risk analyst, GRC platform","Simplified 3x3 matrix, CISO-led, spreadsheet or lightweight GRC"],
        ["Tools","ServiceNow GRC, Archer, OneTrust, Splunk SIEM, CyberArk PAM","Vanta/Drata (automated compliance), MDR service (3-8k€/mo)"],
        ["Certification Scope","Full scope or multi-site (12-36 month journey)","Reduced scope: 1 site or 1 service (6-12 month journey)"],
        ["Budget","€1-5M/year (>5,000 employees)","€30-150k/year all-in (tooling + consultancy + certification)"],
        ["Key Risk","Complexity, organisational silos, regulatory overload","Under-resourcing, founder dependency, no dedicated security staff"],
        ["Certification Body","LRQA, Bureau Veritas, BSI, SGS — full programme","Small CB or combined ISO 27001 + SOC2 Type II approach"],
    ]
    size_t=Table(size_data,colWidths=[95,190,175])
    size_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7.5),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_BLUE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(size_t)
    story.append(Paragraph("Table 7 — PDCA implementation: Large Enterprise vs SME/Mid-Market",ST['caption']))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # PART III — CLAUSES
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("III","ISO 27001 CLAUSES IN DEPTH",
        "Understand, implement and adapt each requirement",DEEP_NAVY))
    story.append(Spacer(1,14))

    # ── CLAUSE 4 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 4","Context of the Organisation",ACCENT_BLUE))
    story.append(Spacer(1,8))
    story.append(InsightBox("Why This Clause Matters",
        "You need a clearer explanation of exactly what business, legal and stakeholder needs your ISMS must address — "
        "and how to define a scope that auditors and clients will trust.",ACCENT_BLUE,LIGHT_BLUE))
    story.append(Spacer(1,8))

    story.append(Paragraph("4.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("4.1","Understand the organisation and its context",
         "Identify internal and external issues relevant to the organisation's purpose that affect the ISMS's ability to achieve its intended outcomes. "
         "This is not a one-off exercise — it must be reviewed when significant changes occur."),
        ("4.2","Understand needs and expectations of interested parties",
         "Identify relevant interested parties (clients, regulators, employees, suppliers, investors, insurers). "
         "Determine their information security requirements. Capture contractual, legal and regulatory obligations explicitly."),
        ("4.3","Determine the scope of the ISMS",
         "Define boundaries clearly: which locations, business units, processes, systems and services are IN scope. "
         "Document exclusions with justifications. The scope must be defensible under external audit scrutiny."),
        ("4.4","Establish and maintain the ISMS",
         "Create, implement, maintain and continually improve the ISMS in accordance with the standard's requirements. "
         "The ISMS must be a real operational system, not a set of documents produced for audit purposes."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_BLUE)); 
    story.append(Spacer(1,10))

    story.append(Paragraph("4.2  Step-by-Step Implementation Guide",ST['section_title']))
    story.append(Paragraph(
        "Context analysis is the most frequently <b>underestimated</b> phase of an ISMS project. "
        "Organisations that rush it produce either an ISMS that is too narrow (leaving critical risks unaddressed) "
        "or too broad (creating unmanageable scope). Here is the expert methodology:", ST['body']))
    story.append(Spacer(1,6))
    impl_steps=[
        ("Step 1\nPESTEL Analysis","2-4 weeks","CISO + Legal + Strategy",
         "Map Political (regulations, geopolitics), Economic (budget constraints), Social (remote work), "
         "Technological (cloud adoption, AI), Environmental (data centre physical risks), Legal (GDPR, DORA, NIS2). "
         "Output: PESTEL matrix feeding directly into risk assessment. Tool: facilitated workshop + shared document."),
        ("Step 2\nSecurity SWOT","1-2 weeks","CISO + DSI + Operations",
         "Strengths (mature SOC, ISO-certified datacentre), Weaknesses (legacy systems, no MFA), "
         "Opportunities (Zero Trust migration, cloud consolidation), Threats (ransomware APT, insider risk). "
         "Output: Security SWOT used as risk assessment input and board communication tool."),
        ("Step 3\nStakeholder Mapping","2 weeks","CISO + Legal + Sales",
         "Use Power/Interest matrix. Identify: Clients (high power), Regulators (high power), "
         "Insurers (medium power), Suppliers (variable). Capture their specific IS requirements. "
         "Output: Stakeholder register with requirements — feeds directly into Clause 6 risk assessment."),
        ("Step 4\nScope Definition","1-2 weeks","CISO + Senior Management",
         "Document what is IN scope (specific sites, systems, services, data types) and OUT of scope (with justification). "
         "Use a logical architecture diagram with ISMS boundary highlighted. "
         "Common scoping strategies: by product (e.g., SaaS platform), by geography (e.g., Paris HQ), "
         "by data type (e.g., customer data). Output: Scope statement — must be reviewed by certification body before Stage 1 audit."),
        ("Step 5\nOngoing Review Process","Per trigger","CISO",
         "Mandatory review triggers: M&A activity, new regulatory requirement, major IT change, security incident, "
         "new key supplier, change in business model. Build this into your ISMS change management procedure (Clause 6.3). "
         "Output: Updated context document with version history."),
    ]
    impl_data=[[Paragraph("STEP",ST['table_header']),Paragraph("DURATION",ST['table_header']),
                Paragraph("TEAM",ST['table_header']),Paragraph("HOW TO DO IT",ST['table_header'])]]
    for step,dur,team,how in impl_steps:
        impl_data.append([Paragraph(step,ST['step_label']),
                          Paragraph(dur,ST['table_cell_c']),
                          Paragraph(team,ST['table_cell']),
                          Paragraph(how,ST['table_cell'])])
    impl_t=Table(impl_data,colWidths=[58,50,100,252])
    impl_style=[
        ('BACKGROUND',(0,0),(-1,0),ACCENT_BLUE),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]
    for i in range(1,len(impl_data)):
        impl_style.append(('BACKGROUND',(0,i),(0,i),ACCENT_BLUE))
        if i%2==0: impl_style.append(('BACKGROUND',(1,i),(-1,i),GREY_BG))
    impl_t.setStyle(TableStyle(impl_style))
    story.append(impl_t)
    story.append(Paragraph("Table 8 — Clause 4 step-by-step implementation with team and duration",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("4.3  Sector-Specific Context Considerations",ST['section_title']))
    for lbl,color,text in [
        ("Energy\n(EDF, Total, Air Liquide)",ACCENT_AMBER,
         "<b>Internal issues:</b> OT/SCADA systems (20-30 year lifecycle), 24/7 operational constraints, IT/OT convergence complexity. "
         "<b>External issues:</b> NIS2 (essential entity obligations), IEC 62443 compliance, geopolitical sabotage risk (state actors). "
         "<b>Key stakeholders:</b> Ministry of Energy, ANSSI, INERIS, network operators (RTE/GRTgaz). "
         "<b>Scope strategy:</b> Separate ICS/SCADA scope from corporate IT scope — different risk profiles, different audit teams."),
        ("Industry\n(Schneider, Airbus, Safran)",INDIGO,
         "<b>Internal issues:</b> IP/R&D protection (patents, CAD files), IT/OT product integration, global supply chain. "
         "<b>External issues:</b> ITAR/EAR export controls, state-sponsored cyber espionage (APT28, APT41), DO-178 (avionics). "
         "<b>Key stakeholders:</b> Defence ministry (DGA), Tier-1/2 suppliers, NATO certification authorities. "
         "<b>Scope strategy:</b> Separate R&D and production scopes with controlled gateways between them."),
        ("Tech\n(Google, Amazon, Capgemini)",ACCENT_BLUE,
         "<b>Internal issues:</b> Microservices architecture, multi-cloud, high staff turnover, product release velocity. "
         "<b>External issues:</b> GDPR, DSA/DMA, Cyber Resilience Act, client contractual IS requirements. "
         "<b>Key stakeholders:</b> Enterprise clients (direct contractual IS obligations), CNIL, investors (ESG/cyber ratings). "
         "<b>Scope strategy:</b> Scope by product/service or by data classification (customer data perimeter)."),
        ("Healthcare\n(AP-HP, Sanofi, Ramsay)",ACCENT_RED,
         "<b>Internal issues:</b> Clinical availability imperative (security must never block care delivery), heterogeneous DPI/PACS/IoT. "
         "<b>External issues:</b> HDS (Hébergement Données Santé) certification, GDPR health data, PGSSI-S, MDR (medical devices). "
         "<b>Key stakeholders:</b> HAS, CNIL, ARS, health insurers, CERT Santé/ANSSI. "
         "<b>Scope strategy:</b> Separate clinical systems scope (high availability focus) from administrative IS scope."),
        ("Finance\n(BNP, AXA, SG)",ACCENT_GREEN,
         "<b>Internal issues:</b> Multi-jurisdictional regulatory complexity, legacy mainframe dependencies, intra-group interconnections. "
         "<b>External issues:</b> DORA (Jan 2025), ACPR/ECB supervision, PCI-DSS v4, SWIFT CSP, EBA Guidelines. "
         "<b>Key stakeholders:</b> ACPR/ECB, Banque de France, counterparty banks, rating agencies, cyber insurers. "
         "<b>Scope strategy:</b> Per legal entity for DORA compliance, consolidated group view for ISO 27001 certification."),
    ]:
        story.append(sector_row(lbl,color,text)); story.append(Spacer(1,3))
    story.append(PageBreak())

    # ── CLAUSE 5 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 5","Leadership — Driving Security from the Top",INDIGO))
    story.append(Spacer(1,8))
    story.append(InsightBox("Leadership Reality Check",
        "In 100+ ISMS missions, the single most common failure point is not a technical control gap — "
        "it is a CISO who cannot get 30 minutes of board time. Clause 5 is the antidote: "
        "it places legal accountability for information security squarely on top management.",INDIGO,LIGHT_PURPLE))
    story.append(Spacer(1,8))

    story.append(Paragraph("5.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("5.1","Leadership and commitment",
         "Top management must demonstrate ongoing commitment: approve the IS policy, integrate ISMS into strategic planning, "
         "allocate adequate resources, promote continual improvement and lead by example. "
         "Auditors will interview C-suite directly — vague commitment is not acceptable."),
        ("5.2","Information security policy",
         "Establish, approve and communicate an IS policy aligned with strategic direction. "
         "Must include security objectives framework, compliance commitment and continual improvement commitment. "
         "Must be available to all staff and relevant interested parties."),
        ("5.3","Roles, responsibilities and authorities",
         "Assign and communicate IS roles. Key roles: CISO/RSSI (policy owner), asset owners (data owners), "
         "process owners (business units), all employees (personal responsibility). "
         "CISO must have direct reporting line to senior leadership — not buried under CTO/DSI."),
    ]:
        story.append(req_row(ref,title,desc,INDIGO))
    story.append(Spacer(1,10))

    story.append(Paragraph("5.2  Information Security Policy — Structure and Content",ST['section_title']))
    story.append(Paragraph(
        "The IS policy is the <b>founding document</b> of your ISMS. "
        "It must be concise (2 pages for leadership + technical annexes), signed by the CEO/MD, "
        "and reviewed annually. Do not confuse it with technical procedures — "
        "it sets direction, not implementation details.", ST['body']))
    story.append(Spacer(1,6))
    policy=[
        ("Section 1: Intent & Context","Why security is strategic for this organisation. "
         "Direct link to business objectives (e.g., 'We handle €Xbn in client assets — security is non-negotiable')."),
        ("Section 2: Scope","Which systems, data, people and locations are covered. Reference to the ISMS scope document."),
        ("Section 3: CIA Principles","Confidentiality, integrity and availability commitments. Need-to-know principle. Defence in depth."),
        ("Section 4: Security Objectives","3-5 SMART objectives (e.g., 'Zero critical vulnerabilities unpatched >72h by Q4 2025')."),
        ("Section 5: Compliance Obligations","Explicit list: GDPR, DORA, NIS2, PCI-DSS, HDS — as applicable to your sector."),
        ("Section 6: Roles & Responsibilities","CISO as policy guardian. Asset owners accountable. Every employee responsible."),
        ("Section 7: CEO/Board Signature","Date, CEO signature — non-negotiable signal of commitment. Refresh annually."),
    ]
    for sec,content in policy: story.append(kv_row(sec,content,ACCENT_TEAL,130))
    story.append(Spacer(1,10))

    story.append(Paragraph("5.3  Three Lines of Defence — Governance Model",ST['section_title']))
    story.append(Paragraph(
        "ISO 27001 integrates naturally into the <b>Three Lines of Defence</b> model, "
        "which is mandatory in regulated sectors (finance, insurance) and strongly recommended elsewhere. "
        "Each line has specific ISMS deliverables:", ST['body']))
    story.append(Spacer(1,6))
    lod_data=[
        [Paragraph("LINE",ST['table_header']),Paragraph("ACTORS",ST['table_header']),
         Paragraph("ISMS ROLE",ST['table_header']),Paragraph("KEY DELIVERABLES",ST['table_header']),
         Paragraph("REPORTING TO",ST['table_header'])],
        [Paragraph("1st Line\nOperations",ParagraphStyle('l',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("IT Ops, DevOps, Business Units, Helpdesk",ST['table_cell']),
         Paragraph("Implement and respect controls. Asset owners. Daily security operations.",ST['table_cell']),
         Paragraph("RACI security matrix. Asset register. Operational procedures. Incident tickets.",ST['table_cell']),
         Paragraph("DSI / CTO",ST['table_cell'])],
        [Paragraph("2nd Line\nOversight",ParagraphStyle('l',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("CISO/RSSI, GRC, Risk Mgmt, DPO, Legal",ST['table_cell']),
         Paragraph("Define framework, manage risks, ensure compliance, monitor 1st line.",ST['table_cell']),
         Paragraph("Security policy, risk register, KPI dashboard, SoA, ISMS documentation.",ST['table_cell']),
         Paragraph("CEO / Board",ST['table_cell'])],
        [Paragraph("3rd Line\nAssurance",ParagraphStyle('l',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Internal Audit, External Auditors, Pentesters, Regulators",ST['table_cell']),
         Paragraph("Independent assurance on ISMS effectiveness. Challenge 1st and 2nd lines.",ST['table_cell']),
         Paragraph("Audit reports, NC findings, management letter, certification opinion.",ST['table_cell']),
         Paragraph("Audit Committee / Board",ST['table_cell'])],
    ]
    lod_t=Table(lod_data,colWidths=[62,107,130,120,41])
    lod_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),
        ('BACKGROUND',(0,1),(0,1),ACCENT_GREEN),('BACKGROUND',(0,2),(0,2),ACCENT_BLUE),('BACKGROUND',(0,3),(0,3),INDIGO),
        ('ROWBACKGROUNDS',(1,1),(-1,-1),[LIGHT_GREEN,LIGHT_BLUE,LIGHT_PURPLE]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(lod_t)
    story.append(Paragraph("Table 9 — Three Lines of Defence integrated into ISO 27001 governance",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("5.4  Making the Business Case to Leadership — Practical Tools",ST['section_title']))
    biz_case=[
        ("ROI Argument","Use Ponemon Institute Cost of a Data Breach report: average breach costs €4.5M. "
         "Compare to ISMS investment (€150k-1M). ROI is typically 3-5x over 3 years. "
         "Frame as insurance premium, not IT cost."),
        ("Regulatory Risk","For regulated sectors: personal liability for directors under GDPR (Art. 83), "
         "DORA (management body accountability), NIS2 (executive personal sanctions). "
         "Make it personal — not abstract regulatory risk."),
        ("Competitive Pressure","Show 2-3 recent client RFPs that required ISO 27001 certification. "
         "Calculate revenue at risk if certification is lost."),
        ("Peer Benchmarking","Reference CISO Benchmark Reports (Cisco, CrowdStrike), sector-specific data. "
         "'All major competitors in our sector are certified — we are the outlier.'"),
        ("Incident Evidence","Use internal near-miss data or anonymised sector incidents. "
         "Concrete examples (CHU Rouen ransomware, Colonial Pipeline) resonate with non-technical boards."),
    ]
    for t,d in biz_case: story.append(kv_row(t,d,ACCENT_AMBER,130))
    story.append(PageBreak())

    # ── CLAUSE 6 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 6","Planning — Risk Management, Objectives & Change",ACCENT_TEAL))
    story.append(Spacer(1,8))

    story.append(Paragraph("6.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("6.1.1","Addressing risks and opportunities",
         "Determine the risks and opportunities that need to be addressed to ensure the ISMS can achieve its intended outcomes, "
         "prevent or reduce undesired effects, and achieve continual improvement."),
        ("6.1.2","Information security risk assessment",
         "Establish and apply a formal risk assessment process: define risk acceptance criteria, identify risks, "
         "analyse (likelihood x impact), evaluate against criteria. Document results. Repeat at planned intervals or when significant changes occur."),
        ("6.1.3","Information security risk treatment",
         "Select risk treatment options (reduce, accept, transfer, avoid). Select Annex A controls. "
         "Produce the Statement of Applicability (SoA) — the most scrutinised document in your certification audit."),
        ("6.2","Information security objectives",
         "Establish SMART security objectives at relevant functions and levels. Document: what, who, how, when, "
         "resources needed and how results will be evaluated."),
        ("6.3","Planning of changes (NEW in 2022)",
         "When the ISMS needs to change, implement changes in a planned manner. "
         "This clause formalises change management as an ISMS requirement — critical for agile organisations."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_TEAL))
    story.append(Spacer(1,10))

    story.append(Paragraph("6.2  Risk Assessment Methodology — ISO 27005 Integrated",ST['section_title']))
    story.append(Paragraph(
        "The risk assessment process is the <b>intellectual core</b> of ISO 27001. "
        "There is no single prescribed methodology — you must define your own and apply it consistently. "
        "Here is the practitioner approach used in 100+ missions:", ST['body']))
    story.append(Spacer(1,6))
    risk_steps=[
        ("Step 1\nAsset Inventory","1-3 weeks","Asset Owners + CISO",
         "Identify all information assets: data (classified by sensitivity), applications, infrastructure, services, people, processes. "
         "Assign a business owner to each asset. Use your CMDB as a starting point but expect significant gaps. "
         "Tool: CMDB, spreadsheet or GRC platform asset module. Output: Asset register with owners."),
        ("Step 2\nThreat & Vulnerability ID","2-4 weeks","CISO + Security Engineers",
         "For each asset: what threats exist (cyberattack, insider, hardware failure, natural disaster, human error)? "
         "What vulnerabilities could be exploited? Use MITRE ATT&CK, ENISA threat landscape, ANSSI advisories. "
         "Tool: Vulnerability scanner (Tenable, Qualys), threat intelligence feeds. Output: Threat/vulnerability matrix."),
        ("Step 3\nRisk Scoring","1-2 weeks","CISO + Risk Manager",
         "Calculate: Risk = Likelihood (1-5) × Impact (1-5). Use consistent criteria for L and I. "
         "Impact dimensions: financial, operational, regulatory, reputational. "
         "Example: Ransomware on production ERP → L=4 (very likely given threat landscape), I=5 (catastrophic) → Risk score=20. "
         "Output: Risk register with scores, risk heat map."),
        ("Step 4\nRisk Treatment","2 weeks","CISO + Risk Committee",
         "For each risk above acceptance threshold: Reduce (implement control), Accept (formal sign-off), "
         "Transfer (cyber insurance, contractual), Avoid (discontinue activity). "
         "Link each treatment to one or more Annex A controls. Output: Risk treatment plan with owners and deadlines."),
        ("Step 5\nStatement of Applicability","1-2 weeks","CISO",
         "List all 93 Annex A controls. For each: Included (Y/N) + justification. "
         "If included: implementation status (planned/partial/full). "
         "If excluded: why (e.g., 'A.7.2 Teleworking — not applicable as all staff work on-site'). "
         "Output: SoA document — the cornerstone of your certification audit."),
        ("Step 6\nRisk Acceptance & Sign-off","1 week","Risk Committee + CEO/Board",
         "Present residual risks (risks remaining after treatment) to risk committee for formal acceptance. "
         "Board-level sign-off on risk appetite. Document formally. "
         "Output: Signed risk acceptance statement — mandatory evidence for certification."),
    ]
    ra_data=[[Paragraph("STEP",ST['table_header']),Paragraph("DURATION",ST['table_header']),
              Paragraph("TEAM",ST['table_header']),Paragraph("HOW TO EXECUTE",ST['table_header'])]]
    for step,dur,team,how in risk_steps:
        ra_data.append([Paragraph(step,ST['step_label']),Paragraph(dur,ST['table_cell_c']),
                        Paragraph(team,ST['table_cell']),Paragraph(how,ST['table_cell'])])
    ra_t=Table(ra_data,colWidths=[58,50,100,252])
    ra_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_TEAL),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]+[('BACKGROUND',(0,i),(0,i),ACCENT_TEAL) for i in range(1,7)]+
    [('BACKGROUND',(1,i),(-1,i),GREY_BG) for i in range(2,7,2)]))
    story.append(ra_t)
    story.append(Paragraph("Table 10 — Risk assessment process: 6-step practitioner methodology",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("6.3  Annex A 2022 — The 93 Controls in 4 Themes",ST['section_title']))
    annexa_data=[
        [Paragraph("THEME",ST['table_header']),Paragraph("REF",ST['table_header']),
         Paragraph("# CONTROLS",ST['table_header']),Paragraph("KEY CONTROLS",ST['table_header']),
         Paragraph("NEW IN 2022",ST['table_header'])],
        [Paragraph("Organisational Controls",ST['table_cell_b']),Paragraph("5.1-5.37",ST['table_cell_c']),
         Paragraph("37",ST['table_cell_c']),
         Paragraph("IS policy, roles, asset mgmt, supplier security, incident mgmt, BCP, compliance",ST['table_cell']),
         Paragraph("Threat intelligence (5.7), cloud services (5.23), IC​T readiness (5.30)",ST['table_cell'])],
        [Paragraph("People Controls",ST['table_cell_b']),Paragraph("6.1-6.8",ST['table_cell_c']),
         Paragraph("8",ST['table_cell_c']),
         Paragraph("Screening, T&Cs, security awareness, confidentiality agreements, remote working",ST['table_cell']),
         Paragraph("Remote working (6.7), reporting events (6.8)",ST['table_cell'])],
        [Paragraph("Physical Controls",ST['table_cell_b']),Paragraph("7.1-7.14",ST['table_cell_c']),
         Paragraph("14",ST['table_cell_c']),
         Paragraph("Physical perimeter, entry controls, equipment security, clear desk/screen, cabling",ST['table_cell']),
         Paragraph("Physical security monitoring (7.4)",ST['table_cell'])],
        [Paragraph("Technological Controls",ST['table_cell_b']),Paragraph("8.1-8.34",ST['table_cell_c']),
         Paragraph("34",ST['table_cell_c']),
         Paragraph("IAM, malware protection, vulnerability mgmt, logging, encryption, SDLC, network security",ST['table_cell']),
         Paragraph("Data masking (8.11), DLP (8.12), monitoring (8.16), secure coding (8.28), web filtering (8.23)",ST['table_cell'])],
    ]
    ax_t=Table(annexa_data,colWidths=[110,42,48,170,90])
    ax_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_TEAL),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG,WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(ax_t)
    story.append(Paragraph("Table 11 — Annex A ISO 27001:2022 (93 controls in 4 themes)",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("6.4  SMART Security Objectives — Examples by Sector",ST['section_title']))
    obj_data=[
        [Paragraph("SECTOR",ST['table_header']),Paragraph("OBJECTIVE",ST['table_header']),
         Paragraph("KPI",ST['table_header']),Paragraph("TARGET",ST['table_header']),Paragraph("DEADLINE",ST['table_header'])],
        ["All sectors","Zero critical vulnerabilities unpatched beyond 72 hours","# critical CVEs >72h open","0","Ongoing"],
        ["All sectors","100% of staff complete annual security awareness training","% staff trained","100%","Dec 2025"],
        ["Energy","OT/IT network segmentation completed on all production sites","# sites with validated segmentation","100%","Q3 2025"],
        ["Finance","DORA-compliant ICT incident management process operational","TLPT completed, regulatory report filed","Pass","Jan 2025"],
        ["Healthcare","HDS certification obtained for patient data hosting environment","HDS audit result","Certified","Q2 2025"],
        ["Tech","Mean Time to Detect (MTTD) security incidents below 1 hour","Average MTTD","<1h","Q4 2025"],
        ["Industry","100% of Tier-1 suppliers assessed with IS questionnaire","% suppliers assessed","100%","Ongoing"],
    ]
    obj_t=Table(obj_data,colWidths=[60,175,120,55,50])
    obj_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),INDIGO),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_BLUE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(obj_t)
    story.append(Paragraph("Table 12 — SMART security objectives examples by sector",ST['caption']))
    story.append(PageBreak())

    # ── CLAUSE 7 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 7","Support — Enabling the ISMS to Function",ACCENT_AMBER))
    story.append(Spacer(1,8))

    story.append(Paragraph("7.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("7.1","Resources",
         "Provide adequate resources for the ISMS: people (FTEs, expertise), technology (tools, licences), "
         "financial (budget) and physical (secure environment). Resources must be assessed at each management review."),
        ("7.2","Competence",
         "Determine required competences, ensure staff are competent, take action where gaps exist, "
         "and retain documented evidence (certifications, training records, performance reviews)."),
        ("7.3","Awareness",
         "All persons under the organisation's control must be aware of: the IS policy, their contribution to ISMS effectiveness, "
         "the implications of non-conformance. Not just security staff — every employee."),
        ("7.4","Communication",
         "Plan internal and external communications: what to communicate, when, to whom, through which channel, by whom. "
         "This includes incident communication, regulatory notifications and client-facing security disclosures."),
        ("7.5","Documented information",
         "Create, control and maintain ISMS documents. Includes: creation/approval workflow, version control, "
         "distribution management, access control, retention and disposal. Documents must be 'current' — not historical."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_AMBER))
    story.append(Spacer(1,10))

    story.append(Paragraph("7.2  Competence Framework — Security Roles Matrix",ST['section_title']))
    comp_data=[
        [Paragraph("ROLE",ST['table_header']),Paragraph("REQUIRED COMPETENCES",ST['table_header']),
         Paragraph("RECOMMENDED CERTIFICATIONS",ST['table_header']),Paragraph("ASSESSMENT METHOD",ST['table_header'])],
        ["CISO/RSSI","Strategic risk management, regulatory literacy, board communication, ISMS governance",
         "CISSP, CISM, ISO 27001 LA, CRISC","Annual board review + 360° peer assessment"],
        ["Security Analyst (L1/L2)","Incident triage, log analysis, SIEM operation, vulnerability scanning",
         "CompTIA Security+, BTL1, CEH, SC-200","Technical assessment + SOC KPI performance"],
        ["Security Engineer","Architecture design, IAM, cloud security, DevSecOps, penetration testing",
         "OSCP, CCSP, AWS Security Specialty, GWAPT","Technical lab assessment + certification"],
        ["Risk & GRC Analyst","Risk assessment (ISO 27005), control testing, audit support, documentation",
         "CRISC, ISO 27001 LA, CIPP/E, CGEIT","Audit quality review + risk register quality score"],
        ["IT Admin / DevOps","Secure configuration, patch management, access management, incident reporting",
         "CompTIA Security+, CIS Benchmarks training","Configuration audit + phishing simulation results"],
        ["All Employees","IS policy, phishing awareness, data handling, reporting obligations",
         "Annual awareness training (LMS certified)","Post-training quiz (>80% pass) + phishing click rate"],
    ]
    comp_t=Table(comp_data,colWidths=[80,140,130,110])
    comp_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),HexColor("#7D6608")),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,LIGHT_AMBER]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_AMBER),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(comp_t)
    story.append(Paragraph("Table 13 — Security competence matrix by role",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("7.3  Security Awareness Programme — Building Real Culture",ST['section_title']))
    aware=[
        ("Frequency","Never rely solely on annual training. Minimum cadence: "
         "All staff quarterly + high-risk profiles monthly (CFO, DG, HR, IT admins, developers)."),
        ("Format","Short e-learning modules (<8 min), simulated phishing, security newsletters, "
         "posters, serious games (gamification), team challenges. Avoid 80-slide PowerPoint sessions."),
        ("Role Customisation","Finance staff → wire fraud, CEO fraud. HR → data privacy, credential sharing. "
         "IT → hardening, privileged access. Developers → secure coding, OWASP Top 10. Executives → social engineering, deepfakes."),
        ("Measurement","Post-training quiz: >80% pass required. Phishing simulation click rate: <5% target. "
         "Training NPS. Track in LMS with exportable evidence for Clause 7.2 compliance."),
        ("Culture Building","Reward and publicise good security behaviour (incident reporting, phishing refusal). "
         "Security champions programme: 1 champion per department. "
         "CISO monthly internal newsletter. Board visibly supports security initiatives."),
    ]
    for k,v in aware: story.append(kv_row(k,v,ACCENT_AMBER,100))
    story.append(Spacer(1,8))

    story.append(Paragraph("7.4  Mandatory Documentation Checklist",ST['section_title']))
    doc_data=[
        [Paragraph("DOCUMENT",ST['table_header']),Paragraph("STATUS",ST['table_header']),
         Paragraph("CLAUSE",ST['table_header']),Paragraph("OWNER",ST['table_header']),Paragraph("REVIEW FREQUENCY",ST['table_header'])],
        ["ISMS Scope Statement","MANDATORY","4.3","CISO","Annual or on major change"],
        ["Information Security Policy","MANDATORY","5.2","CEO + CISO","Annual"],
        ["Risk Assessment Methodology","MANDATORY","6.1.2","CISO","Annual"],
        ["Risk Assessment Results","MANDATORY","6.1.2","Risk Manager","Annual or on change"],
        ["Risk Treatment Plan","MANDATORY","6.1.3","CISO","Annual or on change"],
        ["Statement of Applicability (SoA)","MANDATORY","6.1.3","CISO","Annual"],
        ["Security Objectives","MANDATORY","6.2","CISO + Management","Annual"],
        ["Evidence of Competence","MANDATORY","7.2","HR + CISO","Continuous"],
        ["Monitoring & Measurement Results","MANDATORY","9.1","CISO","Quarterly"],
        ["Internal Audit Programme","MANDATORY","9.2","Internal Audit","Annual"],
        ["Internal Audit Results","MANDATORY","9.2","Internal Auditor","Post each audit"],
        ["Management Review Minutes","MANDATORY","9.3","CISO + Secretary","Annual minimum"],
        ["Non-Conformities & Corrective Actions","MANDATORY","10.1","CISO","Continuous"],
        ["Asset Register","STRONGLY RECOMMENDED","8.1+A.5.9","Asset Owners","Semi-annual"],
        ["Acceptable Use Policy","STRONGLY RECOMMENDED","A.5.10","CISO + Legal","Annual"],
        ["Security Continuity Plan","STRONGLY RECOMMENDED","A.5.30","BCP Manager","Annual + tested"],
        ["Supplier Security Agreements Register","STRONGLY RECOMMENDED","A.5.19-22","TPRM/Legal","Annual"],
        ["ISMS Roles & Responsibilities (RACI)","STRONGLY RECOMMENDED","5.3","CISO + HR","Annual"],
    ]
    doc_t=Table(doc_data,colWidths=[172,90,42,75,81])
    doc_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]
    for i in range(1,len(doc_data)):
        color=LIGHT_AMBER if doc_data[i][1]=="MANDATORY" else LIGHT_GREEN
        tcol=ACCENT_AMBER if doc_data[i][1]=="MANDATORY" else ACCENT_GREEN
        doc_style.extend([('BACKGROUND',(1,i),(1,i),color),('TEXTCOLOR',(1,i),(1,i),tcol),
                          ('FONTNAME',(1,i),(1,i),'Helvetica-Bold')])
        if i%2==0: doc_style.append(('BACKGROUND',(0,i),(0,i),GREY_BG))
        if i%2==0: doc_style.extend([('BACKGROUND',(2,i),(2,i),GREY_BG),('BACKGROUND',(3,i),(-1,i),GREY_BG)])
    doc_t.setStyle(TableStyle(doc_style))
    story.append(doc_t)
    story.append(Paragraph("Table 14 — ISMS documentation checklist (mandatory vs strongly recommended)",ST['caption']))
    story.append(PageBreak())

    # ── CLAUSE 8 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 8","Operation — Putting Security into Practice",ACCENT_RED))
    story.append(Spacer(1,8))

    story.append(Paragraph("8.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("8.1","Operational planning and control",
         "Plan, implement, control and maintain the processes needed to meet ISMS requirements. "
         "Manage planned and unplanned changes. Ensure outsourced processes are controlled as if performed internally."),
        ("8.2","Information security risk assessment",
         "Conduct risk assessments at planned intervals or when significant changes occur. "
         "Retain documented results as evidence of compliance."),
        ("8.3","Information security risk treatment",
         "Implement the approved risk treatment plan. Retain documented evidence of the treatment results. "
         "This is where your SoA becomes operational reality."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_RED))
    story.append(Spacer(1,10))

    story.append(Paragraph("8.2  Key Annex A Controls — Implementation Guide",ST['section_title']))
    story.append(Paragraph(
        "The 93 Annex A controls are the operational heart of ISO 27001. "
        "Below are the most critical controls with concrete implementation guidance and technology solutions:", ST['body']))
    story.append(Spacer(1,6))
    ctrl_data=[
        [Paragraph("CONTROL",ST['table_header']),Paragraph("WHAT IT MEANS IN PRACTICE",ST['table_header']),
         Paragraph("IMPLEMENTATION STEPS",ST['table_header']),Paragraph("TOOLS",ST['table_header'])],
        ["A.5.15 — IAM","Least privilege, MFA everywhere, regular access reviews",
         "1) Audit all accounts 2) Enforce MFA 3) Quarterly access reviews 4) Revoke leavers <1h",
         "Microsoft Entra ID, Okta, CyberArk PAM"],
        ["A.8.7 — Malware Protection","EDR/XDR on all endpoints, email gateway, user training",
         "1) Deploy EDR 2) Configure email filtering 3) Block USB 4) Simulate phishing quarterly",
         "CrowdStrike Falcon, SentinelOne, Proofpoint"],
        ["A.8.8 — Vulnerability Mgmt","Scan, prioritise by CVSS, patch within SLA",
         "1) Weekly infra scan 2) CVSS 9-10 patch <24h 3) CVSS 7-9 patch <72h 4) Track in dashboard",
         "Tenable.io, Qualys, Rapid7, Wiz (cloud)"],
        ["A.8.15 — Logging","Centralise logs, 12-month retention, SIEM alerting",
         "1) Define log sources 2) Ship to SIEM 3) Set alert rules 4) Test monthly 5) Archive 12mo",
         "Splunk, Microsoft Sentinel, Elastic SIEM, QRadar"],
        ["A.8.24 — Cryptography","TLS 1.3 everywhere, AES-256 at rest, PKI management",
         "1) Audit all data flows 2) Enforce TLS 1.3 3) Encrypt databases 4) HSM for keys 5) Certificate lifecycle mgmt",
         "HashiCorp Vault, AWS KMS, Let's Encrypt, Venafi, HSM"],
        ["A.5.23 — Cloud Security","Shared responsibility model, CSPM, cloud access governance",
         "1) Define cloud policy 2) Deploy CSPM 3) Review cloud permissions quarterly 4) Enable GuardDuty/Defender",
         "Prisma Cloud, Wiz, Microsoft Defender for Cloud, AWS Security Hub"],
        ["A.8.20 — Network Security","NGFW, Zero Trust, micro-segmentation, IDS/IPS",
         "1) Firewall rule review quarterly 2) Implement ZTNA 3) Segment IT/OT 4) IDS alerts to SIEM",
         "Palo Alto NGFW, Fortinet, Zscaler ZIA/ZPA, Cisco ISE"],
        ["A.5.30 — ICT Continuity","RTO/RPO defined, BCP tested, immutable backups",
         "1) Define RTO/RPO 2) Identify critical systems 3) Implement failover 4) Test DRP semi-annually 5) Immutable backup",
         "Zerto, Veeam, AWS Backup, Azure Site Recovery"],
        ["A.5.28 — Evidence Collection","Chain of custody, forensic readiness, IR playbooks",
         "1) Define forensic procedures 2) Preserve logs 3) Train IR team 4) Test IR playbook quarterly",
         "Velociraptor, TheHive, MISP, Cortex XSOAR"],
    ]
    ctrl_t=Table(ctrl_data,colWidths=[90,125,145,100])
    ctrl_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_RED),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,LIGHT_RED]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_RED),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(ctrl_t)
    story.append(Paragraph("Table 15 — Key Annex A controls: implementation steps and technology solutions",ST['caption']))
    story.append(Spacer(1,10))

    story.append(Paragraph("8.3  Third-Party Risk Management (TPRM) — Supply Chain Security",ST['section_title']))
    story.append(Paragraph(
        "Outsourcing does not transfer responsibility. ISO 27001 controls A.5.19–A.5.22 "
        "require a <b>continuous, lifecycle-based TPRM process</b>. "
        "This is also directly aligned with DORA Chapter V (ICT third-party risk) and NIS2 Article 21.", ST['body']))
    story.append(Spacer(1,6))
    tprm=[
        ("Phase 1\nPre-contract\nDue Diligence","CISO + Legal + Procurement",
         "IS questionnaire (SIG Lite, CAIQ, custom). Verify certifications (ISO 27001, SOC2 Type II). "
         "Contract clauses: right to audit, 24h incident notification, GDPR DPA, security SLAs. "
         "Risk tiering: Critical/High/Medium/Low based on data sensitivity and operational dependency."),
        ("Phase 2\nOnboarding &\nAccess Control","IT Ops + CISO",
         "Provision access on need-to-know basis only. MFA mandatory. Log all supplier access in SIEM. "
         "Onboarding security briefing. Network segmentation for supplier connections (dedicated VLAN)."),
        ("Phase 3\nOngoing\nMonitoring","TPRM Analyst + CISO",
         "Annual reassessment (or on contract renewal). Security scorecard monitoring (BitSight, SecurityScorecard). "
         "SLA tracking: patch SLAs, incident notification SLAs. Review audit right annually."),
        ("Phase 4\nIncident\nResponse","CISO + Legal + Vendor",
         "Dedicated vendor incident contacts (24/7 for critical suppliers). "
         "Access revocation procedure: <1 hour for critical incidents. "
         "Joint post-mortem. GDPR notification if personal data impacted. Regulatory notification if required."),
        ("Phase 5\nOffboarding","IT Ops + Legal + CISO",
         "Revoke all access within 24h of contract end. Data return/certified destruction. "
         "Close TPRM dossier with final risk assessment. Lessons learned document."),
    ]
    tprm_data=[[Paragraph("PHASE",ST['table_header']),Paragraph("TEAM",ST['table_header']),
                Paragraph("ACTIVITIES & REQUIREMENTS",ST['table_header'])]]
    for phase,team,act in tprm:
        tprm_data.append([Paragraph(phase,ST['step_label']),Paragraph(team,ST['table_cell']),
                          Paragraph(act,ST['table_cell'])])
    tprm_t=Table(tprm_data,colWidths=[68,105,287])
    tprm_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_RED),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),6),
    ]+[('BACKGROUND',(0,i),(0,i),ACCENT_RED) for i in range(1,6)]+
    [('BACKGROUND',(1,i),(-1,i),LIGHT_RED) for i in range(2,6,2)]))
    story.append(tprm_t)
    story.append(Paragraph("Table 16 — TPRM lifecycle: 5-phase process with team responsibilities",ST['caption']))
    story.append(PageBreak())

    # ── CLAUSE 9 ─────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 9","Performance Evaluation — Measure, Monitor, Improve",ACCENT_BLUE))
    story.append(Spacer(1,8))

    story.append(Paragraph("9.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("9.1","Monitoring, measurement, analysis and evaluation",
         "Determine what to monitor and measure, how and when to do it, and who analyses and evaluates results. "
         "Retain documented evidence. This must go beyond annual snapshots — create a real-time security dashboard."),
        ("9.2","Internal audit",
         "Plan and conduct internal audits at planned intervals. Auditors must be independent of audited areas. "
         "Report results to management. Retain records. Non-conformities must generate corrective actions."),
        ("9.3","Management review",
         "Top management must review the ISMS at planned intervals against a defined agenda. "
         "Review outputs must include decisions on continual improvement opportunities and ISMS changes. "
         "Minutes must be retained as documented evidence."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_BLUE))
    story.append(Spacer(1,10))

    story.append(Paragraph("9.2  ISMS KPI Dashboard — Actionable Metrics",ST['section_title']))
    story.append(Paragraph(
        "KPIs must be <b>actionable</b> (someone can act on them), <b>measurable</b> (automated where possible) "
        "and <b>reported at the right level</b> (operational KPIs weekly for SOC, strategic KPIs monthly for CISO, "
        "risk indicators quarterly for Board).", ST['body']))
    story.append(Spacer(1,6))
    kpi_data=[
        [Paragraph("CATEGORY",ST['table_header']),Paragraph("KPI",ST['table_header']),
         Paragraph("TARGET",ST['table_header']),Paragraph("FREQUENCY",ST['table_header']),
         Paragraph("AUDIENCE",ST['table_header'])],
        ["Vulnerability Mgmt","Critical CVEs unpatched >72h","0","Weekly","SOC + CISO"],
        ["Vulnerability Mgmt","% assets scanned (infra + cloud + apps)",">95%","Monthly","CISO"],
        ["Incident Response","Mean Time to Detect (MTTD)","<4h (target <1h)","Monthly","SOC + CISO"],
        ["Incident Response","Mean Time to Respond (MTTR) — critical","<1h","Monthly","CISO + COO"],
        ["Incident Response","# major security incidents","0 critical","Monthly","CISO + Board"],
        ["Compliance","% Annex A controls fully implemented",">90%","Quarterly","CISO + Audit"],
        ["Compliance","Open audit NCs >30 days old","<3","Monthly","CISO + Audit Ctte"],
        ["Awareness","% staff completed annual security training","100%","Quarterly","HR + CISO"],
        ["Awareness","Phishing simulation click rate","<5%","Quarterly","CISO"],
        ["Resilience","DRP test RTO achieved","<stated RTO","Semi-annual","CTO + CISO + Board"],
        ["TPRM","% critical suppliers assessed annually","100%","Annual","CISO + Procurement"],
        ["IAM","% inactive accounts (>90d) deactivated","100%","Monthly","IT Ops + CISO"],
        ["Cloud","% cloud resources with no critical misconfiguration",">99%","Weekly","Cloud Sec + CISO"],
        ["Change Mgmt","% changes with security review before deployment","100%","Monthly","CISO + CAB"],
    ]
    kpi_t=Table(kpi_data,colWidths=[88,165,75,65,67])
    kpi_style=[
        ('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]
    cat_map={'Vulnerability Mgmt':LIGHT_BLUE,'Incident Response':LIGHT_RED,'Compliance':LIGHT_TEAL,
             'Awareness':LIGHT_AMBER,'Resilience':LIGHT_GREEN,'TPRM':GREY_BG,'IAM':LIGHT_BLUE,
             'Cloud':LIGHT_TEAL,'Change Mgmt':LIGHT_PURPLE}
    for i in range(1,len(kpi_data)):
        bg=cat_map.get(kpi_data[i][0],WHITE)
        kpi_style.append(('BACKGROUND',(0,i),(0,i),bg))
    kpi_t.setStyle(TableStyle(kpi_style))
    story.append(kpi_t)
    story.append(Paragraph("Table 17 — ISMS KPI dashboard: 14 actionable indicators by category and audience",ST['caption']))
    story.append(Spacer(1,10))

    story.append(Paragraph("9.3  Internal Audit — Expert Methodology",ST['section_title']))
    audit_phases=[
        ("Phase 1\nProgramme Design","Programme covers all ISMS clauses and Annex A domains across a 3-year rolling cycle. "
         "High-risk areas (access management, cloud, TPRM) audited annually. "
         "Scope: defined by risk level, prior findings, regulatory requirements. "
         "Output: Annual audit programme — approved by management."),
        ("Phase 2\nAudit Preparation","Documentary review: policies, procedures, previous findings, KPI reports. "
         "Prepare tailored audit checklist (clause-by-clause + Annex A control testing). "
         "Pre-notification to auditee 2 weeks in advance. "
         "Independence check: auditor must have no operational responsibility in the audited area."),
        ("Phase 3\nFieldwork Execution","Evidence collection methods: structured interviews, direct observation, "
         "document and record review, technical testing (e.g., verify patch levels, test access controls). "
         "Auditor principle: collect objective evidence — never accept assertions without proof. "
         "Duration: typically 1-3 days per audit scope depending on complexity."),
        ("Phase 4\nFinding Classification","Major NC: clause requirement not met or control absent — blocks certification. "
         "Minor NC: isolated gap with limited impact — does not block certification but requires corrective action. "
         "Observation: opportunity for improvement — no mandatory action. "
         "Strong practice: should be highlighted to the organisation and certification body."),
        ("Phase 5\nCorrective Action","Each NC: root cause analysis (see Clause 10), corrective action plan with owner and deadline, "
         "effectiveness verification at next audit. "
         "Track in corrective action register. Report status monthly to CISO, quarterly to management."),
    ]
    for phase,desc in audit_phases: story.append(kv_row(phase,desc,ACCENT_BLUE,120))
    story.append(Spacer(1,8))

    story.append(Paragraph("9.4  Management Review — Agenda and Decision Framework",ST['section_title']))
    mgmt_data=[
        [Paragraph("AGENDA ITEM",ST['table_header']),Paragraph("CONTENT",ST['table_header']),
         Paragraph("REQUIRED INPUT",ST['table_header']),Paragraph("EXPECTED OUTPUT",ST['table_header'])],
        ["1. Previous actions","Status of decisions from last review","Action tracker","Close/escalate actions"],
        ["2. Context changes","New regulations, threats, M&A, technology changes","PESTEL update, threat intel","Update ISMS scope/policy if needed"],
        ["3. ISMS performance","KPI dashboard, trend analysis vs objectives","CISO monthly reports","Assess objective achievement"],
        ["4. Audit results","Internal audit findings, external audit observations","Audit reports, NC tracker","Approve corrective action plans"],
        ["5. Stakeholder feedback","Client requests, regulator findings, supplier issues","Contracts, regulatory letters","Update stakeholder requirements"],
        ["6. Risk management","Top risks, risk register changes, residual risk","Updated risk register","Adjust risk appetite if needed"],
        ["7. Resources","Budget performance, FTE gaps, tool needs","Budget report, HR data","Approve additional resources"],
        ["8. Strategic decisions","ISMS objectives for next period, major investments","CISO proposal","Board minutes with decisions"],
    ]
    mgmt_t=Table(mgmt_data,colWidths=[95,145,125,95])
    mgmt_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_BLUE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(mgmt_t)
    story.append(Paragraph("Table 18 — Management review: agenda, inputs and expected decisions",ST['caption']))
    story.append(PageBreak())

    # ── CLAUSE 10 ────────────────────────────────────────────────────
    story.append(ChapterBanner("Clause 10","Improvement — Continuous Evolution of Security",ACCENT_GREEN))
    story.append(Spacer(1,8))

    story.append(Paragraph("10.1  What the Standard Requires",ST['section_title']))
    for ref,title,desc in [
        ("10.1","Nonconformity and corrective action",
         "When a nonconformity occurs: react (contain if possible), manage consequences, determine root cause, "
         "implement corrective actions to prevent recurrence, evaluate action effectiveness, update risks if needed. "
         "Retain documented evidence at each step."),
        ("10.2","Continual improvement",
         "Continually improve the suitability, adequacy and effectiveness of the ISMS. "
         "This is a culture and behaviour requirement — not a specific control. "
         "The ISMS must demonstrably improve over time, not simply repeat the same activities annually."),
    ]:
        story.append(req_row(ref,title,desc,ACCENT_GREEN))
    story.append(Spacer(1,10))

    story.append(Paragraph("10.2  Root Cause Analysis — Choosing the Right Method",ST['section_title']))
    rca_data=[
        [Paragraph("TECHNIQUE",ST['table_header']),Paragraph("WHEN TO USE",ST['table_header']),
         Paragraph("METHOD",ST['table_header']),Paragraph("SECURITY EXAMPLE",ST['table_header'])],
        ["5 Whys","Simple or recurring incidents (low complexity)",
         "Ask 'Why?' 5 times from the symptom to reach root cause",
         "Phishing success → Why? No MFA → Why? Not enforced on legacy apps → Why? Technical constraint → Fix: prioritise legacy MFA project"],
        ["Ishikawa (Fishbone / 5M)","Complex multi-cause incidents",
         "Map causes by category: Method, Machine, Manpower, Measurement, Material, Environment",
         "Data leak: insufficient classification policy (Method) + misconfigured DLP (Machine) + untrained staff (Manpower)"],
        ["Fault Tree Analysis","Critical / systemic failures",
         "Top-down decomposition from the failure event to contributing root causes",
         "BCP failure: power outage AND backup generator failure AND no offsite data centre"],
        ["Attack Timeline Analysis","Confirmed security incidents",
         "Reconstruct full attack chronology from first compromise to detection",
         "Ransomware: phishing (Day 1) → persistence (Day 3) → lateral movement (Week 2) → encryption (Week 4)"],
        ["RCSA Integration (Finance)","Regulatory environments (DORA, ACPR)",
         "Link IS NCs to Risk & Control Self Assessment process — dual governance benefit",
         "Access control NC linked to RCSA operational risk event — single remediation for both frameworks"],
    ]
    rca_t=Table(rca_data,colWidths=[75,90,130,165])
    rca_t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),ACCENT_GREEN),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,LIGHT_GREEN]),
        ('GRID',(0,0),(-1,-1),0.3,GREY_MID),('FONTNAME',(0,0),(-1,-1),'Helvetica'),
        ('FONTSIZE',(0,0),(-1,-1),7),('FONTNAME',(0,1),(0,-1),'Helvetica-Bold'),
        ('TEXTCOLOR',(0,1),(0,-1),ACCENT_GREEN),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(rca_t)
    story.append(Paragraph("Table 19 — Root cause analysis techniques for ISMS nonconformities",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("10.3  ISMS Maturity Model — Where Are You?",ST['section_title']))
    mat_data=[
        [Paragraph("LEVEL",ST['table_header']),Paragraph("NAME",ST['table_header']),
         Paragraph("CHARACTERISTICS",ST['table_header']),Paragraph("TYPICAL PROFILE",ST['table_header']),
         Paragraph("PRIORITY ACTION",ST['table_header'])],
        [Paragraph("1",ParagraphStyle('ml',fontSize=10,fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Initial",ST['table_cell']),
         Paragraph("Reactive, ad hoc, no formal processes, security by individual heroics",ST['table_cell']),
         Paragraph("Micro-enterprise, no dedicated security staff",ST['table_cell']),
         Paragraph("Hire/appoint vCISO. Complete basic PESTEL + risk assessment.",ST['table_cell'])],
        [Paragraph("2",ParagraphStyle('ml',fontSize=10,fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Repeatable",ST['table_cell']),
         Paragraph("Basic processes exist but undocumented, inconsistent, person-dependent",ST['table_cell']),
         Paragraph("SME with IT manager, some security policies",ST['table_cell']),
         Paragraph("Document key processes. MFA everywhere. Basic risk register.",ST['table_cell'])],
        [Paragraph("3",ParagraphStyle('ml',fontSize=10,fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Defined",ST['table_cell']),
         Paragraph("ISMS documented, PDCA operational, ISO 27001 certifiable, risk-based approach",ST['table_cell']),
         Paragraph("ETI/Mid-cap with dedicated CISO, certification achieved",ST['table_cell']),
         Paragraph("Obtain certification. Build SOC capability. Formalise TPRM.",ST['table_cell'])],
        [Paragraph("4",ParagraphStyle('ml',fontSize=10,fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Managed",ST['table_cell']),
         Paragraph("KPI-driven, data-informed decisions, mature TPRM, threat intelligence integrated",ST['table_cell']),
         Paragraph("Large enterprise with SOC, structured GRC team",ST['table_cell']),
         Paragraph("Zero Trust architecture. CTI programme. TIBER/TLPT.",ST['table_cell'])],
        [Paragraph("5",ParagraphStyle('ml',fontSize=10,fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Optimised",ST['table_cell']),
         Paragraph("Security as business enabler, innovation-driven, proactive threat hunting, strong cyber culture",ST['table_cell']),
         Paragraph("Tier-1 bank, major tech/telco, national critical infrastructure",ST['table_cell']),
         Paragraph("Contribute to sector threat intelligence. Invest in post-quantum cryptography.",ST['table_cell'])],
    ]
    mat_t=Table(mat_data,colWidths=[35,65,165,120,75])
    mat_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),5),
    ]
    for i,color in enumerate([ACCENT_RED,ACCENT_AMBER,ACCENT_GREEN,ACCENT_BLUE,ACCENT_TEAL]):
        mat_style.append(('BACKGROUND',(0,i+1),(0,i+1),color))
        if i%2==0: mat_style.append(('BACKGROUND',(1,i+1),(-1,i+1),GREY_BG))
    mat_t.setStyle(TableStyle(mat_style))
    story.append(mat_t)
    story.append(Paragraph("Table 20 — ISMS Maturity Model: 5 levels with profile and priority actions",ST['caption']))
    story.append(Spacer(1,8))

    story.append(Paragraph("10.4  36-Month Improvement Roadmap",ST['section_title']))
    road_data=[
        [Paragraph("HORIZON",ST['table_header']),Paragraph("PRIORITIES",ST['table_header']),
         Paragraph("GOVERNANCE MILESTONES",ST['table_header']),Paragraph("SUCCESS INDICATORS",ST['table_header'])],
        [Paragraph("Short Term\n0-6 months",ParagraphStyle('h',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Fix all major NCs. MFA on all critical access. "
                   "Complete mandatory documentation. First phishing simulation.",ST['table_cell']),
         Paragraph("ISMS Steering Committee established. First internal audit completed. "
                   "Management review conducted.",ST['table_cell']),
         Paragraph("0 major NCs open. Training rate >80%. "
                   "Mock audit passed. Scope agreed with CB.",ST['table_cell'])],
        [Paragraph("Medium Term\n6-18 months",ParagraphStyle('h',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("ISO 27001 certification achieved. SOC or MDR operational. "
                   "TPRM programme launched. KPI dashboard live.",ST['table_cell']),
         Paragraph("Stage 1 + Stage 2 certification audit completed. "
                   "Monthly security steering meeting established.",ST['table_cell']),
         Paragraph("ISO 27001 certificate obtained. MTTD <4h. "
                   "TPRM covering top 80% critical suppliers.",ST['table_cell'])],
        [Paragraph("Long Term\n18-36 months",ParagraphStyle('h',fontSize=8,fontName='Helvetica-Bold',
                    textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Zero Trust architecture. CTI programme. "
                   "TIBER-EU / TLPT if required. ISMS scope expansion.",ST['table_cell']),
         Paragraph("Annual surveillance audits passed. Maturity level 4 achieved. "
                   "Board cyber risk report established.",ST['table_cell']),
         Paragraph("Maturity level 4. NIS2/DORA fully compliant. "
                   "TLPT passed. Cyber culture measurable.",ST['table_cell'])],
    ]
    road_t=Table(road_data,colWidths=[78,160,130,92])
    rd_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LEFTPADDING',(0,0),(-1,-1),6),
    ]
    for i,c in enumerate([ACCENT_AMBER,ACCENT_BLUE,ACCENT_TEAL]):
        rd_style.append(('BACKGROUND',(0,i+1),(0,i+1),c))
        if i%2==0: rd_style.append(('BACKGROUND',(1,i+1),(-1,i+1),GREY_BG))
    road_t.setStyle(TableStyle(rd_style))
    story.append(road_t)
    story.append(Paragraph("Table 21 — 36-month ISMS improvement roadmap with governance milestones",ST['caption']))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # PART IV — SECTOR DEPLOYMENT
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("IV","SECTOR & SIZE DEPLOYMENT GUIDE",
        "Common foundation, sector divergences and sizing the ISMS",DEEP_NAVY))
    story.append(Spacer(1,14))

    story.append(ChapterBanner("Section A","Cross-Sector Common Foundation — Universal Baseline",ACCENT_BLUE))
    story.append(Spacer(1,8))
    story.append(Paragraph(
        "Before examining sector divergences, it is critical to understand what is <b>universal across all sectors</b>. "
        "These foundational elements must be in place regardless of industry, size or geography:", ST['body']))
    story.append(Spacer(1,6))
    common=[
        ("All sectors","MFA on all privileged and remote access accounts — no exceptions, no legacy exemptions."),
        ("All sectors","Documented and tested Incident Response Plan (IRP) — minimum annual tabletop exercise."),
        ("All sectors","Annual security awareness training for 100% of staff — with evidence retained."),
        ("All sectors","Vulnerability scanning on all internet-facing assets — monthly minimum, weekly preferred."),
        ("All sectors","Data classification policy — at minimum 3 levels: Public, Internal, Confidential/Restricted."),
        ("All sectors","Asset register — every system, data type and service with an identified owner."),
        ("All sectors","Supplier security clauses in contracts — IS requirements, right to audit, incident notification."),
        ("All sectors","Documented business continuity plan with tested RTO/RPO for critical systems."),
        ("All sectors","Password policy enforcement via technical controls (SSO, password manager) — not just policy."),
        ("All sectors","Patch management SLA: Critical CVE <24h, High CVE <72h, Medium CVE <30 days."),
    ]
    for sec,item in common: story.append(kv_row(item,"",ACCENT_BLUE,400))
    story.append(Spacer(1,2))
    story.append(Paragraph("Note: Items above represent the non-negotiable baseline. Sector-specific additions follow below.",
                           ParagraphStyle('note',fontSize=7.5,fontName='Helvetica-Oblique',textColor=GREY_TEXT,
                                         alignment=TA_CENTER)))
    story.append(Spacer(1,10))

    story.append(ChapterBanner("Sections B-F","Sector-Specific Deployment — Divergences and Priorities",INDIGO))
    story.append(Spacer(1,8))
    synth_data=[
        [Paragraph("SECTOR",ST['table_header']),Paragraph("UNIQUE RISKS",ST['table_header']),
         Paragraph("REGULATIONS",ST['table_header']),Paragraph("ISMS PRIORITIES",ST['table_header']),
         Paragraph("DIVERGENCES FROM BASELINE",ST['table_header']),Paragraph("CRITICAL PITFALLS",ST['table_header'])],
        [Paragraph("Energy\nEDF, Total,\nAir Liquide",ParagraphStyle('ss',fontSize=7,
                    fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("OT/SCADA unavailability, physical sabotage, state-sponsored attacks",ST['table_cell']),
         Paragraph("NIS2, IEC 62443, NERC CIP, ANSSI essential entity",ST['table_cell']),
         Paragraph("IT/OT segmentation. OT patch windows (maintenance only). 24/7 availability >security. Industrial BCP.",ST['table_cell']),
         Paragraph("Standard IT scanners cannot run on OT. Availability always trumps confidentiality. Separate risk registers per domain.",ST['table_cell']),
         Paragraph("Applying IT controls directly on OT. Neglecting physical security of substations/plants.",ST['table_cell'])],
        [Paragraph("Industry\nSchneider,\nAirbus, Safran",ParagraphStyle('ss',fontSize=7,
                    fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("IP theft (state APT), supply chain compromise, embedded product security",ST['table_cell']),
         Paragraph("ITAR/EAR, DO-178C, EN 9100, Cyber Resilience Act",ST['table_cell']),
         Paragraph("R&D network isolation. Tier-1/2 supplier TPRM. Product security (DevSecOps). Export control compliance.",ST['table_cell']),
         Paragraph("R&D and production scopes must be separated. Product security lifecycle is additional to corporate ISMS.",ST['table_cell']),
         Paragraph("Over-broad initial scope. Underestimating embedded product security requirements.",ST['table_cell'])],
        [Paragraph("Tech\nGoogle,\nAmazon,\nCapgemini",ParagraphStyle('ss',fontSize=7,
                    fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Rapid release cycles, cloud misconfiguration, insider threat, client data breaches",ST['table_cell']),
         Paragraph("GDPR, SOC2, CCPA, DSA/DMA, Cyber Resilience Act, client SLAs",ST['table_cell']),
         Paragraph("DevSecOps gates. Cloud CSPM. SBOM. Real-time monitoring. Transparent incident disclosure.",ST['table_cell']),
         Paragraph("Documentation must keep pace with agile releases. Living ISMS documents in version control (Git). Automated evidence collection.",ST['table_cell']),
         Paragraph("Documentation obsolescence in fast release cycles. Treating ISO 27001 as incompatible with agility.",ST['table_cell'])],
        [Paragraph("Healthcare\nAP-HP,\nSanofi,\nRamsay",ParagraphStyle('ss',fontSize=7,
                    fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("Patient data breach, clinical system unavailability, ransomware on medical devices",ST['table_cell']),
         Paragraph("HDS, GDPR health, PGSSI-S, MDR (medical devices), CERT Santé",ST['table_cell']),
         Paragraph("HDS certification. Clinical BCP (RTO<4h). Emergency access bypass controls. Medical IoT isolation.",ST['table_cell']),
         Paragraph("Security must never block clinical care — emergency bypass procedures are mandatory. HDS is separate certification from ISO 27001.",ST['table_cell']),
         Paragraph("Overly restrictive access controls blocking urgent care. Neglecting medical device (IoT) security.",ST['table_cell'])],
        [Paragraph("Finance\nBNP, AXA,\nSoc. Gen.",ParagraphStyle('ss',fontSize=7,
                    fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
         Paragraph("APT financial fraud, systemic interconnection risk, regulatory scrutiny, ransomware",ST['table_cell']),
         Paragraph("DORA (Jan 2025), ACPR/ECB, PCI-DSS v4, SWIFT CSP, TIBER-EU, EBA GL",ST['table_cell']),
         Paragraph("DORA ICT risk management. TLPT (TIBER-EU) annual. SOC 24/7. TPRM for cloud/critical ICT. Regulatory breach notification (4h/72h/1month).",ST['table_cell']),
         Paragraph("DORA requires per-entity ICT risk framework — ISO 27001 covers ISMS but DORA has additional specific requirements. RCSA integration essential.",ST['table_cell']),
         Paragraph("Equating DORA compliance with security maturity. Siloing IS risk from operational risk.",ST['table_cell'])],
    ]
    synth_t=Table(synth_data,colWidths=[52,88,75,105,92,48])
    synth_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),6.5),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),4),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,GREY_BG,WHITE,GREY_BG,WHITE]),
    ]
    for i,c in enumerate([ACCENT_AMBER,INDIGO,ACCENT_BLUE,ACCENT_RED,ACCENT_GREEN]):
        synth_style.append(('BACKGROUND',(0,i+1),(0,i+1),c))
    synth_t.setStyle(TableStyle(synth_style))
    story.append(synth_t)
    story.append(Paragraph("Table 22 — Sector deployment matrix: risks, regulations, priorities and pitfalls",ST['caption']))
    story.append(Spacer(1,12))

    story.append(ChapterBanner("Section G","Large Enterprise vs SME/ETI — Complete Deployment Guide",ACCENT_TEAL))
    story.append(Spacer(1,8))
    bigcap=[
        "CISO/RSSI with COMEX mandate, dedicated GRC team (5-15 FTE minimum)",
        "Integrated GRC platform (ServiceNow GRC, OneTrust, Archer, Diligent)",
        "Internal or hybrid SOC with SIEM/SOAR (Splunk, Microsoft Sentinel, IBM QRadar)",
        "Structured TPRM programme with continuous scoring (BitSight, SecurityScorecard, ProcessUnity)",
        "Independent internal security audit + annual external pentest + TLPT if required (finance/energy)",
        "Monthly Security Steering Committee + quarterly Risk Committee + annual Board cyber review",
        "Budget: €1-5M/year for organisations >5,000 employees (tools + team + audits + certifications)",
        "Certification timeline: 12-18 months for partial scope, 24-36 months for full enterprise scope",
        "Regulatory reporting infrastructure: automated regulatory notification workflows (GDPR/DORA/NIS2)",
        "Threat intelligence programme: CTI team or managed CTI service, ISAC membership",
    ]
    sme=[
        "vCISO (virtual CISO) or part-time RSSI (1-2 days/week) — ANSSI ExpertCyber label recommended",
        "Lightweight GRC tool: Vanta, Drata, Tugboat Logic — automated compliance evidence collection",
        "Managed Detection & Response (MDR) outsourced: €3-8k/month for 24/7 coverage",
        "Simplified TPRM: annual questionnaire for top 10 critical suppliers, contract clauses reviewed",
        "Internal audit by external consultant (1-2 days/year) + targeted pentest (reduced scope)",
        "Semi-annual management review, monthly RSSI report to CEO",
        "Budget: €30-150k/year all-in (tools + vCISO + consultant + certification)",
        "Certification timeline: 6-12 months on reduced scope (1 site, 1 product/service)",
        "Regulatory compliance via DPO (GDPR) and legal counsel — automated where possible",
        "Threat intel via free feeds: ANSSI, ENISA, CISA advisories — no dedicated team needed",
    ]
    hdr=Table([[Paragraph("LARGE ENTERPRISE (>1,000 employees)",ParagraphStyle('gc',fontSize=9,
                fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER)),
                Paragraph("SME / MID-MARKET (<500 employees)",ParagraphStyle('sm',fontSize=9,
                fontName='Helvetica-Bold',textColor=WHITE,alignment=TA_CENTER))]],
              colWidths=[232,228])
    hdr.setStyle(TableStyle([('BACKGROUND',(0,0),(0,0),NAVY),('BACKGROUND',(1,0),(1,0),ACCENT_TEAL),
        ('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story.append(hdr)
    for i,(b,s) in enumerate(zip(bigcap,sme)):
        bg_b=LIGHT_BLUE if i%2==0 else WHITE; bg_s=LIGHT_TEAL if i%2==0 else WHITE
        row=Table([[Paragraph(f"• {b}",ParagraphStyle('bi',fontSize=7.5,fontName='Helvetica',
                              textColor=HexColor("#2C3E50"),leading=11)),
                    Paragraph(f"• {s}",ParagraphStyle('si',fontSize=7.5,fontName='Helvetica',
                              textColor=HexColor("#2C3E50"),leading=11))]],
                 colWidths=[232,228])
        row.setStyle(TableStyle([('BACKGROUND',(0,0),(0,0),bg_b),('BACKGROUND',(1,0),(1,0),bg_s),
            ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
            ('LEFTPADDING',(0,0),(-1,-1),10),('VALIGN',(0,0),(-1,-1),'TOP'),
            ('LINEBELOW',(0,0),(-1,-1),0.3,GREY_LIGHT)]))
        story.append(row)
    story.append(Paragraph("Table 23 — Complete ISMS deployment guide: Large Enterprise vs SME/Mid-Market",ST['caption']))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════
    # PART V — CERTIFICATION CHECKLIST
    # ══════════════════════════════════════════════════════════════════
    story.append(SectionBanner("V","CERTIFICATION READINESS CHECKLIST",
        "Everything you must have in place before your Stage 2 audit",INDIGO))
    story.append(Spacer(1,14))
    story.append(InsightBox("Expert Tip",
        "After 100+ ISO 27001 missions: 90% of certification audit failures come from 3 causes — "
        "(1) SoA not aligned with actual risk assessment, (2) internal audit not completed before Stage 2, "
        "(3) management review not conducted. These are all procedural, not technical failures.",
        ACCENT_AMBER,LIGHT_AMBER))
    story.append(Spacer(1,10))

    chk=[
        ("Cl. 4","MANDATORY","ISMS scope formally documented with justified exclusions"),
        ("Cl. 4","MANDATORY","Context analysis documented (PESTEL + SWOT or equivalent)"),
        ("Cl. 4","MANDATORY","Stakeholder register with their IS requirements captured"),
        ("Cl. 5","MANDATORY","IS policy approved and signed by top management (CEO/MD)"),
        ("Cl. 5","MANDATORY","Security roles and responsibilities formally assigned (RACI)"),
        ("Cl. 5","MANDATORY","CISO/RSSI appointment formally documented with authority defined"),
        ("Cl. 6","MANDATORY","Formal risk assessment methodology document approved"),
        ("Cl. 6","MANDATORY","Risk register completed with likelihood×impact scores for all assets"),
        ("Cl. 6","MANDATORY","Risk treatment plan with owners, actions and deadlines approved"),
        ("Cl. 6","MANDATORY","Statement of Applicability (SoA) covering all 93 Annex A controls"),
        ("Cl. 6","MANDATORY","Security objectives documented (SMART format)"),
        ("Cl. 6","MANDATORY","Residual risks formally accepted by risk committee/board"),
        ("Cl. 7","MANDATORY","Evidence of competence retained for all security-relevant roles"),
        ("Cl. 7","MANDATORY","Security awareness programme executed with measurable outcomes"),
        ("Cl. 7","MANDATORY","All mandatory ISMS documents created, version-controlled and approved"),
        ("Cl. 8","MANDATORY","Annex A controls implemented per SoA, with evidence of operation"),
        ("Cl. 8","MANDATORY","Supplier contracts include IS requirements for critical vendors"),
        ("Cl. 9","MANDATORY","At least 1 complete internal audit cycle completed and documented"),
        ("Cl. 9","MANDATORY","Management review conducted with documented minutes and decisions"),
        ("Cl. 9","MANDATORY","KPI measurement in place with minimum 3 months of data"),
        ("Cl. 10","MANDATORY","All major NCs from internal audit have corrective action plans"),
        ("Cl. 10","MANDATORY","Continual improvement process demonstrably active (not just stated)"),
        ("BONUS","RECOMMENDED","DRP/BCP tested within 12 months with documented results"),
        ("BONUS","RECOMMENDED","External penetration test completed with remediation actions underway"),
        ("BONUS","RECOMMENDED","Cyber insurance policy aligned with risk treatment decisions"),
        ("BONUS","RECOMMENDED","Regulatory mapping document showing ISO 27001 alignment to sector regs"),
    ]
    chk_data=[[Paragraph("CLAUSE",ST['table_header']),Paragraph("STATUS",ST['table_header']),
               Paragraph("CERTIFICATION READINESS CHECKPOINT",ST['table_header']),
               Paragraph("AUDITOR'S FOCUS",ST['table_header'])]]
    auditor_notes={
        "ISMS scope formally documented with justified exclusions":"Will exclusions hold under scrutiny?",
        "IS policy approved and signed by top management (CEO/MD)":"Will interview CEO to verify real commitment.",
        "Statement of Applicability (SoA) covering all 93 Annex A controls":"Most scrutinised document. Every N/A must be justified.",
        "At least 1 complete internal audit cycle completed and documented":"Mandatory before Stage 2. Non-negotiable.",
        "Management review conducted with documented minutes and decisions":"Will verify decisions are acted upon.",
        "All major NCs from internal audit have corrective action plans":"Major NC = potential certification blocker.",
    }
    for clause,status,item in chk:
        note=auditor_notes.get(item,"Evidence required")
        chk_data.append([
            Paragraph(clause,ParagraphStyle('cr',fontSize=7.5,fontName='Helvetica-Bold',
                       textColor=ACCENT_BLUE,alignment=TA_CENTER)),
            Paragraph(status,ParagraphStyle('cs',fontSize=6.5,fontName='Helvetica-Bold',
                       textColor=ACCENT_AMBER if status=="MANDATORY" else ACCENT_GREEN,alignment=TA_CENTER)),
            Paragraph(item,ParagraphStyle('ci',fontSize=7.5,fontName='Helvetica',
                       textColor=HexColor("#2C3E50"),leading=10)),
            Paragraph(note,ParagraphStyle('cn',fontSize=7,fontName='Helvetica-Oblique',
                       textColor=GREY_TEXT,leading=10)),
        ])
    chk_t=Table(chk_data,colWidths=[42,72,265,81])
    chk_style=[
        ('BACKGROUND',(0,0),(-1,0),DEEP_NAVY),('GRID',(0,0),(-1,-1),0.3,GREY_MID),
        ('FONTNAME',(0,0),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),7.5),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),
    ]
    for i in range(1,len(chk_data)):
        if i%2==0: chk_style.append(('BACKGROUND',(0,i),(-1,i),GREY_BG))
    chk_t.setStyle(TableStyle(chk_style))
    story.append(chk_t)
    story.append(Paragraph("Table 24 — Certification readiness checklist with auditor focus areas",ST['caption']))

    story.append(Spacer(1,14))
    story.append(HRFlowable(width="100%",thickness=1,color=ACCENT_AMBER))
    story.append(Spacer(1,8))
    story.append(Paragraph(
        "This guide constitutes Part 1 of the ISO 27001 Practitioner Series. "
        "Part 2 will cover: Annex A deep dive (all 93 controls), technology implementation patterns, "
        "ISO 27001 + DORA/NIS2 dual compliance, and advanced certification strategies.",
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
    # 1. Trouve le dossier où se trouve ce script python
    dossier_script = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Définis le chemin du sous-dossier "pdf"
    dossier_pdf = os.path.join(dossier_script, "pdf")
    
    # 3. Crée le dossier "pdf" s'il n'existe pas déjà
    os.makedirs(dossier_pdf, exist_ok=True)
    
    # 4. Définis le chemin complet du fichier PDF final
    output_filename = os.path.join(dossier_pdf, "Guide_ISO_27001.pdf")
    
    # 5. Lance la génération
    build_pdf(output_filename)
    print(f"🎉 Succès ! Le document PDF a été généré ici : '{output_filename}'")