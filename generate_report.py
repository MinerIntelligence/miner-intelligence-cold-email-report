#!/usr/bin/env python3
"""
Cold Email Outreach Contractor Report — PDF Generator
Miner Intelligence | March 2026

Generates a professional PDF report evaluating cold email outreach
contractors sourced from YouTube creators and web research.
Uses ReportLab with custom Google Fonts (Inter, DM Sans).

Usage:
    pip install reportlab
    python generate_report.py

Output:
    cold_email_outreach_contractors_report.pdf
"""

import urllib.request
from pathlib import Path
from datetime import date

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable,
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

# ---------------------------------------------------------------------------
# Colour palette (Nexus-inspired)
# ---------------------------------------------------------------------------
BG         = HexColor("#F7F6F2")
SURFACE    = HexColor("#F9F8F5")
BORDER     = HexColor("#D4D1CA")
TEXT_MAIN  = HexColor("#28251D")
TEXT_MUTED = HexColor("#7A7974")
TEXT_FAINT = HexColor("#BAB9B4")
PRIMARY    = HexColor("#01696F")   # teal accent
PRIMARY_DK = HexColor("#0C4E54")
HEADER_BG  = HexColor("#0C4E54")
ROW_ALT    = HexColor("#F0EFEB")
SUCCESS    = HexColor("#437A22")
STAR_GOLD  = HexColor("#D19900")

# ---------------------------------------------------------------------------
# Font setup — download Inter & DM Sans from Google Fonts
# ---------------------------------------------------------------------------
FONT_DIR = Path("/tmp/fonts")
FONT_DIR.mkdir(exist_ok=True)

FONTS = {
    "Inter": "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf",
    "DMSans": "https://github.com/google/fonts/raw/main/ofl/dmsans/DMSans%5Bopsz%2Cwght%5D.ttf",
    "DMSans-Bold": "https://github.com/google/fonts/raw/main/ofl/dmsans/DMSans%5Bopsz%2Cwght%5D.ttf",
}

def download_fonts():
    for name, url in FONTS.items():
        path = FONT_DIR / f"{name}.ttf"
        if not path.exists():
            print(f"Downloading {name}...")
            urllib.request.urlretrieve(url, path)
        pdfmetrics.registerFont(TTFont(name, str(path)))

download_fonts()

# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
_base = getSampleStyleSheet()

styles = {
    "title": ParagraphStyle(
        "ReportTitle", parent=_base["Title"],
        fontName="DMSans", fontSize=26, leading=32,
        textColor=PRIMARY_DK, spaceAfter=4, alignment=TA_LEFT,
    ),
    "subtitle": ParagraphStyle(
        "Subtitle", parent=_base["Normal"],
        fontName="Inter", fontSize=11, leading=15,
        textColor=TEXT_MUTED, spaceAfter=16,
    ),
    "h1": ParagraphStyle(
        "H1", parent=_base["Heading1"],
        fontName="DMSans", fontSize=16, leading=20,
        textColor=PRIMARY_DK, spaceBefore=18, spaceAfter=8,
    ),
    "h2": ParagraphStyle(
        "H2", parent=_base["Heading2"],
        fontName="DMSans", fontSize=13, leading=17,
        textColor=TEXT_MAIN, spaceBefore=14, spaceAfter=6,
    ),
    "body": ParagraphStyle(
        "Body", parent=_base["Normal"],
        fontName="Inter", fontSize=9.5, leading=14,
        textColor=TEXT_MAIN, spaceAfter=6,
    ),
    "body_bold": ParagraphStyle(
        "BodyBold", parent=_base["Normal"],
        fontName="DMSans", fontSize=9.5, leading=14,
        textColor=TEXT_MAIN, spaceAfter=6,
    ),
    "bullet": ParagraphStyle(
        "Bullet", parent=_base["Normal"],
        fontName="Inter", fontSize=9.5, leading=14,
        textColor=TEXT_MAIN, spaceAfter=4,
        leftIndent=18, bulletIndent=6,
    ),
    "star_pick": ParagraphStyle(
        "StarPick", parent=_base["Normal"],
        fontName="DMSans", fontSize=10, leading=14,
        textColor=STAR_GOLD, spaceAfter=2,
    ),
    "footnote": ParagraphStyle(
        "Footnote", parent=_base["Normal"],
        fontName="Inter", fontSize=7.5, leading=10,
        textColor=TEXT_MUTED, spaceAfter=2,
    ),
    "page_footer": ParagraphStyle(
        "PageFooter", parent=_base["Normal"],
        fontName="Inter", fontSize=7.5, leading=10,
        textColor=TEXT_FAINT, alignment=TA_CENTER,
    ),
    "toc_item": ParagraphStyle(
        "TOCItem", parent=_base["Normal"],
        fontName="Inter", fontSize=10, leading=16,
        textColor=PRIMARY, spaceAfter=2, leftIndent=12,
    ),
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def hr():
    return HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=10, spaceBefore=6)

def link(url, text=None):
    t = text or url
    return f'<a href="{url}" color="#01696F">{t}</a>'

def bold(text):
    return f'<font name="DMSans">{text}</font>'

def muted(text):
    return f'<font color="#7A7974">{text}</font>'

def spacer(h=0.15):
    return Spacer(1, h * inch)

def section_table(data, col_widths=None):
    """Create a styled data table."""
    if col_widths is None:
        col_widths = [130, 340]
    t = Table(data, colWidths=col_widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("FONTNAME",       (0, 0), (0, -1), "DMSans"),
        ("FONTNAME",       (1, 0), (-1, -1), "Inter"),
        ("FONTSIZE",       (0, 0), (-1, -1), 9),
        ("LEADING",        (0, 0), (-1, -1), 13),
        ("TEXTCOLOR",      (0, 0), (0, -1), TEXT_MUTED),
        ("TEXTCOLOR",      (1, 0), (-1, -1), TEXT_MAIN),
        ("VALIGN",         (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING",     (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 4),
        ("LEFTPADDING",    (0, 0), (-1, -1), 0),
        ("RIGHTPADDING",   (0, 0), (-1, -1), 6),
        ("LINEBELOW",      (0, 0), (-1, -2), 0.4, BORDER),
    ]))
    return t

def pricing_table(rows):
    """rows: list of [Plan, Monthly, Contacts, Emails]"""
    header = ["Plan", "Monthly", "Contacts", "Emails/Mo"]
    data = [header] + rows
    t = Table(data, colWidths=[100, 90, 90, 90], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0), HEADER_BG),
        ("TEXTCOLOR",      (0, 0), (-1, 0), white),
        ("FONTNAME",       (0, 0), (-1, 0), "DMSans"),
        ("FONTNAME",       (0, 1), (-1, -1), "Inter"),
        ("FONTSIZE",       (0, 0), (-1, -1), 9),
        ("LEADING",        (0, 0), (-1, -1), 13),
        ("ALIGN",          (1, 0), (-1, -1), "RIGHT"),
        ("ALIGN",          (0, 0), (0, -1), "LEFT"),
        ("TOPPADDING",     (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 5),
        ("LEFTPADDING",    (0, 0), (-1, -1), 8),
        ("RIGHTPADDING",   (0, 0), (-1, -1), 8),
        ("GRID",           (0, 0), (-1, -1), 0.4, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, ROW_ALT]),
    ]))
    return t

# ---------------------------------------------------------------------------
# Page template callbacks
# ---------------------------------------------------------------------------
def _footer(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setFont("Inter", 7.5)
    canvas_obj.setFillColor(TEXT_FAINT)
    canvas_obj.drawString(
        doc.leftMargin, 28,
        "Miner Intelligence — Cold Email Outreach Contractor Report — March 2026"
    )
    canvas_obj.drawRightString(
        doc.width + doc.rightMargin, 28,
        f"Page {doc.page}"
    )
    canvas_obj.restoreState()

# ---------------------------------------------------------------------------
# Footnotes collector
# ---------------------------------------------------------------------------
_footnotes: list[tuple[int, str, str]] = []   # (num, label, url)
_fn_counter = 0

def fn(label, url):
    global _fn_counter
    _fn_counter += 1
    _footnotes.append((_fn_counter, label, url))
    return f"<super>{_fn_counter}</super>"

def flush_footnotes(story_list):
    """Append collected footnotes and reset."""
    global _fn_counter
    if not _footnotes:
        return
    story_list.append(spacer(0.2))
    story_list.append(HRFlowable(width="40%", thickness=0.3, color=BORDER, spaceAfter=4))
    for num, label, url in _footnotes:
        story_list.append(Paragraph(
            f'{num}. {label} — <a href="{url}" color="#01696F">{url}</a>',
            styles["footnote"],
        ))
    _footnotes.clear()
    _fn_counter = 0

# ---------------------------------------------------------------------------
# BUILD STORY
# ---------------------------------------------------------------------------
def build_report():
    output_path = "/home/user/workspace/cold_email_report/cold_email_outreach_contractors_report.pdf"
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        title="Cold Email Outreach Contractors — Miner Intelligence",
        author="Perplexity Computer",
        leftMargin=60, rightMargin=60, topMargin=55, bottomMargin=55,
    )
    story = []

    # ── TITLE PAGE ──────────────────────────────────────────────────────
    story.append(spacer(1.5))
    story.append(Paragraph(
        "Cold Email Outreach<br/>Contractor Report",
        styles["title"],
    ))
    story.append(spacer(0.15))
    story.append(Paragraph(
        f"Prepared for Miner Intelligence  |  {date.today().strftime('%B %d, %Y')}",
        styles["subtitle"],
    ))
    story.append(spacer(0.3))
    story.append(Paragraph(
        "Sourced from YouTube creator research, agency websites, freelance marketplaces, "
        "and community reviews. Candidates evaluated for cold email expertise, "
        "Notion and Make.com experience, pricing, and fit for a solo mining-stock "
        "research publisher.",
        styles["body"],
    ))
    story.append(spacer(0.3))

    # Table of contents
    story.append(Paragraph("Contents", styles["h2"]))
    toc_items = [
        "1. Notion + Make Specialists (Best Fit)",
        "2. Done-For-You Cold Email Agencies",
        "3. Automation-First Builders (DIY)",
        "4. Freelance Marketplaces",
        "5. Smartlead Platform Overview",
        "6. Industry Pricing Context",
        "7. Recommendation for Miner Intelligence",
    ]
    for item in toc_items:
        story.append(Paragraph(item, styles["toc_item"]))
    story.append(PageBreak())

    # ── SECTION 1: NOTION + MAKE SPECIALISTS ────────────────────────────
    story.append(Paragraph("1. Notion + Make Specialists", styles["h1"]))
    story.append(Paragraph(
        "These contractors use Notion and Make.com as core tools — the best "
        "alignment with your preferred tech stack.",
        styles["body"],
    ))
    story.append(hr())

    # -- Daniel Canosa --
    story.append(Paragraph("Top Pick: Daniel Canosa — Systemify", styles["star_pick"]))
    fn1 = fn("YouTube: The Secret Dashboard Behind My Cold Email Strategy",
             "https://www.youtube.com/watch?v=kQtVUC9rKzM")
    fn2 = fn("LinkedIn: Daniel Canosa on Notion + Make.com",
             "https://www.linkedin.com/posts/danicanosa_building-your-system-in-notion-you-might-activity-7308476170809823232-KiZx")
    fn3 = fn("Systemify", "https://go.systemify.co/systemify")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"Cold email dashboard video demonstrating Notion CRM + Make.com + Smartlead integration{fn1}",
            styles["body"])],
        ["Core Stack", Paragraph(
            f"Notion (CRM/dashboards), Make.com (automation), Smartlead (sending), AI modules. "
            f"5+ years building automated systems for agencies and service businesses{fn2}",
            styles["body"])],
        ["Services", Paragraph(
            f"Consultation-based via Systemify{fn3}. Also offers community access, templates, "
            "and a 12-automation starter pack.",
            styles["body"])],
        ["Pricing", Paragraph("Consultation-based (book a clarity call). Community + templates also available.", styles["body"])],
        ["Why He Fits", Paragraph(
            "Already being evaluated as a Notion consultant for Miner Intelligence. Could bundle "
            "Notion setup and cold email system in one engagement — strong synergy.",
            styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(spacer(0.2))

    # -- Jonathan Richey --
    story.append(Paragraph("Jonathan Richey — GoodWorx AI", styles["h2"]))
    fn4 = fn("YouTube: How to Automate Cold Emails Without Coding",
             "https://www.youtube.com/watch?v=sfS67h0JErU")
    fn5 = fn("Make.com Cold Outreach Blueprint (Gumroad)",
             "https://jonathanrichey.gumroad.com/l/cold-outreach-make-template")
    fn6 = fn("LinkedIn: Jonathan Richey", "https://www.linkedin.com/in/richeyjonathan")
    fn7 = fn("GoodWorx AI", "https://www.goodworx.ai")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"25-min step-by-step Make.com cold email build tutorial{fn4}. "
            f"Sells a Make.com cold outreach blueprint on Gumroad{fn5}.",
            styles["body"])],
        ["Core Stack", Paragraph(
            f"Make.com, Zapier, n8n. Builds lead gen, client onboarding, and ops workflows{fn6}.",
            styles["body"])],
        ["Services", Paragraph(
            f"AI automation consulting via GoodWorx AI{fn7}. Blueprint template available separately.",
            styles["body"])],
        ["Pricing", Paragraph("Consultation-based. Blueprint template sold separately on Gumroad.", styles["body"])],
        ["Why He Fits", Paragraph(
            "Smaller, accessible agency. Good for building a Make.com-based system you own and run yourself.",
            styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(PageBreak())

    # ── SECTION 2: DONE-FOR-YOU AGENCIES ────────────────────────────────
    story.append(Paragraph("2. Done-For-You Cold Email Agencies", styles["h1"]))
    story.append(Paragraph(
        "Full-service agencies that build, manage, and optimize your outbound system. "
        "Higher cost but minimal hands-on effort required.",
        styles["body"],
    ))
    story.append(hr())

    # -- Lead Gen Jay --
    story.append(Paragraph("Best DFY Value: Lead Gen Jay", styles["star_pick"]))
    fn8 = fn("YouTube: Free Cold Email Marketing Course (7 Hours)",
             "https://www.youtube.com/watch?v=DDGcd1JoJV0")
    fn9 = fn("Lead Gen Jay — $97 Custom Lead Machine",
             "https://leadgenjay.com/97-custom-lead-machine")
    fn10 = fn("Lead Gen Jay — Full Buildout ($11,500)",
              "https://leadgenjay.com/reserve")
    fn11 = fn("Trustpilot Reviews (4.9/5, 190+ reviews)",
              "https://www.trustpilot.com/review/leadgenjay.com")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"80K+ subscribers, Inc. 5000 company. 7-hour free cold email course{fn8}.",
            styles["body"])],
        ["Service Tier 1", Paragraph(
            f"$97 setup — Custom Lead Gen Machine{fn9}: DNS config, mailbox warmup, "
            "AI-written email sequences, 50K verified leads. Ongoing ~$127/mo (Instantly AI + mailboxes).",
            styles["body"])],
        ["Service Tier 2", Paragraph(
            f"$11,500 full buildout{fn10}: 50 premium mailboxes, 50K double-verified leads, "
            "white-glove handoff, 12-month warranty, lifetime community. Financing ~$1,000/mo.",
            styles["body"])],
        ["Core Stack", Paragraph(
            f"Instantly AI, Clay, n8n, Apify. Not Notion/Make native. 4.9/5 Trustpilot{fn11}.",
            styles["body"])],
        ["Why to Consider", Paragraph(
            "$97 entry point is extremely low risk to test cold email viability before committing to a custom build.",
            styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(spacer(0.2))

    # -- Matt Lucero --
    story.append(Paragraph("Matt Lucero — Anevo Marketing", styles["h2"]))
    fn12 = fn("YouTube: The $1M Cold Email Campaign",
              "https://www.youtube.com/watch?v=6MoLC10DFxE")
    fn13 = fn("Anevo Marketing", "https://anevomarketing.com")
    fn14 = fn("Cold Email Agency Pricing (Reachoutly)",
              "https://reachoutly.com/cold-email/agency-pricing/")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"Prominent cold email educator with multiple viral videos{fn12}.",
            styles["body"])],
        ["Services", Paragraph(
            f"Full DFY B2B appointment setting via Anevo Marketing{fn13}: infrastructure, "
            "copywriting, lead sourcing, response management, weekly reporting.",
            styles["body"])],
        ["Core Stack", Paragraph("Clay, Smartlead. No Notion or Make.com mentioned.", styles["body"])],
        ["Pricing", Paragraph(
            f"Not published; consultation-based. Industry standard for this tier is $3,000-$7,500/mo{fn14}.",
            styles["body"])],
        ["Target", Paragraph("Agencies and B2B businesses doing $500K+/year.", styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(PageBreak())

    # ── SECTION 3: AUTOMATION-FIRST BUILDERS ────────────────────────────
    story.append(Paragraph("3. Automation-First Builders", styles["h1"]))
    story.append(Paragraph(
        "These creators teach and build cold email automation systems. Range from "
        "affordable communities to enterprise-tier agencies.",
        styles["body"],
    ))
    story.append(hr())

    # -- Nick Saraev --
    story.append(Paragraph("Nick Saraev — Left Click AI / Maker School", styles["h2"]))
    fn15 = fn("YouTube: Deep-Personalized 1000+ Cold Emails Using AI",
              "https://www.youtube.com/watch?v=oAWe5wFwHlo")
    fn16 = fn("Maker School (Skool, $184/mo)",
              "https://www.skool.com/makerschool/about")
    fn17 = fn("Left Click AI Pricing",
              "https://www.leftclick.ai/pricing")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"200K+ subscribers. Extensive Make.com cold email content{fn15}.",
            styles["body"])],
        ["Maker School", Paragraph(
            f"$184/mo community{fn16}: courses on Make.com and n8n, 40+ templates, "
            "live coaching, 90-day client guarantee.",
            styles["body"])],
        ["Left Click AI", Paragraph(
            f"$7,800/mo agency tier{fn17}: senior automation partner, unlimited requests, "
            "Make.com + n8n, weekly strategy calls. Enterprise-level.",
            styles["body"])],
        ["Notion + Make", Paragraph(
            "Make.com is central to his teaching. Left Click explicitly lists Make.com and n8n.",
            styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(spacer(0.2))

    # -- Riccardo Vandra --
    story.append(Paragraph("Riccardo Vandra — Uplifted Consulting", styles["h2"]))
    fn18 = fn("YouTube: How to Automate Cold Email Campaign Reporting with Make",
              "https://www.youtube.com/watch?v=F6Le7M0Ov_o")
    fn19 = fn("Uplifted Consulting", "https://upliftedconsulting.com")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"Cold email reporting automation, AI sales systems tutorials{fn18}.",
            styles["body"])],
        ["Services", Paragraph(
            f"AI Workspace builds for agencies earning $20K+/mo{fn19}. "
            "30+ AI implementations in 18 months.",
            styles["body"])],
        ["Core Stack", Paragraph(
            "n8n, Airtable, Smartlead, Apify. Uses Airtable (not Notion) and n8n (not Make.com).",
            styles["body"])],
        ["Pricing", Paragraph(
            "Consultation-based. Targets agencies at $1M-$50M revenue. Likely above current price point.",
            styles["body"])],
    ]))
    flush_footnotes(story)
    story.append(spacer(0.2))

    # -- Xavier Caffrey --
    story.append(Paragraph("Xavier Caffrey — OneAway", styles["h2"]))
    fn20 = fn("Xavier Caffrey GTM (YouTube)",
              "https://www.youtube.com/watch?v=g99j4R8kVjk")
    fn21 = fn("OneAway", "https://oneaway.io")
    fn22 = fn("LinkedIn: Xavier Caffrey on Clay + Notion",
              "https://www.linkedin.com/posts/xavier-caffrey-157209175_youtube-codl-email-carousel-activity-7371173768716615680-tLkF")

    story.append(section_table([
        ["YouTube", Paragraph(
            f"Smaller but highly tactical GTM channel{fn20}.",
            styles["body"])],
        ["Services", Paragraph(
            f"Clay-certified GTM partner for 40+ B2B clients{fn21}. Custom Clay tables, "
            "lead scoring, CRM hygiene. Claims $100M ACV generated.",
            styles["body"])],
        ["Notion + Make", Paragraph(
            f"Uses Clay, Notion, and AI for GTM workflows{fn22}.",
            styles["body"])],
        ["Pricing", Paragraph(
            "Consultation-based. Enterprise-focused (TAM of 30K+ companies).",
            styles["body"])],
    ]))
    flush_footnotes(story)

    # ── SECTION 4: FREELANCE MARKETPLACES ───────────────────────────────
    story.append(Paragraph("4. Freelance Marketplaces", styles["h1"]))
    story.append(Paragraph(
        "Platforms for hiring individual cold email specialists. "
        "Good for finding contractors with your exact stack preferences.",
        styles["body"],
    ))
    story.append(hr())

    fn23 = fn("Upwork Cold Email Listings",
              "https://www.upwork.com/freelance-jobs/apply/Cold-Email-Outreach-Specialist-Needed_~022027063850467597585/")
    fn24 = fn("ZipRecruiter Cold Email Salary Data",
              "https://www.ziprecruiter.com/Jobs/Cold-Email-Outreach")
    fn25 = fn("Fiverr Cold Email Experts",
              "https://www.fiverr.com/hire/cold-emails")

    story.append(Paragraph("Upwork (Previously Used)", styles["h2"]))
    story.append(Paragraph(
        f"Active cold email outreach specialist listings{fn23}. Freelancers range from "
        f"$15-$86/hr{fn24}. Filter specifically for Notion + Make.com skills. "
        "Start with a small test project to evaluate fit.",
        styles["body"],
    ))
    story.append(spacer(0.1))
    story.append(Paragraph("Fiverr", styles["h2"]))
    story.append(Paragraph(
        f"Vetted cold email experts available{fn25}. Lower price point but more variable quality. "
        "Good for one-off setup tasks rather than ongoing management.",
        styles["body"],
    ))
    flush_footnotes(story)
    story.append(PageBreak())

    # ── SECTION 5: SMARTLEAD OVERVIEW ───────────────────────────────────
    story.append(Paragraph("5. Smartlead Platform Overview", styles["h1"]))
    story.append(Paragraph(
        "Smartlead is a cold email sending platform — the tool that delivers emails "
        "at scale while keeping them out of spam folders. In a Notion + Make stack, "
        "it handles the actual sending while Notion tracks leads and Make.com "
        "connects everything.",
        styles["body"],
    ))
    story.append(hr())

    fn26 = fn("Smartlead Pricing", "https://www.smartlead.ai/pricing")
    fn27 = fn("MarketBetter Smartlead Pricing Breakdown",
              "https://marketbetter.ai/blog/smartlead-pricing-breakdown-2026/")
    fn28 = fn("Saleshandy: Smartlead vs Instantly",
              "https://www.saleshandy.com/blog/smartlead-vs-instantly/")

    story.append(Paragraph("What Smartlead Does", styles["h2"]))
    bullet_items = [
        "Connects unlimited email accounts and rotates between them automatically",
        "Warms up mailboxes so emails land in primary inboxes, not spam",
        "Manages multi-step email sequences and follow-ups",
        "Provides a unified inbox for tracking replies",
        "Handles deliverability monitoring (SPF, DKIM, DMARC, bounce detection)",
    ]
    for item in bullet_items:
        story.append(Paragraph(f"&bull;  {item}", styles["bullet"]))

    story.append(spacer(0.15))
    story.append(Paragraph(f"Smartlead Pricing{fn26}", styles["h2"]))
    story.append(pricing_table([
        ["Base",  "$39/mo",  "2,000",  "6,000"],
        ["Pro",   "$94/mo",  "30,000", "90,000"],
        ["Smart", "$174/mo", "Unlimited", "150,000"],
        ["Prime", "$379/mo", "Unlimited", "500,000"],
    ]))
    story.append(spacer(0.1))
    story.append(Paragraph(
        f"All plans include unlimited mailboxes and warmup. A realistic starting setup "
        f"with 10 mailboxes runs about $147/mo total including add-ons{fn27}.",
        styles["body"],
    ))

    story.append(spacer(0.15))
    story.append(Paragraph("Smartlead vs Instantly", styles["h2"]))
    story.append(Paragraph(
        f"Lead Gen Jay uses Instantly ($37-47/mo). Both offer unlimited mailboxes and warmup. "
        f"Smartlead edges out on deliverability and agency features; Instantly is simpler to "
        f"set up and includes a built-in lead database{fn28}. For a solo operation, either works — "
        "it mostly depends on which tool your contractor prefers.",
        styles["body"],
    ))
    flush_footnotes(story)
    story.append(PageBreak())

    # ── SECTION 6: INDUSTRY PRICING CONTEXT ─────────────────────────────
    story.append(Paragraph("6. Industry Pricing Context", styles["h1"]))
    fn29 = fn("Reachoutly: Cold Email Agency Pricing 2025",
              "https://reachoutly.com/cold-email/agency-pricing/")
    fn30 = fn("Woodpecker: Affordable Cold Outreach",
              "https://woodpecker.co/blog/affordable-cold-outreach-services/")
    fn31 = fn("Reddit r/coldemail: Minimum pricing discussion",
              "https://www.reddit.com/r/coldemail/comments/1r3a3h8/brutally_honest_outlook_on_selling_cold_email_as/")

    story.append(Paragraph(
        f"Cold email agency retainers typically run $2,000-$15,000/mo depending on scale "
        f"and service level{fn29}. Setup fees range from $1,500-$5,000 as a one-time cost{fn30}.",
        styles["body"],
    ))
    story.append(spacer(0.1))

    context_data = [
        ["Service Type", "Typical Range"],
        ["Boutique agency retainer", "$2,500 - $5,000/mo"],
        ["Mid-size agency retainer", "$4,000 - $10,000/mo"],
        ["Enterprise agency retainer", "$8,000 - $25,000+/mo"],
        ["One-time setup fee", "$1,500 - $5,000"],
        ["Per appointment (pay-per-lead)", "$200 - $1,000"],
        ["Hourly consulting", "$200 - $500/hr"],
        ["DIY tools (Instantly, Smartlead)", "$40 - $150/mo"],
        ["Lead Gen Jay $97 setup + tools", "~$127/mo ongoing"],
    ]
    ctx_table = Table(context_data, colWidths=[220, 200], hAlign="LEFT")
    ctx_table.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0), HEADER_BG),
        ("TEXTCOLOR",      (0, 0), (-1, 0), white),
        ("FONTNAME",       (0, 0), (-1, 0), "DMSans"),
        ("FONTNAME",       (0, 1), (-1, -1), "Inter"),
        ("FONTSIZE",       (0, 0), (-1, -1), 9),
        ("LEADING",        (0, 0), (-1, -1), 13),
        ("TOPPADDING",     (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 5),
        ("LEFTPADDING",    (0, 0), (-1, -1), 8),
        ("RIGHTPADDING",   (0, 0), (-1, -1), 8),
        ("GRID",           (0, 0), (-1, -1), 0.4, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, ROW_ALT]),
    ]))
    story.append(ctx_table)
    story.append(spacer(0.1))
    story.append(Paragraph(
        f"Community consensus suggests a minimum of $2,500/mo for viable cold email "
        f"as a service{fn31}. Below that, the economics break down for the provider.",
        styles["body"],
    ))
    flush_footnotes(story)
    story.append(PageBreak())

    # ── SECTION 7: RECOMMENDATION ───────────────────────────────────────
    story.append(Paragraph("7. Recommendation for Miner Intelligence", styles["h1"]))
    story.append(Paragraph(
        "Given your budget range ($500-$2,000 based on Notion consultant evaluation), "
        "preference for Notion + Make.com, and solo-publisher operating model:",
        styles["body"],
    ))
    story.append(hr())

    recs = [
        (
            "1. Start with Daniel Canosa (Systemify)",
            "You are already evaluating him for Notion. Ask about bundling a cold email "
            "system (Notion CRM + Make.com automation + Smartlead) into the engagement. "
            "One contractor for two needs."
        ),
        (
            "2. Test viability with Lead Gen Jay's $97 setup",
            "Before investing in a custom build, spend $97 to validate that cold email works "
            "for reaching junior mining investors and subscribers. Total ongoing cost ~$127/mo."
        ),
        (
            "3. Hire a Notion + Make specialist on Upwork",
            "Post a project specifically requesting 'cold email automation using Notion as CRM "
            "and Make.com for workflows.' Freelancers in the $30-$60/hr range."
        ),
        (
            "4. Grab Jonathan Richey's Make.com blueprint",
            "Worth having as a reference regardless — a template you could hand to any "
            "contractor as a starting framework."
        ),
    ]
    for title, desc in recs:
        story.append(Paragraph(title, styles["h2"]))
        story.append(Paragraph(desc, styles["body"]))

    story.append(spacer(0.2))
    story.append(hr())
    story.append(Paragraph(
        f"{bold('Key Decision:')} Do you want someone to {bold('build-and-hand-off')} a system "
        f"you run yourself, or a {bold('fully managed service')}? For a solo operation like Miner "
        "Intelligence, build-and-handoff with Canosa or an Upwork freelancer is likely the "
        "better long-term value.",
        styles["body"],
    ))

    story.append(spacer(0.5))
    story.append(HRFlowable(width="100%", thickness=0.3, color=BORDER, spaceAfter=6))
    story.append(Paragraph(
        f"Report generated {date.today().strftime('%B %d, %Y')} by Perplexity Computer for Miner Intelligence. "
        "All pricing and service details are based on publicly available information and may change.",
        styles["footnote"],
    ))

    # ── BUILD PDF ───────────────────────────────────────────────────────
    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    print(f"\nPDF generated: {output_path}")
    return output_path


if __name__ == "__main__":
    build_report()
