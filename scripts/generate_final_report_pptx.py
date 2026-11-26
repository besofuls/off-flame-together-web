import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

# Theme Colors (Navy, Flame Orange, Water Blue)
BG_COLOR = RGBColor(18, 22, 27)        # #12161B Deep Dark Navy
CARD_BG = RGBColor(26, 32, 40)         # #1A2028
CARD_BORDER = RGBColor(48, 58, 70)     # #303A46
ORANGE = RGBColor(255, 90, 31)         # #FF5A1F Flame Orange
BLUE = RGBColor(74, 163, 223)          # #4AA3DF Water Blue
CREAM = RGBColor(246, 231, 180)        # #F6E7B4
WHITE = RGBColor(255, 255, 255)
MUTED = RGBColor(163, 175, 187)        # #A3AFBB
GREEN = RGBColor(63, 157, 95)          # #3F9D5F
ROW_ALT = RGBColor(33, 40, 49)
HEADER_BG = RGBColor(38, 46, 58)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG_DIR = os.path.join(ROOT_DIR, "public", "img")


def apply_background(slide, prs):
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()

    # Subtle top accent bar (Flame Orange -> Water Blue split)
    bar1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(4.5), Inches(0.06))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = ORANGE
    bar1.line.fill.background()

    bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), 0, Inches(8.833), Inches(0.06))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = BLUE
    bar2.line.fill.background()
    return bg_shape


def add_header(slide, tag_text, title_text, subtitle_text):
    tb_tag = slide.shapes.add_textbox(Inches(0.65), Inches(0.28), Inches(11.8), Inches(0.26))
    p_tag = tb_tag.text_frame.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(9.5)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ORANGE
    p_tag.font.name = "Arial"

    tb_title = slide.shapes.add_textbox(Inches(0.65), Inches(0.52), Inches(11.8), Inches(0.45))
    p_title = tb_title.text_frame.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(21)
    p_title.font.bold = True
    p_title.font.color.rgb = CREAM
    p_title.font.name = "Arial"

    tb_sub = slide.shapes.add_textbox(Inches(0.65), Inches(0.98), Inches(11.8), Inches(0.3))
    p_sub = tb_sub.text_frame.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.size = Pt(10)
    p_sub.font.color.rgb = MUTED
    p_sub.font.name = "Arial"


def add_footer(slide, page_num, total_pages=8):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(7.08), Inches(12.0), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = CARD_BORDER
    line.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.65), Inches(7.13), Inches(12.0), Inches(0.25))
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    p.text = f"HexaVI6 — Off Flame Together (EXE201 Final Report)   |   Slide {page_num} / {total_pages}"
    p.font.size = Pt(8.5)
    p.font.color.rgb = MUTED
    p.font.name = "Arial"


def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER, accent_left=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = border
    shape.line.width = Pt(1.0)

    if accent_left is not None:
        acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + Inches(0.12), Inches(0.07), height - Inches(0.24))
        acc.fill.solid()
        acc.fill.fore_color.rgb = accent_left
        acc.line.fill.background()
    return shape


def init_tf(shape, margin_x=0.22, margin_y=0.18):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(margin_x)
    tf.margin_right = Inches(margin_x)
    tf.margin_top = Inches(margin_y)
    tf.margin_bottom = Inches(margin_y)
    return tf


def add_para_with_runs(tf, runs_data, space_before=6, align=PP_ALIGN.LEFT):
    p = tf.add_paragraph()
    p.space_before = Pt(space_before)
    p.alignment = align
    for text_val, size_val, bold_val, col_val in runs_data:
        r = p.add_run()
        r.text = text_val
        r.font.size = Pt(size_val)
        r.font.bold = bold_val
        r.font.color.rgb = col_val
        r.font.name = "Arial"
    return p


def add_badge(slide, left, top, width, height, text, bg_col, text_col, font_size=9.5):
    b = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    b.fill.solid()
    b.fill.fore_color.rgb = bg_col
    b.line.color.rgb = text_col
    b.line.width = Pt(1.0)
    p = b.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = True
    p.font.color.rgb = text_col
    p.font.name = "Arial"
    return b


def add_styled_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=9, total_row_idx=None):
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), left, top, width, height)
    table = table_shape.table
    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = HEADER_BG
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h_text
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = CREAM
        p.font.name = "Arial"

    for r_idx, row_data in enumerate(rows):
        is_total = total_row_idx is not None and r_idx == total_row_idx
        bg = RGBColor(42, 28, 22) if is_total else (CARD_BG if r_idx % 2 == 0 else ROW_ALT)
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.size = Pt(font_size)
            p.font.bold = is_total or (c_idx == 0)
            p.font.color.rgb = ORANGE if is_total else WHITE
            p.font.name = "Arial"
    return table_shape


def add_image_card(slide, img_name, left, top, width, height, caption=None):
    frame = add_card(slide, left, top, width, height, bg=ROW_ALT, border=CARD_BORDER)
    img_path = os.path.join(IMG_DIR, img_name)
    if os.path.exists(img_path):
        pad = Inches(0.08)
        pic_h = height - Inches(0.36 if caption else 0.16)
        slide.shapes.add_picture(img_path, left + pad, top + pad, width=width - pad * 2, height=pic_h)
    if caption:
        tb = slide.shapes.add_textbox(left + Inches(0.1), top + height - Inches(0.28), width - Inches(0.2), Inches(0.24))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.text = caption
        p.font.size = Pt(8.5)
        p.font.color.rgb = MUTED
        p.font.name = "Arial"
    return frame


def build_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: HERO COVER & EXECUTIVE SUMMARY
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    apply_background(s1, prs)

    add_badge(s1, Inches(0.65), Inches(0.55), Inches(3.7), Inches(0.4),
              "EXE201 FINAL REPORT  •  HEXAVI6", RGBColor(38, 25, 20), ORANGE, 10)

    tb_main = s1.shapes.add_textbox(Inches(0.65), Inches(1.15), Inches(6.9), Inches(1.8))
    tf_m = tb_main.text_frame
    tf_m.word_wrap = True
    pm1 = tf_m.paragraphs[0]
    pm1.text = "OFF FLAME\nTOGETHER"
    pm1.font.size = Pt(42)
    pm1.font.bold = True
    pm1.font.color.rgb = CREAM
    pm1.font.name = "Arial"
    add_para_with_runs(tf_m, [
        ("Game mô phỏng cứu hỏa 3D Low-poly  •  Kiểm chứng thị trường & Chiến lược tăng trưởng", 13, False, MUTED)
    ], space_before=10)

    # Hero Screenshot Showcase on Right
    add_image_card(s1, "cover.jpg", Inches(7.65), Inches(0.55), Inches(5.0), Inches(3.25),
                   "Off Flame Together — Unity 6 Prototype (itch.io)")

    # 4 KPI Cards across middle-bottom
    kpis = [
        ("238", "Lượt xem trang (Views)", "itch.io Storefront Analytics", BLUE),
        ("112", "Lượt tải bản Build", "Đạt >100 active users (47.06% CR)", ORANGE),
        ("17", "Phản hồi chi tiết thật", "82.4% sẵn sàng mua  |  4.41/5★", GREEN),
        ("0 VNĐ", "Chi phí & Doanh thu Beta", "100% Organic Validation", CREAM),
    ]
    for idx, (val, title, sub, col) in enumerate(kpis):
        left = Inches(0.65 + idx * 3.05)
        c = add_card(s1, left, Inches(4.1), Inches(2.85), Inches(1.65), border=CARD_BORDER, accent_left=col)
        tf = init_tf(c, 0.22, 0.16)
        p0 = tf.paragraphs[0]
        p0.text = val
        p0.font.size = Pt(28)
        p0.font.bold = True
        p0.font.color.rgb = col
        p0.font.name = "Arial"
        add_para_with_runs(tf, [(title, 11, True, WHITE)], space_before=6)
        add_para_with_runs(tf, [(sub, 9, False, MUTED)], space_before=3)

    # Bottom roadmap strip
    c_nav = add_card(s1, Inches(0.65), Inches(6.0), Inches(12.0), Inches(0.85), bg=ROW_ALT)
    tf_nav = init_tf(c_nav, 0.25, 0.14)
    p_n = tf_nav.paragraphs[0]
    p_n.text = "LỘ TRÌNH BÁO CÁO (THEO GUIDELINE EXE201)"
    p_n.font.size = Pt(9.5)
    p_n.font.bold = True
    p_n.font.color.rgb = ORANGE
    p_n.font.name = "Arial"
    add_para_with_runs(tf_nav, [
        ("Part 1: ", 10, True, WHITE), ("MVP & Hệ thống   ▸   ", 10, False, MUTED),
        ("Part 2: ", 10, True, WHITE), ("CAP & Phễu chuyển đổi   ▸   ", 10, False, MUTED),
        ("Part 3: ", 10, True, WHITE), ("Analytics, Tài chính & Reviews   ▸   ", 10, False, MUTED),
        ("Part 4: ", 10, True, WHITE), ("Conclusion   ▸   ", 10, False, MUTED),
        ("Part 5: ", 10, True, WHITE), ("Đóng góp nhóm", 10, False, MUTED),
    ], space_before=6)
    add_footer(s1, 1)

    # =========================================================================
    # SLIDE 2: PART 1 - MVP (WITH GAMEPLAY SCREENSHOTS + ACCENT CARDS)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    apply_background(s2, prs)
    add_header(s2, "PART 1 / OUTCOME 1: MINIMUM VIABLE PRODUCT (MVP)",
               "HỆ SINH THÁI SẢN PHẨM & HẠ TẦNG VẬN HÀNH",
               "Kết hợp Game Prototype Unity 6 trên itch.io cùng Landing Page, Admin Dashboard và Database Supabase")

    # Left: 2 stacked real gameplay screenshots
    add_image_card(s2, "water-hose.jpg", Inches(0.65), Inches(1.42), Inches(4.35), Inches(2.65),
                   "Gameplay: Điều khiển vòi nước dập lửa")
    add_image_card(s2, "gameplay-victim.jpg", Inches(0.65), Inches(4.22), Inches(4.35), Inches(2.65),
                   "Gameplay: Tiến vào nhà giải cứu người mắc kẹt")

    # Right: 4 numbered feature cards with left accent
    mvp_cards = [
        ("01", "GAME PROTOTYPE (ITCH.IO)", BLUE, [
            ("Nền tảng:", "Windows PC (Unity 6 Standalone, Low-poly 3D)."),
            ("Phát hành:", "3 bản Build (1.0.0 -> 1.0.1 -> 1.0.2 mới nhất) tại besofuls.itch.io/off-flame-together."),
        ]),
        ("02", "LANDING PAGE & GOOGLE FORM", ORANGE, [
            ("Website:", "besofuls.github.io/off-flame-together-web/ (Song ngữ VI/EN, PC & Mobile)."),
            ("Chuyển đổi:", "Nút tải trực tiếp itch.io + Form Góp ý/Báo lỗi + Link Google Form khảo sát."),
        ]),
        ("03", "ADMIN DASHBOARD & SUPABASE DB", GREEN, [
            ("Quản trị:", "#/admin (Tài khoản: adminoffflame@gmail.com — Supabase Auth + RLS)."),
            ("6 Bảng:", "admin_users, builds, feedback, bug_reports, analytics_snapshots, traffic_referrers."),
        ]),
        ("04", "VIDEO DEMO & TÀI LIỆU KỸ THUẬT", CREAM, [
            ("Video & Docs:", "Video Walkthrough 3–5 phút + ERD, Data Dictionary & Hướng dẫn kiểm tra DB trên GitHub."),
        ]),
    ]
    y_cursor = 1.42
    for num, title, col, items in mvp_cards:
        h = Inches(1.42 if len(items) == 2 else 1.0)
        c = add_card(s2, Inches(5.25), Inches(y_cursor), Inches(7.4), h, accent_left=col)
        tf = init_tf(c, 0.25, 0.14)
        p = tf.paragraphs[0]
        r_num = p.add_run()
        r_num.text = f"[{num}]  "
        r_num.font.size = Pt(11)
        r_num.font.bold = True
        r_num.font.color.rgb = col
        r_num.font.name = "Arial"
        r_t = p.add_run()
        r_t.text = title
        r_t.font.size = Pt(11.5)
        r_t.font.bold = True
        r_t.font.color.rgb = WHITE
        r_t.font.name = "Arial"
        for k, v in items:
            add_para_with_runs(tf, [(f"• {k} ", 9.8, True, CREAM), (v, 9.5, False, MUTED)], space_before=4)
        y_cursor += (1.42 if len(items) == 2 else 1.0) + 0.14
    add_footer(s2, 2)

    # =========================================================================
    # SLIDE 3: PART 2 - CAP & TRUE TRAPEZOID FUNNEL DIAGRAM
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    apply_background(s3, prs)
    add_header(s3, "PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "CHIẾN LƯỢC 2 KÊNH TIẾP CẬN & PHỄU CHUYỂN ĐỔI (0 VNĐ)",
               "Phân phối tự nhiên trên itch.io kết hợp Landing Page điều hướng cộng đồng — tối đa hóa tỷ lệ tải")

    # Left: 2 Channel Cards
    c_ch1 = add_card(s3, Inches(0.65), Inches(1.45), Inches(5.35), Inches(2.55), accent_left=BLUE)
    tf1 = init_tf(c_ch1, 0.25, 0.18)
    p = tf1.paragraphs[0]
    p.text = "KÊNH 1: ITCH.IO STOREFRONT & SEARCH"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.font.name = "Arial"
    add_para_with_runs(tf1, [("• Vai trò: ", 10, True, WHITE), ("Cửa hàng phân phối chính thức 3 bản build Windows PC.", 9.8, False, MUTED)], space_before=8)
    add_para_with_runs(tf1, [("• Chiến thuật: ", 10, True, WHITE), ("Tối ưu từ khóa (off flame, firefighting, simulation) & cập nhật Build liên tục.", 9.8, False, MUTED)], space_before=6)
    add_para_with_runs(tf1, [("• Bằng chứng: ", 10, True, WHITE), ("10 lượt truy cập trực tiếp từ itch.io/search trong 30 ngày gần nhất.", 9.8, False, MUTED)], space_before=6)

    c_ch2 = add_card(s3, Inches(0.65), Inches(4.2), Inches(5.35), Inches(2.65), accent_left=ORANGE)
    tf2 = init_tf(c_ch2, 0.25, 0.18)
    p = tf2.paragraphs[0]
    p.text = "KÊNH 2: LANDING PAGE & CỘNG ĐỒNG"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.font.name = "Arial"
    add_para_with_runs(tf2, [("• Vai trò: ", 10, True, WHITE), ("Trang giới thiệu trực quan, chuyển đổi người xem thành người tải & tester.", 9.8, False, MUTED)], space_before=8)
    add_para_with_runs(tf2, [("• Chiến thuật: ", 10, True, WHITE), ("Chia sẻ qua Zalo, sinh viên ĐH FPT, cộng đồng indie; gắn nút tải + Google Form.", 9.8, False, MUTED)], space_before=6)
    add_para_with_runs(tf2, [("• Bằng chứng: ", 10, True, WHITE), ("Landing Page live + 17 bản khảo sát chi tiết thật (4.41/5★).", 9.8, False, MUTED)], space_before=6)

    # Right: TRUE FUNNEL CARD (Inverted Trapezoids!)
    c_fun_wrap = add_card(s3, Inches(6.25), Inches(1.45), Inches(6.4), Inches(5.4))
    tb_ft = s3.shapes.add_textbox(Inches(6.5), Inches(1.62), Inches(5.9), Inches(0.35))
    p_ft = tb_ft.text_frame.paragraphs[0]
    p_ft.alignment = PP_ALIGN.CENTER
    p_ft.text = "PHỄU CHUYỂN ĐỔI THỰC TẾ (CONVERSION FUNNEL)"
    p_ft.font.size = Pt(12)
    p_ft.font.bold = True
    p_ft.font.color.rgb = CREAM
    p_ft.font.name = "Arial"

    # Funnel tiers: center_x = 8.45 (leaving right side for conversion badges)
    center_x = 8.45
    funnel_layers = [
        (4.1, 1.05, 2.15, "238 VIEWS\n(100% Awareness)", BLUE, "Nguồn: itch.io + Community", RGBColor(26, 48, 66)),
        (3.15, 1.05, 3.30, "112 DOWNLOADS\n(Tải bản Build PC)", ORANGE, "CR: 47.06% (View -> Download)", RGBColor(54, 30, 22)),
        (2.2, 1.05, 4.45, "17 SURVEYS + 1★\n(Phản hồi chi tiết)", GREEN, "15.2% người tải để lại review", RGBColor(24, 48, 34)),
    ]
    for width_in, height_in, top_in, label, col, side_note, badge_bg in funnel_layers:
        trap = s3.shapes.add_shape(
            MSO_SHAPE.TRAPEZOID,
            Inches(center_x - width_in / 2), Inches(top_in),
            Inches(width_in), Inches(height_in)
        )
        trap.rotation = 180  # Invert trapezoid to narrow downward like a true funnel
        trap.fill.solid()
        trap.fill.fore_color.rgb = col
        trap.line.color.rgb = BG_COLOR
        trap.line.width = Pt(2.0)

        # Overlay un-rotated centered textbox so text is upright!
        tb_ov = s3.shapes.add_textbox(
            Inches(center_x - width_in / 2), Inches(top_in + 0.16),
            Inches(width_in), Inches(height_in - 0.3)
        )
        tf_ov = tb_ov.text_frame
        tf_ov.word_wrap = True
        for i_line, line_txt in enumerate(label.split("\n")):
            pl = tf_ov.paragraphs[0] if i_line == 0 else tf_ov.add_paragraph()
            pl.alignment = PP_ALIGN.CENTER
            pl.text = line_txt
            pl.font.size = Pt(13 if i_line == 0 else 9.5)
            pl.font.bold = (i_line == 0)
            pl.font.color.rgb = WHITE if i_line == 0 else CREAM
            pl.font.name = "Arial"

        # Side conversion callout badge
        add_badge(s3, Inches(10.65), Inches(top_in + 0.25), Inches(1.85), Inches(0.55),
                  side_note, badge_bg, col, 8.5)

    # Funnel Spout / Base
    spout = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(center_x - 0.55), Inches(5.55), Inches(1.1), Inches(0.45))
    spout.fill.solid()
    spout.fill.fore_color.rgb = CREAM
    spout.line.fill.background()
    p_sp = spout.text_frame.paragraphs[0]
    p_sp.alignment = PP_ALIGN.CENTER
    p_sp.text = "0 VNĐ"
    p_sp.font.size = Pt(11)
    p_sp.font.bold = True
    p_sp.font.color.rgb = BG_COLOR
    p_sp.font.name = "Arial"

    tb_sp_note = s3.shapes.add_textbox(Inches(6.5), Inches(6.15), Inches(5.9), Inches(0.45))
    psn = tb_sp_note.text_frame.paragraphs[0]
    psn.alignment = PP_ALIGN.CENTER
    psn.text = "100% Organic Growth — Chi phí marketing thực tế: 0 VNĐ"
    psn.font.size = Pt(10)
    psn.font.bold = True
    psn.font.color.rgb = CREAM
    psn.font.name = "Arial"
    add_footer(s3, 3)

    # =========================================================================
    # SLIDE 4: PART 3A - USERS' ANALYTICS (NATIVE CHART + TABLES)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    apply_background(s4, prs)
    add_header(s4, "PART 3: RESULTS — USERS' ANALYTICS",
               "BIỂU ĐỒ TĂNG TRƯỞNG THEO TUẦN & PHÂN BỔ THEO BẢN BUILD",
               "Đối chiếu trực tiếp từ itch.io Analytics (Tổng: 238 Views | 112 Downloads | 47.06% CR)")

    # Left: Native Clustered Column Chart (Views vs Downloads by period)
    c_chart = add_card(s4, Inches(0.65), Inches(1.42), Inches(6.3), Inches(3.65))
    chart_data = CategoryChartData()
    chart_data.categories = ["15/10-27/10", "28/10-03/11", "04/11-10/11", "11/11-17/11", "18/11-26/11"]
    chart_data.add_series("Views (238)", (103, 15, 28, 30, 62))
    chart_data.add_series("Downloads (112)", (34, 8, 18, 8, 44))

    chart_frame = s4.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.8), Inches(1.55), Inches(6.0), Inches(3.4), chart_data
    )
    chart = chart_frame.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.TOP
    chart.legend.font.size = Pt(9.5)
    chart.legend.font.color.rgb = WHITE
    chart.has_title = True
    chart.chart_title.text_frame.text = "Xu hướng Views & Downloads qua 5 giai đoạn"
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(11)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    chart.chart_title.text_frame.paragraphs[0].font.color.rgb = CREAM

    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.size = Pt(8.5)
    plot.data_labels.font.color.rgb = WHITE
    plot.series[0].format.fill.solid()
    plot.series[0].format.fill.fore_color.rgb = BLUE
    plot.series[1].format.fill.solid()
    plot.series[1].format.fill.fore_color.rgb = ORANGE

    cat_ax = chart.category_axis
    cat_ax.tick_labels.font.size = Pt(8.5)
    cat_ax.tick_labels.font.color.rgb = MUTED
    val_ax = chart.value_axis
    val_ax.tick_labels.font.size = Pt(8.5)
    val_ax.tick_labels.font.color.rgb = MUTED
    val_ax.has_major_gridlines = True

    # Bottom Left: Build Breakdown Horizontal Bar Chart
    c_bchart = add_card(s4, Inches(0.65), Inches(5.2), Inches(6.3), Inches(1.7))
    b_data = CategoryChartData()
    b_data.categories = ["Build 1.0.0", "Build 1.0.1", "Build 1.0.2 (Mới)"]
    b_data.add_series("Downloads", (25, 37, 50))
    b_frame = s4.shapes.add_chart(
        XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.8), Inches(5.28), Inches(6.0), Inches(1.55), b_data
    )
    bc = b_frame.chart
    bc.has_legend = False
    bc.has_title = True
    bc.chart_title.text_frame.text = "Lượt tải theo từng phiên bản Build (Tổng = 112)"
    bc.chart_title.text_frame.paragraphs[0].font.size = Pt(10)
    bc.chart_title.text_frame.paragraphs[0].font.bold = True
    bc.chart_title.text_frame.paragraphs[0].font.color.rgb = ORANGE
    bp = bc.plots[0]
    bp.has_data_labels = True
    bp.data_labels.font.size = Pt(9)
    bp.data_labels.font.color.rgb = WHITE
    bp.series[0].format.fill.solid()
    bp.series[0].format.fill.fore_color.rgb = ORANGE
    bc.category_axis.tick_labels.font.size = Pt(9)
    bc.category_axis.tick_labels.font.color.rgb = WHITE
    bc.value_axis.tick_labels.font.size = Pt(8)
    bc.value_axis.tick_labels.font.color.rgb = MUTED

    # Right: Weekly Table + Insight Card
    weekly_headers = ["Giai đoạn", "Views", "DL", "CR", "Sự kiện chính"]
    weekly_rows = [
        ["15/10 – 27/10", "103", "34", "33.0%", "Ra mắt Build 1.0.0 & 1.0.1"],
        ["28/10 – 03/11", "15", "8", "53.3%", "Traffic Landing Page & Zalo"],
        ["04/11 – 10/11", "28", "18", "64.3%", "Đạt đỉnh 06/11 (9 DL/ngày)"],
        ["11/11 – 17/11", "30", "8", "26.7%", "Phát hành Build 1.0.2"],
        ["18/11 – 26/11", "62", "44", "71.0%", "Cao điểm cuối kỳ (1.0.2)"],
        ["TỔNG CỘNG", "238", "112", "47.1%", "Vượt mốc >=100 active users"],
    ]
    add_styled_table(
        s4, Inches(7.15), Inches(1.42), Inches(5.5), Inches(3.65),
        weekly_headers, weekly_rows,
        col_widths=[Inches(1.25), Inches(0.65), Inches(0.55), Inches(0.65), Inches(2.4)],
        font_size=8.8, total_row_idx=5
    )

    c_ins = add_card(s4, Inches(7.15), Inches(5.2), Inches(5.5), Inches(1.7), accent_left=GREEN)
    tfi = init_tf(c_ins, 0.25, 0.16)
    pi = tfi.paragraphs[0]
    pi.text = "NHẬN XÉT TỪ SỐ LIỆU THỰC TẾ"
    pi.font.size = Pt(11)
    pi.font.bold = True
    pi.font.color.rgb = GREEN
    pi.font.name = "Arial"
    add_para_with_runs(tfi, [("• Build 1.0.2 chiếm 44.7% tổng lượt tải (50/112), chứng tỏ các bản vá lỗi cải thiện trải nghiệm rất hiệu quả.", 9.5, False, WHITE)], space_before=6)
    add_para_with_runs(tfi, [("• Tỷ lệ chuyển đổi giai đoạn cuối đạt 71.0%, kéo CR trung bình toàn kỳ lên 47.06%.", 9.5, False, MUTED)], space_before=4)
    add_footer(s4, 4)

    # =========================================================================
    # SLIDE 5: PART 3B - REVENUE, COSTS & FINANCIAL ANALYSIS
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    apply_background(s5, prs)
    add_header(s5, "PART 3: RESULTS — REVENUE, COSTS & FINANCIAL ANALYSIS",
               "BẢNG DOANH THU - CHI PHÍ & LỘ TRÌNH THƯƠNG MẠI HÓA",
               "Minh bạch số liệu thực tế (0 VNĐ) và phân tích 2 mô hình tạo doanh thu sau khi vượt mốc 100 người dùng")

    rc_headers = ["Giai đoạn", "Doanh thu", "Chi phí MKT", "Chi phí Hạ tầng", "Lợi nhuận", "Ghi chú thực tế"]
    rc_rows = [
        ["W4 – W7 (15/10 – 10/11)", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "Phát hành miễn phí kiểm chứng MVP"],
        ["W8+ (11/11 – 26/11)", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "GitHub Pages, Supabase Free, itch.io Free"],
        ["TỔNG CỘNG", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "Đạt 112 Downloads (112% KPI >=100 users)"],
    ]
    add_styled_table(
        s5, Inches(0.65), Inches(1.42), Inches(12.0), Inches(1.62),
        rc_headers, rc_rows,
        col_widths=[Inches(2.2), Inches(1.2), Inches(1.3), Inches(1.6), Inches(1.2), Inches(4.5)],
        font_size=9, total_row_idx=2
    )

    # Visual Guideline Progress Bar (112 / 100 users)
    c_prog = add_card(s5, Inches(0.65), Inches(3.18), Inches(12.0), Inches(0.72), bg=ROW_ALT)
    tb_pr = s5.shapes.add_textbox(Inches(0.85), Inches(3.26), Inches(5.3), Inches(0.5))
    p_pr = tb_pr.text_frame.paragraphs[0]
    p_pr.text = "Mục tiêu Guideline (Freemium / Ad-supported): >= 100 Users"
    p_pr.font.size = Pt(10)
    p_pr.font.bold = True
    p_pr.font.color.rgb = WHITE
    p_pr.font.name = "Arial"

    # Bar track & fill
    track = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.25), Inches(3.38), Inches(4.8), Inches(0.3))
    track.fill.solid()
    track.fill.fore_color.rgb = BG_COLOR
    track.line.color.rgb = CARD_BORDER
    fill_bar = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.25), Inches(3.38), Inches(4.8), Inches(0.3))
    fill_bar.fill.solid()
    fill_bar.fill.fore_color.rgb = GREEN
    fill_bar.line.fill.background()
    p_fb = fill_bar.text_frame.paragraphs[0]
    p_fb.alignment = PP_ALIGN.CENTER
    p_fb.text = "112 / 100 DOWNLOADS (ĐẠT 112%)"
    p_fb.font.size = Pt(9.5)
    p_fb.font.bold = True
    p_fb.font.color.rgb = WHITE
    p_fb.font.name = "Arial"

    add_badge(s5, Inches(11.2), Inches(3.33), Inches(1.25), Inches(0.4), "PASSED ✓", RGBColor(24, 48, 34), GREEN, 9.5)

    # Two Financial Analysis Options with top color bands
    for idx, (tag, title, col, items) in enumerate([
        ("DÀI HẠN  •  B2C SCALE", "HƯỚNG 1: PORT MOBILE + IN-APP ADS (FREEMIUM)", BLUE, [
            ("Chiến lược sản phẩm:", "Hoàn thiện theo 17 góp ý thật, chuyển đổi sang Android/iOS để tiếp cận tệp người chơi casual rộng lớn."),
            ("Nguồn thu (IAA):", "Rewarded Video (hồi sinh, thêm thời gian/bình chữa cháy) + Interstitial Ads giữa màn chơi."),
            ("Chi phí & Điểm hòa vốn:", "Phí Google Play Console $25 (~630k VNĐ, trả 1 lần). Với eCPM $1.5–$3.0, chỉ cần ~10k–15k lượt xem quảng cáo là hòa vốn phát hành."),
        ]),
        ("NGẮN HẠN  •  B2B CASHFLOW", "HƯỚNG 2: B2B LICENSING / BRANDED ADVERGAME", ORANGE, [
            ("Ý tưởng cốt lõi:", "Bán hoặc cấp phép bản quyền game cho đối tác tích hợp vào hệ thống/app của họ làm game quảng cáo tương tác."),
            ("Khách hàng mục tiêu:", "Doanh nghiệp bảo hiểm, trung tâm thương mại, sự kiện truyền thông & chiến dịch nâng cao nhận thức PCCC."),
            ("Hiệu quả tài chính:", "Tùy biến logo/nhân vật/bối cảnh thương hiệu. Thu tiền theo hợp đồng B2B, hoàn vốn nhanh mà không tốn ngân sách chạy Ads B2C."),
        ]),
    ]):
        x = Inches(0.65 + idx * 6.15)
        c = add_card(s5, x, Inches(4.08), Inches(5.85), Inches(2.82), border=col)
        band = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(4.08), Inches(5.85), Inches(0.36))
        band.fill.solid()
        band.fill.fore_color.rgb = col
        band.line.fill.background()
        pb = band.text_frame.paragraphs[0]
        pb.text = f"  {tag}"
        pb.font.size = Pt(9.5)
        pb.font.bold = True
        pb.font.color.rgb = BG_COLOR
        pb.font.name = "Arial"

        tb_t = s5.shapes.add_textbox(x + Inches(0.2), Inches(4.52), Inches(5.45), Inches(0.35))
        pt = tb_t.text_frame.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(11.5)
        pt.font.bold = True
        pt.font.color.rgb = CREAM
        pt.font.name = "Arial"

        tb_b = s5.shapes.add_textbox(x + Inches(0.2), Inches(4.85), Inches(5.45), Inches(1.95))
        tf_b = tb_b.text_frame
        tf_b.word_wrap = True
        for i_it, (k, v) in enumerate(items):
            if i_it == 0:
                p0 = tf_b.paragraphs[0]
                r1 = p0.add_run(); r1.text = f"• {k} "; r1.font.size = Pt(9.8); r1.font.bold = True; r1.font.color.rgb = WHITE; r1.font.name = "Arial"
                r2 = p0.add_run(); r2.text = v; r2.font.size = Pt(9.5); r2.font.color.rgb = MUTED; r2.font.name = "Arial"
            else:
                add_para_with_runs(tf_b, [(f"• {k} ", 9.8, True, WHITE), (v, 9.5, False, MUTED)], space_before=6)
    add_footer(s5, 5)

    # =========================================================================
    # SLIDE 6: PART 3C - CUSTOMERS' REVIEWS (CHART + QUOTE CARDS)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    apply_background(s6, prs)
    add_header(s6, "PART 3: RESULTS — CUSTOMERS' REVIEWS",
               "PHÂN TÍCH 17 PHẢN HỒI THẬT TỪ NGƯỜI CHƠI (GOOGLE FORM & ITCH.IO)",
               "Thu thập từ 16/10 – 25/10/2026: Điểm giới thiệu 4.41/5★  |  82.4% (14/17) sẵn sàng ủng hộ 20k–50k VNĐ")

    # Left Top: 2 Mini KPI Badges
    for idx, (big, sub, col) in enumerate([
        ("4.41 / 5.0 ★", "Điểm giới thiệu bạn bè (N=17)", GREEN),
        ("82.4% CÓ", "Sẵn sàng mua (20k–50k VNĐ)", ORANGE),
    ]):
        c_m = add_card(s6, Inches(0.65 + idx * 2.55), Inches(1.42), Inches(2.4), Inches(1.1), accent_left=col)
        tfm = init_tf(c_m, 0.2, 0.14)
        pm = tfm.paragraphs[0]
        pm.text = big
        pm.font.size = Pt(18)
        pm.font.bold = True
        pm.font.color.rgb = col
        pm.font.name = "Arial"
        add_para_with_runs(tfm, [(sub, 9, False, MUTED)], space_before=4)

    # Left Bottom: Horizontal Bar Chart of Liked Elements
    c_lik = add_card(s6, Inches(0.65), Inches(2.68), Inches(4.95), Inches(4.2))
    l_data = CategoryChartData()
    l_data.categories = ["Giao diện / HD", "Cơ chế dập lửa", "Cứu người", "Điều khiển", "Âm thanh", "Đồ họa Low-poly"]
    l_data.add_series("Số lượt chọn (N=17)", (3, 4, 4, 5, 9, 11))
    lf = s6.shapes.add_chart(
        XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.75), Inches(2.8), Inches(4.75), Inches(3.95), l_data
    )
    lc = lf.chart
    lc.has_legend = False
    lc.has_title = True
    lc.chart_title.text_frame.text = "Yếu tố người chơi yêu thích nhất"
    lc.chart_title.text_frame.paragraphs[0].font.size = Pt(10.5)
    lc.chart_title.text_frame.paragraphs[0].font.bold = True
    lc.chart_title.text_frame.paragraphs[0].font.color.rgb = BLUE
    lp = lc.plots[0]
    lp.has_data_labels = True
    lp.data_labels.font.size = Pt(9)
    lp.data_labels.font.color.rgb = WHITE
    lp.series[0].format.fill.solid()
    lp.series[0].format.fill.fore_color.rgb = BLUE
    lc.category_axis.tick_labels.font.size = Pt(8.8)
    lc.category_axis.tick_labels.font.color.rgb = WHITE
    lc.value_axis.tick_labels.font.size = Pt(8)
    lc.value_axis.tick_labels.font.color.rgb = MUTED

    # Right: 4 Quote Cards
    quotes = [
        ("Tester #5 (18/10)  •  4/5 ★", GREEN,
         "\"Thích cách tình huống bắt đầu từ đám cháy nhỏ rồi thành vụ cháy lớn... Phần vào nhà cứu người bị kẹt hấp dẫn nhất.\"",
         "Góp ý: Thêm phụ đề chuyển cảnh & màn tổng kết nhiệm vụ."),
        ("Tester #7 (19/10)  •  5/5 ★", BLUE,
         "\"Cảnh lính cứu hỏa đến hiện trường, dập lửa ở cửa rồi vào nhà cứu người tạo cảm giác khẩn cấp, có mục tiêu rõ ràng.\"",
         "Góp ý: Thêm khói trong nhà, tiếng NPC kêu cứu định hướng."),
        ("Tester #8 & #12 (20–23/10)  •  5/5 ★", ORANGE,
         "\"Concept low-poly rất phù hợp... Cơ chế dập lửa dễ hiểu nhưng cần phản hồi rõ hơn khi nước chạm vào lửa.\"",
         "Góp ý: Thêm hiệu ứng bốc hơi/xèo & bảng chấm điểm chơi lại."),
        ("Tester #4 (17/10)  •  Yêu cầu cải thiện", CREAM,
         "\"Khá kỳ vọng cho chế độ co-op sắp ra mắt.\"",
         "Góp ý trực tiếp: Không nên hiện mã QR giữa lúc chơi vì làm đứt mạch game."),
    ]
    for idx, (who, col, q_text, imp_text) in enumerate(quotes):
        top = Inches(1.42 + idx * 1.4)
        cq = add_card(s6, Inches(5.85), top, Inches(6.8), Inches(1.25), accent_left=col)
        tfq = init_tf(cq, 0.24, 0.12)
        pq = tfq.paragraphs[0]
        pq.text = who
        pq.font.size = Pt(9.8)
        pq.font.bold = True
        pq.font.color.rgb = col
        pq.font.name = "Arial"
        add_para_with_runs(tfq, [(q_text, 9.3, False, WHITE)], space_before=3)
        add_para_with_runs(tfq, [(imp_text, 8.8, False, MUTED)], space_before=3)
    add_footer(s6, 6)

    # =========================================================================
    # SLIDE 7: PART 4 - CONCLUSION (3 PILLARS + ACTION FLOW)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    apply_background(s7, prs)
    add_header(s7, "PART 4: CONCLUSION",
               "BÀI HỌC KINH NGHIỆM, HẠN CHẾ & HƯỚNG PHÁT TRIỂN",
               "Tổng hợp từ số liệu thực nghiệm (238 Views / 112 Downloads) và 17 góp ý chi tiết")

    conc_cols = [
        ("1. LESSONS LEARNED", "BÀI HỌC KINH NGHIỆM", GREEN, [
            ("Core Concept thu hút:", "Tỷ lệ tải 47.06% và điểm giới thiệu 4.41/5★ chứng minh chủ đề cứu hỏa Low-poly rất có sức hút."),
            ("Cập nhật liên tục hiệu quả:", "Build 1.0.2 đạt 50 downloads (44.7% tổng tải), minh chứng việc vá lỗi giúp tăng trưởng rõ rệt."),
            ("Cách thu thập feedback:", "Người chơi ít rating công khai trên itch.io (1/112) nhưng góp ý rất sâu qua Google Form."),
        ]),
        ("2. LIMITATIONS", "HẠN CHẾ HIỆN TẠI", ORANGE, [
            ("Chưa có Co-op Online:", "Bản hiện tại mới chơi đơn offline trên PC, chưa đáp ứng kỳ vọng chơi cùng bạn bè."),
            ("Trải nghiệm UX ban đầu:", "Thiếu mũi tên/viền sáng chỉ bình chữa cháy và hiệu ứng phản hồi khi nước trúng lửa."),
            ("Chưa thương mại hóa:", "Doanh thu thực tế 0 VNĐ, thời lượng 1 màn demo chưa tạo lý do chơi lại nhiều lần."),
        ]),
        ("3. SUGGESTIONS", "ĐỀ XUẤT CẢI TIẾN", BLUE, [
            ("Nâng cấp UX & Game Feel:", "Thêm UI chỉ dẫn mục tiêu, hiệu ứng bốc hơi/xèo, màn tổng kết điểm và bỏ QR giữa trận."),
            ("Mở rộng nội dung & Co-op:", "Thêm nhiều màn chơi với độ khó tăng dần, nhiều kết thúc và chế độ Multiplayer."),
            ("Triển khai kiếm tiền:", "Port Mobile + In-App Ads (Rewarded Video) hoặc đóng gói bán B2B Branded Advergame."),
        ]),
    ]
    for idx, (tag, title, col, items) in enumerate(conc_cols):
        x = Inches(0.65 + idx * 4.1)
        c = add_card(s7, x, Inches(1.45), Inches(3.8), Inches(5.4), border=col)
        band = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.45), Inches(3.8), Inches(0.65))
        band.fill.solid()
        band.fill.fore_color.rgb = col
        band.line.fill.background()
        tfb = band.text_frame
        tfb.margin_left = Inches(0.2)
        pb1 = tfb.paragraphs[0]
        pb1.text = tag
        pb1.font.size = Pt(9)
        pb1.font.bold = True
        pb1.font.color.rgb = BG_COLOR
        pb1.font.name = "Arial"
        add_para_with_runs(tfb, [(title, 12, True, BG_COLOR)], space_before=1)

        tb_body = s7.shapes.add_textbox(x + Inches(0.2), Inches(2.25), Inches(3.4), Inches(4.4))
        tf_bd = tb_body.text_frame
        tf_bd.word_wrap = True
        for i_it, (k, v) in enumerate(items):
            if i_it == 0:
                p0 = tf_bd.paragraphs[0]
                r1 = p0.add_run(); r1.text = f"• {k} "; r1.font.size = Pt(10.5); r1.font.bold = True; r1.font.color.rgb = WHITE; r1.font.name = "Arial"
                r2 = p0.add_run(); r2.text = v; r2.font.size = Pt(9.8); r2.font.color.rgb = MUTED; r2.font.name = "Arial"
            else:
                add_para_with_runs(tf_bd, [(f"• {k} ", 10.5, True, WHITE), (v, 9.8, False, MUTED)], space_before=14)
    add_footer(s7, 7)

    # =========================================================================
    # SLIDE 8: PART 5 - MEMBERS' CONTRIBUTION & MENTOR MEETINGS (EDITABLE)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    apply_background(s8, prs)
    add_header(s8, "PART 5: MEMBERS' CONTRIBUTION",
               "PHÂN CÔNG THÀNH VIÊN & LỊCH SỬ HỌP LECTURER / MENTOR",
               "Khung bảng đã thiết kế sẵn — nhóm điền % đóng góp & ngày giờ họp thực tế trực tiếp trên PowerPoint")

    tb_m1 = s8.shapes.add_textbox(Inches(0.65), Inches(1.38), Inches(12.0), Inches(0.26))
    pm1 = tb_m1.text_frame.paragraphs[0]
    pm1.text = "1. BẢNG ĐÓNG GÓP CỦA 6 THÀNH VIÊN (MEMBERS' CONTRIBUTION)"
    pm1.font.size = Pt(10.5)
    pm1.font.bold = True
    pm1.font.color.rgb = ORANGE
    pm1.font.name = "Arial"

    m_headers = ["Họ và tên", "Vai trò (Role)", "Đầu việc chính phụ trách", "Tỷ lệ (%)"]
    m_rows = [
        ["Trần Ngọc Minh", "[Điền vai trò, VD: Team Lead / Dev]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["Hồ Kim Thành", "[Điền vai trò]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["Ngô Triều Duy", "[Điền vai trò]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["Nguyễn Đình Khải", "[Điền vai trò]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["Trần Uy Đạt", "[Điền vai trò]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["Trần Thiện Nhân", "[Điền vai trò]", "[Điền đầu việc cụ thể...]", "[... %]"],
        ["TỔNG CỘNG", "6 thành viên", "Hoàn thiện MVP, CAP, Results & Báo cáo", "100%"],
    ]
    add_styled_table(
        s8, Inches(0.65), Inches(1.66), Inches(12.0), Inches(2.5),
        m_headers, m_rows,
        col_widths=[Inches(2.3), Inches(2.8), Inches(5.5), Inches(1.4)],
        font_size=8.8, total_row_idx=6
    )

    tb_m2 = s8.shapes.add_textbox(Inches(0.65), Inches(4.32), Inches(12.0), Inches(0.26))
    pm2 = tb_m2.text_frame.paragraphs[0]
    pm2.text = "2. LỊCH SỬ CÁC BUỔI HỌP VỚI LECTURER & MENTOR (XẾP THEO THỨ TỰ NGÀY GIỜ)"
    pm2.font.size = Pt(10.5)
    pm2.font.bold = True
    pm2.font.color.rgb = BLUE
    pm2.font.name = "Arial"

    meet_headers = ["Ngày & Giờ", "Đối tượng", "Nội dung chính đã trao đổi", "Kết quả / Action Items"]
    meet_rows = [
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Chốt đề tài & scope MVP Off Flame Together]", "[Đã duyệt / Điều chỉnh ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Review Outcome 1 (Landing Page, Admin, DB)]", "[Bổ sung hướng dẫn DB ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Review tiến độ Build & chiến lược CAP]", "[Tăng cường thu thập feedback ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Kiểm tra số liệu trước Final Report]", "[Hoàn thiện Part 3, 4, 5 ...]"],
    ]
    add_styled_table(
        s8, Inches(0.65), Inches(4.6), Inches(12.0), Inches(2.25),
        meet_headers, meet_rows,
        col_widths=[Inches(2.0), Inches(2.2), Inches(4.6), Inches(3.2)],
        font_size=8.8
    )
    add_footer(s8, 8)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    out_repo = os.path.join(ROOT_DIR, "docs", "HexaVI6_Final_Report_EXE201.pptx")
    build_presentation(out_repo)
