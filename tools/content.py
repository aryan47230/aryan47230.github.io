"""All site copy and project data. Facts only: see DESIGN.md "Content rules"."""
import json

META_DESC = ("Aryan studies Electrical Engineering at UIUC and builds FPGA systems in SystemVerilog: "
             "a multi-cycle CPU, AXI4-Lite peripherals, HDMI video pipelines and timing-driven datapaths.")

TYPED = json.dumps([
    "FPGA & digital design engineer",
    "SystemVerilog RTL designer",
    "AXI4-Lite IP integrator",
    "timing-report reader",
    "hardware bring-up on the bench",
])

HOME_LEDE = ("I build hardware that has to agree with software: processor datapaths, memory-mapped AXI "
             "peripherals and HDMI video pipelines on AMD FPGAs. Electrical Engineering at UIUC, CS minor.")
SEEKING = "Looking for FPGA / RTL / hardware-validation internships for 2027"

# label, number, unit, caption, link
STATS = [
    ("Critical path", "4.611", "ns", "16-bit carry-lookahead adder, 35% faster than ripple carry", "adders.html"),
    ("Pixel clock", "25", "MHz", "640×480 HDMI raster from my MicroBlaze video system", "fpga-video.html"),
    ("Text grid", "80", "× 30", "characters rendered by my AXI4-Lite HDMI text controller", "fpga-video.html"),
    ("FPGA builds", "5", "designs", "built in Vivado, from RTL through simulation to implementation", "hardware.html"),
]

ABOUT_LEAD = ("I'm an Electrical Engineering student at the University of Illinois Urbana-Champaign who likes "
              "the point where a design leaves simulation and has to work on real hardware.")
ABOUT_BODY = """<p>Most of my recent work comes from ECE 385, the Digital Systems Laboratory. I started with a 4-bit logic processor wired from discrete TTL chips on a breadboard and rebuilt it as 8-bit SystemVerilog. From there I implemented a multi-cycle LC-3 CPU, compared three 16-bit adder architectures using Vivado timing reports, and integrated a MicroBlaze soft processor with a custom AXI4-Lite HDMI text controller.</p>
<p>The loop I enjoy is: write the RTL, prove it in simulation, read the timing and utilization reports, flash the board, then check that the screen matches what the waveform promised.</p>"""
ABOUT_MORE = """<p>Before FPGAs took over, I worked on the software and robotics side: perception and path planning in ROS 2 for the Illini EVConcept autonomous team, shelf-sensing telemetry on an Arduino for undergraduate research, and a data pipeline for an Android nutrition app I led as project manager. That background is why I care about how hardware is consumed by software, and why register maps and data interfaces get as much attention as the datapath.</p>"""

WORKING_TOWARD = [
    "Translating algorithm and fixed-point models into pipelined RTL",
    "Integrating vendor IP (memory controllers, high-speed interfaces) into top-level designs",
    "Static timing analysis and closing timing on real builds",
    "Video and camera data paths, from pixel clock to frame buffer",
    "Scripting build and simulation flows with Python and TCL",
]

FACTS = [
    ("Degree", "B.S. Electrical Engineering<br>Computer Science minor"),
    ("School", "University of Illinois Urbana-Champaign"),
    ("Graduation", "Expected May 2028"),
    ("Focus", "FPGA design, RTL, SoC integration, timing"),
    ("Tools", "Vivado, Vivado Simulator, SystemVerilog, C, Python"),
    ("Board", "RealDigital Urbana (AMD Spartan-7)"),
    ("Based in", "Champaign, Illinois"),
]

ALSO = ["Python", "C", "ROS 2", "Gazebo / RViz", "Arduino", "Node-RED", "REST / JSON", "pandas / scikit-learn", "Android"]

CONTACT_TEXT = ("I'm looking for FPGA, RTL and hardware-validation internships for 2027. "
                "LinkedIn is the fastest way to reach me, and my code lives on GitHub.")

# Skills matrix: columns are FPGA projects
MATRIX_COLS = [
    ("HDMI text ctrl", "Labs 6–7", "fpga-video"),
    ("Strike Urbana", "Final project", "strike-7"),
    ("SLC-3.2 CPU", "Lab 5", "slc3"),
    ("Adders", "Timing study", "adders"),
    ("Logic proc.", "TTL → RTL", "logic-processor"),
]
MATRIX = [
    ("RTL design", [
        ("SystemVerilog", [1, 1, 1, 1, 1]),
        ("Control FSMs", [0, 1, 1, 0, 1]),
        ("Datapath design", [1, 0, 1, 1, 1]),
        ("Block RAM / memory", [1, 0, 1, 0, 0]),
    ]),
    ("Integration", [
        ("AXI4-Lite registers", [1, 1, 0, 0, 0]),
        ("MicroBlaze + C", [1, 1, 0, 0, 0]),
        ("Vendor IP (clocking, HDMI TX)", [1, 1, 0, 0, 0]),
        ("HDMI / VGA timing", [1, 1, 0, 0, 0]),
        ("I²C", [0, 1, 0, 0, 0]),
    ]),
    ("Verification & timing", [
        ("Simulation testbenches", [1, 0, 1, 1, 1]),
        ("Waveform debugging", [1, 0, 1, 1, 1]),
        ("Critical-path analysis", [0, 0, 0, 1, 0]),
        ("Utilization reports", [0, 0, 0, 1, 0]),
        ("Board bring-up", [1, 1, 1, 0, 1]),
    ]),
]

EXPERIENCE = [
    {"when": "Fall 2026", "role": "Digital Systems Laboratory", "org": "ECE 385 · University of Illinois",
     "bullets": ["Designed and simulated SystemVerilog datapaths and FSMs, then brought them up on the Urbana FPGA board",
                 "Packaged a custom AXI4-Lite HDMI text controller for a MicroBlaze system",
                 "Compared adder architectures using Vivado post-implementation timing"],
     "link": ("hardware.html", "FPGA projects")},
    {"when": "Sep – Dec 2025", "role": "Undergraduate Researcher", "org": "University of Illinois",
     "bullets": ["Built shelf-level telemetry with load cells and ultrasonic sensors on an Arduino over I²C and UART",
                 "Wrote Python analytics for stockout risk and connected reorder logic to Node-RED"],
     "link": ("inventory.html", "Case study")},
    {"when": "Autonomous team", "role": "Autonomous Team Member", "org": "Illini EVConcept",
     "bullets": ["Integrated lane and YOLOv8 object detection with ROS 2",
                 "Connected perception outputs to A* planning and checked behavior in Gazebo and RViz"],
     "link": ("evconcept.html", "Case study")},
    {"when": "CS 124 Honors", "role": "Project Manager", "org": "NutriIllini · six-person team",
     "bullets": ["Led a six-student team building an Android nutrition app for four UIUC dining halls",
                 "Built the Python menu pipeline that kept 100+ items current each week"],
     "link": ("nutriillini.html", "Case study")},
]

COURSES = [
    ("ECE 385", "Digital Systems Laboratory"),
    ("ECE 364", "Programming Methods for Machine Learning"),
    ("", "Signal Processing"),
    ("", "Computer Systems"),
    ("", "Data Structures"),
]

SOON = []

# ------------------------------------------------------------------ projects
PROJECTS = [
    {"slug": "fpga-video", "short": "HDMI text controller", "cat": "fpga",
     "title": "AXI4-Lite HDMI text controller",
     "eyebrow": "ECE 385 · Labs 6–7 · Featured",
     "summary": "A MicroBlaze video system extended with a custom AXI4-Lite peripheral that renders an 80×30 colour text display over HDMI, with video memory in dual-port block RAM.",
     "img": "video-pipeline.png", "size": (900, 408), "alt": "Text controller datapath: AXI, dual-port BRAM, glyph lookup and HDMI output",
     "tags": ["AXI4-Lite", "MicroBlaze", "Dual-port BRAM", "HDMI", "SystemVerilog", "Vivado"],
     "metric": "640×480 @ 25 MHz · 80×30 characters · 16-colour palette",
     "meta": [("Course", "ECE 385"), ("Term", "Fall 2026"), ("Team", "2 people"), ("Board", "Urbana · Spartan-7")]},
    {"slug": "strike-7", "short": "Strike Urbana", "cat": "fpga",
     "title": "Strike Urbana",
     "eyebrow": "ECE 385 · Final project · Team",
     "summary": "An FPGA bowling game: Wii Nunchuk motion over I²C in, HDMI graphics out, with scoring in C on MicroBlaze talking to the RTL through AXI4-Lite registers.",
     "img": "strike-urbana-screen.jpg", "size": (1284, 824), "fill": True, "alt": "Strike Urbana game mode menu and bowling lane on a monitor",
     "tags": ["SystemVerilog", "AXI4-Lite", "I²C", "MicroBlaze", "HDMI", "Vivado"],
     "metric": "Demo video · bench photos · HW/SW split",
     "meta": [("Course", "ECE 385"), ("Term", "Fall 2026"), ("My part", "AXI, I²C, Vivado"), ("Board", "Urbana · Spartan-7")]},
    {"slug": "slc3", "short": "SLC-3.2 CPU", "cat": "fpga",
     "title": "SLC-3.2 processor",
     "eyebrow": "ECE 385 · Lab 5",
     "summary": "A multi-cycle LC-3 subset in SystemVerilog: shared 16-bit datapath, register file, ALU and the fetch–decode–execute control FSM, verified by running real programs in simulation.",
     "img": "lc3-datapath.png", "size": (1233, 1307), "alt": "SLC-3.2 CPU datapath and control unit",
     "tags": ["SystemVerilog", "FSM control", "16-bit datapath", "Simulation"],
     "metric": "8 registers · shared 16-bit bus · memory-mapped I/O",
     "meta": [("Course", "ECE 385"), ("Term", "Fall 2026"), ("Type", "Lab 5"), ("Board", "Urbana · Spartan-7")]},
    {"slug": "adders", "short": "Adder tradeoffs", "cat": "fpga",
     "title": "16-bit adder tradeoffs",
     "eyebrow": "ECE 385 · Timing study",
     "summary": "Ripple-carry, carry-select and carry-lookahead adders implemented separately and compared with Vivado post-implementation timing and utilization.",
     "img": "adder.png", "size": (866, 502), "alt": "Hierarchical carry-lookahead adder architecture",
     "tags": ["SystemVerilog", "STA", "Critical path", "Vivado"],
     "metric": "7.121 → 4.611 ns for +23 LUTs",
     "meta": [("Course", "ECE 385"), ("Term", "Fall 2026"), ("Result", "−35% delay"), ("Tool", "Vivado")]},
    {"slug": "logic-processor", "short": "Logic processor", "cat": "fpga",
     "title": "Bit-serial logic processor",
     "eyebrow": "ECE 385 · TTL to RTL",
     "summary": "One reusable compute stage applied bit by bit, built first from discrete TTL logic on a breadboard and then rebuilt as an 8-bit SystemVerilog design.",
     "img": "logic.png", "size": (1476, 1085), "alt": "Register, computation, routing and control blocks",
     "tags": ["TTL logic", "SystemVerilog", "Shift registers", "Control FSM"],
     "meta": [("Course", "ECE 385"), ("Term", "Fall 2026"), ("Width", "4 → 8 bits"), ("Built on", "Breadboard, FPGA")]},
    {"slug": "ml-labs", "short": "ML lab notebook", "cat": "ml",
     "title": "Machine learning lab notebook",
     "eyebrow": "ECE 364 · Fall 2026",
     "summary": "Four visual studies from Programming Methods for Machine Learning: optimization, regression, segmentation and sequence models.",
     "img": "vision.png", "size": (1132, 895), "alt": "Segmentation predictions on sample scenes",
     "tags": ["Python", "Optimization", "Segmentation", "Positional encoding"],
     "meta": [("Course", "ECE 364"), ("Term", "Fall 2026"), ("Labs", "L4 – L20"), ("Lang", "Python")]},
    {"slug": "exoplanets", "short": "Earth similarity", "cat": "ml",
     "title": "Estimating Earth similarity",
     "eyebrow": "Applied machine learning",
     "summary": "A neural regression model that estimates the Earth Similarity Index of 1,000+ exoplanets from planetary and stellar features.",
     "flow": ["PHL dataset", "Impute + scale", "Neural regression", "ESI"],
     "tags": ["Python", "pandas", "scikit-learn", "Neural regression"],
     "metric": "R² = 0.9506 (project records)",
     "meta": [("Type", "Personal project"), ("Data", "1,000+ planets"), ("Model", "MLP regressor"), ("Lang", "Python")]},
    {"slug": "evconcept", "short": "Perception & planning", "cat": "embedded",
     "title": "Perception and path planning",
     "eyebrow": "Robotics · Illini EVConcept",
     "summary": "A simulated perception-to-planning pipeline for an autonomous vehicle: lane and YOLOv8 detection in ROS 2 feeding A* planning, checked in Gazebo and RViz.",
     "flow": ["Camera + LiDAR", "Perception", "A* planning", "Gazebo / RViz"],
     "tags": ["ROS 2", "YOLOv8", "A*", "Gazebo"],
     "meta": [("Team", "Illini EVConcept"), ("Role", "Autonomy member"), ("Stack", "ROS 2"), ("Sim", "Gazebo, RViz")]},
    {"slug": "inventory", "short": "Shelf sensing", "cat": "embedded",
     "title": "Shelf sensing and inventory alerts",
     "eyebrow": "Embedded · Undergraduate research",
     "summary": "Load cells and ultrasonic sensors on an Arduino streamed shelf telemetry over I²C and UART into Python analytics and a Node-RED reorder workflow.",
     "flow": ["Load + range sensors", "Arduino", "Python analytics", "Node-RED"],
     "tags": ["Arduino", "I²C", "UART", "Python", "Node-RED"],
     "meta": [("Role", "Undergrad researcher"), ("When", "Sep – Dec 2025"), ("MCU", "Arduino"), ("Buses", "I²C, UART")]},
    {"slug": "nutriillini", "short": "NutriIllini", "cat": "sw",
     "title": "NutriIllini",
     "eyebrow": "Software · CS 124 Honors",
     "summary": "An Android nutrition app for four UIUC dining halls. I led the six-person team and built the Python pipeline that keeps menus current.",
     "flow": ["Dining menus", "Python extraction", "JSON / REST", "Android app"],
     "tags": ["Python", "REST", "JSON", "Android"],
     "metric": "100+ menu items refreshed weekly",
     "meta": [("Course", "CS 124 Honors"), ("Role", "Project manager"), ("Team", "6 students"), ("Halls", "4")]},
    {"slug": "game-of-life", "short": "Game of Life", "cat": "sw",
     "title": "Conway's Game of Life",
     "eyebrow": "Software · C",
     "summary": "A grid simulation in C that advances every cell from the same snapshot of the previous generation, with stability detection.",
     "flow": ["Flat C array", "Neighbour count", "Snapshot update", "Stability check"],
     "tags": ["C", "Arrays", "Simulation"],
     "meta": [("Language", "C"), ("Type", "Course project"), ("Tests", "All passed"), ("Focus", "Memory layout")]},
]


def fig(src, w, h, alt, cap, anim="up"):
    return (f'<figure data-a="{anim}"><a class="fig" href="{src}"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


def flow(steps):
    return '<ol class="flow" data-a="up">' + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def checks(items):
    return '<ol class="checks">' + "".join(
        f'<li data-a="up"><span class="n">{i + 1:02d}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate(items)) + "</ol>"


CASES = {}

CASES["fpga-video"] = f"""
<section id="overview" data-toc="Overview">
<span class="sn">01 · Overview</span><h2>From a bouncing ball to a text display</h2>
<p data-a="up">Labs 6 and 7 built one video system in two steps. First a MicroBlaze soft processor drove a ball around a 640×480 HDMI screen from keyboard input. Then my lab partner and I replaced the ball renderer with our own memory-mapped text controller, packaged as an AXI4-Lite peripheral.</p>
{fig("video-pipeline.png", 900, 408, "Colour HDMI text pipeline showing AXI, dual-port block RAM, glyph lookup and video output", "Colour text-controller datapath from the Lab 7 team report.")}
</section>
<section id="lab6" data-toc="Lab 6 · Keyboard to HDMI">
<span class="sn">02 · Lab 6.2</span><h2>Keyboard input to HDMI</h2>
<p data-a="up">MicroBlaze software passed keyboard input to the ball logic through a GPIO-style keycode interface. The design fed pixel coordinates into the renderer and reused the course-provided clocking, VGA timing, and RealDigital VGA-to-HDMI transmitter IP.</p>
{flow(["USB keyboard", "MicroBlaze C", "GPIO keycode", "Ball + VGA timing", "HDMI TX IP"])}
</section>
<section id="lab7" data-toc="Lab 7 · Custom AXI IP">
<span class="sn">03 · Lab 7</span><h2>Package a custom AXI4-Lite peripheral</h2>
<p data-a="up">We replaced the ball renderer with an 80-column by 30-row text controller. MicroBlaze software accessed video memory, colour settings and status registers over AXI4-Lite.</p>
<div class="callout" data-a="up"><p><b>Design decision:</b> the second iteration moved video memory into <b>dual-port block RAM</b>. One port serves the AXI bus, the other serves the renderer, so software writes never stall the pixel pipeline. A 16-entry palette added colour.</p></div>
{fig("video-microblaze.png", 1702, 787, "Vivado block design connecting MicroBlaze and its AXI peripherals", "MicroBlaze system integration from the Lab 7 team report.")}
<table class="data" data-a="up"><thead><tr><th>Clock / timing</th><th>Value</th><th>Source</th></tr></thead><tbody>
<tr><td>Raster</td><td>640 × 480</td><td>VGA timing</td></tr><tr><td>Pixel clock</td><td>25 MHz</td><td>Clocking IP</td></tr>
<tr><td>Serializer clock</td><td>125 MHz</td><td>HDMI transmitter IP</td></tr><tr class="best"><td>Text grid</td><td>80 × 30 chars, 16 colours</td><td>Our RTL</td></tr></tbody></table>
<p data-a="up">The custom work was the memory-mapped text controller and rendering logic; clocking and the HDMI transmitter were supplied IP integrated in Vivado.</p>
</section>
<section id="verify" data-toc="Verification">
<span class="sn">04 · Verification</span><h2>Verify the bus, then the pixels</h2>
{checks([("AXI write / read-back in simulation", "Wrote registers and video memory from a testbench and read them back over AXI4-Lite."), ("Frame bitmap", "Generated a frame bitmap from simulation to inspect the rendered characters before touching hardware."), ("On the board", "Ran the colour screensaver demo on the Urbana board over HDMI.")])}
{fig("video-waveform.png", 2048, 1149, "Simulation waveform showing an AXI write and read-back", "Week 1 AXI write and read-back from the Lab 7 team report.")}
</section>
"""
CASES["fpga-video"] = CASES["fpga-video"].replace('<ol class="flow" data-a="up">', '<ol class="flow" data-a="up" style="grid-template-columns:repeat(5,minmax(0,1fr))">')

CASES["strike-7"] = f"""
<section id="demo" data-toc="Demo">
<span class="sn">01 · Demo</span><h2>Watch it run</h2>
<p data-a="up">I worked on the AXI, I²C and Vivado integration for our team's FPGA bowling game. The footage shows the game interface running on the board.</p>
<figure data-a="up"><video controls playsinline preload="none" width="1054" height="596" poster="strike-urbana-screen.jpg" aria-label="Strike Urbana gameplay capture"><source src="strike-urbana-demo-1.mp4" type="video/mp4"></video><figcaption>Gameplay capture. <a href="strike-urbana-demo-1.mp4">Open video</a></figcaption></figure>
<figure data-a="up"><video controls playsinline preload="none" width="1440" height="750" aria-label="Bowling visualization and telemetry recording"><source src="strike-urbana-demo-2.mp4" type="video/mp4"></video><figcaption>Bowling visualization and telemetry. <a href="strike-urbana-demo-2.mp4">Open video</a></figcaption></figure>
</section>
<section id="bench" data-toc="On the bench">
<span class="sn">02 · Hardware</span><h2>On the bench</h2>
<div class="figrow">
{fig("strike-urbana-board.jpg", 1284, 1712, "Powered Urbana FPGA board connected to the controller adapter", "Urbana board and controller connection.")}
{fig("strike-urbana-screen.jpg", 1284, 824, "Strike Urbana game mode menu on a monitor", "Game mode menu and lane.")}
{fig("strike-urbana-setup.jpg", 500, 437, "Bench setup with monitor, Urbana board and handheld controller", "Full bench setup.")}
</div>
</section>
<section id="architecture" data-toc="Architecture">
<span class="sn">03 · Architecture</span><h2>From swing to pixels</h2>
{flow(["Wii Nunchuk", "I²C input", "Game FSM", "HDMI render"])}
<p data-a="up">The controller supplies motion and button data. Motion logic turns those samples into game commands, a state machine sequences the throw and game updates, and the display path renders the result.</p>
{fig("bowling.png", 1124, 759, "Strike Urbana proposal diagram showing controller input, FPGA game logic, video output and embedded scoring", "Architecture from the original project proposal.")}
<div class="callout" data-a="up"><p><b>Why split gameplay from scoring?</b> Game logic needs predictable, cycle-level updates, so it lives in RTL. Scoring only changes on game events, so it runs in C on MicroBlaze and exchanges status and control with the FPGA logic through AXI4-Lite registers.</p></div>
</section>
<section id="bringup" data-toc="Bring-up plan">
<span class="sn">04 · Bring-up</span><h2>Bring-up plan</h2>
{checks([("Controller input", "Inspect the I²C transactions and confirm decoded button and motion values before using them as game commands."), ("Game state", "Drive aim, release and reset directly in simulation. Check that a completed roll produces exactly one scoring event."), ("Register interface", "Read and write the AXI4-Lite registers from MicroBlaze and compare software observations against the RTL signals."), ("Display and integration", "Bring up HDMI with known graphics, then run the full input-to-display path on the board.")])}
</section>
<section id="results" data-toc="Results &amp; limits">
<span class="sn">05 · Results</span><h2>Results and limits</h2>
<p data-a="up">The proposal documents the architecture and interface split; the demo footage and bench photos document the working game and hardware setup. Implementation reports would be the next thing to add, to show timing closure and resource use.</p>
</section>
"""

CASES["slc3"] = f"""
<section id="datapath" data-toc="Datapath">
<span class="sn">01 · Datapath</span><h2>Fetch, decode, execute</h2>
<p data-a="up">I completed the datapath and modified the control logic to sequence instructions across multiple cycles. An eight-register file, ALU, program counter, instruction register, memory registers and condition codes exchange values over a shared 16-bit bus, with a multiplexer selecting the bus source.</p>
{fig("lc3-datapath.png", 1233, 1307, "SLC-3.2 processor datapath and control unit", "CPU datapath and control from the Lab 5 report.")}
</section>
<section id="isa" data-toc="Instruction support">
<span class="sn">02 · ISA</span><h2>What it runs</h2>
<table class="data" data-a="up"><thead><tr><th>Class</th><th>Instructions</th></tr></thead><tbody>
<tr><td>Arithmetic &amp; logic</td><td>ADD, AND, NOT (register and immediate)</td></tr>
<tr><td>Control flow</td><td>BR (condition codes), JMP, JSR</td></tr>
<tr><td>Memory</td><td>LDR, STR (base + offset)</td></tr>
<tr class="best"><td>I/O</td><td>Memory-mapped switches and displays on the board</td></tr></tbody></table>
<p data-a="up">The multi-cycle control FSM walks each instruction through fetch, decode and execute states, asserting the bus-select and load-enable signals for that step.</p>
</section>
<section id="verify" data-toc="Verification">
<span class="sn">03 · Verification</span><h2>Test programs as verification</h2>
<p data-a="up">Instead of only poking individual signals, I ran whole programs in simulation to follow control and data together. The sorting trace shows instruction fetch, conditional branches and memory updates combining across successive cycles.</p>
{fig("lc3-waveform.png", 2048, 1065, "Simulation trace of the sort program entering and traversing memory", "Sort program entry and first traversal from the Lab 5 report.")}
</section>
<section id="next" data-toc="What came next">
<span class="sn">04 · Next</span><h2>From CPU design to system integration</h2>
<p data-a="up">Lab 5 implemented the course SLC-3.2 core directly in SystemVerilog. In the later video labs I swapped to AMD's MicroBlaze soft processor and focused on integration: memory-mapped peripherals and custom display logic. <a href="fpga-video.html">See the HDMI text controller →</a></p>
</section>
"""

CASES["adders"] = f"""
<section id="question" data-toc="The question">
<span class="sn">01 · Question</span><h2>Same sum, three timing stories</h2>
<p data-a="up">Three circuits compute the same 16-bit sum. The difference is how the carry travels, and that sets the critical path. I implemented each design separately in Vivado and compared the post-implementation reports.</p>
{fig("adder.png", 866, 502, "Hierarchical carry-lookahead diagram", "Hierarchical carry-lookahead architecture from my ECE 385 report.")}
</section>
<section id="results" data-toc="Results">
<span class="sn">02 · Results</span><h2>What the carry path costs</h2>
<div class="bars" data-a="up"><h3>Critical-path delay · shorter is better</h3>
<div class="row"><span>Ripple carry</span><div class="track"><div class="fill" style="--w:89"></div></div><span class="v">7.121 ns</span></div>
<div class="row"><span>Carry select</span><div class="track"><div class="fill" style="--w:71.3"></div></div><span class="v">5.705 ns</span></div>
<div class="row best"><span>Carry lookahead</span><div class="track"><div class="fill" style="--w:57.6"></div></div><span class="v">4.611 ns</span></div>
</div>
<div class="tablewrap" data-a="up"><table class="data"><caption>Vivado post-implementation comparison</caption><thead><tr><th>Architecture</th><th>Path delay</th><th>LUTs</th><th>Est. power</th></tr></thead><tbody>
<tr><td>Ripple carry</td><td>7.121 ns</td><td>88</td><td>84 mW</td></tr>
<tr><td>Carry select</td><td>5.705 ns</td><td>95</td><td>83 mW</td></tr>
<tr class="best"><td>Carry lookahead</td><td>4.611 ns</td><td>111</td><td>83 mW</td></tr></tbody></table></div>
<div class="callout" data-a="up"><p>Carry lookahead cut the reported path delay by about <b>35%</b> for <b>23 extra LUTs</b>. Power figures are low-confidence tool estimates and don't show a meaningful difference.</p></div>
</section>
<section id="paths" data-toc="Carry paths">
<span class="sn">03 · Architectures</span><h2>How each carry moves</h2>
<dl class="defs">
<div data-a="up"><dt>Ripple carry</dt><dd>Scale the supplied 4-bit block to 16 bits. The carry moves serially from one stage to the next, so delay grows with width.</dd></div>
<div data-a="up"><dt>Carry select</dt><dd>Compute candidate upper sums for both carry-in values in parallel, then select the right one when the real carry arrives.</dd></div>
<div data-a="up"><dt>Carry lookahead</dt><dd>Combine bit-level propagate and generate signals into group signals that determine the carry between 4-bit blocks in advance.</dd></div>
</dl>
</section>
<section id="evidence" data-toc="Timing evidence">
<span class="sn">04 · Evidence</span><h2>Simulation and timing evidence</h2>
<p data-a="up">The same additions ran through all three implementations in RTL simulation first. Then I traced the critical path through the mapped logic in the implementation view.</p>
{fig("waveform.png", 1400, 491, "Annotated simulation waveform of the 16-bit ripple-carry adder", "Annotated RTL waveform from the lab report.")}
{fig("critical-path.png", 540, 897, "Highlighted carry-lookahead critical path in Vivado", "Vivado view of the implemented carry-lookahead critical path.")}
</section>
"""

CASES["logic-processor"] = f"""
<section id="idea" data-toc="The idea">
<span class="sn">01 · Idea</span><h2>Trade area for cycles</h2>
<p data-a="up">Instead of one wide computation block, the processor reuses a single compute stage and shifts operands through it one bit per cycle: a smaller circuit in exchange for more cycles. I built it first as 4 bits of discrete TTL logic on a breadboard, then rebuilt it as an 8-bit SystemVerilog design.</p>
{fig("logic.png", 1476, 1085, "Register, computation, routing and control blocks", "Block diagram from my ECE 385 logic processor report.")}
</section>
<section id="datapath" data-toc="Datapath">
<span class="sn">02 · Datapath</span><h2>Registers, compute, route</h2>
{flow(["Shift reg A / B", "Compute (8 ops)", "Routing", "Back to A / B"])}
<p data-a="up">Two shift registers hold operands A and B. The computation block selects one of eight bitwise operations. A routing block decides whether the result goes back into A or B, or whether register contents are kept or swapped.</p>
</section>
<section id="control" data-toc="Control FSM">
<span class="sn">03 · Control</span><h2>Control sequence</h2>
<p data-a="up">The controller sequences register loading, then shifts one bit through the datapath on each active cycle until the word is done.</p>
{fig("state.png", 1442, 719, "State diagram for the logic processor controller", "Controller state diagram from the logic processor report.")}
</section>
<section id="checks" data-toc="FPGA checks">
<span class="sn">04 · Checks</span><h2>From breadboard to FPGA</h2>
<p data-a="up">Moving from discrete TTL chips to an 8-bit RTL design, I used simulation and Vivado's debug tooling to inspect sequencing and register behaviour before running it on the board.</p>
</section>
"""

CASES["ml-labs"] = f"""
<section id="optimization" data-toc="Optimization">
<span class="sn">L4 · Optimization</span><h2>Follow the gradient</h2>
<p data-a="up">The loss surface can contain several basins. Starting position and step size change the path the optimizer takes.</p>
{fig("optimization.png", 1470, 448, "Gradient descent on a nonconvex objective", "Saved output from the ECE 364 lab notebook.")}
</section>
<section id="regression" data-toc="Regression">
<span class="sn">L7 · Regression</span><h2>Fit a model two ways</h2>
<p data-a="up">I compared iterative updates with the closed-form least-squares solution. The closed form is a useful check on the iterative fit.</p>
{fig("regression.png", 1489, 590, "Output from the iterative linear regression notebook cell", "Saved output from the ECE 364 lab notebook.")}
</section>
<section id="vision" data-toc="Computer vision">
<span class="sn">L16 · Vision</span><h2>Inspect the predicted mask</h2>
<p data-a="up">Segmentation predicts a label for every pixel. I compared output masks to targets to see where predictions go wrong.</p>
{fig("vision.png", 1132, 895, "Segmentation predictions for example scenes", "Saved output from the ECE 364 lab notebook.")}
</section>
<section id="sequence" data-toc="Sequence models">
<span class="sn">L20 · Sequence</span><h2>Encode token position</h2>
<p data-a="up">Sinusoidal position features vary at different frequencies, giving attention layers position information alongside token embeddings.</p>
{fig("sequence.png", 687, 393, "Heatmap of sinusoidal position encodings", "Saved output from the ECE 364 lab notebook.")}
</section>
"""

CASES["exoplanets"] = f"""
<section id="flow" data-toc="System flow">
<span class="sn">01 · Pipeline</span><h2>System flow</h2>
{flow(["PHL dataset", "Impute + scale", "Neural regression", "Predicted ESI"])}
</section>
<section id="data" data-toc="Inputs">
<span class="sn">02 · Data</span><h2>Inputs and preprocessing</h2>
<p data-a="up">I used a dataset of more than 1,000 exoplanets. Inputs included temperature, radius, mass and stellar characteristics. Cleaning, scaling and imputation were automated with pandas, NumPy and scikit-learn.</p>
</section>
<section id="training" data-toc="Training">
<span class="sn">03 · Model</span><h2>Training and evaluation</h2>
<p data-a="up">The network used Leaky ReLU activations, dropout and a learning-rate schedule. My project records report <b>R² = 0.9506</b>; a baseline and split details are not documented here.</p>
</section>
"""

CASES["evconcept"] = f"""
<section id="flow" data-toc="System flow">
<span class="sn">01 · Pipeline</span><h2>System flow</h2>
{flow(["Camera + LiDAR", "Perception", "A* planning", "Gazebo + RViz"])}
</section>
<section id="perception" data-toc="Perception to planning">
<span class="sn">02 · Perception</span><h2>Perception to planning</h2>
<p data-a="up">I integrated lane detection and YOLOv8 object detection with ROS 2 and connected the perception outputs to A* planning nodes.</p>
</section>
<section id="sim" data-toc="Simulation">
<span class="sn">03 · Simulation</span><h2>Simulation checks</h2>
<p data-a="up">Gazebo exercised the pipeline across simulated environments, and I inspected the planned trajectories in RViz.</p>
</section>
"""

CASES["inventory"] = f"""
<section id="flow" data-toc="System flow">
<span class="sn">01 · Pipeline</span><h2>System flow</h2>
{flow(["Load + range sensors", "Arduino telemetry", "Python analytics", "Node-RED"])}
</section>
<section id="sensing" data-toc="Shelf sensing">
<span class="sn">02 · Hardware</span><h2>Shelf sensing</h2>
<p data-a="up">Load cells and ultrasonic sensors captured shelf-level telemetry. The Arduino collected readings over I²C and UART and sent structured updates upstream.</p>
</section>
<section id="decisions" data-toc="Decision workflow">
<span class="sn">03 · Software</span><h2>Decision workflow</h2>
<p data-a="up">Python analytics flagged stockout risk and demand mismatches, and I connected demand signals and reorder-point logic to a Node-RED workflow.</p>
</section>
"""

CASES["nutriillini"] = f"""
<section id="flow" data-toc="System flow">
<span class="sn">01 · Pipeline</span><h2>System flow</h2>
{flow(["Dining menu pages", "Python extraction", "JSON + REST API", "Android app"])}
</section>
<section id="data" data-toc="Data pipeline">
<span class="sn">02 · Data</span><h2>How data reaches the app</h2>
<p data-a="up">I built a Python pipeline that extracts menus and nutrition data, converts it to JSON and syncs it through REST APIs. The app shows hall-specific menus and lets students track meals.</p>
</section>
<section id="scope" data-toc="Scope &amp; team">
<span class="sn">03 · Team</span><h2>Project scope</h2>
<p data-a="up">The pipeline kept more than 100 menu items current each week. As project manager I coordinated the six-person team across Android and backend work.</p>
</section>
"""

CASES["game-of-life"] = f"""
<section id="board" data-toc="Board">
<span class="sn">01 · Data</span><h2>Board representation</h2>
<p data-a="up">The board is a flat C array. Each cell maps to a row and column; neighbour counting checks the board edges and skips the centre cell.</p>
</section>
<section id="update" data-toc="Generation update">
<span class="sn">02 · Update</span><h2>Generation update</h2>
<p data-a="up">A copy of the board preserves the previous generation while the original array receives updates. Stability detection advances a temporary board and compares it with the original.</p>
</section>
<section id="verify" data-toc="Verification">
<span class="sn">03 · Tests</span><h2>Verification</h2>
<p data-a="up">The course tests passed for neighbour counting, board updates and stability detection.</p>
</section>
"""
