import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Theme Colors (Navy, Flame Orange, Water Blue)
BG_COLOR = RGBColor(20, 24, 29)        # #14181D Deep Dark Navy
CARD_BG = RGBColor(28, 34, 41)         # #1C2229
CARD_BORDER = RGBColor(47, 56, 66)     # #2F3842
ORANGE = RGBColor(255, 90, 31)         # #FF5A1F Flame Orange
BLUE = RGBColor(74, 163, 223)          # #4AA3DF Water Blue
CREAM = RGBColor(246, 231, 180)        # #F6E7B4
WHITE = RGBColor(255, 255, 255)
MUTED = RGBColor(163, 175, 187)        # #A3AFBB
GREEN = RGBColor(63, 157, 95)
ROW_ALT = RGBColor(34, 41, 50)
HEADER_BG = RGBColor(38, 46, 56)


def apply_background(slide, prs):
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()
    return bg_shape


def add_header(slide, tag_text, title_text, subtitle_text):
    tb_tag = slide.shapes.add_textbox(Inches(0.65), Inches(0.32), Inches(11.8), Inches(0.28))
    tf_tag = tb_tag.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ORANGE
    p_tag.font.name = "Arial"

    tb_title = slide.shapes.add_textbox(Inches(0.65), Inches(0.56), Inches(11.8), Inches(0.48))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(21)
    p_title.font.bold = True
    p_title.font.color.rgb = CREAM
    p_title.font.name = "Arial"

    tb_sub = slide.shapes.add_textbox(Inches(0.65), Inches(1.06), Inches(11.8), Inches(0.32))
    tf_sub = tb_sub.text_frame
    tf_sub.word_wrap = True
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.size = Pt(10.5)
    p_sub.font.color.rgb = MUTED
    p_sub.font.name = "Arial"


def add_footer(slide, page_num, total_pages=8):
    tb = slide.shapes.add_textbox(Inches(0.65), Inches(7.12), Inches(12.0), Inches(0.25))
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    p.text = f"HexaVI6 — Off Flame Together (EXE201 Final Report)   |   {page_num} / {total_pages}"
    p.font.size = Pt(8.5)
    p.font.color.rgb = MUTED
    p.font.name = "Arial"


def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = border
    shape.line.width = Pt(1.1)
    return shape


def init_tf(shape, margin_x=0.25, margin_y=0.2):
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


def add_styled_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=9.5, total_row_idx=None):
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
        bg = RGBColor(40, 28, 22) if is_total else (CARD_BG if r_idx % 2 == 0 else ROW_ALT)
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


def build_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: COVER & EXECUTIVE SUMMARY
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    apply_background(s1, prs)

    pill = add_card(s1, Inches(0.8), Inches(0.8), Inches(3.7), Inches(0.45), bg=RGBColor(38, 25, 20), border=ORANGE)
    p_pill = pill.text_frame.paragraphs[0]
    p_pill.alignment = PP_ALIGN.CENTER
    p_pill.text = "EXE201 FINAL REPORT  |  NHÓM HEXAVI6"
    p_pill.font.size = Pt(11)
    p_pill.font.bold = True
    p_pill.font.color.rgb = ORANGE
    p_pill.font.name = "Arial"

    tb_main = s1.shapes.add_textbox(Inches(0.8), Inches(1.55), Inches(11.6), Inches(1.5))
    tf_m = tb_main.text_frame
    tf_m.word_wrap = True
    pm1 = tf_m.paragraphs[0]
    pm1.text = "OFF FLAME TOGETHER"
    pm1.font.size = Pt(42)
    pm1.font.bold = True
    pm1.font.color.rgb = CREAM
    pm1.font.name = "Arial"
    add_para_with_runs(tf_m, [
        ("Game mô phỏng cứu hỏa 3D Low-poly  •  Kiểm chứng thị trường & Chiến lược tăng trưởng", 16, False, MUTED)
    ], space_before=10)

    kpis = [
        ("238", "Lượt xem trang (Views)", "itch.io Storefront Analytics", BLUE),
        ("112", "Lượt tải bản Build", "Đạt >100 active users (47.06% CR)", ORANGE),
        ("17", "Phản hồi chi tiết thật", "82.4% sẵn sàng mua  |  4.41/5★ giới thiệu", GREEN),
        ("0 VNĐ", "Chi phí & Doanh thu Beta", "100% Organic Validation", CREAM),
    ]
    for idx, (val, title, sub, col) in enumerate(kpis):
        left = Inches(0.8 + idx * 3.0)
        c = add_card(s1, left, Inches(3.5), Inches(2.8), Inches(1.85), border=col)
        tf = init_tf(c, 0.2, 0.22)
        p0 = tf.paragraphs[0]
        p0.text = val
        p0.font.size = Pt(30)
        p0.font.bold = True
        p0.font.color.rgb = col
        p0.font.name = "Arial"
        add_para_with_runs(tf, [(title, 11.5, True, WHITE)], space_before=8)
        add_para_with_runs(tf, [(sub, 9.5, False, MUTED)], space_before=4)

    c_nav = add_card(s1, Inches(0.8), Inches(5.75), Inches(11.8), Inches(1.0))
    tf_nav = init_tf(c_nav, 0.3, 0.18)
    p_n = tf_nav.paragraphs[0]
    p_n.text = "CẤU TRÚC BÁO CÁO (THEO GUIDELINE EXE201)"
    p_n.font.size = Pt(10.5)
    p_n.font.bold = True
    p_n.font.color.rgb = ORANGE
    p_n.font.name = "Arial"
    add_para_with_runs(tf_nav, [
        ("Part 1: ", 10.5, True, WHITE), ("MVP & Hệ thống   |   ", 10.5, False, MUTED),
        ("Part 2: ", 10.5, True, WHITE), ("Customer Acquisition Plan (CAP)   |   ", 10.5, False, MUTED),
        ("Part 3: ", 10.5, True, WHITE), ("Results, Financial Analysis & Reviews   |   ", 10.5, False, MUTED),
        ("Part 4: ", 10.5, True, WHITE), ("Conclusion   |   ", 10.5, False, MUTED),
        ("Part 5: ", 10.5, True, WHITE), ("Members' Contribution", 10.5, False, MUTED),
    ], space_before=8)
    add_footer(s1, 1)

    # =========================================================================
    # SLIDE 2: PART 1 - MINIMUM VIABLE PRODUCT (MVP)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    apply_background(s2, prs)
    add_header(s2, "PART 1 / OUTCOME 1: MINIMUM VIABLE PRODUCT (MVP)",
               "HỆ SINH THÁI SẢN PHẨM & HẠ TẦNG VẬN HÀNH",
               "Đảm bảo sản phẩm chạy ổn định, dễ tải, có hệ thống thu thập phản hồi và quản trị dữ liệu thực tế")

    mvp_cards = [
        ("1. GAME PROTOTYPE (ITCH.IO)", BLUE, [
            ("Nền tảng:", "Windows PC (Unity 6 Standalone, Low-poly 3D)."),
            ("Các bản phát hành:", "Build 1.0.0 -> 1.0.1 -> 1.0.2 (mới nhất)."),
            ("Core Loop:", "Phát hiện cháy -> Dùng bình chữa cháy -> Gọi cứu hỏa -> Dập lửa & cứu người mắc kẹt."),
            ("Link tải:", "besofuls.itch.io/off-flame-together")
        ]),
        ("2. LANDING PAGE & KHẢO SÁT", ORANGE, [
            ("Website chính thức:", "besofuls.github.io/off-flame-together-web/"),
            ("Tính năng:", "Song ngữ (VI/EN), tương thích PC & Mobile, giới thiệu cốt truyện, gallery ảnh game, nút tải itch.io."),
            ("Thu thập dữ liệu:", "Tích hợp Form Góp ý/Báo lỗi (Supabase) & Link Google Form khảo sát người chơi."),
        ]),
        ("3. ADMIN DASHBOARD & DATABASE", GREEN, [
            ("Trang quản trị:", ".../off-flame-together-web/#/admin"),
            ("Tài khoản kiểm tra:", "adminoffflame@gmail.com (Supabase Auth + RLS)."),
            ("Database (6 bảng):", "admin_users, builds, feedback, bug_reports, analytics_snapshots, traffic_referrers."),
            ("Chức năng:", "Duyệt góp ý/lỗi, quản lý build, theo dõi Analytics."),
        ]),
        ("4. VIDEO DEMO & TÀI LIỆU", CREAM, [
            ("Video Walkthrough:", "Quay trực tiếp gameplay, landing page & thao tác kiểm tra Admin Dashboard."),
            ("Tài liệu kỹ thuật:", "ERD, Data Dictionary, Hướng dẫn kiểm tra DB & Test Checklist lưu trên GitHub."),
            ("Trạng thái:", "Public ổn định, sẵn sàng nghiệm thu & mở rộng."),
        ]),
    ]

    positions = [(0.65, 1.55), (6.75, 1.55), (0.65, 4.3), (6.75, 4.3)]
    for (x, y), (title, col, items) in zip(positions, mvp_cards):
        c = add_card(s2, Inches(x), Inches(y), Inches(5.9), Inches(2.55), border=col)
        tf = init_tf(c, 0.25, 0.2)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12.5)
        p.font.bold = True
        p.font.color.rgb = col
        p.font.name = "Arial"
        for k, v in items:
            add_para_with_runs(tf, [(f"• {k} ", 10.5, True, WHITE), (v, 10, False, MUTED)], space_before=6)
    add_footer(s2, 2)

    # =========================================================================
    # SLIDE 3: PART 2 - CUSTOMER ACQUISITION PLAN (CAP)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    apply_background(s3, prs)
    add_header(s3, "PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "CHIẾN LƯỢC 2 KÊNH TIẾP CẬN & PHỄU CHUYỂN ĐỔI (0 VNĐ)",
               "Kết hợp phân phối tự nhiên trên itch.io và điều hướng qua Landing Page / Cộng đồng")

    c_ch1 = add_card(s3, Inches(0.65), Inches(1.55), Inches(5.9), Inches(2.5), border=BLUE)
    tf1 = init_tf(c_ch1, 0.25, 0.2)
    p = tf1.paragraphs[0]
    p.text = "KÊNH 1: ITCH.IO STOREFRONT & SEARCH"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.font.name = "Arial"
    add_para_with_runs(tf1, [("• Vai trò: ", 10.5, True, WHITE), ("Cửa hàng chính thức lưu trữ & phân phối 3 bản build Windows.", 10, False, MUTED)], space_before=6)
    add_para_with_runs(tf1, [("• Chiến thuật: ", 10.5, True, WHITE), ("Tối ưu từ khóa tìm kiếm (off flame, simulation, firefighting), cập nhật build liên tục (1.0.0 -> 1.0.2) để giữ hiển thị tự nhiên.", 10, False, MUTED)], space_before=5)
    add_para_with_runs(tf1, [("• Bằng chứng: ", 10.5, True, WHITE), ("Ghi nhận nguồn traffic từ itch.io/search (10 lượt truy cập trực tiếp trong 30 ngày qua).", 10, False, MUTED)], space_before=5)

    c_ch2 = add_card(s3, Inches(6.75), Inches(1.55), Inches(5.9), Inches(2.5), border=ORANGE)
    tf2 = init_tf(c_ch2, 0.25, 0.2)
    p = tf2.paragraphs[0]
    p.text = "KÊNH 2: LANDING PAGE & CỘNG ĐỒNG SINH VIÊN"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.font.name = "Arial"
    add_para_with_runs(tf2, [("• Vai trò: ", 10.5, True, WHITE), ("Trang giới thiệu trực quan, chuyển đổi người xem thành người tải và tester.", 10, False, MUTED)], space_before=6)
    add_para_with_runs(tf2, [("• Chiến thuật: ", 10.5, True, WHITE), ("Chia sẻ qua Zalo, nhóm sinh viên ĐH FPT, cộng đồng indie; gắn CTA tải game + form khảo sát Google Form.", 10, False, MUTED)], space_before=5)
    add_para_with_runs(tf2, [("• Bằng chứng: ", 10.5, True, WHITE), ("Landing Page live trên GitHub Pages + 17 bản khảo sát chi tiết từ tester.", 10, False, MUTED)], space_before=5)

    c_fn = add_card(s3, Inches(0.65), Inches(4.25), Inches(12.0), Inches(2.65))
    tf_fn = init_tf(c_fn, 0.3, 0.2)
    p = tf_fn.paragraphs[0]
    p.text = "PHỄU CHUYỂN ĐỔI TỔNG THỂ TOÀN DỰ ÁN (OVERALL FUNNEL)"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = CREAM
    p.font.name = "Arial"

    funnel_steps = [
        ("238 VIEWS", "Lượt xem trang itch.io", "Awareness & Storefront Visits", BLUE),
        ("112 DOWNLOADS", "Tỷ lệ tải: 47.06%", "Build 1.0.0 (25) + 1.0.1 (37) + 1.0.2 (50)", ORANGE),
        ("17 REVIEWS", "Khảo sát chi tiết", "Google Form + 1 Rating & 1 Comment", GREEN),
        ("0 VNĐ SPEND", "Hiệu quả chi phí", "100% Organic Growth", CREAM),
    ]
    for i, (big, mid, desc, col) in enumerate(funnel_steps):
        box = add_card(s3, Inches(0.95 + i * 2.9), Inches(4.85), Inches(2.65), Inches(1.75), bg=ROW_ALT, border=col)
        tf_b = init_tf(box, 0.18, 0.16)
        pb = tf_b.paragraphs[0]
        pb.text = big
        pb.font.size = Pt(19)
        pb.font.bold = True
        pb.font.color.rgb = col
        pb.font.name = "Arial"
        add_para_with_runs(tf_b, [(mid, 10.5, True, WHITE)], space_before=6)
        add_para_with_runs(tf_b, [(desc, 9, False, MUTED)], space_before=4)
    add_footer(s3, 3)

    # =========================================================================
    # SLIDE 4: PART 3A - RESULTS: USERS' ANALYTICS (WEEKLY & BY BUILD)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    apply_background(s4, prs)
    add_header(s4, "PART 3: RESULTS — USERS' ANALYTICS",
               "SỐ LIỆU NGƯỜI DÙNG THEO TUẦN & THEO BẢN BUILD",
               "Đối chiếu trực tiếp từ itch.io Analytics Dashboard & File Download Counts (Tổng: 238 Views | 112 Downloads)")

    # Left Table: Weekly
    tb_l = s4.shapes.add_textbox(Inches(0.65), Inches(1.5), Inches(7.4), Inches(0.3))
    p = tb_l.text_frame.paragraphs[0]
    p.text = "1. BẢNG THEO DÕI THEO TUẦN (15/10/2026 – 26/11/2026)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = BLUE
    p.font.name = "Arial"

    weekly_headers = ["Giai đoạn", "Views", "Downloads", "CR (%)", "Sự kiện chính"]
    weekly_rows = [
        ["15/10 – 27/10 (Khởi chạy)", "103", "34", "33.01%", "Ra mắt Build 1.0.0 & 1.0.1, gửi Google Form"],
        ["28/10 – 03/11 (Tuần 1 / 30d)", "15", "8", "53.33%", "Duy trì traffic từ Landing Page & Zalo"],
        ["04/11 – 10/11 (Tuần 2 / 30d)", "28", "18", "64.29%", "Đạt đỉnh ngày 06/11 (16 views, 9 downloads)"],
        ["11/11 – 17/11 (Tuần 3 / 30d)", "30", "8", "26.67%", "Cập nhật Build 1.0.2 (tối ưu trải nghiệm)"],
        ["18/11 – 26/11 (Tuần 4 / 30d)", "62", "44", "70.97%", "Cao điểm 22-26/11 (Build 1.0.2 bứt phá)"],
        ["TỔNG CỘNG", "238", "112", "47.06%", "Vượt mốc >=100 users (112 downloads)"],
    ]
    add_styled_table(
        s4, Inches(0.65), Inches(1.85), Inches(7.45), Inches(3.85),
        weekly_headers, weekly_rows,
        col_widths=[Inches(2.15), Inches(0.75), Inches(1.0), Inches(0.85), Inches(2.7)],
        font_size=9.5, total_row_idx=5
    )

    # Right Table: By Build
    tb_r = s4.shapes.add_textbox(Inches(8.35), Inches(1.5), Inches(4.3), Inches(0.3))
    p = tb_r.text_frame.paragraphs[0]
    p.text = "2. PHÂN BỔ THEO BẢN BUILD (ITCH.IO)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.font.name = "Arial"

    build_headers = ["Phiên bản Build", "Downloads", "Tỷ trọng"]
    build_rows = [
        ["Build 1.0.0 (Windows)", "25", "22.3%"],
        ["Build 1.0.1 (Windows)", "37", "33.0%"],
        ["Build 1.0.2 (Mới nhất)", "50", "44.7%"],
        ["TỔNG DOWNLOADS", "112", "100%"],
    ]
    add_styled_table(
        s4, Inches(8.35), Inches(1.85), Inches(4.3), Inches(2.5),
        build_headers, build_rows,
        col_widths=[Inches(2.0), Inches(1.15), Inches(1.15)],
        font_size=9.5, total_row_idx=3
    )

    # Note Card below Right Table
    c_note = add_card(s4, Inches(8.35), Inches(4.55), Inches(4.3), Inches(2.2), border=GREEN)
    tf_n = init_tf(c_note, 0.2, 0.18)
    pn = tf_n.paragraphs[0]
    pn.text = "ĐIỂM NHẤN TĂNG TRƯỞNG"
    pn.font.size = Pt(11)
    pn.font.bold = True
    pn.font.color.rgb = GREEN
    pn.font.name = "Arial"
    add_para_with_runs(tf_n, [("• Build 1.0.2 chiếm tới 44.7% tổng lượt tải (50/112), cho thấy bản cập nhật mới giữ chân và thu hút tốt hơn.", 9.5, False, WHITE)], space_before=6)
    add_para_with_runs(tf_n, [("• Tỷ lệ chuyển đổi View -> Download tăng từ 33% giai đoạn đầu lên 47.06% toàn kỳ.", 9.5, False, MUTED)], space_before=5)

    # Bottom note left
    c_bl = add_card(s4, Inches(0.65), Inches(5.85), Inches(7.45), Inches(0.9))
    tf_bl = init_tf(c_bl, 0.2, 0.14)
    pbl = tf_bl.paragraphs[0]
    pbl.text = "Nguồn xác thực: Ảnh chụp Analytics itch.io (28/10–26/11), bảng File download counts (25 + 37 + 50 = 112), và đồng bộ trên Supabase Admin Dashboard."
    pbl.font.size = Pt(9.5)
    pbl.font.color.rgb = MUTED
    pbl.font.name = "Arial"
    add_footer(s4, 4)

    # =========================================================================
    # SLIDE 5: PART 3B - REVENUE, COSTS & FINANCIAL ANALYSIS
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    apply_background(s5, prs)
    add_header(s5, "PART 3: RESULTS — REVENUE, COSTS & FINANCIAL ANALYSIS",
               "BẢNG DOANH THU - CHI PHÍ & PHÂN TÍCH MÔ HÌNH KINH DOANH",
               "Minh bạch số liệu thực tế (0 VNĐ) và lộ trình thương mại hóa khả thi sau khi đạt mốc >100 người dùng")

    tb_rc = s5.shapes.add_textbox(Inches(0.65), Inches(1.48), Inches(12.0), Inches(0.3))
    p = tb_rc.text_frame.paragraphs[0]
    p.text = "1. BẢNG DOANH THU & CHI PHÍ THỰC TẾ (WEEKLY & TOTAL)"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = CREAM
    p.font.name = "Arial"

    rc_headers = ["Giai đoạn", "Doanh thu (Revenue)", "Chi phí Marketing", "Chi phí Hạ tầng (Web/DB/Host)", "Lợi nhuận ròng", "Ghi chú thực tế"]
    rc_rows = [
        ["W4 – W7 (15/10 – 10/11)", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "Phát hành miễn phí kiểm chứng MVP"],
        ["W8+ (11/11 – 26/11)", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "GitHub Pages, Supabase Free, itch.io Free"],
        ["TỔNG CỘNG", "0 VNĐ", "0 VNĐ", "0 VNĐ", "0 VNĐ", "Đạt 112 Downloads (vượt chuẩn >=100 users)"],
    ]
    add_styled_table(
        s5, Inches(0.65), Inches(1.8), Inches(12.0), Inches(1.75),
        rc_headers, rc_rows,
        col_widths=[Inches(2.1), Inches(1.5), Inches(1.5), Inches(2.4), Inches(1.3), Inches(3.2)],
        font_size=9.5, total_row_idx=2
    )

    # Two Financial Analysis Options
    c_opt1 = add_card(s5, Inches(0.65), Inches(3.8), Inches(5.85), Inches(3.05), border=BLUE)
    tf_o1 = init_tf(c_opt1, 0.25, 0.2)
    po1 = tf_o1.paragraphs[0]
    po1.text = "HƯỚNG 1: PORT MOBILE + IN-APP ADS (FREEMIUM)"
    po1.font.size = Pt(12)
    po1.font.bold = True
    po1.font.color.rgb = BLUE
    po1.font.name = "Arial"
    add_para_with_runs(tf_o1, [("• Cơ sở Guideline: ", 10, True, WHITE), ("Mô hình Freemium thu từ quảng cáo yêu cầu >=100 active users (nhóm đã đạt 112 downloads).", 9.5, False, MUTED)], space_before=6)
    add_para_with_runs(tf_o1, [("• Chiến lược sản phẩm: ", 10, True, WHITE), ("Hoàn thiện gameplay theo 17 feedback thật, chuyển đổi sang Android/iOS để mở rộng tệp người chơi đại chúng.", 9.5, False, MUTED)], space_before=5)
    add_para_with_runs(tf_o1, [("• Nguồn thu (IAA): ", 10, True, WHITE), ("Rewarded Video (hồi sinh, thêm thời gian/bình chữa cháy) + Interstitial Ads giữa các màn chơi.", 9.5, False, MUTED)], space_before=5)
    add_para_with_runs(tf_o1, [("• Dự phóng chi phí & hoàn vốn: ", 10, True, WHITE), ("Phí Google Play Console $25 (~630k VNĐ, trả 1 lần). Với eCPM dự phóng $1.5–$3.0, chỉ cần ~10k–15k lượt hiển thị là hoàn vốn phát hành.", 9.5, False, MUTED)], space_before=5)

    c_opt2 = add_card(s5, Inches(6.8), Inches(3.8), Inches(5.85), Inches(3.05), border=ORANGE)
    tf_o2 = init_tf(c_opt2, 0.25, 0.2)
    po2 = tf_o2.paragraphs[0]
    po2.text = "HƯỚNG 2: B2B LICENSING / BRANDED ADVERGAME"
    po2.font.size = Pt(12)
    po2.font.bold = True
    po2.font.color.rgb = ORANGE
    po2.font.name = "Arial"
    add_para_with_runs(tf_o2, [("• Ý tưởng cốt lõi: ", 10, True, WHITE), ("Bán hoặc cấp phép bản quyền game cho doanh nghiệp/đơn vị đối tác để tích hợp vào hệ thống của họ làm game quảng cáo tương tác.", 9.5, False, MUTED)], space_before=6)
    add_para_with_runs(tf_o2, [("• Khách hàng mục tiêu: ", 10, True, WHITE), ("Công ty bảo hiểm, trung tâm thương mại, sự kiện truyền thông, chiến dịch nâng cao nhận thức PCCC.", 9.5, False, MUTED)], space_before=5)
    add_para_with_runs(tf_o2, [("• Giá trị mang lại: ", 10, True, WHITE), ("Tùy biến logo, nhân vật, bối cảnh thương hiệu giúp tăng thời gian tương tác của khách hàng cuối.", 9.5, False, MUTED)], space_before=5)
    add_para_with_runs(tf_o2, [("• Hiệu quả tài chính: ", 10, True, WHITE), ("Tạo doanh thu trực tiếp theo hợp đồng B2B, không tốn chi phí marketing B2C để cạnh tranh trên Store.", 9.5, False, MUTED)], space_before=5)
    add_footer(s5, 5)

    # =========================================================================
    # SLIDE 6: PART 3C - CUSTOMERS' REVIEWS (17 REAL FEEDBACKS)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    apply_background(s6, prs)
    add_header(s6, "PART 3: RESULTS — CUSTOMERS' REVIEWS",
               "TỔNG HỢP PHẢN HỒI THỰC TẾ TỪ NGƯỜI CHƠI (17 KHẢO SÁT)",
               "Dữ liệu thật thu thập qua Google Form (16/10 – 25/10/2026) kết hợp nhận xét công khai trên itch.io")

    # Left: Quantitative stats
    c_ql = add_card(s6, Inches(0.65), Inches(1.55), Inches(4.5), Inches(5.3), border=BLUE)
    tf_ql = init_tf(c_ql, 0.25, 0.22)
    pql = tf_ql.paragraphs[0]
    pql.text = "CHỈ SỐ ĐỊNH LƯỢNG (N = 17)"
    pql.font.size = Pt(12.5)
    pql.font.bold = True
    pql.font.color.rgb = BLUE
    pql.font.name = "Arial"

    stat_lines = [
        ("4.41 / 5.0 ★", "Điểm sẵn sàng giới thiệu bạn bè (10 điểm 5, 4 điểm 4, 3 điểm 3).", GREEN),
        ("82.4% (14/17)", "Sẵn sàng chi trả mức 20k–50k VNĐ nếu ra bản hoàn chỉnh.", ORANGE),
        ("64.7% (11/17)", "Yêu thích nhất: Đồ họa / Phong cách nghệ thuật Low-poly.", CREAM),
        ("52.9% (9/17)", "Đánh giá cao: Âm nhạc & Hiệu ứng âm thanh.", WHITE),
        ("29.4% (5/17)", "Ấn tượng: Cơ chế điều khiển & Cảnh cứu người trong nhà.", WHITE),
        ("itch.io Public:", "1 Rating + 1 Comment công khai trên trang game.", MUTED),
    ]
    for big, desc, col in stat_lines:
        add_para_with_runs(tf_ql, [(f"{big} — ", 11, True, col), (desc, 9.5, False, MUTED)], space_before=11)

    # Right: Qualitative quotes
    quotes = [
        ("Tester #5 (18/10/2026 — Đánh giá 4/5 ★)",
         "\"Tôi thích cách tình huống bắt đầu từ đám cháy nhỏ rồi phát triển thành vụ cháy lớn... Phần vào trong nhà tìm và cứu người bị kẹt là đoạn hấp dẫn nhất.\"",
         "Đề xuất: Thêm phụ đề giải thích chuyển cảnh và màn tổng kết nhiệm vụ (thời gian, số người cứu)."),
        ("Tester #7 (19/10/2026 — Đánh giá 5/5 ★)",
         "\"Cảnh lính cứu hỏa đến hiện trường, dập lửa ở cửa rồi vào trong nhà cứu người tạo cảm giác khẩn cấp, có mục tiêu rõ ràng.\"",
         "Đề xuất: Thêm hiệu ứng khói, tiếng NPC kêu cứu định hướng hoặc thanh oxy/nhiệt độ đơn giản."),
        ("Tester #8 & #12 (20–23/10/2026 — Đánh giá 5/5 ★)",
         "\"Concept và phong cách low-poly rất phù hợp... Cơ chế dập lửa dễ hiểu nhưng cần phản hồi rõ hơn khi nước chạm vào lửa.\"",
         "Đề xuất: Thêm hiệu ứng bốc hơi/khói trắng/âm thanh xèo khi dập lửa & chấm điểm chơi lại."),
        ("Tester #4 (17/10/2026 — Yêu cầu cải thiện)",
         "\"Khá kỳ vọng cho chế độ co-op sắp ra mắt.\"",
         "Góp ý trực tiếp: Không nên hiện mã QR giữa lúc chơi vì làm đứt mạch trải nghiệm game."),
    ]
    for idx, (who, q_text, imp_text) in enumerate(quotes):
        top = Inches(1.55 + idx * 1.35)
        cq = add_card(s6, Inches(5.35), top, Inches(7.3), Inches(1.22))
        tfq = init_tf(cq, 0.22, 0.12)
        pq = tfq.paragraphs[0]
        pq.text = who
        pq.font.size = Pt(10)
        pq.font.bold = True
        pq.font.color.rgb = ORANGE
        pq.font.name = "Arial"
        add_para_with_runs(tfq, [(q_text, 9.5, False, WHITE)], space_before=3)
        add_para_with_runs(tfq, [(imp_text, 9, False, MUTED)], space_before=2)
    add_footer(s6, 6)

    # =========================================================================
    # SLIDE 7: PART 4 - CONCLUSION
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    apply_background(s7, prs)
    add_header(s7, "PART 4: CONCLUSION",
               "BÀI HỌC KINH NGHIỆM, HẠN CHẾ & HƯỚNG CẢI TIẾN",
               "Tổng kết từ dữ liệu vận hành thực tế và 17 phản hồi chi tiết của người chơi")

    conc_cols = [
        ("1. LESSONS LEARNED (BÀI HỌC)", GREEN, [
            ("Sức hút của Core Concept:", "Tỷ lệ tải đạt 47.06% (112/238) và điểm giới thiệu 4.41/5★ chứng minh chủ đề cứu hỏa kết hợp cứu người rất tiềm năng."),
            ("Cập nhật liên tục có hiệu quả:", "Build 1.0.2 đạt 50 downloads (cao nhất trong 3 bản), cho thấy việc lắng nghe và vá lỗi giúp tăng lượt tải rõ rệt."),
            ("Kênh thu thập phản hồi:", "Người chơi ít để lại rating công khai trên itch.io (1/112) nhưng sẵn sàng góp ý rất chi tiết khi có Google Form ngắn gọn."),
        ]),
        ("2. LIMITATIONS (HẠN CHẾ)", ORANGE, [
            ("Chưa có Co-op Online:", "Bản hiện tại chỉ chơi đơn offline trên PC Windows, chưa phát huy hết kỳ vọng 'Overcooked-style' phối hợp nhiều người."),
            ("Trải nghiệm dẫn dắt (UX):", "Một số tester gặp khó khăn khi tìm bình chữa cháy lúc đầu và chưa thấy rõ hiệu ứng nước dập lửa."),
            ("Chưa thương mại hóa:", "Doanh thu thực tế đang là 0 VNĐ, thời lượng 1 màn chơi chưa tạo nhiều động lực chơi lại."),
        ]),
        ("3. SUGGESTIONS (ĐỀ XUẤT CẢI TIẾN)", BLUE, [
            ("Nâng cấp UX & Game Feel:", "Thêm mũi tên/viền sáng chỉ mục tiêu, hiệu ứng khói trắng/xèo khi dập lửa, màn tổng kết điểm số và bỏ QR giữa trận."),
            ("Mở rộng nội dung & Co-op:", "Thêm nhiều màn chơi với độ khó tăng dần, nhiều kết thúc và chế độ Multiplayer."),
            ("Lộ trình kiếm tiền:", "Triển khai port Mobile + In-App Ads (Rewarded Video) hoặc đóng gói bán B2B Branded Advergame cho đối tác."),
        ]),
    ]

    for idx, (title, col, items) in enumerate(conc_cols):
        c = add_card(s7, Inches(0.65 + idx * 4.05), Inches(1.55), Inches(3.85), Inches(5.3), border=col)
        tf = init_tf(c, 0.22, 0.22)
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p.font.name = "Arial"
        for k, v in items:
            add_para_with_runs(tf, [(f"• {k} ", 10.5, True, WHITE), (v, 9.8, False, MUTED)], space_before=12)
    add_footer(s7, 7)

    # =========================================================================
    # SLIDE 8: PART 5 - MEMBERS' CONTRIBUTION & MENTOR MEETINGS (EDITABLE TEMPLATE)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    apply_background(s8, prs)
    add_header(s8, "PART 5: MEMBERS' CONTRIBUTION",
               "PHÂN CÔNG THÀNH VIÊN & LỊCH SỬ HỌP LECTURER / MENTOR",
               "Lưu ý: Bảng dưới đây đã dựng sẵn khung theo đúng danh sách nhóm HexaVI6 — nhóm điền % đóng góp & ngày giờ họp thực tế trước khi nộp")

    tb_m1 = s8.shapes.add_textbox(Inches(0.65), Inches(1.45), Inches(12.0), Inches(0.28))
    pm1 = tb_m1.text_frame.paragraphs[0]
    pm1.text = "1. BẢNG ĐÓNG GÓP CỦA 6 THÀNH VIÊN (MEMBERS' CONTRIBUTION)"
    pm1.font.size = Pt(11)
    pm1.font.bold = True
    pm1.font.color.rgb = ORANGE
    pm1.font.name = "Arial"

    m_headers = ["Họ và tên", "Vai trò (Role)", "Đầu việc chính phụ trách", "Tỷ lệ đóng góp (%)"]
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
        s8, Inches(0.65), Inches(1.75), Inches(12.0), Inches(2.5),
        m_headers, m_rows,
        col_widths=[Inches(2.3), Inches(2.8), Inches(5.3), Inches(1.6)],
        font_size=9, total_row_idx=6
    )

    tb_m2 = s8.shapes.add_textbox(Inches(0.65), Inches(4.38), Inches(12.0), Inches(0.28))
    pm2 = tb_m2.text_frame.paragraphs[0]
    pm2.text = "2. LỊCH SỬ CÁC BUỔI HỌP VỚI LECTURER & MENTOR (XẾP THEO THỨ TỰ NGÀY GIỜ)"
    pm2.font.size = Pt(11)
    pm2.font.bold = True
    pm2.font.color.rgb = BLUE
    pm2.font.name = "Arial"

    meet_headers = ["Ngày & Giờ", "Đối tượng (Lecturer / Mentor)", "Nội dung chính đã trao đổi", "Kết quả / Action Items"]
    meet_rows = [
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Chốt đề tài & scope MVP Off Flame Together]", "[Đã duyệt / Điều chỉnh ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Review Outcome 1 (Landing Page, Admin, DB)]", "[Bổ sung hướng dẫn DB ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Review tiến độ Build & chiến lược CAP]", "[Tăng cường thu thập feedback ...]"],
        ["[dd/mm/2026 - hh:mm]", "[Lecturer / Mentor]", "[VD: Kiểm tra số liệu trước Final Report]", "[Hoàn thiện Part 3, 4, 5 ...]"],
    ]
    add_styled_table(
        s8, Inches(0.65), Inches(4.68), Inches(12.0), Inches(2.2),
        meet_headers, meet_rows,
        col_widths=[Inches(2.0), Inches(2.4), Inches(4.4), Inches(3.2)],
        font_size=9
    )
    add_footer(s8, 8)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    out_repo = os.path.join(os.path.dirname(__file__), "..", "docs", "HexaVI6_Final_Report_EXE201.pptx")
    build_presentation(out_repo)
