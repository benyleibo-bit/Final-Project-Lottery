#!/usr/bin/env python
"""
Create PowerPoint Presentation for Lottery Analysis Project
Based on Dashboard Data - Final Project
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def add_title_slide(prs, title, subtitle):
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(30, 136, 229)  # Blue
    background.line.fill.background()
    
    # Emoji/Icon
    icon_box = slide.shapes.add_textbox(Inches(4), Inches(1.5), Inches(2), Inches(1))
    tf = icon_box.text_frame
    p = tf.paragraphs[0]
    p.text = "🎰"
    p.font.size = Pt(72)
    p.alignment = PP_ALIGN.CENTER
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.8), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.3), Inches(9), Inches(1.5))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(22)
    p.font.color.rgb = RGBColor(220, 237, 255)
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_content_slide(prs, title, bullet_points, emoji="📊"):
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = RGBColor(30, 136, 229)
    title_bar.line.fill.background()
    
    # Title text with emoji
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{emoji} {title}"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.6), Inches(9), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, point in enumerate(bullet_points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {point}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(14)
    
    return slide

def add_table_slide(prs, title, headers, rows, emoji="📋"):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = RGBColor(30, 136, 229)
    title_bar.line.fill.background()
    
    # Title text
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{emoji} {title}"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Table
    num_cols = len(headers)
    num_rows = len(rows) + 1
    
    table = slide.shapes.add_table(num_rows, num_cols, Inches(0.3), Inches(1.5), Inches(9.4), Inches(4.5)).table
    
    # Headers
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(30, 136, 229)
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
    
    # Data rows
    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_text)
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(11)
            p.alignment = PP_ALIGN.CENTER
            # Highlight best rows
            if row_idx == 0:  # First data row (best performers)
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(232, 245, 233)  # Light green
    
    return slide

def add_metrics_slide(prs, title, metrics, emoji="📈"):
    """Add a slide with key metrics in boxes"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title bar
    title_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2))
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = RGBColor(30, 136, 229)
    title_bar.line.fill.background()
    
    # Title text
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{emoji} {title}"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Create metric boxes
    colors = [
        RGBColor(30, 136, 229),   # Blue
        RGBColor(67, 160, 71),    # Green
        RGBColor(255, 167, 38),   # Orange
        RGBColor(171, 71, 188),   # Purple
    ]
    
    num_metrics = len(metrics)
    box_width = 2.0
    gap = 0.3
    total_width = num_metrics * box_width + (num_metrics - 1) * gap
    start_x = (10 - total_width) / 2
    
    for i, (label, value) in enumerate(metrics):
        x = start_x + i * (box_width + gap)
        
        # Box background
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, 
                                     Inches(x), Inches(2), 
                                     Inches(box_width), Inches(2.5))
        box.fill.solid()
        box.fill.fore_color.rgb = colors[i % len(colors)]
        box.line.fill.background()
        
        # Value
        val_box = slide.shapes.add_textbox(Inches(x), Inches(2.3), Inches(box_width), Inches(1))
        tf = val_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(value)
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        # Label
        lbl_box = slide.shapes.add_textbox(Inches(x), Inches(3.4), Inches(box_width), Inches(0.8))
        tf = lbl_box.text_frame
        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_end_slide(prs, title, subtitle):
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    background = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(67, 160, 71)  # Green
    background.line.fill.background()
    
    # Emoji
    icon_box = slide.shapes.add_textbox(Inches(4), Inches(1.8), Inches(2), Inches(1))
    tf = icon_box.text_frame
    p = tf.paragraphs[0]
    p.text = "🎯"
    p.font.size = Pt(72)
    p.alignment = PP_ALIGN.CENTER
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.5), Inches(9), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(220, 255, 220)
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # ========== Slide 1: Title ==========
    add_title_slide(prs, 
        "ניתוח הגרלות הלוטו הישראלי",
        "פרויקט גמר - ניתוח סטטיסטי עם שיטת ה-SETs\n\nDecember 2025"
    )
    
    # ========== Slide 2: Key Metrics ==========
    add_metrics_slide(prs, "נתונים מרכזיים מה-Dashboard", [
        ("הגרלות", "3,873"),
        ("מספר SETs", "16"),
        ("5-התאמות", "713"),
        ("6-התאמות", "54"),
    ])
    
    # ========== Slide 3: Introduction ==========
    add_content_slide(prs, "מבוא לפרויקט", [
        "מטרת הפרויקט: ניתוח סטטיסטי מעמיק של הגרלות הלוטו הישראלי",
        "פיתוח מערכת SETs - קבוצות מספרים לשיפור סיכויי זכייה",
        "בניית Dashboard אינטראקטיבי עם Streamlit",
        "ניתוח היסטורי של 3,873 הגרלות עד 03-12-2025",
        "השוואת הסתברויות תאורטיות לתוצאות בפועל",
        "המלצות מבוססות נתונים לבחירת מספרים"
    ], "📌")
    
    # ========== Slide 4: Lottery System ==========
    add_content_slide(prs, "מערכת הלוטו הישראלי", [
        "בחירת 6 מספרים מתוך 37 (מספרים 1-37)",
        "סה\"כ צירופים אפשריים: C(37,6) = 2,324,784",
        "הסתברות לזכייה ב-6 מספרים: 1 ל-2,324,784 (0.00004%)",
        "הסתברות לזכייה ב-5 מספרים: 186 ל-2,324,784 (0.008%)",
        "פרסים: 6 התאמות = ג'קפוט, 5 התאמות = פרס שני",
        "הגרלות 3 פעמים בשבוע"
    ], "🎲")
    
    # ========== Slide 5: What are SETs ==========
    add_content_slide(prs, "מהם SETs? - הרעיון המרכזי", [
        "SET = קבוצת מספרים נבחרת מתוך 37 המספרים",
        "16 קבוצות SETs שונות (SET1 עד SET16)",
        "SET1-SET4: 16 מספרים בכל קבוצה (הגדולות ביותר)",
        "SET5-SET16: 13-15 מספרים בכל קבוצה",
        "הרעיון: בחירת 6 מספרים מתוך SET קטן יותר",
        "מגדיל את ההסתברות שכל 6 המספרים יפלו בתוך אותו SET"
    ], "💡")
    
    # ========== Slide 6: Probability Calculation ==========
    add_content_slide(prs, "חישוב הסתברויות - נוסחה היפר-גאומטרית", [
        "נוסחה: P(k) = C(N,k) × C(37-N, 6-k) / C(37,6)",
        "N = מספר המספרים ב-SET, k = מספר התאמות רצוי",
        "SET עם 16 מספרים: P(5 התאמות) = 3.95%",
        "SET עם 16 מספרים: P(6 התאמות) = 0.344%",
        "שיפור של פי ~500 לעומת הסתברות סטנדרטית ל-5 התאמות!",
        "שיפור של פי ~8,000 לעומת הסתברות סטנדרטית ל-6 התאמות!"
    ], "🧮")
    
    # ========== Slide 7: SET Comparison Table ==========
    add_table_slide(prs, "טבלת השוואת SETs - הסתברויות", 
        ["קבוצת SET", "N (מספרים)", "P(5 התאמות)", "P(6 התאמות)", "שיפור לעומת סטנדרט"],
        [
            ["SET1-SET4", "16", "3.95%", "0.344%", "x493 / x8,000"],
            ["SET5,8-10,13-16", "15", "2.84%", "0.215%", "x355 / x5,000"],
            ["SET6,11,12", "14", "1.98%", "0.129%", "x247 / x3,000"],
            ["SET7", "13", "1.33%", "0.074%", "x166 / x1,720"],
        ]
    )
    
    # ========== Slide 8: Historical Results ==========
    add_table_slide(prs, "תוצאות היסטוריות - ביצועי SETs", 
        ["SET", "ממוצע התאמות", "5-התאמות", "6-התאמות", "סה\"כ 5+6"],
        [
            ["SET3", "2.57", "65", "7", "72"],
            ["SET15", "2.45", "40", "6", "46"],
            ["SET16", "2.44", "35", "6", "41"],
            ["SET1", "2.57", "58", "6", "64"],
            ["SET2", "2.57", "62", "5", "67"],
            ["SET10", "2.44", "60", "4", "64"],
        ], "📊"
    )
    
    # ========== Slide 9: Dashboard Features ==========
    add_content_slide(prs, "תכונות ה-Dashboard", [
        "Overview - סטטיסטיקות כלליות, גרפים, טבלאות מסכמות",
        "SET Comparison - השוואה גרפית בין SETs שונים",
        "Probability Calculator - מחשבון הסתברויות וכרטיסים נדרשים",
        "Historical Trends - מגמות היסטוריות וממוצעים נעים",
        "Manual Lottery Checker - בדיקת מספרי הגרלה מול כל ה-SETs",
        "SET Visual Grid - תצוגה גרפית של SETs על טופס לוטו",
        "Recommendations - דירוג SETs וציון ביצועים (SCORE)"
    ], "🖥️")
    
    # ========== Slide 10: Recommendations ==========
    add_content_slide(prs, "המלצות מבוססות נתונים", [
        "העדיפו SETs עם 16 מספרים (SET1-SET4) - הסתברות גבוהה יותר",
        "SET3 מומלץ במיוחד - הכי הרבה 6-התאמות בהיסטוריה (7)",
        "SET15 ו-SET16 מציגים ביצועים מעולים עם 6 התאמות כל אחד",
        "לסיכוי 50% לזכייה ב-5 התאמות: נדרשים כ-18 כרטיסים",
        "לסיכוי 50% לזכייה ב-6 התאמות: נדרשים כ-202 כרטיסים",
        "עלות לסיכוי 50% (5 התאמות): 54₪ | (6 התאמות): 606₪"
    ], "💡")
    
    # ========== Slide 11: Technologies ==========
    add_content_slide(prs, "טכנולוגיות שנעשה בהן שימוש", [
        "Python - שפת התכנות הראשית",
        "Streamlit - פיתוח ה-Dashboard האינטראקטיבי",
        "Pandas & NumPy - עיבוד וניתוח נתונים",
        "Plotly - גרפים אינטראקטיביים ודינמיים",
        "CrewAI - מערכת סוכנים חכמים לניתוח",
        "Excel - אחסון נתוני ההגרלות ומידע SETs"
    ], "⚙️")
    
    # ========== Slide 12: Summary ==========
    add_content_slide(prs, "סיכום וממצאים עיקריים", [
        "שיטת ה-SETs מגדילה משמעותית את ההסתברות לזכייה",
        "SETs גדולים יותר (16 מספרים) = סיכוי גבוה יותר להתאמות",
        "התוצאות בפועל מאשרות את החישובים התאורטיים",
        "SET3, SET15, SET16 - הסטים עם הביצועים הטובים ביותר",
        "ה-Dashboard מאפשר ניתוח מעמיק ואינטראקטיבי",
        "⚠️ זכרו: הלוטו עדיין משחק של מזל - השתמשו בניתוח בחכמה!"
    ], "🎯")
    
    # ========== Slide 13: Thank You ==========
    add_end_slide(prs, 
        "תודה רבה!",
        "שאלות?"
    )
    
    # Save
    output_path = 'Lottery_Analysis_Presentation.pptx'
    prs.save(output_path)
    print(f"Presentation created successfully: {output_path}")
    print(f"Total slides: {len(prs.slides)}")

if __name__ == "__main__":
    create_presentation()
