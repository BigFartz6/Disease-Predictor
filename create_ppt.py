"""Generate Mini Project PPT for Disease Predictor - NGIT Format"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

TEAL = RGBColor(0x00, 0xB4, 0xA0)
DARK_TEAL = RGBColor(0x00, 0x7A, 0x6E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x1A, 0x1A, 0x2E)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT_BG = RGBColor(0xF0, 0xFD, 0xFA)
ACCENT = RGBColor(0x0D, 0x94, 0x88)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

ASSETS = "d:/disease_predictor_backup/ppt_assets"

def add_bg(slide, color=LIGHT_BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_accent_bar(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.08))
    shape.fill.solid()
    shape.fill.fore_color.rgb = TEAL
    shape.line.fill.background()

def add_footer(slide, num):
    tf = slide.shapes.add_textbox(Inches(0.5), Inches(7.0), Inches(5), Inches(0.4)).text_frame
    p = tf.paragraphs[0]
    p.text = "NGIT | Department of Computer Science"
    p.font.size = Pt(10)
    p.font.color.rgb = GRAY
    tf2 = slide.shapes.add_textbox(Inches(11), Inches(7.0), Inches(2), Inches(0.4)).text_frame
    p2 = tf2.paragraphs[0]
    p2.text = f"Slide {num}"
    p2.font.size = Pt(10)
    p2.font.color.rgb = GRAY
    p2.alignment = PP_ALIGN.RIGHT

def add_title_text(slide, title, subtitle="", y=1.5):
    tf = slide.shapes.add_textbox(Inches(0.8), Inches(y), Inches(11.5), Inches(1.2)).text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = DARK_TEAL
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(16)
        p2.font.color.rgb = GRAY
        p2.space_before = Pt(8)

def add_bullets(slide, items, x=0.8, y=3.0, w=11.5, sz=18):
    tf = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(4)).text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(sz)
        p.font.color.rgb = DARK
        p.space_before = Pt(10)
        p.space_after = Pt(4)

# ── SLIDE 1: Title ──
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, RGBColor(0xE6, 0xFA, 0xF7))
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.12))
shape.fill.solid(); shape.fill.fore_color.rgb = TEAL; shape.line.fill.background()

tf = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11), Inches(0.8)).text_frame
p = tf.paragraphs[0]; p.text = "NEIL GOGTE INSTITUTE OF TECHNOLOGY"; p.font.size = Pt(20); p.font.bold = True; p.font.color.rgb = DARK_TEAL; p.alignment = PP_ALIGN.CENTER

tf = slide.shapes.add_textbox(Inches(1), Inches(1.2), Inches(11), Inches(0.5)).text_frame
p = tf.paragraphs[0]; p.text = "Department of Computer Science"; p.font.size = Pt(14); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

tf = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(1.5)).text_frame
p = tf.paragraphs[0]; p.text = "AI-Based Disease Prediction System"; p.font.size = Pt(44); p.font.bold = True; p.font.color.rgb = DARK; p.alignment = PP_ALIGN.CENTER
p2 = tf.add_paragraph(); p2.text = "Using Machine Learning Algorithms"; p2.font.size = Pt(24); p2.font.color.rgb = TEAL; p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(8)

tf = slide.shapes.add_textbox(Inches(2), Inches(4.8), Inches(9), Inches(1.5)).text_frame
tf.paragraphs[0].alignment = PP_ALIGN.CENTER
for line in ["Student Names          Roll Numbers", "Under the Guidance of", "Guide Name, Designation"]:
    p = tf.add_paragraph(); p.text = line; p.font.size = Pt(16); p.font.color.rgb = DARK; p.alignment = PP_ALIGN.CENTER; p.space_before = Pt(6)

# ── SLIDE 2: Introduction ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 2)
add_title_text(slide, "Introduction", "Background & Motivation")
add_bullets(slide, [
    "Healthcare systems face growing pressure due to rising patient loads and diagnostic complexity",
    "Misdiagnosis accounts for 10-15% of all diagnoses globally (WHO, 2023)",
    "AI and Machine Learning can assist clinicians by rapidly analyzing symptom patterns",
    "This project builds a web-based diagnostic support system that predicts diseases from structured symptom inputs",
    "Uses ensemble ML models trained on clinical datasets covering 55 diseases and 80 symptoms",
])

# ── SLIDE 3: Objectives ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 3)
add_title_text(slide, "Objectives", "Key Goals of the Project")
add_bullets(slide, [
    "Develop a full-stack web application for AI-assisted disease prediction",
    "Train and deploy multiple ML classifiers (Random Forest, XGBoost, Decision Tree, Logistic Regression, Naive Bayes)",
    "Build a structured symptom input schema with severity, detail, and location attributes",
    "Implement secure user authentication with JWT tokens for prediction history tracking",
    "Generate downloadable PDF medical reports with prediction results and recommendations",
])

# ── SLIDE 4: Problem Statement ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 4)
add_title_text(slide, "Problem Statement", "What problem are we solving?")
add_bullets(slide, [
    "Manual diagnosis is time-consuming and error-prone, especially in resource-constrained settings",
    "Patients often lack access to specialist doctors for rare or complex conditions",
    "There is no lightweight, accessible tool for preliminary disease screening based on symptoms",
    "Need: A system that takes structured patient symptoms as input and provides ranked disease predictions using ML models, accessible via a modern web interface",
])

# ── SLIDE 5: Methodology ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 5)
add_title_text(slide, "Methodology / Approach", "System Design & Workflow")
items = [
    "1. Data Collection → Clinical symptom-disease dataset with 55 diseases, 80 symptoms, 214 features",
    "2. Feature Engineering → Symptoms encoded with present/severity/detail/location attributes",
    "3. Model Training → 5 classifiers trained: Random Forest, XGBoost, Decision Tree, LR, Naive Bayes",
    "4. Backend API → FastAPI REST endpoints for prediction, authentication, and report generation",
    "5. Frontend UI → React.js SPA with real-time symptom selection and result visualization",
    "6. Integration → Axios HTTP client connecting React frontend to FastAPI backend",
]
add_bullets(slide, items, sz=16)

# ── SLIDE 6: Technology Stack ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 6)
add_title_text(slide, "Technology Stack", "Software & Tools Used")

# Two columns
left_items = ["Frontend:", "  • React 19 with Vite", "  • React Router DOM", "  • Axios HTTP Client", "  • CSS3 with Glassmorphism", "", "Backend:", "  • Python 3.11", "  • FastAPI 0.111", "  • SQLAlchemy 2.0 ORM", "  • SQLite Database", "  • Uvicorn ASGI Server"]
right_items = ["Machine Learning:", "  • scikit-learn 1.5", "  • XGBoost 2.0", "  • Pandas & NumPy", "  • Joblib (serialization)", "", "Security & Reports:", "  • JWT (python-jose)", "  • Passlib + bcrypt", "  • ReportLab (PDF gen)", "", "Dev Tools:", "  • VS Code, WSL, conda"]

tf = slide.shapes.add_textbox(Inches(0.8), Inches(2.8), Inches(5.5), Inches(4.2)).text_frame
tf.word_wrap = True
for item in left_items:
    p = tf.add_paragraph(); p.text = item; p.font.size = Pt(15); p.font.color.rgb = DARK if not item.endswith(":") else DARK_TEAL
    if item.endswith(":"): p.font.bold = True
    p.space_before = Pt(2)

tf2 = slide.shapes.add_textbox(Inches(6.8), Inches(2.8), Inches(5.5), Inches(4.2)).text_frame
tf2.word_wrap = True
for item in right_items:
    p = tf2.add_paragraph(); p.text = item; p.font.size = Pt(15); p.font.color.rgb = DARK if not item.endswith(":") else DARK_TEAL
    if item.endswith(":"): p.font.bold = True
    p.space_before = Pt(2)

# ── SLIDE 7: Implementation - Architecture ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 7)
add_title_text(slide, "System Architecture", "Three-Tier Architecture")
add_bullets(slide, [
    "Presentation Layer (React) → User interface with symptom forms, results display, history",
    "Application Layer (FastAPI) → REST API with authentication, prediction, report generation",
    "Data Layer → SQLite database for users/predictions + Pickle/JSON ML artifacts on disk",
    "",
    "Request Flow: User selects symptoms → React sends POST /api/predict →",
    "   FastAPI preprocesses features → ML model predicts → Results returned as JSON →",
    "   React renders predictions with confidence scores and recommendations",
], sz=16)

# ── SLIDE 8: Implementation - Code Snippet (Backend) ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 8)
add_title_text(slide, "Implementation — Code Snippets", "Key Backend Logic")

code = """# ML Inference Engine (ml/inference.py)
def predict(age, gender, symptoms, model_name="random_forest"):
    feature_vector = build_feature_vector(age, gender, symptoms)
    model = get_model(model_name)          # Lazy-loaded & cached
    label_encoder = get_label_encoder()
    
    predicted_class = model.predict(feature_vector)[0]
    predicted_disease = label_encoder.inverse_transform([predicted_class])[0]
    
    probabilities = model.predict_proba(feature_vector)[0]
    top_indices = np.argsort(probabilities)[::-1][:5]  # Top 5
    
    return {"predicted_disease": ..., "confidence": ..., "top_predictions": ...}"""

tf = slide.shapes.add_textbox(Inches(0.8), Inches(2.8), Inches(11.5), Inches(4)).text_frame
tf.word_wrap = True
for i, line in enumerate(code.split("\n")):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.text = line
    p.font.size = Pt(13)
    p.font.name = "Consolas"
    p.font.color.rgb = DARK
    p.space_before = Pt(1)

# ── SLIDE 9: Results — Screenshots ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 9)
add_title_text(slide, "Results — Application Screenshots", "Live Demo Captures", y=0.3)

img_path = os.path.join(ASSETS, "homepage.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(0.4), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(0.4), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 1: Landing Page with Hero Section"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

img_path = os.path.join(ASSETS, "register.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(6.8), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(6.8), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 2: User Registration Page"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

# ── SLIDE 10: Results — More Screenshots ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 10)
add_title_text(slide, "Results — Diagnosis Flow", "Symptom Input & Prediction Output", y=0.3)

img_path = os.path.join(ASSETS, "diagnose.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(0.4), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(0.4), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 3: Symptom Selection & Patient Demographics"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

img_path = os.path.join(ASSETS, "results.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(6.8), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(6.8), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 4: AI Prediction Results with Top-5 Diseases"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

# ── SLIDE 11: Results — History & API ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 11)
add_title_text(slide, "Results — History & API", "Prediction Tracking & Backend Docs", y=0.3)

img_path = os.path.join(ASSETS, "history.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(0.4), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(0.4), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 5: Prediction History Page"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

img_path = os.path.join(ASSETS, "api_docs.png")
if os.path.exists(img_path):
    slide.shapes.add_picture(img_path, Inches(6.8), Inches(1.8), Inches(6.2), Inches(3.4))
    tf = slide.shapes.add_textbox(Inches(6.8), Inches(5.3), Inches(6.2), Inches(0.4)).text_frame
    p = tf.paragraphs[0]; p.text = "Fig 6: FastAPI Swagger Documentation"; p.font.size = Pt(11); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER

# ── SLIDE 12: Discussion / Analysis ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 12)
add_title_text(slide, "Discussion & Analysis", "Key Observations")
add_bullets(slide, [
    "Random Forest achieved the best overall accuracy among the 5 models tested",
    "Feature engineering (severity, detail, location) significantly improved prediction quality over binary symptom presence",
    "Lazy-loading of ML models reduces startup time — only loads a model when first prediction request uses it",
    "JWT-based authentication ensures prediction history is private and user-specific",
    "The system handles 55 diseases with 80 symptoms mapped to 214 engineered features",
    "PDF report generation provides a tangible deliverable for patient-doctor communication",
])

# ── SLIDE 13: Conclusion ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 13)
add_title_text(slide, "Conclusion", "Summary & Learnings")
add_bullets(slide, [
    "Successfully built a full-stack AI diagnostic support system with 5 ML models",
    "The system provides ranked disease predictions with confidence scores and clinical metadata",
    "Modern tech stack: React 19 + FastAPI + scikit-learn + SQLite — fully local, no cloud dependency",
    "Secure authentication, prediction history, and downloadable PDF reports implemented",
    "Learned end-to-end ML deployment: from model training to REST API to frontend integration",
    "The application demonstrates practical application of ML in healthcare domain",
])

# ── SLIDE 14: Future Scope ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 14)
add_title_text(slide, "Future Scope", "Improvements & Extensions")
add_bullets(slide, [
    "Integrate deep learning models (LSTM, Transformer) for improved accuracy on complex symptom patterns",
    "Add natural language symptom input using NLP (instead of structured dropdowns)",
    "Deploy to cloud (GCP/AWS) with Docker for real-world accessibility",
    "Incorporate medical imaging analysis (X-ray, CT scan) as additional input modality",
    "Implement multi-language support for regional healthcare accessibility",
    "Add doctor dashboard for reviewing AI-assisted diagnoses and providing feedback",
])

# ── SLIDE 15: References ──
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_bg(slide); add_accent_bar(slide); add_footer(slide, 15)
add_title_text(slide, "References", "Books, Articles & Resources")
refs = [
    '[1] Breiman, L. "Random Forests", Machine Learning, Vol. 45, pp. 5-32, 2001',
    '[2] Chen, T., Guestrin, C. "XGBoost: A Scalable Tree Boosting System", KDD, pp. 785-794, 2016',
    '[3] Pedregosa, F. et al. "Scikit-learn: Machine Learning in Python", JMLR, Vol. 12, pp. 2825-2830, 2011',
    '[4] FastAPI Documentation, https://fastapi.tiangolo.com/, 2024',
    '[5] React Documentation, https://react.dev/, 2024',
    '[6] WHO, "Diagnostic Errors in Healthcare", World Health Organization Technical Report, 2023',
    '[7] Ramírez-Gallego, S. et al. "A Survey on Feature Selection", Information Sciences, Vol. 483, 2019',
]
add_bullets(slide, refs, sz=14)

# ── SLIDE 16: Thank You ──
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, RGBColor(0xE6, 0xFA, 0xF7))
shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.12))
shape.fill.solid(); shape.fill.fore_color.rgb = TEAL; shape.line.fill.background()

tf = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(1.5)).text_frame
p = tf.paragraphs[0]; p.text = "Thank You!"; p.font.size = Pt(52); p.font.bold = True; p.font.color.rgb = DARK_TEAL; p.alignment = PP_ALIGN.CENTER
p2 = tf.add_paragraph(); p2.text = "Questions?"; p2.font.size = Pt(28); p2.font.color.rgb = TEAL; p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(20)

tf = slide.shapes.add_textbox(Inches(2), Inches(5.0), Inches(9), Inches(1)).text_frame
p = tf.paragraphs[0]; p.text = "AI-Based Disease Prediction System Using Machine Learning"; p.font.size = Pt(16); p.font.color.rgb = GRAY; p.alignment = PP_ALIGN.CENTER
p2 = tf.add_paragraph(); p2.text = "Neil Gogte Institute of Technology | Dept. of Computer Science"; p2.font.size = Pt(14); p2.font.color.rgb = GRAY; p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(8)

# ── Save ──
output_path = "d:/disease_predictor_backup/Disease_Prediction_MiniProject_PPT.pptx"
prs.save(output_path)
print(f"PPT saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
