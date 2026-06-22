import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # Set to widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Colors
    NAVY = RGBColor(2, 6, 23)      # #020617 (Background)
    NAVY_CARD = RGBColor(13, 21, 38) # #0d1526 (Card fill)
    BORDER = RGBColor(25, 35, 60)   # #19233c (Card border)
    WHITE = RGBColor(241, 245, 249) # #f1f5f9
    MUTED = RGBColor(148, 163, 184) # #94a3b8
    
    BLUE = RGBColor(59, 130, 246)   # #3b82f6
    BLUE_LT = RGBColor(96, 165, 250) # #60a5fa
    PURPLE = RGBColor(129, 140, 248) # #818cf8
    CYAN = RGBColor(34, 211, 238)   # #22d3ee
    GREEN = RGBColor(52, 211, 153)  # #34d399
    
    blank_layout = prs.slide_layouts[6]
    
    # -------------------------------------------------------------
    # HELPER FUNCTIONS
    # -------------------------------------------------------------
    def set_slide_bg(slide):
        # Base solid navy
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = NAVY
        
        # Background gradient blobs (emulated)
        blob1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.5), Inches(-1.5), Inches(5.0), Inches(5.0))
        blob1.fill.solid()
        blob1.fill.fore_color.rgb = RGBColor(8, 20, 50)
        blob1.line.fill.background()
        
        blob2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-1.5), Inches(4.5), Inches(5.0), Inches(5.0))
        blob2.fill.solid()
        blob2.fill.fore_color.rgb = RGBColor(5, 15, 40)
        blob2.line.fill.background()

    def add_branding(slide, slide_num):
        # Branding mark: actual logo.jpg image from website
        slide.shapes.add_picture("logo.jpg", Inches(0.5), Inches(0.28), Inches(0.35), Inches(0.35))
        
        # Branding text: Reveza
        tx_box = slide.shapes.add_textbox(Inches(0.95), Inches(0.26), Inches(2.0), Inches(0.4))
        p = tx_box.text_frame.paragraphs[0]
        p.text = "Reveza"
        p.font.name = "Trebuchet MS"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
        # Slide counter
        counter_box = slide.shapes.add_textbox(Inches(11.5), Inches(0.26), Inches(1.3), Inches(0.4))
        p_c = counter_box.text_frame.paragraphs[0]
        p_c.text = f"{slide_num} / 15"
        p_c.font.name = "Arial"
        p_c.font.size = Pt(10.5)
        p_c.font.color.rgb = MUTED
        p_c.alignment = PP_ALIGN.RIGHT
        
        # Full-width dividing line anchor
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.75), Inches(12.333), Inches(0.015))
        line.fill.solid()
        line.fill.fore_color.rgb = BORDER
        line.line.fill.background()

    def add_tag(slide, text):
        tag_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.88), Inches(8.0), Inches(0.3))
        p = tag_box.text_frame.paragraphs[0]
        p.text = text.upper()
        p.font.name = "Arial"
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = BLUE_LT

    def add_title(slide, text):
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.15), Inches(12.3), Inches(0.6))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.name = "Trebuchet MS"
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = WHITE

    def add_card(slide, left, top, width, height, border_col=BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = NAVY_CARD
        card.line.color.rgb = border_col
        card.line.width = Pt(1.0)
        return card

    def add_card_text(slide, left, top, width, height, title, body="", tag="", title_color=WHITE, tag_color=BLUE_LT):
        card = add_card(slide, left, top, width, height)
        tx_box = slide.shapes.add_textbox(left + Inches(0.12), top + Inches(0.12), width - Inches(0.24), height - Inches(0.24))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.04)
        
        first = True
        if tag:
            p_tag = tf.paragraphs[0]
            p_tag.text = tag.upper()
            p_tag.font.name = "Arial"
            p_tag.font.size = Pt(8.5)
            p_tag.font.bold = True
            p_tag.font.color.rgb = tag_color
            p_tag.space_after = Pt(2)
            first = False
            
        if first:
            p_title = tf.paragraphs[0]
        else:
            p_title = tf.add_paragraph()
            
        p_title.text = title
        p_title.font.name = "Trebuchet MS"
        p_title.font.size = Pt(12)
        p_title.font.bold = True
        p_title.font.color.rgb = title_color
        p_title.space_after = Pt(4)
        
        if body:
            if isinstance(body, list):
                for item in body:
                    p_b = tf.add_paragraph()
                    p_b.text = "• " + item
                    p_b.font.name = "Calibri"
                    p_b.font.size = Pt(10)
                    p_b.font.color.rgb = MUTED
                    p_b.space_after = Pt(2)
            else:
                p_b = tf.add_paragraph()
                p_b.text = body
                p_b.font.name = "Calibri"
                p_b.font.size = Pt(10.5)
                p_b.font.color.rgb = MUTED
                p_b.space_after = Pt(3)
        return card

    def add_quote(slide, left, top, width, height, quote_text, border_col=PURPLE):
        add_card(slide, left, top, width, height)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(0.05), height)
        bar.fill.solid()
        bar.fill.fore_color.rgb = border_col
        bar.line.fill.background()
        
        tx = slide.shapes.add_textbox(left + Inches(0.15), top + Inches(0.1), width - Inches(0.25), height - Inches(0.2))
        tf = tx.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = quote_text
        p.font.name = "Calibri"
        p.font.size = Pt(11.5)
        p.font.italic = True
        p.font.color.rgb = WHITE
        p.line_spacing = 1.1
        p.alignment = PP_ALIGN.LEFT

    def add_tech_chips(slide, left, top, width, chips, chip_color=RGBColor(25, 33, 56), border_color=BORDER):
        chip_w = (width - Inches(0.2)) / 2
        chip_h = Inches(0.38)
        spacing_x = Inches(0.12)
        spacing_y = Inches(0.1)
        
        for idx, text in enumerate(chips):
            col = idx % 2
            row = idx // 2
            cx = left + col * (chip_w + spacing_x)
            cy = top + row * (chip_h + spacing_y)
            
            chip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, chip_w, chip_h)
            chip.fill.solid()
            chip.fill.fore_color.rgb = chip_color
            chip.line.color.rgb = border_color
            chip.line.width = Pt(0.8)
            
            tf = chip.text_frame
            tf.word_wrap = True
            tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = Inches(0.02)
            p = tf.paragraphs[0]
            p.text = text
            p.font.name = "Arial"
            p.font.size = Pt(8.5)
            p.font.bold = True
            p.font.color.rgb = WHITE
            p.alignment = PP_ALIGN.CENTER
            chip.text_frame.margin_top = Inches(0.06)

    # =============================================================
    # SLIDE 1 — COVER / TITLE
    # =============================================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide1)
    
    # Large actual logo in the center of Cover
    slide1.shapes.add_picture("logo.jpg", Inches(5.916), Inches(1.1), Inches(1.5), Inches(1.5))
    
    cover_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.8), Inches(11.3), Inches(2.2))
    tf1 = cover_box.text_frame
    tf1.word_wrap = True
    
    p_tag = tf1.paragraphs[0]
    p_tag.text = "COMPANY OVERVIEW · 2026"
    p_tag.font.name = "Arial"
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = BLUE_LT
    p_tag.alignment = PP_ALIGN.CENTER
    p_tag.space_after = Pt(12)
    
    p_title1 = tf1.add_paragraph()
    p_title1.text = "Enterprise Systems. Reimagined with Intelligence."
    p_title1.font.name = "Trebuchet MS"
    p_title1.font.size = Pt(36)
    p_title1.font.bold = True
    p_title1.font.color.rgb = WHITE
    p_title1.alignment = PP_ALIGN.CENTER
    p_title1.space_after = Pt(12)
    
    p_sub = tf1.add_paragraph()
    p_sub.text = "Reveza Technologies — SAP Modernisation · Applied AI · Digital Commerce · Cloud Infrastructure"
    p_sub.font.name = "Calibri"
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = MUTED
    p_sub.alignment = PP_ALIGN.CENTER
    
    # Badges row
    badge_data = [
        "SAP Partner Ecosystem",
        "17+ Country Rollouts",
        "AI-First Architecture",
        "10+ Enterprise Clients"
    ]
    b_width = Inches(2.6)
    b_height = Inches(0.6)
    b_spacing = Inches(0.3)
    b_start_x = Inches(1.0)
    b_y = Inches(5.2)
    
    for i, txt in enumerate(badge_data):
        bx = b_start_x + i * (b_width + b_spacing)
        b_card = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, bx, b_y, b_width, b_height)
        b_card.fill.solid()
        b_card.fill.fore_color.rgb = RGBColor(10, 30, 60)
        b_card.line.color.rgb = BLUE
        b_card.line.width = Pt(1.0)
        
        p_b = b_card.text_frame.paragraphs[0]
        p_b.text = txt
        p_b.font.name = "Arial"
        p_b.font.size = Pt(10)
        p_b.font.bold = True
        p_b.font.color.rgb = BLUE_LT
        p_b.alignment = PP_ALIGN.CENTER
        b_card.text_frame.margin_top = Inches(0.15)

    # =============================================================
    # SLIDE 2 — THE PROBLEM
    # =============================================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide2)
    add_branding(slide2, 2)
    add_tag(slide2, "The Problem")
    add_title(slide2, "Why most enterprise transformations stall")
    
    # Left description & quote
    left_desc = slide2.shapes.add_textbox(Inches(0.5), Inches(1.9), Inches(5.8), Inches(1.6))
    tf2 = left_desc.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = "Most corporate transformation programs stall because they're treated as simple one-off software migrations. The infrastructure lands; the operating model never catches up."
    p2.font.name = "Calibri"
    p2.font.size = Pt(14)
    p2.font.color.rgb = MUTED
    p2.line_spacing = 1.15
    
    add_quote(slide2, Inches(0.5), Inches(3.7), Inches(5.8), Inches(2.2), 
              '"Six quarters later, the platform is live — yet the business still moves at its traditional pace."', border_col=BLUE)
    
    # Right column - stack of 3 warning cards (tightly spaced, no extra gap)
    card_data = [
        ("❌ TECHNOLOGY ≠ TRANSFORMATION", "Platforms ship, but decision velocity stays the same.", BLUE_LT),
        ("❌ MISSED OUTCOME", "AI added as an afterthought, never embedded in workflows.", PURPLE),
        ("❌ LOST VALUE", "Processes replicate the old system in a new interface.", CYAN)
    ]
    
    card_width = Inches(6.1)
    card_height = Inches(1.3)
    spacing = Inches(0.15)
    start_y = Inches(1.9)
    start_x = Inches(6.7)
    
    for i, (head, desc, color) in enumerate(card_data):
        cy = start_y + i * (card_height + spacing)
        add_card_text(slide2, start_x, cy, card_width, card_height, head, desc, title_color=color)

    # =============================================================
    # SLIDE 3 — OUR THESIS
    # =============================================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide3)
    add_branding(slide3, 3)
    add_tag(slide3, "Our Thesis")
    add_title(slide3, "Transformation is an operating posture — not a project")
    
    left_desc = slide3.shapes.add_textbox(Inches(0.5), Inches(1.9), Inches(5.8), Inches(1.8))
    tf3 = left_desc.text_frame
    tf3.word_wrap = True
    p3 = tf3.paragraphs[0]
    p3.text = "Every engagement starts with the operating posture — how decisions are made, where real-time data flows, and what the human-to-AI handoff looks like. The technology choices follow."
    p3.font.name = "Calibri"
    p3.font.size = Pt(13.5)
    p3.font.color.rgb = MUTED
    p3.line_spacing = 1.15
    p3.space_after = Pt(8)
    
    p3_2 = tf3.add_paragraph()
    p3_2.text = "That is what allows an enterprise architecture to continue compounding value long after we have completed the rollout."
    p3_2.font.name = "Calibri"
    p3_2.font.size = Pt(13.5)
    p3_2.font.color.rgb = MUTED
    p3_2.line_spacing = 1.15
    
    add_quote(slide3, Inches(0.5), Inches(4.0), Inches(5.8), Inches(2.2), 
              '"AI isn\'t a layer we bolt on after the fact; it\'s a core design principle from the first system conversation."', border_col=PURPLE)
    
    # Right column - Orbit Visual Representation
    circle_d = Inches(4.0)
    cx = Inches(8.0)
    cy = Inches(2.1)
    
    orbit_bg = slide3.shapes.add_shape(MSO_SHAPE.OVAL, cx, cy, circle_d, circle_d)
    orbit_bg.fill.solid()
    orbit_bg.fill.fore_color.rgb = NAVY
    orbit_bg.line.color.rgb = BORDER
    orbit_bg.line.width = Pt(1.5)
    
    # Center badge: REVEZA with the actual logo
    center_d = Inches(1.6)
    ccx = cx + (circle_d - center_d) / 2
    ccy = cy + (circle_d - center_d) / 2
    
    # Add logo in center
    slide3.shapes.add_picture("logo.jpg", ccx, ccy, center_d, center_d)
    
    # 4 Orbit badges on the ring (tighter, neat)
    b_sap = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx + Inches(1.3), cy - Inches(0.2), Inches(1.4), Inches(0.42))
    b_sap.fill.solid()
    b_sap.fill.fore_color.rgb = RGBColor(30, 41, 59)
    b_sap.line.color.rgb = BLUE_LT
    b_sap.text_frame.paragraphs[0].text = "SAP"
    b_sap.text_frame.paragraphs[0].font.size = Pt(10)
    b_sap.text_frame.paragraphs[0].font.bold = True
    b_sap.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    b_sap.text_frame.margin_top = Inches(0.08)
    
    b_az = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx + Inches(1.3), cy + circle_d - Inches(0.22), Inches(1.4), Inches(0.42))
    b_az.fill.solid()
    b_az.fill.fore_color.rgb = RGBColor(30, 41, 59)
    b_az.line.color.rgb = PURPLE
    b_az.text_frame.paragraphs[0].text = "Azure"
    b_az.text_frame.paragraphs[0].font.size = Pt(10)
    b_az.text_frame.paragraphs[0].font.bold = True
    b_az.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    b_az.text_frame.margin_top = Inches(0.08)
    
    b_ai = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx - Inches(0.5), cy + Inches(1.8), Inches(1.4), Inches(0.42))
    b_ai.fill.solid()
    b_ai.fill.fore_color.rgb = RGBColor(30, 41, 59)
    b_ai.line.color.rgb = CYAN
    b_ai.text_frame.paragraphs[0].text = "OpenAI"
    b_ai.text_frame.paragraphs[0].font.size = Pt(10)
    b_ai.text_frame.paragraphs[0].font.bold = True
    b_ai.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    b_ai.text_frame.margin_top = Inches(0.08)
    
    b_sf = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx + circle_d - Inches(0.9), cy + Inches(1.8), Inches(1.4), Inches(0.42))
    b_sf.fill.solid()
    b_sf.fill.fore_color.rgb = RGBColor(30, 41, 59)
    b_sf.line.color.rgb = GREEN
    b_sf.text_frame.paragraphs[0].text = "SFDC"
    b_sf.text_frame.paragraphs[0].font.size = Pt(10)
    b_sf.text_frame.paragraphs[0].font.bold = True
    b_sf.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    b_sf.text_frame.margin_top = Inches(0.08)

    # =============================================================
    # SLIDE 4 — CAPABILITIES OVERVIEW
    # =============================================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide4)
    add_branding(slide4, 4)
    add_tag(slide4, "What We Do")
    add_title(slide4, "Two practices. One delivery model.")
    
    sub_desc = slide4.shapes.add_textbox(Inches(0.5), Inches(1.75), Inches(12.3), Inches(0.4))
    p = sub_desc.text_frame.paragraphs[0]
    p.text = "Every engagement is managed by a single accountable engineering squad — whether a multi-country ERP migration, a custom agent program, or both concurrently."
    p.font.name = "Calibri"
    p.font.size = Pt(12.5)
    p.font.color.rgb = MUTED
    
    # Side by side cards
    add_card_text(slide4, Inches(0.5), Inches(2.2), Inches(5.9), Inches(4.3),
                  "Digital Transformation & ERP",
                  [
                      "Core Platform Implementation & ERP Rollouts",
                      "Legacy Modernization & S/4HANA Conversions",
                      "Integration & API-first fabric construction",
                      "24x7 Application Managed Services (L1-L4)"
                  ],
                  tag="Practice 01", title_color=BLUE_LT)
                  
    add_card_text(slide4, Inches(6.9), Inches(2.2), Inches(5.9), Inches(4.3),
                  "AI & Intelligence Layer",
                  [
                      "Modern Data Foundations & Lakehouses",
                      "Agentic AI Systems & Multi-Agent Orchestration",
                      "Decision Intelligence & Production ML Models",
                      "AI-Powered CX & Conversational Engagement"
                  ],
                  tag="Practice 02", title_color=PURPLE)

    # =============================================================
    # SLIDE 5 — SERVICE 01: ERP / SAP
    # =============================================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide5)
    add_branding(slide5, 5)
    add_tag(slide5, "Service 01")
    add_title(slide5, "ERP Modernisation & SAP")
    
    desc_box = slide5.shapes.add_textbox(Inches(0.5), Inches(1.75), Inches(12.3), Inches(0.4))
    p = desc_box.text_frame.paragraphs[0]
    p.text = "Migrating enterprise operations from legacy environments to modern, clean-core SAP S/4HANA instances with zero operational downtime."
    p.font.name = "Calibri"
    p.font.size = Pt(12.5)
    p.font.color.rgb = MUTED
    
    # 3 columns layout (aligned perfectly)
    add_card_text(slide5, Inches(0.5), Inches(2.2), Inches(3.9), Inches(4.5),
                  "Delivery Methodology",
                  "SAP Activate blueprints with a clean-core philosophy — all custom extensions wrapped inside SAP BTP applications, never inside the ERP core.",
                  tag="Blueprint", title_color=BLUE_LT)
                  
    add_card_text(slide5, Inches(4.71), Inches(2.2), Inches(3.9), Inches(4.5),
                  "3-Phase Execution",
                  [
                      "Phase 1: Readiness Audit & Custom Code Analysis",
                      "Phase 2: Clean Core Re-platforming on BTP",
                      "Phase 3: Dry-Run Cutovers & Load Validation"
                  ],
                  tag="Method", title_color=PURPLE)
                  
    # Column 3 has chips
    card_blueprint = add_card(slide5, Inches(8.93), Inches(2.2), Inches(3.9), Inches(4.5))
    tx_bl = slide5.shapes.add_textbox(Inches(9.05), Inches(2.32), Inches(3.66), Inches(1.2))
    tf_bl = tx_bl.text_frame
    tf_bl.word_wrap = True
    tf_bl.margin_top = tf_bl.margin_bottom = tf_bl.margin_left = tf_bl.margin_right = Inches(0.02)
    
    p_tag = tf_bl.paragraphs[0]
    p_tag.text = "STACK"
    p_tag.font.name = "Arial"
    p_tag.font.size = Pt(8.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = BLUE_LT
    p_tag.space_after = Pt(2)
    
    p_title = tf_bl.add_paragraph()
    p_title.text = "Technology Blueprint"
    p_title.font.name = "Trebuchet MS"
    p_title.font.size = Pt(12)
    p_title.font.bold = True
    p_title.font.color.rgb = CYAN
    p_title.space_after = Pt(4)
    
    sap_chips = ["S/4HANA Cloud", "SAP BTP", "SAP Signavio", "ABAP Cloud", "Integration Suite", "Build Apps"]
    add_tech_chips(slide5, Inches(9.05), Inches(3.3), Inches(3.66), sap_chips)

    # =============================================================
    # SLIDE 6 — SERVICE 02: AI & AUTOMATION
    # =============================================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide6)
    add_branding(slide6, 6)
    add_tag(slide6, "Service 02")
    add_title(slide6, "AI & Intelligent Automation")
    
    desc_box = slide6.shapes.add_textbox(Inches(0.5), Inches(1.75), Inches(12.3), Inches(0.4))
    p = desc_box.text_frame.paragraphs[0]
    p.text = "Embedding reasoning models, Retrieval-Augmented Generation (RAG) structures, and custom agent networks inside core business paths."
    p.font.name = "Calibri"
    p.font.size = Pt(12.5)
    p.font.color.rgb = MUTED
    
    add_card_text(slide6, Inches(0.5), Inches(2.2), Inches(3.9), Inches(4.5),
                  "Agentic Network Engineering",
                  "Autonomous agent grids for high-volume database matching, transaction auditing, and customer support triage with strict rule boundaries and human escalation paths.",
                  tag="Automation", title_color=PURPLE)
                  
    add_card_text(slide6, Inches(4.71), Inches(2.2), Inches(3.9), Inches(4.5),
                  "3-Phase Execution",
                  [
                      "Phase 1: Feasibility & Prompts Audit",
                      "Phase 2: Vector RAG Pipeline Construction",
                      "Phase 3: API Integration into ERP Systems"
                  ],
                  tag="Method", title_color=BLUE_LT)
                  
    card_ai = add_card(slide6, Inches(8.93), Inches(2.2), Inches(3.9), Inches(4.5))
    tx_ai = slide6.shapes.add_textbox(Inches(9.05), Inches(2.32), Inches(3.66), Inches(1.2))
    tf_ai = tx_ai.text_frame
    tf_ai.word_wrap = True
    tf_ai.margin_top = tf_ai.margin_bottom = tf_ai.margin_left = tf_ai.margin_right = Inches(0.02)
    
    p_tag = tf_ai.paragraphs[0]
    p_tag.text = "STACK"
    p_tag.font.name = "Arial"
    p_tag.font.size = Pt(8.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = BLUE_LT
    p_tag.space_after = Pt(2)
    
    p_title = tf_ai.add_paragraph()
    p_title.text = "Technology Blueprint"
    p_title.font.name = "Trebuchet MS"
    p_title.font.size = Pt(12)
    p_title.font.bold = True
    p_title.font.color.rgb = CYAN
    p_title.space_after = Pt(4)
    
    ai_chips = ["OpenAI GPT-4", "LlamaIndex", "LangChain", "Pinecone DB", "FastAPI", "Supabase Context"]
    add_tech_chips(slide6, Inches(9.05), Inches(3.3), Inches(3.66), ai_chips)

    # =============================================================
    # SLIDE 7 — SERVICES 03–06
    # =============================================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide7)
    add_branding(slide7, 7)
    add_tag(slide7, "Services 03 - 06")
    add_title(slide7, "Full-Spectrum Delivery Portfolio")
    
    col_w = Inches(2.85)
    col_spacing = Inches(0.31)
    start_x = Inches(0.5)
    card_y = Inches(2.0)
    card_h = Inches(4.7)
    
    add_card_text(slide7, start_x, card_y, col_w, card_h,
                  "Digital Commerce",
                  "Re-engineering cart engines, real-time inventory, and multi-channel checkout with SAP CAR integration and headless architecture.",
                  tag="Service 03", title_color=GREEN)
                  
    add_card_text(slide7, start_x + (col_w + col_spacing) * 1, card_y, col_w, card_h,
                  "Cloud & Infrastructure",
                  "Hybrid networks, IaC-declared environments, VPC segmentation, Kubernetes orchestration, and automated SRE monitoring.",
                  tag="Service 04", title_color=BLUE_LT)
                  
    add_card_text(slide7, start_x + (col_w + col_spacing) * 2, card_y, col_w, card_h,
                  "Data & Analytics",
                  "Snowflake lakehouses, Databricks, dbt pipelines, Apache Airflow scheduling, and SAP Analytics Cloud (SAC) BI dashboards.",
                  tag="Service 05", title_color=PURPLE)
                  
    add_card_text(slide7, start_x + (col_w + col_spacing) * 3, card_y, col_w, card_h,
                  "Transformation PMO",
                  "Risk-mitigated governance — change impact audits, hourly cutover schedules, SOP manuals, and Jira / Confluence delivery management.",
                  tag="Service 06", title_color=CYAN)

    # =============================================================
    # SLIDE 8 — METHODOLOGY
    # =============================================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide8)
    add_branding(slide8, 8)
    add_tag(slide8, "Our Methodology")
    add_title(slide8, "The 5-Step Transformation Path")
    
    # 5 step timeline horizontal layout (precise, clean)
    line = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.5), Inches(2.2), Inches(10.33), Inches(0.03))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    line.line.fill.background()
    
    steps = ["1. Assess", "2. Blueprint", "3. Integrate", "4. Infuse AI", "5. Optimize"]
    step_width = Inches(2.2)
    step_start_x = Inches(0.8)
    
    for i, step in enumerate(steps):
        sx = step_start_x + i * Inches(2.45)
        # Circle
        circle = slide8.shapes.add_shape(MSO_SHAPE.OVAL, sx + Inches(0.9), Inches(2.0), Inches(0.4), Inches(0.4))
        circle.fill.solid()
        circle.fill.fore_color.rgb = BLUE
        circle.line.fill.background()
        
        p = circle.text_frame.paragraphs[0]
        p.text = str(i+1)
        p.font.name = "Trebuchet MS"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        circle.text_frame.margin_top = Inches(0.06)
        
        # Label below
        lbl = slide8.shapes.add_textbox(sx, Inches(2.45), Inches(2.2), Inches(0.4))
        p_l = lbl.text_frame.paragraphs[0]
        p_l.text = step
        p_l.font.name = "Trebuchet MS"
        p_l.font.size = Pt(11.5)
        p_l.font.bold = True
        p_l.font.color.rgb = WHITE
        p_l.alignment = PP_ALIGN.CENTER
        
    # Detail rows below (tighter spacing)
    add_card_text(slide8, Inches(0.5), Inches(3.2), Inches(3.9), Inches(3.5),
                  "Capability & Data Audit",
                  "Full infrastructure dependency mapping, security evaluations, database schema audit, and hosting cost baseline estimations.",
                  tag="Step 01 / Diagnostics", title_color=BLUE_LT)
                  
    add_card_text(slide8, Inches(4.71), Inches(3.2), Inches(3.9), Inches(3.5),
                  "Blueprint & Core Integration",
                  "Architecture blueprints, core ERP S/4HANA environment setups, API integrations, data lakehouse pipeline construction, and commerce catalogs linking.",
                  tag="Steps 02-03 / Engineering", title_color=PURPLE)
                  
    add_card_text(slide8, Inches(8.93), Inches(3.2), Inches(3.9), Inches(3.5),
                  "AI Infusion & SRE Support",
                  "Agentic reasoning model configurations, human-in-the-loop task triggers, automated invoice dispute resolution deployment, and 24x7 active telemetry tracking.",
                  tag="Steps 04-05 / Optimization", title_color=CYAN)

    # =============================================================
    # SLIDE 9 — ARCHITECTURE STACK
    # =============================================================
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide9)
    add_branding(slide9, 9)
    add_tag(slide9, "Structural Architecture")
    add_title(slide9, "ERP runs the business. AI makes it learn.")
    
    # 5 layer stacked blocks on the left (tight)
    stack_x = Inches(0.5)
    stack_w = Inches(5.8)
    stack_h = Inches(0.85)
    stack_spacing = Inches(0.08)
    stack_start_y = Inches(1.9)
    
    layers = [
        ("① Channels & Experience", "Web · Mobile · Stores", CYAN),
        ("② AI & Intelligence Layer", "Agents · Decisioning · MLOps", PURPLE),
        ("③ Integration & Data Fabric", "APIs · Events · Lakehouse", BLUE_LT),
        ("④ ERP & Core Systems", "Finance · Supply Chain · Commerce", GREEN),
        ("⑤ Foundations & Security", "Hybrid Cloud · SRE · IAM", WHITE)
    ]
    
    for i, (name, details, color) in enumerate(layers):
        sy = stack_start_y + i * (stack_h + stack_spacing)
        l_shape = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, stack_x, sy, stack_w, stack_h)
        l_shape.fill.solid()
        l_shape.fill.fore_color.rgb = NAVY_CARD
        l_shape.line.color.rgb = BORDER
        l_shape.line.width = Pt(1.0)
        
        # Color bar on the left of each stack item
        bar = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, stack_x, sy, Inches(0.06), stack_h)
        bar.fill.solid()
        bar.fill.fore_color.rgb = color
        bar.line.fill.background()
        
        tx = slide9.shapes.add_textbox(stack_x + Inches(0.12), sy + Inches(0.08), stack_w - Inches(0.24), stack_h - Inches(0.16))
        tf = tx.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = Inches(0.02)
        
        p = tf.paragraphs[0]
        p.text = name
        p.font.name = "Trebuchet MS"
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = color
        
        p2 = tf.add_paragraph()
        p2.text = details
        p2.font.name = "Calibri"
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = MUTED
        p2.space_before = Pt(2)
        
    # Detail cards on the right (perfect alignment)
    add_card_text(slide9, Inches(6.7), Inches(1.9), Inches(6.1), Inches(2.2),
                  "AI & Intelligence Layer details",
                  [
                      "Multi-agent task orchestration loops based on OpenAI GPT models.",
                      "Custom vector RAG pipelines mapping inventory, tax compliance, and supplier books.",
                      "Contextual semantic embedding paths supporting direct natural language queries."
                  ],
                  title_color=PURPLE)
                  
    add_card_text(slide9, Inches(6.7), Inches(4.35), Inches(6.1), Inches(2.2),
                  "ERP & Core operational systems details",
                  [
                      "Core S/4HANA financial ledger instances configured for zero database drift.",
                      "Inventory databases, supplier logistics schedules, and material planning sheets.",
                      "Headless commerce catalogs, point-of-sale logs, and customer transaction records."
                  ],
                  title_color=GREEN)

    # =============================================================
    # SLIDE 10 — TECHNOLOGY LANDSCAPE
    # =============================================================
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide10)
    add_branding(slide10, 10)
    add_tag(slide10, "Technology Integrations")
    add_title(slide10, "Platforms We Master")
    
    col_w = Inches(3.9)
    col_x1 = Inches(0.5)
    col_x2 = Inches(4.71)
    col_x3 = Inches(8.93)
    col_y = Inches(1.9)
    col_h = Inches(4.8)
    
    # 3 columns with tech chips inside cards
    card_sap = add_card(slide10, col_x1, col_y, col_w, col_h)
    tx_c1 = slide10.shapes.add_textbox(col_x1 + Inches(0.12), col_y + Inches(0.12), col_w - Inches(0.24), Inches(1.0))
    p_c1 = tx_c1.text_frame.paragraphs[0]
    p_c1.text = "🔶 SAP Core Integration"
    p_c1.font.name = "Trebuchet MS"
    p_c1.font.size = Pt(13)
    p_c1.font.bold = True
    p_c1.font.color.rgb = BLUE_LT
    
    sap_landscape = ["SAP S/4HANA", "SAP BTP", "SAP CAR / Retail", "SuccessFactors", "SAP Analytics", "SAP Fiori / UI5", "Signavio", "ABAP Cloud"]
    add_tech_chips(slide10, col_x1 + Inches(0.12), col_y + Inches(0.7), col_w - Inches(0.24), sap_landscape)
    
    # Column 2
    card_cloud = add_card(slide10, col_x2, col_y, col_w, col_h)
    tx_c2 = slide10.shapes.add_textbox(col_x2 + Inches(0.12), col_y + Inches(0.12), col_w - Inches(0.24), Inches(1.0))
    p_c2 = tx_c2.text_frame.paragraphs[0]
    p_c2.text = "☁️ Cloud & Web Frameworks"
    p_c2.font.name = "Trebuchet MS"
    p_c2.font.size = Pt(13)
    p_c2.font.bold = True
    p_c2.font.color.rgb = WHITE
    
    cloud_landscape = ["Microsoft Azure", "AWS VPC Cloud", "Salesforce API", "MuleSoft ESB", "Stripe Gateway", "Shopify headless", "ONDC Protocol", "Kubernetes"]
    add_tech_chips(slide10, col_x2 + Inches(0.12), col_y + Inches(0.7), col_w - Inches(0.24), cloud_landscape)
    
    # Column 3
    card_ai_tech = add_card(slide10, col_x3, col_y, col_w, col_h)
    tx_c3 = slide10.shapes.add_textbox(col_x3 + Inches(0.12), col_y + Inches(0.12), col_w - Inches(0.24), Inches(1.0))
    p_c3 = tx_c3.text_frame.paragraphs[0]
    p_c3.text = "🤖 AI & Modern Database"
    p_c3.font.name = "Trebuchet MS"
    p_c3.font.size = Pt(13)
    p_c3.font.bold = True
    p_c3.font.color.rgb = PURPLE
    
    ai_landscape = ["OpenAI GPT-4", "Claude Sonnet", "Gemini Pro", "LlamaIndex", "FastAPI Python", "Snowflake", "PostgreSQL", "Redis cache"]
    add_tech_chips(slide10, col_x3 + Inches(0.12), col_y + Inches(0.7), col_w - Inches(0.24), ai_landscape)

    # =============================================================
    # SLIDE 11 — CASE STUDIES
    # =============================================================
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide11)
    add_branding(slide11, 11)
    add_tag(slide11, "Case Studies")
    add_title(slide11, "Enterprises Our Team Has Moved")
    
    # 3 columns case study cards (aligned, outcome boxes in green)
    col_w = Inches(3.9)
    col_spacing = Inches(0.31)
    start_x = Inches(0.5)
    card_y = Inches(1.9)
    card_h = Inches(3.4)
    
    # Helper to build case card
    def add_case_card(slide, left, top, width, height, sector, title, desc, outcome, col_theme):
        card = add_card(slide, left, top, width, height)
        tx = slide.shapes.add_textbox(left + Inches(0.12), top + Inches(0.12), width - Inches(0.24), height - Inches(0.24))
        tf = tx.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = Inches(0.02)
        
        p_sec = tf.paragraphs[0]
        p_sec.text = sector.upper()
        p_sec.font.name = "Arial"
        p_sec.font.size = Pt(8.5)
        p_sec.font.bold = True
        p_sec.font.color.rgb = col_theme
        p_sec.space_after = Pt(2)
        
        p_title = tf.add_paragraph()
        p_title.text = title
        p_title.font.name = "Trebuchet MS"
        p_title.font.size = Pt(12.5)
        p_title.font.bold = True
        p_title.font.color.rgb = WHITE
        p_title.space_after = Pt(4)
        
        p_desc = tf.add_paragraph()
        p_desc.text = desc
        p_desc.font.name = "Calibri"
        p_desc.font.size = Pt(10)
        p_desc.font.color.rgb = MUTED
        p_desc.space_after = Pt(10)
        
        # Outcome green banner
        out_shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.12), top + height - Inches(0.9), width - Inches(0.24), Inches(0.7))
        out_shape.fill.solid()
        out_shape.fill.fore_color.rgb = RGBColor(10, 38, 28)
        out_shape.line.color.rgb = RGBColor(30, 80, 50)
        out_shape.line.width = Pt(0.8)
        
        p_out = out_shape.text_frame.paragraphs[0]
        p_out.text = "✓  " + outcome
        p_out.font.name = "Calibri"
        p_out.font.size = Pt(9.5)
        p_out.font.bold = True
        p_out.font.color.rgb = GREEN
        out_shape.text_frame.margin_top = Inches(0.18)

    add_case_card(slide11, start_x, card_y, col_w, card_h, 
                  "Specialty Retail", "Omnichannel Re-Platforming",
                  "Re-engineered inventory tracking systems, consolidating 36 retail branches and D2C commerce with a central operational core database and AI scheduling logic.",
                  "Unified stock tracking & automated replenishment rules", CYAN)
                  
    add_case_card(slide11, start_x + (col_w + col_spacing) * 1, card_y, col_w, card_h, 
                  "Heavy Industry", "High-Volume Data Integration",
                  "Designed structured API routes and event streams between heavy fabrication equipment metrics, supply hubs, and finance ledgers. Clients: Bridgestone · ArcelorMittal.",
                  "Reduced transactional latency across regional hubs", PURPLE)
                  
    add_case_card(slide11, start_x + (col_w + col_spacing) * 2, card_y, col_w, card_h, 
                  "Consumer Goods", "Multi-National ERP Core Rollout",
                  "Structured legal, tax compliance, and localization rules for unified enterprise core templates — 17-country rollout program with shared reporting policies.",
                  "Structured tax governance with standard deployment plans", BLUE_LT)
                  
    # Client logos row
    chips_y = Inches(5.6)
    chips_h = Inches(1.1)
    chips_w = Inches(12.33)
    
    add_card(slide11, Inches(0.5), chips_y, chips_w, chips_h)
    tx_c = slide11.shapes.add_textbox(Inches(0.6), chips_y + Inches(0.08), chips_w - Inches(0.2), chips_h - Inches(0.16))
    tf_c = tx_c.text_frame
    tf_c.word_wrap = True
    tf_c.margin_top = tf_c.margin_bottom = tf_c.margin_left = tf_c.margin_right = Inches(0.02)
    
    p = tf_c.paragraphs[0]
    p.text = "CLIENT PROGRAM EXPERIENCE LED BY OUR ENGINEERS:"
    p.font.name = "Arial"
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = BLUE_LT
    p.space_after = Pt(3)
    
    # 2 rows of 5 client logos to be extremely neat and space-efficient
    p2 = tf_c.add_paragraph()
    p2.text = "RELIANCE    |    BRIDGESTONE    |    ARCELORMITTAL    |    MONSANTO    |    BOOKMYSHOW"
    p2.font.name = "Trebuchet MS"
    p2.font.size = Pt(10)
    p2.font.bold = True
    p2.font.color.rgb = WHITE
    p2.alignment = PP_ALIGN.CENTER
    p2.space_after = Pt(2)
    
    p3 = tf_c.add_paragraph()
    p3.text = "GUESS    |    SAMSONITE    |    BURGER KING    |    GLOBUS STORES    |    ABROS"
    p3.font.name = "Trebuchet MS"
    p3.font.size = Pt(10)
    p3.font.bold = True
    p3.font.color.rgb = WHITE
    p3.alignment = PP_ALIGN.CENTER

    # =============================================================
    # SLIDE 12 — INDUSTRIES
    # =============================================================
    slide12 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide12)
    add_branding(slide12, 12)
    add_tag(slide12, "Industries We Serve")
    add_title(slide12, "Domain experience in depth")
    
    ind_w = Inches(2.85)
    ind_spacing = Inches(0.31)
    ind_start_x = Inches(0.5)
    ind_h = Inches(2.15)
    row_1_y = Inches(1.9)
    row_2_y = Inches(4.35)
    
    industries_r1 = [
        ("Retail & Lifestyle", "Unified inventory layers, point-of-sale integrations, and automated logistics scheduling.", "01"),
        ("Consumer & D2C", "Composable web checkouts, unified customer database profiles, and dispatch logic.", "02"),
        ("Manufacturing", "Plant-level integration architectures, production scheduling, and supply chain visibility.", "03"),
        ("Financial Services", "Regulatory compliance layers, automated reconciliation pipelines, and audit trails.", "04")
    ]
    
    industries_r2 = [
        ("Food & Beverage", "Franchise management, POS connectivity, and real-time perishable inventory control.", "05"),
        ("Agribusiness", "Multi-country seed distribution, multi-currency compliance, and procurement automation.", "06"),
        ("Entertainment", "High-volume ticketing systems, real-time seat allocations, and payment gateways.", "07"),
        ("Healthcare", "Regulatory-compliant data pipelines, patient data governance, and claims automation.", "08")
    ]
    
    for i, (name, desc, num) in enumerate(industries_r1):
        x = ind_start_x + i * (ind_w + ind_spacing)
        add_card_text(slide12, x, row_1_y, ind_w, ind_h, name, desc, tag=num, title_color=WHITE, tag_color=BLUE_LT)
        
    for i, (name, desc, num) in enumerate(industries_r2):
        x = ind_start_x + i * (ind_w + ind_spacing)
        add_card_text(slide12, x, row_2_y, ind_w, ind_h, name, desc, tag=num, title_color=WHITE, tag_color=BLUE_LT)

    # =============================================================
    # SLIDE 13 — CORE PRINCIPLES
    # =============================================================
    slide13 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide13)
    add_branding(slide13, 13)
    add_tag(slide13, "What We Believe")
    add_title(slide13, "Core Operating Principles")
    
    col_w = Inches(5.9)
    col_spacing = Inches(0.53)
    col_x1 = Inches(0.5)
    col_x2 = col_x1 + col_w + col_spacing
    col_y = Inches(1.9)
    col_h = Inches(4.8)
    
    # Principle Helper Function
    def render_principles(tf_pr, num_tag, title, desc, add_space=True):
        p_tag = tf_pr.paragraphs[0] if not tf_pr.paragraphs[0].text else tf_pr.add_paragraph()
        p_tag.text = num_tag
        p_tag.font.name = "Arial"
        p_tag.font.size = Pt(8.5)
        p_tag.font.bold = True
        p_tag.font.color.rgb = BLUE_LT
        p_tag.space_after = Pt(2)
        
        p_t = tf_pr.add_paragraph()
        p_t.text = title
        p_t.font.name = "Trebuchet MS"
        p_t.font.size = Pt(13)
        p_t.font.bold = True
        p_t.font.color.rgb = WHITE
        p_t.space_after = Pt(4)
        
        p_d = tf_pr.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Calibri"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = MUTED
        if add_space:
            p_d.space_after = Pt(18)

    card1 = add_card(slide13, col_x1, col_y, col_w, col_h)
    tx1 = slide13.shapes.add_textbox(col_x1 + Inches(0.18), col_y + Inches(0.18), col_w - Inches(0.36), col_h - Inches(0.36))
    tf_pr1 = tx1.text_frame
    tf_pr1.word_wrap = True
    
    render_principles(tf_pr1, "01 — CONTINUOUS TRANSFORMATION", 
                      "Transformation is continuous, not punctual.",
                      "Every architecture we develop assumes market regulations, transaction loads, and internal workflows will change. We design modules to adapt dynamically, avoiding hardcoded dependencies.")
                      
    render_principles(tf_pr1, "02 — INCLUSIVE AI",
                      "AI is inclusive, not extractive.",
                      "The most successful implementations assist human experts rather than replacing them. We structure agentic tasks to handle repetitive approvals, routing edge cases to managers.", add_space=False)
    
    card2 = add_card(slide13, col_x2, col_y, col_w, col_h)
    tx2 = slide13.shapes.add_textbox(col_x2 + Inches(0.18), col_y + Inches(0.18), col_w - Inches(0.36), col_h - Inches(0.36))
    tf_pr2 = tx2.text_frame
    tf_pr2.word_wrap = True
    
    render_principles(tf_pr2, "03 — COMPOSABLE ARCHITECTURE",
                      "The future of enterprise software is composable.",
                      "We build with standard API connectors and messaging fabrics. A composable design ensures technology partners can be swapped without requiring complete database rewrites.")
                      
    render_principles(tf_pr2, "04 — COMPOUNDING VALUE",
                      "Value should compound long-term.",
                      "A true partner leaves behind documented schemas, automated build scripts, and trained engineering teams. Your digital capabilities grow long after our engagement ends.", add_space=False)

    # =============================================================
    # SLIDE 14 — WHY REVEZA / KPIs
    # =============================================================
    slide14 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide14)
    add_branding(slide14, 14)
    add_tag(slide14, "Why Reveza")
    add_title(slide14, "Senior execution. Modern thinking.")
    
    # 4 KPI boxes row (tight layout)
    kpi_w = Inches(2.85)
    kpi_spacing = Inches(0.31)
    kpi_start_x = Inches(0.5)
    kpi_y = Inches(1.9)
    kpi_h = Inches(1.2)
    
    kpis = [
        ("17+", "Countries Deployed"),
        ("10+", "Enterprise Clients"),
        ("6", "Service Lines"),
        ("24x7", "Managed Services")
    ]
    
    for i, (num, label) in enumerate(kpis):
        kx = kpi_start_x + i * (kpi_w + kpi_spacing)
        box = add_card(slide14, kx, kpi_y, kpi_w, kpi_h, border_col=BLUE)
        
        tx = slide14.shapes.add_textbox(kx + Inches(0.1), kpi_y + Inches(0.08), kpi_w - Inches(0.2), kpi_h - Inches(0.15))
        tf = tx.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = num
        p.font.name = "Trebuchet MS"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = BLUE_LT
        p.alignment = PP_ALIGN.CENTER
        
        p2 = tf.add_paragraph()
        p2.text = label.upper()
        p2.font.name = "Arial"
        p2.font.size = Pt(8.5)
        p2.font.bold = True
        p2.font.color.rgb = WHITE
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(2)
        
    # 3 differentiator cards below (fully aligned)
    diff_w = Inches(3.9)
    diff_spacing = Inches(0.31)
    diff_y = Inches(3.35)
    diff_h = Inches(3.3)
    
    add_card_text(slide14, Inches(0.5), diff_y, diff_w, diff_h,
                  "One Accountable Squad",
                  "No hand-offs between strategy and delivery. A single engineering squad owns the full outcome from audit to go-live.",
                  tag="Practitioners", title_color=BLUE_LT)
                  
    add_card_text(slide14, Inches(4.71), diff_y, diff_w, diff_h,
                  "AI as Core Design",
                  "Intelligence is embedded from system architecture Day 1, not bolted on post-deployment as an afterthought feature layer.",
                  tag="AI-Native", title_color=PURPLE)
                  
    add_card_text(slide14, Inches(8.93), diff_y, diff_w, diff_h,
                  "Zero Disruption Delivery",
                  "Structured dry-run cutovers, robust automated checks, and rollback mitigation plans ensure operations never halt during rollout.",
                  tag="Risk Mitigated", title_color=CYAN)

    # =============================================================
    # SLIDE 15 — CLOSING / CONTACT
    # =============================================================
    slide15 = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide15)
    add_branding(slide15, 15)
    add_tag(slide15, "Let's Build")
    
    # Website logo centered at top of closing slide
    slide15.shapes.add_picture("logo.jpg", Inches(5.916), Inches(1.0), Inches(1.3), Inches(1.3))
    
    # Title
    t_box = slide15.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(11.3), Inches(1.0))
    tf15 = t_box.text_frame
    tf15.word_wrap = True
    p = tf15.paragraphs[0]
    p.text = "Ready to modernize your enterprise core?"
    p.font.name = "Trebuchet MS"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    p2 = tf15.add_paragraph()
    p2.text = "We partner with forward-thinking enterprises to build compounding digital systems."
    p2.font.name = "Calibri"
    p2.font.size = Pt(13)
    p2.font.color.rgb = MUTED
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(4)
    
    # Quote box in center (tightly positioned)
    add_quote(slide15, Inches(2.2), Inches(3.6), Inches(8.93), Inches(1.2), 
              '"AI isn\'t a layer we bolt on after the fact; it\'s a core design principle from the first system conversation."', border_col=BLUE)
              
    # 3 contact cards at the bottom
    c_w = Inches(3.9)
    c_spacing = Inches(0.31)
    c_start_x = Inches(0.5)
    c_y = Inches(5.0)
    c_h = Inches(1.2)
    
    contacts = [
        ("Website Domain", "reveza.tech", "WEB"),
        ("Direct Engagement", "contact.html", "EMAIL / FORM"),
        ("Strategic Partner", "SAP Partner Ecosystem", "BLUEPRINT")
    ]
    
    for i, (name, val, tag) in enumerate(contacts):
        cx = c_start_x + i * (c_w + c_spacing)
        add_card_text(slide15, cx, c_y, c_w, c_h, name, val, tag=tag, title_color=WHITE, tag_color=BLUE_LT)
        
    # Copyright
    copy_box = slide15.shapes.add_textbox(Inches(1.0), Inches(6.55), Inches(11.3), Inches(0.4))
    p_copy = copy_box.text_frame.paragraphs[0]
    p_copy.text = "© 2026 Reveza Technologies. All rights reserved. · Engineered with intelligence."
    p_copy.font.name = "Arial"
    p_copy.font.size = Pt(9)
    p_copy.font.color.rgb = MUTED
    p_copy.alignment = PP_ALIGN.CENTER

    # Save presentation
    filename = "Reveza_Technologies_Presentation_2026.pptx"
    try:
        prs.save(filename)
        print(f"Presentation saved successfully as {filename}")
    except PermissionError:
        filename = "Reveza_Technologies_Presentation_2026_Updated.pptx"
        prs.save(filename)
        print(f"Presentation saved successfully as {filename} (PowerPoint was locking the original file)")

if __name__ == "__main__":
    create_presentation()
