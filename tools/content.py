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

TYPED = json.dumps([
    "FPGA & digital design",
    "embedded firmware on STM32",
    "autonomy & perception",
    "hardware validation",
    "ML engineering",
])

HOME_LEDE = ("I build where hardware meets AI: SystemVerilog on FPGAs, firmware on STM32s, perception and "
             "planning in ROS 2, and the software platforms that hold teams together. Electrical Engineering at UIUC.")
SEEKING = "Open to 2027 internships in hardware, embedded and AI engineering"

# --------------------------------------------------------------- role families
ROLES = {
    "hw": {"label": "Hardware & FPGA", "short": "Hardware",
           "covers": "FPGA, RTL / ASIC design, design verification, post-silicon validation",
           "headline": "I design digital hardware and prove it works on the bench.",
           "pitch": "From a breadboarded TTL processor to a two-person FPGA game with an I²C controller front end, AXI4-Lite register map and HDMI renderer, then a summer validating STM32 alarm boards for a medical gas company.",
           "order": ["strike-urbana", "ece385", "beaconmedaes", "lora-radio", "f1tenth", "inventory"],
           "skills": ["SystemVerilog", "Vivado", "AXI4-Lite", "MicroBlaze", "I²C / SPI / UART / CAN", "HDMI timing", "Simulation & waveform debug", "Timing reports", "Python test automation", "Modbus RTU", "HIL testing"]},
    "embedded": {"label": "Embedded & Firmware", "short": "Embedded",
                 "covers": "Embedded software, firmware, hardware-in-the-loop test",
                 "headline": "I write firmware that has to work on the car, not just on my desk.",
                 "pitch": "A Codec2 voice radio on STM32 and LoRa for the race team, Modbus validation of production alarm boards, an FPGA game with a soft processor, and Arduino edge sensing for a supply-chain research project.",
                 "order": ["lora-radio", "beaconmedaes", "strike-urbana", "inventory", "hackillinois", "f1tenth"],
                 "skills": ["Embedded C", "STM32 F4 / G4 / WL", "STM32 HAL", "CMake cross-compiling", "LoRa (SX126x)", "Codec2", "I²C / SPI / UART / CAN", "Modbus RTU", "Python test frameworks", "Arduino", "Raspberry Pi"]},
    "ai": {"label": "AI / ML Engineering", "short": "AI / ML",
           "covers": "ML engineer, computer vision, AI engineer, MLOps",
           "headline": "I train models and wire them into real systems.",
           "pitch": "YOLOv8 perception in ROS 2 for an autonomous vehicle, a labeled motion dataset captured straight off an FPGA, analytics over 3,204 John Deere inventory records, and ECE 364 machine learning coursework.",
           "order": ["autonomy-stack", "strike-urbana", "inventory", "ece364", "f1tenth", "cs124h"],
           "skills": ["PyTorch", "YOLOv8", "OpenCV", "Python", "ROS 2", "Dataset capture & labeling", "Model evaluation (IoU, mAP)", "pandas", "Docker", "LLM systems workshops"]},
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
            "skills": ["Next.js", "React", "Supabase (PostgreSQL)", "Google OAuth / RBAC", "Python", "Java / Android", "Playwright", "Gherkin BDD", "Azure DevOps CI/CD", "Git workflows", "Docker"]},
}
ROLE_ORDER = ["hw", "embedded", "ai", "robotics", "swe"]

STATS = [
    ("Voice over LoRa", "5", "kbps", "Codec2 speech compression on an STM32F446RE for the race radio", "lora-radio.html"),
    ("Detection mAP", "0.70", "", "YOLOv8 perception in ROS 2, IoU above 0.65", "autonomy-stack.html"),
    ("CI pass rate", "90", "%", "up from 67% with Playwright + Gherkin BDD regression", "beaconmedaes.html"),
    ("Students served", "200", "+", "in the CS 124 Honors course I co-led", "cs124h.html"),
]

# --------------------------------------------------------------- stories
# cat: family ids the story belongs to. feature: home placement.
STORIES = [
    {"slug": "strike-urbana", "title": "Strike Urbana", "short": "Strike Urbana",
     "kicker": "ECE 385 final project · Showcase",
     "hook": "Wii-style bowling built entirely in FPGA hardware: swing a Nunchuk, and a true-scale physics engine, a pseudo-3D renderer with no frame buffer, and a CPU opponent that plans its throws with physics dry runs take it from there.",
     "org": "ECE 385 · Digital Systems Lab", "when": "Fall 2026", "team": "2 people", "role": "Architecture, RTL, verification, tools",
     "img": "media/su3-impact.jpg", "size": (1054, 594), "alt": "Strike Urbana pin camera: the ball reaching the pin deck",
     "cat": ["hw", "embedded", "ai"], "tags": ["SystemVerilog", "Vivado", "Fixed-point physics", "Pseudo-3D rendering", "I²C", "Python golden model", "MicroBlaze"],
     "metric": "8 hardware revisions · 240 Hz physics · 86% of the FPGA"},
    {"slug": "lora-radio", "title": "Driver radio over LoRa", "short": "LoRa voice radio",
     "kicker": "Illini EV Concept · Embedded",
     "hook": "Getting a driver's voice from a racecar to the pit wall on a radio link built for sensor pings: MEMS microphone, PDM-to-PCM, Codec2 under 5 kbps, and LoRa on STM32.",
     "org": "Illini EV Concept", "when": "Jan 2026 – present", "team": "Embedded subteam", "role": "Embedded Software Engineer",
     "img": "media/ev-breadboard.jpg", "size": (1100, 1467), "fill": True, "alt": "Bench with a multimeter, breadboard and three STM32 Nucleo boards wired together",
     "cat": ["embedded", "hw", "robotics"], "tags": ["STM32F446RE", "STM32WL55", "Codec2", "LoRa", "CMake", "HAL", "CAN"],
     "metric": "< 5 kbps voice · 245-byte LoRa payloads"},
    {"slug": "autonomy-stack", "title": "Autonomous driving stack", "short": "YOLOv8 autonomy stack",
     "kicker": "Illini EV Concept · Autonomous",
     "hook": "Teaching a car to see and plan: YOLOv8 over camera and LiDAR in ROS 2, models trained from scratch in PyTorch, and A* paths checked for collisions in Gazebo.",
     "org": "Illini EV Concept", "when": "Jan – Dec 2025", "team": "Autonomous subteam", "role": "Autonomous Team Member",
     "img": "media/f1t-slam-mapping.jpg", "size": (1240, 700), "fill": True, "alt": "Laptop running a ROS 2 mapping session: Foxglove 3D panel building a track map next to the car camera feed",
     "cat": ["ai", "robotics"], "tags": ["ROS 2", "YOLOv8", "PyTorch", "OpenCV", "LiDAR", "A*", "Gazebo"],
     "flow": ["Camera + LiDAR", "YOLOv8 node", "Obstacle map", "A* planner", "Gazebo check"],
     "metric": "mAP ≈ 0.70 · IoU > 0.65"},
    {"slug": "f1tenth", "title": "F1TENTH autonomous racing", "short": "F1TENTH racing",
     "kicker": "SIGRobotics @ UIUC",
     "hook": "1/10-scale autonomous racing: from the intro labs (wall following, Follow-the-Gap, time-to-collision braking) to mapping, localization and racelines in the AutoDRIVE simulator and on a real track.",
     "org": "SIGRobotics @ UIUC", "when": "Jan 2026 – present", "team": "F1TENTH team", "role": "Robotics Engineer",
     "img": "media/f1t-autodrive-poster.jpg", "size": (960, 596), "fill": True, "alt": "RoboRacer car in the AutoDRIVE simulator",
     "cat": ["robotics", "ai", "embedded"], "tags": ["ROS 2", "AutoDRIVE", "PID", "Follow-the-Gap", "iTTC", "MCL", "Pure Pursuit"],
     "metric": "14.22 s best lap at 5.69 m/s (team, sim)"},
    {"slug": "beaconmedaes", "title": "Validating medical alarm firmware", "short": "BeaconMedaes",
     "kicker": "Internship · BeaconMedaes (Atlas Copco)",
     "hook": "A summer making sure alarm boards for medical gas systems behave exactly as specified, from Modbus registers on STM32 hardware to the CI pipeline of a production web app.",
     "org": "BeaconMedaes · Atlas Copco Group", "when": "Jun – Aug 2026", "team": "Software quality", "role": "Software Quality Intern",
     "img": "media/bm-intern-team.jpg", "size": (1600, 900), "fill": True, "alt": "BeaconMedaes and Atlas Copco summer 2026 intern class outside the Rock Hill office",
     "cat": ["embedded", "hw", "swe"], "tags": ["Python", "Modbus RTU", "STM32", "Playwright", "Gherkin BDD", "Azure DevOps"],
     "flow": ["Test procedure", "Python Modbus script", "STM32 alarm PCB", "Timestamped log", "Triage"],
     "metric": "67% → 90% CI pass rate · 20.1% faster runs"},
    {"slug": "cs124h", "title": "Running CS 124 Honors", "short": "CS 124 Honors",
     "kicker": "Siebel School · CS 124 Honors",
     "hook": "From managing one six-person app team to co-leading Illinois' largest student-run CS course: 200+ students, 20+ project managers, and the Next.js platform the course runs on.",
     "org": "Siebel School of Computing", "when": "Aug 2025 – Aug 2026", "team": "Course staff", "role": "Project Manager → Web Lead → Course Lead",
     "img": "media/cs124-home.jpg", "size": (1200, 750), "fill": True, "alt": "CS124 Honors platform home page",
     "cat": ["swe", "ai"], "tags": ["Next.js", "React", "Supabase", "Google OAuth", "RBAC", "Java / Android", "Python"],
     "metric": "200+ students · 150+ checked in across 20+ events"},
    {"slug": "inventory", "title": "AI inventory automation", "short": "Inventory research",
     "kicker": "Undergraduate research · Best Presentation",
     "hook": "A low-cost supply chain monitor: Python analytics that turned 3,204 inventory records into 3,084 actionable alerts, and Arduino shelf sensors that judge stock levels at the edge without the cloud.",
     "org": "URSA · Grainger College of Engineering", "when": "Aug – Dec 2025", "team": "4 students + mentor", "role": "Undergraduate Researcher",
     "img": "media/ursa-team.jpg", "size": (800, 600), "fill": True, "alt": "The URSA team standing beside their research poster at the symposium",
     "cat": ["ai", "embedded", "swe", "hw"], "tags": ["Python", "Arduino", "Load cells", "Ultrasonic", "Node-RED", "SQL"],
     "flow": ["Load cell + ultrasonic", "Arduino edge", "Python analytics", "KPI alerts", "Node-RED reorder"],
     "metric": "Best Presentation · top 28 of 506 applicants"},
    {"slug": "hackillinois", "title": "Autonomous leveling rover", "short": "HackIllinois rover",
     "kicker": "HackIllinois 2026 · John Deere track",
     "hook": "36 hours to build a rover that looks at terrain and levels it: a Raspberry Pi brain, an ESP32-CAM eye, Arduino motor control, and a 3D-printed loader bucket.",
     "org": "HackIllinois 2026", "when": "Feb 2026", "team": "Hackathon team", "role": "Hardware + firmware",
     "img": "media/hack-rover.jpg", "size": (1400, 1049), "fill": True, "alt": "GalaxyRVR rover mid-build with wiring and blue underglow",
     "cat": ["robotics", "embedded"], "tags": ["Raspberry Pi", "ESP32-CAM", "Arduino UNO", "C", "Computer vision", "3D printing"],
     "flow": ["ESP32-CAM", "Raspberry Pi vision", "Serial / GPIO", "Arduino motors", "Loader bucket"],
     "metric": "Built in 36 hours · manual override fallback"},
    {"slug": "ece385", "title": "Learning digital design, gate by gate", "short": "ECE 385 labs",
     "kicker": "Coursework · ECE 385",
     "hook": "The semester that led to Strike Urbana: a TTL processor on a breadboard, three adders raced on timing, a multi-cycle CPU, and a custom AXI4-Lite HDMI peripheral.",
     "org": "Digital Systems Laboratory", "when": "Fall 2026", "team": "Lab partner", "role": "Student",
     "img": "media/ece385-ttl-board.jpg", "size": (320, 330), "fill": True, "alt": "Breadboarded TTL logic processor with hand-labelled chips",
     "cat": ["hw"], "tags": ["SystemVerilog", "TTL logic", "LC-3 CPU", "Timing analysis", "AXI4-Lite", "BRAM"],
     "metric": "7.121 → 4.611 ns critical path"},
    {"slug": "ece364", "title": "Teaching machines to see", "short": "ECE 364 vision",
     "kicker": "Coursework · ECE 364",
     "hook": "Image classification in PyTorch from the inside: why CNNs survive a shifted image when MLPs collapse, what a ResNet's first layer learns, and how a 5% pixel change fools a 92%-confident model.",
     "org": "Programming Methods for ML", "when": "Fall 2026", "team": "Individual", "role": "Student",
     "img": "media/ece364-filters-card.png", "size": (660, 300), "fill": True, "alt": "First-layer convolution filters of a pretrained ResNet-18",
     "cat": ["ai"], "tags": ["Python", "PyTorch", "Optimization", "Segmentation", "Transformers"],
     "metric": "4 visual studies"},
]
SHOWCASE = "strike-urbana"
FEATURED = ["lora-radio", "autonomy-stack"]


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

# --------------------------------------------------------------- resume data
# Each bullet: (text, {role: priority}) — higher priority shows first; absent role = hidden.
RESUME = {
    "education": {"school": "University of Illinois Urbana-Champaign", "where": "Urbana-Champaign, IL",
                  "degree": "B.S. Electrical Engineering, Minor in Computer Science", "when": "Aug 2024 – May 2028",
                  "courses": {"hw": "Digital Systems Laboratory, Computer Systems Programming, Analog Signal Processing, Computing and Electronics, Data Structures & Algorithms",
                              "embedded": "Digital Systems Laboratory, Computer Systems Programming, Analog Signal Processing, Computing and Electronics",
                              "ai": "Programming Methods for ML, Data Structures & Algorithms, Digital Systems Laboratory, Analog Signal Processing",
                              "robotics": "Programming Methods for ML, Digital Systems Laboratory, Analog Signal Processing, Data Structures & Algorithms",
                              "swe": "Data Structures & Algorithms, Computer Systems Programming, Programming Methods for ML"}},
    "experience": [
        {"org": "BeaconMedaes (Atlas Copco Group)", "where": "Rock Hill, SC", "title": "Software Quality Intern", "when": "Jun 2026 – Aug 2026",
         "roles": {"hw": 9, "embedded": 10, "ai": 5, "robotics": 5, "swe": 9},
         "bullets": [
             ("Validated <b>STM32 microcontroller alarm PCBs</b> with <b>30+ Python Modbus scripts</b>, expanding embedded test coverage for critical I/O, sensor, relay and secure-register flows", {"hw": 10, "embedded": 10, "robotics": 6, "ai": 5, "swe": 6}),
             ("Authored <b>20+ hardware test procedures</b> for PCB/microcontroller qualification, improving repeatability and cutting execution overhead by about <b>30%</b>", {"hw": 9, "embedded": 8}),
             ("Built <b>timestamped test logging</b> producing traceable run artifacts per cycle, enabling <b>25% faster defect triage</b>", {"hw": 7, "embedded": 7, "swe": 7, "ai": 4}),
             ("Automated regression with <b>Python, Playwright and Gherkin BDD</b>; raised <b>Azure DevOps CI/CD</b> from <b>67% to 90%</b> green builds and cut runtime <b>20.1%</b>", {"swe": 10, "ai": 6, "hw": 5, "embedded": 5}),
         ]},
        {"org": "Illini EV Concept", "where": "Champaign, IL", "title": "Embedded Software Engineer", "when": "Jan 2026 – Present",
         "roles": {"hw": 8, "embedded": 10, "ai": 4, "robotics": 7, "swe": 3},
         "bullets": [
             ("Cross-compiled the <b>Codec2</b> speech codec into <b>STM32F446RE</b> firmware with <b>CMake</b>, compressing MEMS microphone audio to <b>under 5 kbps</b> for driver-to-pit LoRa radio", {"embedded": 10, "hw": 9, "robotics": 7, "ai": 3}),
             ("Built a <b>PDM-to-PCM audio pipeline</b> with STM32 HAL and an <b>MP34DT06J</b> MEMS mic; validated capture, Codec2 encode/decode and playback on hardware", {"embedded": 9, "hw": 8}),
             ("Brought up <b>LoRa firmware on STM32WL55</b> with ping-pong payload tests (up to 245-byte packets), tuning <b>spreading factor</b> for range vs. throughput", {"embedded": 8, "hw": 7, "robotics": 6}),
         ]},
        {"org": "SIGRobotics @ UIUC", "where": "Champaign, IL", "title": "Robotics Engineer (F1TENTH)", "when": "Jan 2026 – Present",
         "roles": {"robotics": 10, "ai": 6, "embedded": 5, "hw": 3},
         "bullets": [
             ("Built an autonomous navigation and safety stack in <b>ROS 2</b>: <b>PID wall following</b>, reactive <b>Follow-the-Gap</b> avoidance and LaserScan-driven <b>iTTC emergency braking</b>", {"robotics": 10, "embedded": 6, "ai": 5, "hw": 3}),
             ("Set up the <b>AutoDRIVE</b> simulator and team racing stack; compared <b>Cartographer vs. MCL</b> localization and <b>pure pursuit</b> control toward a <b>14.22 s</b> lap at 5.69 m/s", {"robotics": 9, "ai": 6}),
         ]},
        {"org": "CS 124 Honors, Siebel School of Computing", "where": "Champaign, IL", "title": "Course Lead · Web Developer Team Lead · Project Manager", "when": "Aug 2025 – Aug 2026",
         "roles": {"swe": 10, "ai": 6, "robotics": 2, "embedded": 2, "hw": 2},
         "bullets": [
             ("Co-led Illinois' largest undergraduate-run CS course (<b>200+ students</b>), managing <b>20+ project managers and developers</b> with sprint planning and Git workflows", {"swe": 10, "ai": 6, "hw": 4, "embedded": 4, "robotics": 4}),
             ("Led a production <b>Next.js / React</b> course platform and a <b>Supabase (PostgreSQL)</b> QR check-in system with <b>Google OAuth</b> and role-based admin dashboards", {"swe": 9, "ai": 4}),
             ("Automated attendance-to-points for <b>150+ students across 20+ events</b>; ran <b>5+ workshops</b> on LLM systems, AI agents and full-stack architecture", {"swe": 8, "ai": 8}),
             ("Led a 6-person team shipping an <b>Android (Java)</b> nutrition app; built the <b>Python</b> scraper and REST sync keeping <b>100+ menu items</b> current weekly", {"swe": 7, "ai": 3}),
         ]},
        {"org": "Illini EV Concept", "where": "Champaign, IL", "title": "Autonomous Team Member", "when": "Jan 2025 – Dec 2025",
         "roles": {"ai": 10, "robotics": 9, "swe": 4, "embedded": 3, "hw": 2},
         "bullets": [
             ("Built a <b>YOLOv8</b> perception pipeline in <b>ROS 2</b> over camera and LiDAR; trained and evaluated models in <b>PyTorch / OpenCV</b> to <b>IoU > 0.65</b> and <b>mAP ≈ 0.70</b>", {"ai": 10, "robotics": 10, "swe": 4, "embedded": 3, "hw": 2}),
             ("Wrote <b>Python validation scripts</b> verifying <b>A*</b> path planning across simulated environments, documenting collision-free trajectories", {"robotics": 8, "ai": 7, "swe": 5}),
         ]},
    ],
    "projects": [
        {"name": "Strike Urbana: FPGA Motion-Controlled Bowling", "stack": "SystemVerilog, Vivado, Python, I²C", "when": "Fall 2026",
         "roles": {"hw": 10, "embedded": 8, "ai": 7, "robotics": 5, "swe": 3},
         "bullets": [
             ("Built a motion-controlled bowling game on an <b>AMD Spartan-7</b> FPGA: <b>I²C</b> Wii Nunchuk swing detection, a true-scale <b>240 Hz fixed-point physics engine</b> and a <b>pseudo-3D HDMI renderer</b> with no frame buffer", {"hw": 10, "embedded": 8, "robotics": 5, "ai": 4}),
             ("Verified the physics RTL <b>bit-exact</b> against a <b>Python golden model</b>; tuned it so pocket hits strike <b>97%</b> while head-on hits leave realistic splits", {"hw": 9, "ai": 8, "embedded": 6, "swe": 5, "robotics": 5}),
             ("Closed timing (<b>+1.25 ns WNS</b>) at <b>86% LUT</b> utilization over 8 revisions; CPU opponent picks throws via headless physics dry runs and adapts its line", {"hw": 8, "ai": 7, "robotics": 6, "embedded": 5}),
             ("Streamed 200 Hz motion telemetry over UART into a capture tool that labels swings for a future classifier", {"ai": 6, "embedded": 7, "swe": 4}),
         ]},
        {"name": "John Deere Track, HackIllinois 2026", "stack": "Raspberry Pi, ESP32-CAM, Arduino, C", "when": "Feb 2026",
         "roles": {"robotics": 9, "embedded": 8, "ai": 5, "hw": 5},
         "bullets": [
             ("Used a <b>Raspberry Pi</b> as onboard compute with an <b>ESP32-CAM</b> over serial/GPIO for real-time terrain analysis", {"robotics": 9, "embedded": 8, "ai": 6, "hw": 5}),
             ("Wrote <b>Arduino UNO</b> firmware in C for motor control and sensing; built a rover with a 3D-printed loader bucket and autonomous leveling in <b>36 hours</b>", {"robotics": 8, "embedded": 9, "hw": 5}),
         ]},
        {"name": "AI Inventory Automation (URSA, Best Presentation Award)", "stack": "Python, Arduino, Node-RED, SQL", "when": "Aug – Dec 2025",
         "roles": {"ai": 8, "embedded": 7, "swe": 7, "hw": 5, "robotics": 3},
         "bullets": [
             ("Processed <b>3,204</b> John Deere inventory records into <b>3,084 KPI alerts</b> (96.3% coverage) flagging stockout risk, demand mismatch and zone imbalance", {"ai": 9, "swe": 8, "embedded": 4}),
             ("Built Arduino shelf sensing with load cells and ultrasonic sensors; calibration and signal conditioning cut sensor variance <b>10–15%</b>", {"embedded": 9, "hw": 8, "ai": 5}),
             ("Connected forecasts and reorder points to a <b>Node-RED</b> workflow, cutting replenishment decision time about <b>40%</b>", {"swe": 7, "ai": 6, "embedded": 5}),
         ]},
    ],
    "skills": {
        "hw": [("Hardware", "SystemVerilog, Verilog, Vivado, MicroBlaze, AXI4-Lite, HDMI/VGA timing, BRAM, timing analysis"),
               ("Validation", "Python, Modbus RTU, HIL testing, test procedures, defect triage"),
               ("Embedded", "Embedded C, STM32 (F4/G4/WL), Arduino, I²C, SPI, UART, CAN"),
               ("Tools", "Git, Azure DevOps, Docker, ROS 2")],
        "embedded": [("Embedded", "Embedded C, STM32 (F4/G4/WL), STM32 HAL, CMake, Nucleo, Arduino, Raspberry Pi, ESP32"),
                     ("Interfaces", "I²C, SPI, UART, CAN, LoRa (SX126x), Modbus RTU, PDM audio"),
                     ("Validation", "Python test frameworks, HIL testing, test procedures, defect triage"),
                     ("Also", "SystemVerilog, Vivado, ROS 2, Git, Azure DevOps")],
        "ai": [("ML / CV", "PyTorch, YOLOv8, OpenCV, model evaluation (IoU, mAP), dataset capture and labeling"),
               ("Data", "Python, pandas, SQL, Node-RED"),
               ("Systems", "ROS 2, Docker, Git, Azure DevOps CI/CD, Next.js"),
               ("Hardware", "STM32, FPGA (SystemVerilog), sensors and telemetry")],
        "robotics": [("Robotics", "ROS 2, Gazebo, RViz, AutoDRIVE, PID control, Follow-the-Gap, iTTC, A*, pure pursuit, MCL"),
                     ("Perception", "YOLOv8, PyTorch, OpenCV, LiDAR, ESP32-CAM"),
                     ("Embedded", "Embedded C, STM32, Arduino, Raspberry Pi, I²C, SPI, UART, CAN"),
                     ("Tools", "Python, Docker, Git")],
        "swe": [("Web", "Next.js, React, JavaScript, Supabase (PostgreSQL), Google OAuth, RBAC"),
                ("Languages", "Python, Java, C, SQL, JavaScript"),
                ("Quality", "Playwright, Gherkin BDD, Allure, Qase, Azure DevOps CI/CD"),
                ("Also", "Docker, Git, ROS 2, PyTorch")],
    },
}
