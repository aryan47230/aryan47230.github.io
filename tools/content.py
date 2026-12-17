"""All copy and data for the site (v3, story-first). See DESIGN.md.

Rules: facts come from Aryan's LinkedIn, resume, team Discords and his answers.
Team media is credited to the team. BeaconMedaes is NDA: resume-level only.
"""
import json

NAME = "Aryan"
FULL_NAME = "Aryan Aryan"
EMAIL = "aryan15@illinois.edu"
LINKEDIN = "https://www.linkedin.com/in/aryan-aryan-172203233/"
GITHUB = "https://github.com/aryan47230"
SITE = "https://aryan47230.github.io/"

META_DESC = ("Aryan is an Electrical Engineering student at UIUC who builds where hardware meets AI: "
             "FPGA systems, STM32 firmware, autonomy stacks and the software platforms around them.")

# static hero line (the old typed rotator cycled five roles and read as "generalist")
HOME_LINE = "I design digital hardware, and the firmware and autonomy that run on it."
HOME_LEDE = ("I build where hardware meets AI: SystemVerilog on FPGAs, firmware on STM32s, perception and "
             "planning in ROS 2, and the software platforms that hold teams together. Electrical Engineering at UIUC.")
SEEKING = "Open to 2027 internships in hardware, embedded and AI engineering"

# --------------------------------------------------------------- role families
ROLES = {
    "hw": {"label": "Digital Design & FPGA", "short": "RTL / FPGA",
           "covers": "RTL design, FPGA prototyping, design verification",
           "headline": "I design digital hardware and prove it works on the bench.",
           "pitch": "From a breadboarded TTL processor to a two-person FPGA game with a custom I²C master, bit-exact physics and an HDMI renderer, then a summer validating STM32 alarm boards for a medical gas company.",
           "order": ["strike-urbana", "slc3", "ece385", "beaconmedaes", "lora-radio", "f1tenth", "inventory"],
           "skills": ["SystemVerilog", "Vivado", "AXI4-Lite", "MicroBlaze", "I²C / UART", "HDMI timing", "Simulation & waveform debug", "Timing reports", "Python test automation", "Modbus RTU", "HIL testing"]},
    "embedded": {"label": "Embedded & Firmware", "short": "Embedded",
                 "covers": "Embedded software, firmware, hardware-in-the-loop test",
                 "headline": "I write firmware that has to work on the car, not just on my desk.",
                 "pitch": "A Codec2 voice radio on STM32 and LoRa for the race team, Modbus validation of production alarm boards, an FPGA game with a soft processor, and Arduino edge sensing for a supply-chain research project.",
                 "order": ["lora-radio", "beaconmedaes", "strike-urbana", "inventory", "hackillinois", "f1tenth"],
                 "skills": ["Embedded C", "STM32 F4 / G4 / WL", "STM32 HAL", "CMake cross-compiling", "LoRa (SX126x)", "Codec2", "I²C / UART", "Modbus RTU", "Python test frameworks", "Arduino", "Raspberry Pi"]},
    "ai": {"label": "AI / ML Engineering", "short": "AI / ML",
           "covers": "ML engineer, computer vision, AI engineer",
           "headline": "I train models and wire them into real systems.",
           "pitch": "YOLOv8 perception in ROS 2 for an autonomous vehicle, a labeled motion dataset captured straight off an FPGA, analytics over 3,204 John Deere inventory records, and ECE 364 machine learning coursework.",
           "order": ["autonomy-stack", "strike-urbana", "inventory", "ece364", "f1tenth", "cs124h"],
           "skills": ["PyTorch", "YOLOv8", "OpenCV", "Python", "ROS 2", "Dataset capture & labeling", "Model evaluation (IoU, mAP)", "pandas", "LLM systems workshops"]},
    "robotics": {"label": "Robotics", "short": "Robotics",
                 "covers": "Robotics, autonomy, computer vision",
                 "headline": "I build robots that see, plan and stop in time.",
                 "pitch": "F1TENTH racing in simulation and on a real track, a YOLOv8 + A* autonomous driving stack in ROS 2 and Gazebo, and a 36-hour Raspberry Pi rover with camera-based terrain analysis.",
                 "order": ["f1tenth", "autonomy-stack", "hackillinois", "strike-urbana", "lora-radio"],
                 "skills": ["ROS 2", "Gazebo / RViz", "AutoDRIVE sim", "PID control", "Follow-the-Gap", "iTTC emergency braking", "A* planning", "YOLOv8", "LiDAR", "Raspberry Pi / ESP32-CAM"]},
    "swe": {"label": "Software & Platforms", "short": "Software",
            "covers": "Software engineering, full-stack, forward-deployed, AI infrastructure",
            "headline": "I ship platforms that hundreds of students use every week.",
            "pitch": "Co-led a 200+ student course and its Next.js platform, built a Supabase QR check-in system, led an Android app team, and raised a production CI pipeline from 67% to 90% green builds.",
            "order": ["cs124h", "beaconmedaes", "inventory", "autonomy-stack", "strike-urbana"],
            "skills": ["Next.js", "React", "Supabase (PostgreSQL)", "Google OAuth / RBAC", "Python", "Java / Android", "Playwright", "Gherkin BDD", "Azure DevOps CI/CD", "Git workflows"]},
}
# Disciplines: a finer, cross-cutting axis than the five resume roles. Ordered silicon -> software;
# the order is also the row order of the stack map on the Projects page. Each story lists its
# disciplines with the primary one first.
DISCIPLINES = {
    "rtl": {"label": "RTL & FPGA", "short": "RTL & FPGA", "layer": "Silicon"},
    "dv": {"label": "Verification & validation", "short": "Verification", "layer": "Silicon"},
    "fw": {"label": "Embedded firmware", "short": "Firmware", "layer": "Device"},
    "robo": {"label": "Robotics & autonomy", "short": "Robotics", "layer": "System"},
    "ml": {"label": "ML & computer vision", "short": "ML & vision", "layer": "Intelligence"},
    "sw": {"label": "Software & platforms", "short": "Software", "layer": "Product"},
}
DISC_ORDER = ["rtl", "dv", "fw", "robo", "ml", "sw"]

ROLE_ORDER = ["hw", "embedded", "ai", "robotics", "swe"]

STATS = [
    ("Voice over LoRa", "5", "kbps", "Codec2 speech compression on an STM32F446RE for the race radio", "lora-radio.html"),
    ("Detection mAP", "0.70", "", "YOLOv8 perception in ROS 2, IoU above 0.65", "autonomy-stack.html"),
    ("CI pass rate", "90", "%", "up from 67% with Playwright + Gherkin BDD regression", "beaconmedaes.html"),
    ("Students served", "200", "+", "in the CS 124 Honors course I co-led", "cs124h.html"),
]

# flip to True once github.com/aryan47230/Strike-Urbana is public
STRIKE_URBANA_PUBLIC = False

# --------------------------------------------------------------- stories
# cat: family ids the story belongs to. feature: home placement.
STORIES = [
    {"slug": "strike-urbana", "code": ('<a href="https://github.com/aryan47230/Strike-Urbana">github.com/aryan47230/Strike-Urbana</a>' if STRIKE_URBANA_PUBLIC else None), "title": "Strike Urbana", "short": "Strike Urbana",
     "kicker": "ECE 385 final project · Showcase",
     "hook": "Wii-style bowling built entirely in FPGA hardware: swing a Nunchuk, and a true-scale physics engine, a pseudo-3D renderer with no frame buffer, and a CPU opponent that plans its throws with physics dry runs take it from there.",
     "org": "ECE 385 · Digital Systems Lab", "when": "Aug – Dec 2026", "team": "2 people", "role": "Architecture, RTL, verification, tools",
     "img": "media/su3-impact.jpg", "size": (1054, 594), "alt": "Strike Urbana pin camera: the ball reaching the pin deck",
     "disc": ["rtl", "dv", "fw", "ml"], "cat": ["hw", "embedded", "ai"], "tags": ["SystemVerilog", "Vivado", "Fixed-point physics", "Pseudo-3D rendering", "I²C", "Python golden model", "ADPCM audio"],
     "metric": "23 hardware revisions · 240 Hz physics · +4.9 ns slack"},
    {"slug": "lora-radio", "code": "Private team repository (team NDA)", "title": "Driver radio over LoRa", "short": "LoRa voice radio",
     "kicker": "Illini EV Concept · Embedded",
     "hook": "Getting a driver's voice from a racecar to the pit wall on a radio link built for sensor pings: MEMS microphone, PDM-to-PCM, Codec2 under 5 kbps, and LoRa on STM32.",
     "org": "Illini EV Concept", "when": "Jan 2026 – present", "team": "Embedded subteam", "role": "Embedded Software Engineer",
     "img": "media/ev-breadboard.jpg", "size": (1100, 1467), "fill": True, "alt": "Bench with a multimeter, breadboard and three STM32 Nucleo boards wired together",
     "disc": ["fw"], "cat": ["embedded", "hw", "robotics"], "tags": ["STM32F446RE", "STM32WL55", "Codec2", "LoRa", "CMake", "HAL"],
     "metric": "< 5 kbps voice · 245-byte LoRa payloads"},
    {"slug": "autonomy-stack", "code": "Private team repository (team NDA)", "title": "Autonomous driving stack", "short": "YOLOv8 autonomy stack",
     "kicker": "Illini EV Concept · Autonomous",
     "hook": "My year on Illini EV Concept's autonomous subteam: a ROS 2 Humble driving stack in simulation, YOLOv8 perception over camera and LiDAR, A* paths checked for collisions, and a navigation demo for Engineering Open House.",
     "org": "Illini EV Concept", "when": "Jan – Dec 2025", "team": "Autonomous subteam", "role": "Autonomous Team Member",
     "disc": ["robo", "ml"], "img": "media/evc-nav2-costmap.jpg", "size": (1412, 812), "fill": True, "alt": "RViz showing a Nav2 costmap with inflated obstacles, AMCL localization particles and a planned path to a goal pose", "cat": ["ai", "robotics"], "tags": ["ROS 2", "YOLOv8", "PyTorch", "OpenCV", "LiDAR", "A*", "Gazebo"],
     "flow": ["Camera + LiDAR", "YOLOv8 node", "Obstacle map", "A* planner", "Gazebo check"],
     "metric": "mAP ≈ 0.70 · IoU > 0.65"},
    {"slug": "f1tenth", "code": "Private team repository (team NDA)", "title": "F1TENTH autonomous racing", "short": "F1TENTH racing",
     "kicker": "SIGRobotics @ UIUC",
     "hook": "1/10-scale autonomous racing: from the intro labs (wall following, Follow-the-Gap, time-to-collision braking) to mapping, localization and racelines in the AutoDRIVE simulator and on a real track.",
     "org": "SIGRobotics @ UIUC", "when": "Jan 2026 – present", "team": "F1TENTH team", "role": "Robotics Engineer",
     "img": "media/f1t-autodrive-poster.jpg", "size": (960, 596), "fill": True, "alt": "RoboRacer car in the AutoDRIVE simulator",
     "disc": ["robo"], "cat": ["robotics", "ai", "embedded"], "tags": ["ROS 2", "AutoDRIVE", "PID", "Follow-the-Gap", "iTTC", "MCL", "Pure Pursuit"],
     "metric": "14.22 s best lap at 5.69 m/s (team, sim)"},
    {"slug": "beaconmedaes", "title": "Validating medical alarm firmware", "short": "BeaconMedaes",
     "kicker": "Internship · BeaconMedaes (Atlas Copco)",
     "hook": "A summer making sure alarm boards for medical gas systems behave exactly as specified, from Modbus registers on STM32 hardware to the CI pipeline of a production web app.",
     "org": "BeaconMedaes · Atlas Copco Group", "when": "Jun – Aug 2026", "team": "Software quality", "role": "Software Quality Intern",
     "img": "media/bm-intern-team.jpg", "size": (1600, 900), "fill": True, "alt": "BeaconMedaes and Atlas Copco summer 2026 intern class outside the Rock Hill office",
     "disc": ["dv", "fw", "sw"], "cat": ["embedded", "hw", "swe"], "tags": ["Python", "Modbus RTU", "STM32", "Playwright", "Gherkin BDD", "Azure DevOps"],
     "flow": ["Test procedure", "Python Modbus script", "STM32 alarm PCB", "Timestamped log", "Triage"],
     "metric": "67% → 90% CI pass rate · 20.1% faster runs"},
    {"slug": "cs124h", "title": "Running CS 124 Honors", "short": "CS 124 Honors",
     "kicker": "Siebel School · CS 124 Honors",
     "hook": "From managing one six-person app team to co-leading Illinois' largest student-run CS course: 200+ students, 20+ project managers, and the Next.js platform the course runs on.",
     "org": "Siebel School of Computing", "when": "Aug 2025 – Aug 2026", "team": "Course staff", "role": "Project Manager → Web Lead → Course Lead",
     "img": "media/cs124-home.jpg", "size": (1200, 750), "fill": True, "alt": "CS124 Honors platform home page",
     "disc": ["sw"], "cat": ["swe", "ai"], "tags": ["Next.js", "React", "Supabase", "Google OAuth", "RBAC", "Java / Android", "Python"],
     "metric": "200+ students · 150+ checked in across 20+ events"},
    {"slug": "inventory", "title": "AI inventory automation", "short": "Inventory research",
     "kicker": "Undergraduate research · Best Presentation",
     "hook": "A low-cost supply chain monitor: Python analytics that turned 3,204 inventory records into 3,084 actionable alerts, and Arduino shelf sensors that judge stock levels at the edge without the cloud.",
     "org": "URSA · Grainger College of Engineering", "when": "Aug – Dec 2025", "team": "4 students + mentor", "role": "Undergraduate Researcher",
     "img": "media/ursa-team.jpg", "size": (800, 600), "fill": True, "alt": "The URSA team standing beside their research poster at the symposium",
     "disc": ["ml", "fw", "sw"], "cat": ["ai", "embedded", "swe", "hw"], "tags": ["Python", "Arduino", "Load cells", "Ultrasonic", "Node-RED", "SQL"],
     "flow": ["Load cell + ultrasonic", "Arduino edge", "Python analytics", "KPI alerts", "Node-RED reorder"],
     "metric": "Best Presentation · top 28 of 506 applicants"},
    {"slug": "hackillinois", "title": "Autonomous sand-leveling rover", "short": "HackIllinois rover",
     "kicker": "HackIllinois 2026 · John Deere Sand Leveling Challenge",
     "hook": "John Deere's challenge: turn a hobby robot kit into a machine that flattens a sandbox with hidden terrain, scored on flatness, speed and autonomy. Four boards split the work: an ESP32-CAM streams the projected contour colours, a Raspberry Pi 5 finds the high ground with OpenCV, an ESP32 aims the camera, and an Arduino drives the rover.",
     "org": "HackIllinois 2026", "when": "Feb 2026", "team": "Hackathon team", "role": "Hardware + firmware",
     "img": "media/hack-rover.jpg", "size": (1400, 1049), "fill": True, "alt": "GalaxyRVR rover mid-build with wiring and blue underglow",
     "disc": ["robo", "fw", "ml"], "cat": ["robotics", "embedded"], "tags": ["Raspberry Pi 5", "OpenCV", "Python", "ESP32-CAM", "ESP32 PWM", "Arduino C"],
     "flow": ["ESP32-CAM stream", "Pi 5 · OpenCV", "ESP32 · servo PWM", "Arduino · motors"],
     "metric": "Levelness 36.4/50 · speed 28/30 · autonomy bonus"},
    {"slug": "ece385", "title": "Learning digital design, gate by gate", "short": "ECE 385 labs",
     "kicker": "Coursework · ECE 385",
     "hook": "The semester that led to Strike Urbana: a 13-chip TTL logic processor on a breadboard (Lab 2), three 16-bit adders raced on FPGA timing (Lab 3), a multi-cycle CPU (Lab 5), and a custom AXI4-Lite HDMI text IP (Lab 7).",
     "org": "Digital Systems Laboratory", "when": "Fall 2026", "team": "Lab partner", "role": "Student",
     "img": "media/ece385-ttl-board.jpg", "size": (320, 330), "fill": True, "alt": "Breadboarded TTL logic processor with hand-labelled chips",
     "disc": ["rtl", "fw"], "cat": ["hw"], "tags": ["SystemVerilog", "TTL logic", "LC-3 CPU", "Timing analysis", "AXI4-Lite", "BRAM"],
     "metric": "Lab 3 adders · 7.121 → 4.611 ns critical path"},
    {"slug": "slc3", "title": "A 16-bit CPU, from datapath to control", "short": "SLC-3 CPU",
     "kicker": "ECE 385 Lab 5 · CPU design",
     "hook": "A multi-cycle processor for a subset of the LC-3 instruction set in SystemVerilog: a muxed 16-bit datapath, a 26-state control FSM that waits out block-RAM latency, and seven test programs ending in a bubble sort checked value by value.",
     "org": "Digital Systems Laboratory", "when": "Fall 2026", "team": "Solo", "role": "Sole designer: RTL, FSM, testbench",
     "disc": ["rtl", "dv"], "cat": ["hw"], "tags": ["SystemVerilog", "Vivado", "LC-3 ISA", "FSM design", "Block RAM", "Simulation"],
     "flow": ["Fetch", "Memory wait ×3", "Decode", "Execute", "Write back"],
     "metric": "100 MHz timing met · 26-state FSM · 7 test programs"},
    {"slug": "ece364", "title": "Teaching machines to see", "short": "ECE 364 vision",
     "kicker": "Coursework · ECE 364",
     "hook": "Image classification in PyTorch from the inside: why CNNs survive a shifted image when MLPs collapse, what a ResNet's first layer learns, and how a 5% pixel change fools a 92%-confident model.",
     "org": "Programming Methods for ML", "when": "Fall 2026", "team": "Individual", "role": "Student",
     "img": "media/ece364-filters-card.png", "size": (660, 300), "fill": True, "alt": "First-layer convolution filters of a pretrained ResNet-18",
     "disc": ["ml"], "cat": ["ai"], "tags": ["Python", "PyTorch", "Optimization", "Segmentation", "Transformers"],
     "metric": "4 visual studies"},
]
SHOWCASE = "strike-urbana"
FEATURED = ["lora-radio", "autonomy-stack"]
HOME_MORE = 3  # non-featured stories shown on the home page before "See all"

# One or two lines for story cards; the full hook stays on each story page.
BLURBS = {
    "lora-radio": "A driver's voice from racecar to pit wall over LoRa: Codec2 on STM32, under 5 kbps.",
    "autonomy-stack": "ROS 2 driving stack with YOLOv8 perception over camera and LiDAR, and A* planning.",
    "f1tenth": "1/10-scale autonomous racing, from wall following to mapping, localization and racelines.",
    "beaconmedaes": "Validating STM32 alarm boards for medical gas systems, from Modbus registers to CI.",
    "cs124h": "Co-leading a 200+ student CS course and the Next.js platform it runs on.",
    "inventory": "Python analytics and Arduino shelf sensors for a low-cost supply chain monitor.",
    "hackillinois": "Four boards turn a hobby kit into a rover that flattens a sandbox on its own.",
    "ece385": "A breadboard TTL processor, FPGA adders, a multi-cycle CPU and an AXI4-Lite HDMI IP.",
    "slc3": "A multi-cycle LC-3 subset CPU in SystemVerilog, checked by seven test programs.",
    "ece364": "CNNs, ResNet filters and adversarial pixels, studied from the inside in PyTorch.",
}
for _s in STORIES:
    if _s["slug"] in BLURBS:
        _s["blurb"] = BLURBS[_s["slug"]]


def story(slug):
    return next(s for s in STORIES if s["slug"] == slug)


# --------------------------------------------------------------- timeline
EXPERIENCE = [
    {"when": "Jun – Aug 2026", "role": "Software Quality Intern", "org": "BeaconMedaes · Atlas Copco Group", "link": "beaconmedaes.html",
     "bullets": ["Validated STM32 alarm PCBs with 30+ Python Modbus scripts", "Raised Azure DevOps CI from 67% to 90% green builds"]},
    {"when": "Jan 2026 – now", "role": "Embedded Software Engineer", "org": "Illini EV Concept", "link": "lora-radio.html",
     "bullets": ["Codec2 voice codec on STM32F446RE, under 5 kbps", "PDM-to-PCM MEMS audio and LoRa link tests on STM32WL55"]},
    {"when": "Jan 2026 – now", "role": "Robotics Engineer", "org": "SIGRobotics @ UIUC", "link": "f1tenth.html",
     "bullets": ["F1TENTH: PID wall following, Follow-the-Gap, iTTC braking", "Team stack: mapping, MCL localization, pure pursuit"]},
    {"when": "Jan – Aug 2026", "role": "Course Lead", "org": "CS 124 Honors · Siebel School", "link": "cs124h.html",
     "bullets": ["Co-led a 200+ student course, managing 20+ PMs and developers", "Led the Next.js platform and 5+ workshops on LLMs and agents"]},
    {"when": "Aug 2025 – Aug 2026", "role": "Web Developer Team Lead", "org": "CS 124 Honors · Siebel School", "link": "cs124h.html#checkin",
     "bullets": ["QR check-in on Next.js + Supabase for 150+ students", "Google OAuth with role-based admin dashboards"]},
    {"when": "Aug – Dec 2025", "role": "Undergraduate Researcher", "org": "URSA · John Deere logistics data", "link": "inventory.html",
     "bullets": ["Best Presentation, Fall 2025 URSA Research Symposium (28 of 506 selected)", "3,084 KPI alerts across 3,204 SKUs (96.3% coverage)"]},
    {"when": "Aug – Dec 2025", "role": "Project Manager", "org": "CS 124 Honors · NutriIllini", "link": "cs124h.html#nutriillini",
     "bullets": ["Led six engineers on an Android dining-hall nutrition app", "Python pipeline keeping 100+ menu items current weekly"]},
    {"when": "Jan – Dec 2025", "role": "Autonomous Team Member", "org": "Illini EV Concept", "link": "autonomy-stack.html",
     "bullets": ["YOLOv8 perception in ROS 2: mAP ≈ 0.70, IoU > 0.65", "Validated A* paths as collision-free in simulation"]},
]

COURSES = [
    ("ECE 385", "Digital Systems Laboratory"),
    ("ECE 364", "Programming Methods for ML"),
    ("CS 225", "Data Structures & Algorithms"),
    ("ECE 220", "Computer Systems &amp; Programming"),
    ("ECE 120", "Introduction to Computing"),
    ("CS 124", "Introduction to Computer Science I"),
    ("ECE 110", "Computing and Electronics"),
    ("ECE 210", "Analog Signal Processing"),
]

# Resume data lives in data/resume.json; the compiler (compiler/engine.mjs) reads it directly.
