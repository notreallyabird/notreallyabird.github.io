from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Inches(0.5)
    s.left_margin = s.right_margin = Inches(0.6)
RIGHT = Inches(7.3)

normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)

def add_md(p, text, italic=False):
    """Add text to paragraph; segments wrapped in ** are bold."""
    for i, part in enumerate(text.split("**")):
        if part:
            r = p.add_run(part)
            r.bold = (i % 2 == 1)
            r.italic = italic

def line(text, italic=False, align=None, size=None):
    p = doc.add_paragraph()
    add_md(p, text, italic)
    if size:
        for r in p.runs: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    return p

def section(title):
    p = line(f"**{title}**", size=11)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    pBdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in {"val": "single", "sz": "6", "space": "1", "color": "000000"}.items():
        b.set(qn(f"w:{k}"), v)
    pBdr.append(b)
    p._p.get_or_add_pPr().append(pBdr)

def entry(left, date, sub=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.tab_stops.add_tab_stop(RIGHT, WD_TAB_ALIGNMENT.RIGHT)
    add_md(p, left)
    r = p.add_run("\t" + date); r.italic = True
    if sub: line(sub, italic=True)

def bullets(items):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        add_md(p, it)

# ---------- HEADER ----------
line("**Kendall Binkley**", align=WD_ALIGN_PARAGRAPH.CENTER, size=18)
line("Cambridge, MA | (256) 630-6414 | candle@mit.edu | linkedin.com/in/kendall-binkley | kendallbinkley.com",
     align=WD_ALIGN_PARAGRAPH.CENTER)

# ---------- EDUCATION ----------
section("EDUCATION")
entry("**Massachusetts Institute of Technology**, Cambridge, MA", "Expected May 2029")
line("B.S. in Mechanical Engineering, Minor in Electrical Engineering & Computer Science | **GPA: 4.5/5.0**")
bullets([
    "**Completed Coursework:** Mechanics & Materials I (2.001), MechE Tools (2.670), Numerical Computation for MechEs (2.086), Solid-State Chemistry (3.091)",
    "**Spring 2027:** Dynamics & Control I (2.003), Design & Manufacturing I (2.007), Electronics for Mechanical Systems (2.678)",
])
entry("**Fort Payne High School**, Fort Payne, AL | Class Rank: 4/273 | Weighted GPA: 4.5/4.0", "May 2025")

# ---------- RESEARCH ----------
section("RESEARCH EXPERIENCE")
entry("**Undergraduate Researcher (UROP), The 77 Lab — PI: Dr. Hermano Igo Krebs**, MIT", "May 2026 – Oct 2026")
bullets([
    "Co-designed a 1/12-scale electromechanical excavator tiltrotator for teleoperation research and operator training. Instead of scaled hydraulics, it uses stepper motors that drive a differential gearbox through non-backdrivable worm gears (200:1 reduction).",
    "Reached ±50° tilt, continuous 360° rotation at 7.5 RPM and **226 N·cm peak torque** (13% above the requirement), at a weight of **1.13 kg** (43% under the 2 kg mass limit)",
    "Modeled friction losses in the worm and bevel gears to predict 57.2% drivetrain efficiency, within 4 points of the measured 53.3%",
    "Added a grapple driven by a stepper motor through herringbone gears, with power routed through a slip ring so the tiltrotator keeps its full 360° rotation",
    "Built the ESP32 control system with UART-configured TMC2209 drivers and selectable torque and speed modes. Cut idle current by **97.5%** (0.8 A to 0.02 A) by turning the motors off and letting the self-locking worm gears hold position.",
])

# ---------- PUBLICATIONS ----------
section("PUBLICATIONS (*equal contribution)")
bullets([
    "**K. Binkley***, A. Reinhardt*, \"Electrical and Control System Design of a Scaled Excavator Tilt Rotator for Teleoperation Research and Training,\" 2026 IEEE MIT Undergraduate Research Technology Conference (URTC), accepted and presented; to appear 2027",
    "A. Reinhardt*, **K. Binkley***, \"Mechanical Design of a Scaled Electrical Differential Excavator Tilt Rotator for Training and Teleoperation Research,\" 2026 IEEE MIT URTC, accepted and presented; to appear 2027",
])

# ---------- ENGINEERING TEAMS & PROJECTS ----------
section("ENGINEERING TEAMS & PROJECTS")
entry("**MIT Combat Robotics Club — ARES (30-lb Combat Robot)**, Cambridge, MA", "Sep 2025 – Present",
      "Team Captain & Driver | Club Treasurer & Executive Board Member")
bullets([
    "Currently lead design, fabrication and driving for ARES, a 30-lb combat robot in the National Havoc Robotics League (NHRL), with a 4-person core team",
    "**2nd Place, 2026 NHRL 30-lb World Championship**; Finalist, NHRL 30-lb Division (Apr 2026)",
    "Designed and built armor and weapon systems using CAD/CAM: a bent, TIG-welded AR500 wedge; AR500 top armor that resists piercing; bent A36 forks that deflect weapons; and an S7 tool steel weapon machined and heat-treated in-house",
    "Designed all of Black Panther, the 0.75-lb half of an antweight multibot. It went 3–2 against full-weight robots and placed **5th of 20** at MIT House Battle 2025.",
    "As Treasurer, manage a **$15K–$20K** club budget, purchasing and team communications",
])
entry("**East Campus Fortress & Roller Coaster — Project & Build Lead**, Cambridge, MA", "Aug 2025 – Present")
bullets([
    "One of 5 leads designing the 2027 East Campus fortress, a three-story structure up to **40 × 40 × 20 ft** with a built-in roller coaster",
    "Create CAD models and engineering drawings; lead structural analysis, design reviews with several structural engineers and safety planning",
    "Manage a **$25K+** budget, plus the schedule and crews for **~100 volunteers** during a 2-week build before the Fall 2027 semester",
    "As Small Build Lead (2025), designed and built a double-decker wooden merry-go-round rated for 2,000+ lbs",
])

# ---------- LEADERSHIP ----------
section("LEADERSHIP & MENTORSHIP")
entry("**Makerspace Mentor** — Project Manus, Toolcomm, MITERS", "Sep 2025 – Present")
bullets([
    "Host open hours and tool trainings for the MIT community; maintain power tools and manage shop funds for Toolcomm; keyholder at MITERS",
    "Trained at Hobby Shop, Edgerton Center Machine Shop, Student Project Lab and Morningside Academy for Design",
])
entry("**East Campus Government — CPW Chair & First East Hall Chair**, Cambridge, MA", "Aug 2025 – Present")
bullets([
    "**CPW Chair:** Organized **30+ events** for **~1,000 prospective students** during Campus Preview Weekend 2026",
    "**Hall Chair:** Manage the hall and represent residents on the dorm executive board",
])
entry("**FRC Team 7428 GIGAWATTS — Team Captain & Design Lead**, Fort Payne, AL", "Aug 2020 – May 2025")
bullets([
    "Led 40+ students in designing, building and competing with 125-lb robots at regional and world championship events",
    "Mentored 100+ middle school students to success at state and national competitions; won the Impact Award, the Creativity Award and Dean's List Semi-Finalist",
])

# ---------- SKILLS ----------
section("SKILLS")
bullets([
    "**CAD/CAM:** SolidWorks, Onshape, Fusion 360, Mach3 | **Slicers:** Bambu Studio, PrusaSlicer, OrcaSlicer, Formlabs PreForm",
    "**Fabrication:** CNC machining, manual mill and lathe, waterjet, CO2 and metal laser cutting, sheet metal bending, TIG and spot welding, heat treating, FDM/SLA 3D printing, soldering, woodworking",
    "**Electronics & Controls:** Brushed and brushless DC motors, stepper motors and TMC2209 drivers (UART), encoder-based motor control, IMU feedback and control, closed-loop control, ESP32, Arduino",
    "**Programming:** Python, C, Java, MATLAB, Assembly",
    "**Awards:** 3rd of 359 worldwide, Cults3D Design Contest",
])

# ---------- PERSONAL PROJECTS ----------
section("PERSONAL PROJECTS")
bullets([
    "**Any-Level Tool Cart:** Motorized cart with 27 in. of lift travel that repeatedly lifts 300+ lbs",
    "**Beetleweight (3-lb) Combat Robot:** Kiwi-drive robot with custom omniwheels made in-house and metal cleats for traction in the arena",
    "**Clip-On Roller Skates:** Made in-house with a manual mill, metal laser cutter and sheet metal bending",
])

doc.save("KBinkley_Resume.docx")
print("Saved KBinkley_Resume.docx")
