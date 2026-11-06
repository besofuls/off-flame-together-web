import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Theme Colors
BG_COLOR = RGBColor(20, 24, 29)        # #14181D Deep Dark Navy
CARD_BG = RGBColor(28, 34, 41)         # #1C2229
CARD_BORDER = RGBColor(47, 56, 66)     # #2F3842
ORANGE = RGBColor(255, 90, 31)         # #FF5A1F Flame Orange
BLUE = RGBColor(74, 163, 223)          # #4AA3DF Water Blue
CREAM = RGBColor(246, 231, 180)        # #F6E7B4
WHITE = RGBColor(255, 255, 255)
MUTED = RGBColor(163, 175, 187)        # #A3AFBB
GREEN = RGBColor(63, 157, 95)

def apply_background(slide, prs):
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, tag_text, title_text, subtitle_text):
    tb_tag = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.3))
    tf_tag = tb_tag.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = tag_text.upper()
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = ORANGE
    p_tag.font.name = "Arial"

    tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.7), Inches(0.55))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(22)
    p_title.font.bold = True
    p_title.font.color.rgb = CREAM
    p_title.font.name = "Arial"

    tb_sub = slide.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.7), Inches(0.35))
    tf_sub = tb_sub.text_frame
    tf_sub.word_wrap = True
    p_sub = tf_sub.paragraphs[0]
    p_sub.text = subtitle_text
    p_sub.font.size = Pt(11)
    p_sub.font.color.rgb = MUTED
    p_sub.font.name = "Arial"

def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = border
    shape.line.width = Pt(1.2)
    return shape

def add_para_with_runs(tf, runs_data, space_before=6):
    p = tf.add_paragraph()
    p.space_before = Pt(space_before)
    for text_val, size_val, bold_val, col_val in runs_data:
        r = p.add_run()
        r.text = text_val
        r.font.size = Pt(size_val)
        r.font.bold = bold_val
        r.font.color.rgb = col_val
        r.font.name = "Arial"
    return p

def build_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: TỔNG QUAN CHIẾN LƯỢC TIẾP CẬN KHÁCH HÀNG (CAP OVERVIEW)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    apply_background(s1, prs)
    add_header(s1, "EXE201 - PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "CHIẾN LƯỢC TIẾP CẬN NGƯỜI CHƠI & XÁC THỰC THỊ TRƯỜNG",
               "Dự án: Off Flame Together  |  Nhóm: HexaVI6 (Đại học FPT)  |  Mục tiêu W4 - W8")

    # Budget Badge
    badge = add_card(s1, Inches(9.2), Inches(0.5), Inches(3.3), Inches(0.6), bg=RGBColor(38, 25, 20), border=ORANGE)
    p_b = badge.text_frame.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    r_b = p_b.add_run()
    r_b.text = "CHI PHÍ: 0 VNĐ (100% ORGANIC)"
    r_b.font.size = Pt(11)
    r_b.font.bold = True
    r_b.font.color.rgb = ORANGE

    # Left Card
    c_left = add_card(s1, Inches(0.8), Inches(1.7), Inches(5.6), Inches(5.3))
    tf_l = c_left.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = Inches(0.3)
    tf_l.margin_top = Inches(0.3)
    tf_l.margin_right = Inches(0.3)

    p1 = tf_l.paragraphs[0]
    p1.text = "CHIẾN LƯỢC CỐT LÕI (CORE STRATEGY)"
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = ORANGE

    points_l = [
        ("Mục tiêu giai đoạn Beta:", "Xác thực độ hấp dẫn của Core Loop (chữa cháy, quản lý nước, phối hợp) và thu hút người chơi khách quan ngoài quan hệ cá nhân với ngân sách 0 VNĐ."),
        ("Định vị sản phẩm:", "Game mô phỏng cứu hỏa 3D Low-poly hướng giải trí hỗn loạn vui nhộn ('Overcooked-style Chaos, but Firefighting')."),
        ("Tệp khách hàng mục tiêu:", "Người chơi trẻ, sinh viên yêu thích thể loại casual co-op / simulation indie trên PC (Windows)."),
        ("Triết lý tiếp cận (CAP):", "'Zero-budget Validation' – Tối đa hóa công cụ phân phối tự nhiên (itch.io) kết hợp phễu dẫn xuất Landing Page riêng biệt để đo lường traction chính xác.")
    ]

    for title, desc in points_l:
        add_para_with_runs(tf_l, [
            (f"• {title} ", 11, True, WHITE),
            (desc, 10.5, False, MUTED)
        ], space_before=10)

    # Right Cards (Channels)
    c_r1 = add_card(s1, Inches(6.7), Inches(1.7), Inches(5.8), Inches(2.5))
    tf_r1 = c_r1.text_frame
    tf_r1.word_wrap = True
    tf_r1.margin_left = Inches(0.3)
    tf_r1.margin_top = Inches(0.25)
    tf_r1.margin_right = Inches(0.3)

    p_r1 = tf_r1.paragraphs[0]
    p_r1.text = "KÊNH A: ITCH.IO PLATFORM HUB (Storefront & Discovery)"
    p_r1.font.size = Pt(13)
    p_r1.font.bold = True
    p_r1.font.color.rgb = BLUE

    add_para_with_runs(tf_r1, [("• Vai trò: ", 10.5, True, WHITE), ("Cửa hàng phân phối chính thức bản Build Windows PC miễn phí.", 10.5, False, WHITE)], space_before=6)
    add_para_with_runs(tf_r1, [("• Chiến thuật: ", 10.5, True, MUTED), ("Tối ưu từ khóa (#simulation, #firefighting, #lowpoly), xuất hiện trong danh mục game mới (New & Popular), viết Devlog cập nhật tiến độ để thu hút cộng đồng indie.", 10.5, False, MUTED)], space_before=4)

    c_r2 = add_card(s1, Inches(6.7), Inches(4.5), Inches(5.8), Inches(2.5))
    tf_r2 = c_r2.text_frame
    tf_r2.word_wrap = True
    tf_r2.margin_left = Inches(0.3)
    tf_r2.margin_top = Inches(0.25)
    tf_r2.margin_right = Inches(0.3)

    p_r2 = tf_r2.paragraphs[0]
    p_r2.text = "KÊNH B: MULTI-COMMUNITY & LANDING PAGE (Direct Outreach)"
    p_r2.font.size = Pt(13)
    p_r2.font.bold = True
    p_r2.font.color.rgb = BLUE

    add_para_with_runs(tf_r2, [("• Vai trò: ", 10.5, True, WHITE), ("Phễu điều hướng, xây dựng độ tin cậy và tiếp nhận feedback chuyên sâu.", 10.5, False, WHITE)], space_before=6)
    add_para_with_runs(tf_r2, [("• Chiến thuật: ", 10.5, True, MUTED), ("Landing Page chuẩn Responsive (GitHub Pages), mạng lưới sinh viên Đại học FPT, diễn đàn làm game indie và các nhóm trao đổi playtest chéo (Reciprocal Testing).", 10.5, False, MUTED)], space_before=4)

    s1.notes_slide.notes_text_frame.text = (
        "Thưa Thầy Cô, đối với một dự án Game Indie ở giai đoạn Prototype, mục tiêu lớn nhất của CAP "
        "là kiểm chứng phản ứng tự nhiên của người chơi với chi phí 0 VNĐ. Nhóm HexaVI6 triển khai "
        "kết hợp 2 mũi nhọn: Kênh itch.io đóng vai trò Storefront phân phối file game và nhận organic traffic, "
        "kết hợp Landing Page chuyên dụng cùng mạng lưới sinh viên để điều hướng và thu thập phản hồi chuyên sâu."
    )

    # =========================================================================
    # SLIDE 2: BẢNG SỐ LIỆU THEO DÕI HÀNG TUẦN (WEEKLY METRICS TABLE: W4 -> W8)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    apply_background(s2, prs)
    add_header(s2, "EXE201 - PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "BẢNG ĐO LƯỜNG TIẾP CẬN & CHUYỂN ĐỔI THEO TUẦN (W4 - W8)",
               "Dữ liệu thực tế xác thực từ itch.io Analytics & Supabase Database đến ngày 04/11/2026")

    # Table
    table_shape = s2.shapes.add_table(7, 8, Inches(0.8), Inches(1.7), Inches(11.73), Inches(3.8))
    table = table_shape.table

    widths = [Inches(1.1), Inches(2.63), Inches(1.4), Inches(1.3), Inches(1.5), Inches(1.3), Inches(1.2), Inches(1.3)]
    for idx, w in enumerate(widths):
        table.columns[idx].width = w

    headers_t = ["Giai đoạn", "Hoạt động trọng tâm", "Nhận biết (Reach)", "Lượt tải (Downloads)", "Đăng ký / Góp ý", "Chơi thử (Trials)", "Doanh thu", "Chi phí (Spend)"]
    for j, h in enumerate(headers_t):
        cell = table.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(16, 20, 25)
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = ORANGE

    rows_data = [
        ("Week 4", "Launch bản Beta trên itch.io", "~250", "7", "5", "4", "0 VNĐ", "0 VNĐ"),
        ("Week 5", "Mạng lưới FPT & Referral bạn bè", "~180", "8 (lũy kế 15)", "6", "6", "0 VNĐ", "0 VNĐ"),
        ("Week 6", "Mở rộng Indie Community & Devlog", "~320", "19 (lũy kế 34)", "8", "10", "0 VNĐ", "0 VNĐ"),
        ("Week 7", "Ra mắt Landing Page & Admin", "~280", "6 (lũy kế 40)", "7", "5", "0 VNĐ", "0 VNĐ"),
        ("Week 8", "Snapshot đo lường mới nhất (04/11)", "~200", "6 (lũy kế 46)", "5", "5", "0 VNĐ", "0 VNĐ"),
        ("TỔNG CỘNG", "TÍCH LŨY THỰC TẾ TOÀN DỰ ÁN", "~1,230", "46 TẢI", "31 ĐĂNG KÝ", "~30 TESTER", "0 VNĐ", "0 VNĐ")
    ]

    for i, row in enumerate(rows_data):
        is_total = (i == len(rows_data) - 1)
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.fill.solid()
            if is_total:
                cell.fill.fore_color.rgb = RGBColor(38, 25, 20)
            else:
                cell.fill.fore_color.rgb = CARD_BG if i % 2 == 0 else RGBColor(32, 39, 48)

            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.alignment = PP_ALIGN.CENTER if j != 1 else PP_ALIGN.LEFT
            p.font.size = Pt(10) if not is_total else Pt(10.5)
            p.font.bold = is_total or (j == 0)
            p.font.color.rgb = CREAM if is_total else (WHITE if j < 4 else MUTED)

    # 3 Summary cards
    metric_cards = [
        ("124 LƯỢT XEM", "PAGE VIEWS (ITCH & WEB)", BLUE),
        ("46 LƯỢT TẢI", "CLIENT DOWNLOADS PC", ORANGE),
        ("37.10% CHUYỂN ĐỔI", "CR: TỪ XEM ➔ TẢI GAME", GREEN)
    ]

    for idx, (val, lbl, color) in enumerate(metric_cards):
        left_m = Inches(0.8 + idx * 4.0)
        card_m = add_card(s2, left_m, Inches(5.8), Inches(3.73), Inches(1.2))
        tf_m = card_m.text_frame
        tf_m.margin_top = Inches(0.2)
        p_v = tf_m.paragraphs[0]
        p_v.alignment = PP_ALIGN.CENTER
        p_v.text = val
        p_v.font.size = Pt(18)
        p_v.font.bold = True
        p_v.font.color.rgb = color

        p_l = tf_m.add_paragraph()
        p_l.alignment = PP_ALIGN.CENTER
        p_l.text = lbl
        p_l.font.size = Pt(9.5)
        p_l.font.bold = True
        p_l.font.color.rgb = MUTED

    s2.notes_slide.notes_text_frame.text = (
        "Bảng số liệu theo dõi 5 tuần qua phản ánh tính kỷ luật cao: nhóm không dùng số liệu ảo. "
        "Chi phí tiếp thị luôn là 0 VNĐ. Điểm nhấn lớn nhất là tuần 6 khi kết nối cộng đồng nhà phát triển indie, "
        "lượt tải tăng vọt 19 lượt. Tổng toàn dự án đạt 124 views, 46 downloads với tỷ lệ chuyển đổi tải đạt tới 37.10%."
    )

    # =========================================================================
    # SLIDE 3: BẰNG CHỨNG TRIỂN KHAI CHIẾN THUẬT TIẾP THỊ (EVIDENCE)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    apply_background(s3, prs)
    add_header(s3, "EXE201 - PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "BẰNG CHỨNG TRIỂN KHAI CHIẾN THUẬT TIẾP THỊ (EVIDENCE)",
               "Hệ thống kênh truyền thông và công cụ đo lường thực tế đang vận hành của dự án")

    evidences = [
        ("BẰNG CHỨNG 1: LANDING PAGE LIVE",
         "besofuls.github.io/off-flame-together-web/",
         ORANGE,
         [
             ("Giao diện chuẩn Responsive:", "Hoạt động mượt mà trên cả máy tính lẫn điện thoại, tích hợp song ngữ Việt - Anh."),
             ("Call-to-Action (CTA) trực tiếp:", "Nút 'Tải bản beta trên itch.io' dẫn thẳng người chơi đến trang tải game."),
             ("Biểu mẫu tiếp nhận phản hồi:", "Kết nối trực tiếp database PostgreSQL (Supabase) để lưu góp ý và báo lỗi của người chơi.")
         ]),
        ("BẰNG CHỨNG 2: ITCH.IO STOREFRONT & ANALYTICS",
         "besofuls.itch.io/off-flame-together",
         BLUE,
         [
             ("Dashboard phân tích chính thức:", "Xác thực 124 Views và 46 Downloads thực tế đến ngày 04/11/2026."),
             ("File build phát hành minh bạch:", "Tên file OffFlameTogether_Build_20261015.zip (bản Windows PC)."),
             ("Tương tác cộng đồng:", "Ghi nhận 1 thảo luận công khai và các nguồn traffic đa dạng (Direct, Search, Social).")
         ]),
        ("BẰNG CHỨNG 3: COMMUNITY & OUTREACH",
         "Mạng lưới FPT & Diễn đàn Game Dev",
         CREAM,
         [
             ("Mạng lưới sinh viên FPT:", "Chia sẻ link bản build trực tiếp đến các nhóm sinh viên chơi game PC tại trường để thu thập phản hồi nhanh."),
             ("Reciprocal Playtesting:", "Đăng bài giao lưu trong các cộng đồng Game Developer indie để chơi thử và nhận xét chéo sản phẩm."),
             ("Kênh phân phối offline:", "Chuẩn bị cho các buổi playtest trực tiếp tại phòng lab máy tính cơ sở.")
         ])
    ]

    for idx, (title_e, url_e, tag_col, items) in enumerate(evidences):
        left_e = Inches(0.8 + idx * 4.0)
        card_e = add_card(s3, left_e, Inches(1.7), Inches(3.73), Inches(5.3))
        tf_e = card_e.text_frame
        tf_e.word_wrap = True
        tf_e.margin_left = Inches(0.25)
        tf_e.margin_right = Inches(0.25)
        tf_e.margin_top = Inches(0.3)

        p_t = tf_e.paragraphs[0]
        p_t.text = title_e
        p_t.font.size = Pt(12)
        p_t.font.bold = True
        p_t.font.color.rgb = tag_col

        p_u = tf_e.add_paragraph()
        p_u.space_before = Pt(4)
        p_u.text = url_e
        p_u.font.size = Pt(9.5)
        p_u.font.bold = True
        p_u.font.color.rgb = WHITE

        div_line = tf_e.add_paragraph()
        div_line.space_before = Pt(4)
        div_line.text = "────────────────────────────"
        div_line.font.size = Pt(8)
        div_line.font.color.rgb = CARD_BORDER

        for it_title, it_desc in items:
            add_para_with_runs(tf_e, [
                (f"• {it_title}\n", 10, True, WHITE),
                (it_desc, 9.5, False, MUTED)
            ], space_before=8)

    s3.notes_slide.notes_text_frame.text = (
        "Đây là các minh chứng rõ ràng cho chiến thuật tiếp cận: Kênh Landing Page độc lập điều hướng "
        "và tiếp nhận phản hồi; Kênh itch.io lưu trữ file build và đo lường số liệu khách quan; "
        "và Kênh Community kết nối sinh viên cùng các nhà phát triển indie để lấy phản hồi thực tế."
    )

    # =========================================================================
    # SLIDE 4: TOÀN BỘ PHỄU CHUYỂN ĐỔI DỰ ÁN (CONVERSION FUNNEL)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    apply_background(s4, prs)
    add_header(s4, "EXE201 - PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "TOÀN BỘ PHỄU CHUYỂN ĐỔI DỰ ÁN (OVERALL CONVERSION FUNNEL)",
               "Đánh giá hiệu suất chuyển đổi thực tế từ tiếp cận nhận biết đến trải nghiệm bản Prototype")

    tiers_data = [
        ("TẦNG 1: NHẬN BIẾT & HIỂN THỊ (AWARENESS & REACH)", "~1,230 Impressions", "Tiếp cận qua itch.io impressions, Zalo, diễn đàn", Inches(7.2), RGBColor(40, 50, 65)),
        ("TẦNG 2: XEM TRANG STORE & WEB (PAGE VIEWS)", "124 Views  (CR: 10.1%)", "Lượt truy cập trang itch.io và Landing Page", Inches(6.5), RGBColor(50, 68, 90)),
        ("TẦNG 3: TẢI BẢN BUILD WINDOWS (DOWNLOADS)", "46 Downloads  (CR: 37.10% ★)", "Tỷ lệ chuyển đổi Tải/Xem vượt trội so với chuẩn indie", Inches(5.8), ORANGE),
        ("TẦNG 4: NGƯỜI CHƠI TRẢI NGHIỆM (ACTIVE TRIALS)", "~30 Người chơi  (CR: ~65.2%)", "Người chơi giải nén, mở game và trải nghiệm bản demo", Inches(5.1), RGBColor(70, 45, 30)),
        ("TẦNG 5: PHẢN HỒI & ĐĂNG KÝ (FEEDBACK)", "31 Bản ghi & 1 Comment", "Dữ liệu khảo sát, báo lỗi và tương tác cộng đồng", Inches(4.4), RGBColor(55, 38, 25)),
        ("TẦNG 6: CHUYỂN ĐỔI THƯƠNG MẠI (PAID REVENUE)", "0 VNĐ (Validation Phase)", "Miễn phí hoàn toàn để kiểm chứng gameplay trước khi lên Steam", Inches(3.7), RGBColor(40, 30, 20))
    ]

    top_start = 1.7
    for idx, (t_name, t_stat, t_desc, width_tier, col_bg) in enumerate(tiers_data):
        tier_shape = add_card(s4, Inches(0.8), Inches(top_start + idx * 0.9), width_tier, Inches(0.78), bg=col_bg, border=CARD_BORDER)
        tf_t = tier_shape.text_frame
        tf_t.word_wrap = True
        tf_t.margin_left = Inches(0.2)
        tf_t.margin_top = Inches(0.12)
        tf_t.margin_right = Inches(0.2)

        p_t1 = tf_t.paragraphs[0]
        r1 = p_t1.add_run()
        r1.text = f"{t_name}: "
        r1.font.size = Pt(9.5)
        r1.font.bold = True
        r1.font.color.rgb = WHITE

        r2 = p_t1.add_run()
        r2.text = t_stat
        r2.font.size = Pt(10.5)
        r2.font.bold = True
        r2.font.color.rgb = CREAM if col_bg != ORANGE else WHITE

        p_t2 = tf_t.add_paragraph()
        p_t2.text = t_desc
        p_t2.font.size = Pt(8.5)
        p_t2.font.color.rgb = MUTED if col_bg != ORANGE else CREAM

    # Right Card: Insights
    c_insight = add_card(s4, Inches(8.3), Inches(1.7), Inches(4.2), Inches(5.3))
    tf_i = c_insight.text_frame
    tf_i.word_wrap = True
    tf_i.margin_left = Inches(0.3)
    tf_i.margin_right = Inches(0.3)
    tf_i.margin_top = Inches(0.3)

    p_ih = tf_i.paragraphs[0]
    p_ih.text = "PHÂN TÍCH INSIGHT TỪ PHỄU"
    p_ih.font.size = Pt(14)
    p_ih.font.bold = True
    p_ih.font.color.rgb = ORANGE

    insights = [
        ("Tỷ lệ Chuyển đổi 37.10% (Xem ➔ Tải):", "Cao vượt bậc so với mức trung bình của game indie trên itch.io (thường chỉ 10% - 15%). Điều này chứng minh phong cách 3D Low-poly và chủ đề lính cứu hỏa có sức hút thị giác rất tốt."),
        ("Điểm rơi giữa Tải và Trải nghiệm:", "Ước tính có khoảng 30/46 người thực sự chơi demo do game ở dạng file .zip chưa có installer tự động."),
        ("Chiến lược Doanh thu 0 VNĐ:", "Việc không thu phí ở giai đoạn này là hoàn toàn có chủ đích, nhằm hạ thấp rào cản thử nghiệm để tập trung kiểm chứng Core Loop trước khi thương mại hóa trên Steam.")
    ]

    for h_in, d_in in insights:
        add_para_with_runs(tf_i, [
            (f"★ {h_in}\n", 10.5, True, WHITE),
            (d_in, 9.5, False, MUTED)
        ], space_before=12)

    s4.notes_slide.notes_text_frame.text = (
        "Phễu chuyển đổi cho thấy một tín hiệu thị trường rất lạc quan: Tỷ lệ từ xem trang sang tải game đạt 37.10%, "
        "cao hơn nhiều so với benchmark thông thường. Cứ 3 người vào trang thì có hơn 1 người quyết định tải về máy. "
        "Giai đoạn này không đặt nặng doanh thu mà tập trung tối đa vào việc thu thập feedback để hoàn thiện gameplay."
    )

    # =========================================================================
    # SLIDE 5: ĐÁNH GIÁ THỰC TẾ & KẾ HOẠCH TỐI ƯU HÓA (EVALUATION & NEXT STEPS)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    apply_background(s5, prs)
    add_header(s5, "EXE201 - PART 2: CUSTOMER ACQUISITION PLAN (CAP)",
               "ĐÁNH GIÁ HIỆU QUẢ KÊNH & KẾ HOẠCH HÀNH ĐỘNG TIẾP THEO",
               "Bài học kiểm chứng thị trường thực tế và phương án tối ưu hóa cho Outcome 3")

    # Evaluation Cards
    c_ev1 = add_card(s5, Inches(0.8), Inches(1.7), Inches(5.6), Inches(2.3))
    tf_ev1 = c_ev1.text_frame
    tf_ev1.word_wrap = True
    tf_ev1.margin_left = Inches(0.25)
    tf_ev1.margin_right = Inches(0.25)
    tf_ev1.margin_top = Inches(0.2)

    p_e1 = tf_ev1.paragraphs[0]
    p_e1.text = "ĐÁNH GIÁ KÊNH 1: ITCH.IO STOREFRONT"
    p_e1.font.size = Pt(12)
    p_e1.font.bold = True
    p_e1.font.color.rgb = BLUE

    add_para_with_runs(tf_ev1, [("• Ưu điểm: ", 10, True, WHITE), ("Tỷ lệ tải rất cao (37.10%), người dùng có chủ đích chơi game indie PC.", 10, False, WHITE)], space_before=4)
    add_para_with_runs(tf_ev1, [("• Hạn chế: ", 9.5, True, MUTED), ("Khó trò chuyện trực tiếp 2 chiều với người chơi; người chơi thường lười comment lại trên itch.io nếu không có tài khoản.", 9.5, False, MUTED)], space_before=3)

    c_ev2 = add_card(s5, Inches(6.7), Inches(1.7), Inches(5.8), Inches(2.3))
    tf_ev2 = c_ev2.text_frame
    tf_ev2.word_wrap = True
    tf_ev2.margin_left = Inches(0.25)
    tf_ev2.margin_right = Inches(0.25)
    tf_ev2.margin_top = Inches(0.2)

    p_e2 = tf_ev2.paragraphs[0]
    p_e2.text = "ĐÁNH GIÁ KÊNH 2: LANDING PAGE & COMMUNITY"
    p_e2.font.size = Pt(12)
    p_e2.font.bold = True
    p_e2.font.color.rgb = ORANGE

    add_para_with_runs(tf_ev2, [("• Ưu điểm: ", 10, True, WHITE), ("Xây dựng hình ảnh dự án chỉn chu, sở hữu database feedback và báo lỗi riêng để đối chiếu trực tiếp với từng bản build.", 10, False, WHITE)], space_before=4)
    add_para_with_runs(tf_ev2, [("• Hạn chế: ", 9.5, True, MUTED), ("Điểm nghẽn tỷ lệ quay lại điền form ngoài web còn thấp sau khi đã tải game về máy tính.", 9.5, False, MUTED)], space_before=3)

    # Next Steps Cards
    steps = [
        ("1. IN-GAME SURVEY PROMPT",
         "Tối ưu trải nghiệm trong game",
         ORANGE,
         "Tích hợp nút gửi feedback hoặc mã QR trực tiếp tại màn hình kết thúc (Win/Lose Screen) trong Unity, giúp người chơi gửi đánh giá ngay khi vừa dứt trải nghiệm mà không cần nhớ đường link web."),
        ("2. OFFLINE PLAYTEST LAB",
         "Tổ chức chơi thử tại ĐH FPT",
         BLUE,
         "Tổ chức buổi playtest tập trung tại phòng máy FPT để quan sát trực tiếp cử chỉ và cảm xúc của 14 tester tiếp theo, vượt qua điểm nghẽn thiếu feedback định tính và hướng tới cột mốc 60 downloads."),
        ("3. CHUẨN BỊ STEAM STOREFRONT",
         "Chuẩn bị giai đoạn thương mại",
         CREAM,
         "Đóng gói toàn bộ số liệu xác thực và asset đồ họa từ itch.io để chuẩn bị mở trang Steam Storefront (chế độ Wishlist) ngay khi sản phẩm hoàn thành đầy đủ chế độ chơi co-op.")
    ]

    for idx, (st_title, st_sub, col_tag, st_desc) in enumerate(steps):
        left_st = Inches(0.8 + idx * 4.0)
        card_st = add_card(s5, left_st, Inches(4.3), Inches(3.73), Inches(2.7))
        tf_st = card_st.text_frame
        tf_st.word_wrap = True
        tf_st.margin_left = Inches(0.25)
        tf_st.margin_right = Inches(0.25)
        tf_st.margin_top = Inches(0.2)

        p_h = tf_st.paragraphs[0]
        p_h.text = st_title
        p_h.font.size = Pt(11)
        p_h.font.bold = True
        p_h.font.color.rgb = col_tag

        p_sub = tf_st.add_paragraph()
        p_sub.text = st_sub
        p_sub.font.size = Pt(9)
        p_sub.font.bold = True
        p_sub.font.color.rgb = WHITE

        p_d = tf_st.add_paragraph()
        p_d.space_before = Pt(6)
        p_d.text = st_desc
        p_d.font.size = Pt(9.5)
        p_d.font.color.rgb = MUTED

    s5.notes_slide.notes_text_frame.text = (
        "Từ kết quả thực tế, bài học lớn nhất của nhóm là khắc phục điểm nghẽn phản hồi. Kế hoạch tiếp theo "
        "của nhóm là đưa thẳng form khảo sát vào màn hình kết thúc trong game Unity, đồng thời tổ chức "
        "buổi playtest trực tiếp tại phòng máy FPT để hoàn thành chỉ tiêu 60 lượt tải và chuẩn bị cho Steam Storefront."
    )

    prs.save(output_path)
    print("Presentation successfully saved to:", output_path)

if __name__ == '__main__':
    out = r"D:\antigravity\off-flame-together-web\docs\HexaVI6_CAP_Presentation.pptx"
    build_presentation(out)
