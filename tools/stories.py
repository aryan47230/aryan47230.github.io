"""Story bodies. Each section: <section id=".." data-toc="..">. Written as narrative, facts only."""


def fig(src, w, h, alt, cap, credit="", cls="", anim="up"):
    cr = f' <span class="credit">{credit}</span>' if credit else ""
    return (f'<figure class="{cls}" data-a="{anim}"><a class="fig" href="{src}"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}{cr}</figcaption></figure>')


def chain(steps, note=""):
    """Responsive block diagram: [(title, sub)] -> boxes with arrows."""
    items = "".join(f'<li><b>{t}</b><span>{s}</span></li>' for t, s in steps)
    n = f'<p class="chain-note">{note}</p>' if note else ""
    return f'<div class="chain-wrap" data-a="up"><ol class="chain">{items}</ol>{n}</div>'


def beats(items):
    return '<ol class="beats">' + "".join(
        f'<li data-a="up"><span class="n">{i + 1:02d}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate(items)) + "</ol>"


def quote(text, who=""):
    w = f"<cite>{who}</cite>" if who else ""
    return f'<blockquote class="pull" data-a="blur"><p>{text}</p>{w}</blockquote>'


def callout(title, text, kind=""):
    return f'<div class="callout {kind}" data-a="up"><b>{title}</b><p>{text}</p></div>'


def numbers(items):
    return '<div class="numbers" data-a="up">' + "".join(
        f'<div><b>{v}</b><span>{k}</span></div>' for v, k in items) + "</div>"


def gallery(figs):
    return '<div class="gallery">' + "".join(figs) + "</div>"


S = {}

# =================================================================== STRIKE URBANA
S["strike-urbana"] = f"""
<section id="idea" data-toc="The idea">
<span class="sn">01 · The idea</span><h2>Make the controller the hard part</h2>
<p class="lead" data-a="up">Most ECE 385 final projects take keyboard input and put something on a screen. My partner and I wanted the input itself to be the engineering problem: you should bowl by <em>swinging your arm</em>, and the FPGA should work out how hard, which way, and with what spin.</p>
<p data-a="up">That one decision shaped everything after it. A swing is a burst of noisy accelerometer samples, not a keypress. Turning it into a believable throw meant an I²C front end, calibration, a swing state machine, a physics model and a renderer, all running in hardware on an AMD Spartan-7, with a soft processor handling the game rules on the side.</p>
{numbers([("2", "people, every layer split between us"), ("5", "swing phases in the FSM"), ("204 Hz", "motion telemetry over UART"), ("2", "player modes")])}
</section>

<section id="demo" data-toc="Watch it">
<span class="sn">02 · Demo</span><h2>Watch a frame</h2>
<figure class="hero-video" data-a="zoom"><video controls playsinline preload="none" width="1054" height="594" poster="media/su-demo-poster.jpg" aria-label="Strike Urbana gameplay capture"><source src="strike-urbana-demo-1.mp4" type="video/mp4"></video><figcaption>Gameplay straight off the board's HDMI output: move, aim, hold Z, swing, release.</figcaption></figure>
{gallery([fig("media/su-release.jpg", 1054, 596, "Mid-swing with RELEASE Z NOW prompt and power meter", "The swing: the power meter fills while you hold Z; letting go releases the ball."),
          fig("media/su-strike.jpg", 1054, 596, "Pins scattered after a throw, scoreboard updated", "After the roll: pin deck, frame and both players' scores update.")])}
</section>

<section id="architecture" data-toc="Architecture">
<span class="sn">03 · Architecture</span><h2>From a wrist flick to pixels</h2>
<p data-a="up">The pipeline runs left to right. Everything with a deadline (sampling the controller, advancing the ball, drawing each pixel) lives in SystemVerilog. Everything that only changes on events (whose turn it is, the score, the menus) lives in C on a MicroBlaze, talking to the hardware through AXI4-Lite registers.</p>
{chain([("Wii Nunchuk", "accel · joystick · C/Z"), ("I²C master", "SystemVerilog decoder"), ("Motion", "calibration · swing FSM"), ("Physics", "ball, gutters, pin hits"), ("Game FSM", "turns · pin reset"), ("HDMI", "lane, sprites, scoreboard")],
        "MicroBlaze sits beside the game FSM: scoring and menus in C, exchanged through AXI4-Lite control/status registers.")}
{fig("bowling.png", 1124, 759, "Strike Urbana block diagram: Nunchuk, I2C master, motion processing, physics, game FSM, graphics, PWM audio and MicroBlaze", "The plan we committed to: solid blocks were the MVP, dashed hexagons were stretch goals.")}
{callout("Why split hardware and software here?", "Physics and rendering need a result every clock or every pixel; a processor would add jitter. Scoring and menus change a few times per frame at most, and they're far easier to write and change in C. The AXI4-Lite register map is the contract between the two halves.")}
</section>

<section id="swing" data-toc="The swing FSM">
<span class="sn">04 · Input</span><h2>Five phases of a throw</h2>
<p data-a="up">The hardest part was making a swing feel intentional. Raw samples are noisy, people hold the controller differently, and a throw has to be recognised once, not three times. The answer was a state machine that only advances on deliberate actions, prompting the player at each step. Click through the phases:</p>
<div class="rail" data-rail data-a="up">
<div class="rail-tabs" role="tablist">
<button role="tab" aria-selected="true">Position</button><button role="tab">Angle</button><button role="tab">Ready</button><button role="tab">Swing</button><button role="tab">Roll</button>
</div>
<div class="rail-panels">
<div role="tabpanel"><b>Position</b><p>The joystick's X axis slides the ball along the foul line. On screen: <code>MOVE STICK X C</code>. C confirms.</p></div>
<div role="tabpanel" hidden><b>Angle</b><p>The aim arrow sweeps; the same stick sets the launch direction the physics engine will use.</p></div>
<div role="tabpanel" hidden><b>Ready</b><p><code>HOLD STILL Z UP</code>: the FSM waits for a steady controller so the swing starts from a known baseline, not mid-motion.</p></div>
<div role="tabpanel" hidden><b>Swing</b><p><code>HOLD Z AND SWING</code>: acceleration fills the power meter. Hook mode (no hook, hold Z, swing release, left or right hook) changes how the throw is interpreted. <code>RELEASE Z NOW</code> lets go.</p></div>
<div role="tabpanel" hidden><b>Roll</b><p>Speed and direction hand off to the physics block: ball travel, gutters, ball–pin collisions. Then <code>C FOR NEXT BALL</code>, and scoring updates through MicroBlaze.</p></div>
</div></div>
</section>

<section id="telemetry" data-toc="Telemetry → dataset">
<span class="sn">05 · Tooling</span><h2>Seeing what the controller sees</h2>
<p data-a="up">Tuning thresholds by squinting at a bowling animation doesn't work. So I streamed the FPGA's motion data out over UART at 115200 baud, about <b>204 samples a second</b>, into a companion telemetry app. It shows acceleration magnitude, arm and wrist angles and Z-button state live, has a two-step calibration (arm down, then arm forward), and summarises each throw's speed, spin and release angle.</p>
<div class="split-media">
{fig("media/su-telemetry.jpg", 1440, 750, "Telemetry app: 3D bowler animation and live sensor panel", "Demo 2: a throw replayed next to the live sensor panel.", cls="wide")}
{fig("media/su-panel.jpg", 320, 750, "Telemetry panel: connected at 115200 baud, 204 Hz, calibration, live angles, last throw 16.8 mph, record swings", "The panel: 16.8 mph, straight, released at −10.4°.", cls="tall")}
</div>
{quote("The same tool that let me tune the swing FSM also turned every practice throw into a labeled training example.")}
<p data-a="up">The record panel labels each swing (for example <code>soft_straight</code>) and exports CSV or JSON. The point was a dataset: real, labeled arm motion captured straight off the hardware, to train a swing classifier, the "optional classifier" block on our original diagram. It's the bridge between this FPGA project and the ML work I want to do next.</p>
<figure class="hero-video" data-a="up"><video controls playsinline preload="none" width="1440" height="750" poster="media/su-telemetry.jpg" aria-label="Telemetry and 3D visualization recording"><source src="strike-urbana-demo-2.mp4" type="video/mp4"></video><figcaption>Full telemetry recording.</figcaption></figure>
</section>

<section id="bench" data-toc="On the bench">
<span class="sn">06 · Hardware</span><h2>On the bench</h2>
{gallery([fig("strike-urbana-board.jpg", 1284, 1712, "Urbana FPGA board wired to the Nunchuk breakout", "The Urbana board with the Nunchuk breakout on its I²C header."),
          fig("strike-urbana-setup.jpg", 500, 437, "Bench setup with monitor, board and controller", "The full setup during testing.")])}
</section>

<section id="lessons" data-toc="What I learned">
<span class="sn">07 · Reflection</span><h2>What I'd do next</h2>
{beats([("Put the contract first", "The AXI4-Lite register map was the most valuable document we wrote. Once it was fixed, hardware and software could move in parallel without stepping on each other."),
        ("Build the instrument before the feature", "The telemetry app took time away from gameplay, and it paid that back many times over: every threshold we tuned was tuned against data, not guesses."),
        ("Close the loop with ML", "Next step: train the swing classifier on the recorded dataset and run inference in fixed point on the FPGA, replacing hand-tuned thresholds with a learned model.")])}
</section>
"""

# =================================================================== LORA RADIO
S["lora-radio"] = f"""
<section id="problem" data-toc="The problem">
<span class="sn">01 · The problem</span><h2>A voice link on a sensor network's budget</h2>
<p class="lead" data-a="up">On the track, the driver needs to talk to the team. Off-the-shelf radios exist, but the team already had LoRa in the car for telemetry: long range, low power, and very little bandwidth. The question was whether we could squeeze speech through it.</p>
<p data-a="up">Raw voice at 8 kHz and 16 bits is 128 kbps. A LoRa link at useful range moves a few kilobits per second in packets of at most 255 bytes. That's roughly a 40× gap, and closing it meant a real speech codec running on a microcontroller.</p>
{numbers([("128 kbps", "raw 8 kHz, 16-bit voice"), ("< 5 kbps", "after Codec2"), ("245 B", "LoRa payload we planned around"), ("3", "STM32 boards in the chain")])}
</section>

<section id="pipeline" data-toc="Signal chain">
<span class="sn">02 · Design</span><h2>Microphone to pit wall</h2>
{chain([("MEMS mic", "MP34DT06J · PDM"), ("PDM → PCM", "STM32F446RE · HAL"), ("Codec2 encode", "< 5 kbps"), ("UART", "to radio MCU"), ("LoRa TX", "STM32WL55 · SX126x"), ("Pit receiver", "decode · playback")],
        "The audio front end has to be an STM32F4: ST's PDM-to-PCM library supports F4/F7 parts, not the F1.")}
{gallery([fig("media/ev-audio-fsm.jpg", 750, 1000, "Hand-drawn state machine: idle, audio record, compress, transmit, decompress, playback", "The radio's control flow sketched as a state machine: record, compress, transmit on one side; decompress and play on the other.", credit="EV Concept embedded team"),
          fig("media/ev-lora-block.jpg", 1080, 494, "Block diagram: transmitter with STM32WL55JC, SX126 LoRa, GPS and CAN transceiver; receiver with STM32WL55JC to laptop over UART", "The LoRa link as the team uses it now: STM32WL55 + SX126x on each end, CAN and GPS on the car side.", credit="EV Concept embedded team")])}
</section>

<section id="codec" data-toc="Codec2 on STM32">
<span class="sn">03 · Firmware</span><h2>Getting Codec2 onto an STM32</h2>
<p data-a="up">Codec2 is an open-source speech codec built for HF and VHF digital radio, running between 700 and 3200 bits per second. It's written for desktop builds, not an STM32 project. I cross-compiled it into the existing <b>STM32F446RE</b> firmware by bringing the library into the project's <b>CMake</b> build, so it compiles and links with the rest of the firmware instead of living as a side experiment.</p>
{callout("What broke", "The first encode/decode round trip kept the <em>shape</em> of our test signals (superimposed sine waves) but shrank their amplitude by roughly 100×. Synthetic tones aren't speech, so the next step was testing with real voice before deciding whether the codec, the scaling, or the test itself was at fault.", "warn")}
</section>

<section id="audio" data-toc="Audio capture">
<span class="sn">04 · Audio</span><h2>Capturing sound the hard way</h2>
<p data-a="up">The microphone, an <b>MP34DT06J</b> on an X-NUCLEO-CCA02M2 expansion board, doesn't output samples. It outputs <b>PDM</b>, a one-bit stream at a high clock rate that has to be filtered and decimated into PCM before any codec can use it. I built that path with the STM32 HAL and ST's PDM-to-PCM library, then validated the whole loop: capture, Codec2 encode and decode, and playback on hardware. Recording and playback were working by April.</p>
</section>

<section id="lora" data-toc="LoRa link tests">
<span class="sn">05 · Radio</span><h2>Finding the link's limits</h2>
<p data-a="up">On a pair of <b>NUCLEO-WL55JC</b> boards I set up ping-pong tests: one board transmits, the other replies, and you measure what survives. Payloads go up to 255 bytes; 245 is plenty for compressed voice frames. Then came the real trade-off, <b>spreading factor</b>. Higher spreading factors reach farther but carry less data, so the job was finding the setting that kept voice intelligible at track distances.</p>
{gallery([fig("media/ev-telemetry-bench.jpg", 1000, 1333, "Bench with LoRa radio boards, CAN adapter and battery", "The LoRa hardware on the bench, now carrying car telemetry.", credit="EV Concept embedded team"),
          fig("media/ev-breadboard.jpg", 1100, 1467, "Multimeter, breadboard and three STM32 Nucleo boards", "Late-night bring-up: three Nucleos and a breadboard. ECE 110 flashbacks, as the team put it.", credit="EV Concept embedded team")])}
{fig("media/ev-can-lora-log.png", 1345, 127, "Serial logs: CAN message received, sent over LoRa, received on the other side", "A CAN frame crossing the LoRa link end to end: TX on the left, RX on the right.", credit="EV Concept embedded team", cls="log")}
</section>

<section id="now" data-toc="Where it is now">
<span class="sn">06 · Status</span><h2>Where it is now</h2>
<p data-a="up">In late August the team paused voice to get regular telemetry running first. That turned out to reuse almost everything: the same WL55 radios, the same packet budget, the same link tests. Telemetry now carries CAN frames over LoRa, and the audio state machine above is how voice gets folded back in on the same link.</p>
{beats([("Codec2 is in the firmware build", "Cross-compiled with CMake into the F446RE project, not a separate experiment."),
        ("Audio capture works end to end", "PDM microphone → PCM → encode/decode → playback on hardware."),
        ("The link is characterised", "Payload size and spreading-factor trade-offs measured with ping-pong tests.")])}
</section>
"""

# =================================================================== AUTONOMY
S["autonomy-stack"] = f"""
<section id="goal" data-toc="The goal">
<span class="sn">01 · The goal</span><h2>See, decide, and prove it's safe</h2>
<p class="lead" data-a="up">My first year on Illini EV Concept was on the autonomous subteam. The goal was a full driving stack in simulation: perceive the world, plan a path through it, and show that the path never hits anything.</p>
{numbers([("≈ 0.70", "mAP on our detection set"), ("> 0.65", "IoU"), ("ROS 2", "everything is a node"), ("A*", "path planning")])}
</section>

<section id="stack" data-toc="The stack">
<span class="sn">02 · Architecture</span><h2>The stack as a graph</h2>
<p data-a="up">In ROS 2 every piece is a node publishing and subscribing to topics. That's what makes a stack like this testable: you can replay sensor data into perception, or feed planning a known world, without the rest running.</p>
{chain([("Camera + LiDAR", "sensor topics"), ("YOLOv8 node", "PyTorch · OpenCV"), ("Detections", "boxes + classes"), ("A* planner", "grid search"), ("Trajectory", "to controller"), ("Gazebo / RViz", "simulate · inspect")],
        "Perception and planning are separate nodes, so each can be validated on its own.")}
</section>

<section id="perception" data-toc="Perception">
<span class="sn">03 · Perception</span><h2>Training detection, not just downloading it</h2>
<p data-a="up">Off-the-shelf YOLO weights are trained on everyday COCO classes. A race car cares about different things, so I trained and evaluated models myself in <b>PyTorch</b> and <b>OpenCV</b> instead of using a pretrained model as-is, then wrapped the model in a ROS 2 node over the camera and LiDAR streams.</p>
{callout("How I judged it", "Two numbers: <b>IoU above 0.65</b> (how tightly boxes fit what's really there) and <b>mAP around 0.70</b> (how well detections hold up across confidence thresholds and classes). Those set the bar for what planning could trust.")}
</section>

<section id="planning" data-toc="Planning &amp; validation">
<span class="sn">04 · Planning</span><h2>Checking every path</h2>
<p data-a="up">Planning used <b>A*</b>. The part I owned was proving it worked: Python validation scripts that ran the planner across simulated environments in Gazebo and documented that each trajectory was correct and collision-free, with RViz to inspect anything that looked wrong.</p>
{beats([("Generate a world", "Simulated environment with obstacles in Gazebo."),
        ("Plan", "A* searches a path from start to goal."),
        ("Check", "Scripts verify the trajectory never intersects an obstacle and actually reaches the goal."),
        ("Record", "Results documented per environment, so regressions show up immediately.")])}
</section>

<section id="next" data-toc="What came next">
<span class="sn">05 · Next</span><h2>From the car to the radio</h2>
<p data-a="up">After a year in autonomy I moved to the embedded subteam to work on hardware that ships on the car: the <a href="lora-radio.html">driver radio over LoRa</a>. The robotics thread continued at SIGRobotics with <a href="f1tenth.html">F1TENTH racing</a>.</p>
</section>
"""

# =================================================================== F1TENTH
S["f1tenth"] = f"""
<section id="intro" data-toc="Why F1TENTH">
<span class="sn">01 · Context</span><h2>Racing at one-tenth scale</h2>
<p class="lead" data-a="up">F1TENTH (now RoboRacer) is autonomous racing with 1/10-scale cars: real LiDAR, real IMUs, real crashes, small enough to run in a basement. At SIGRobotics I went from setting up the simulator and working through the intro labs to racing on the team stack.</p>
{numbers([("14.22 s", "best lap, first map (sim)"), ("5.69 m/s", "max speed on that lap"), ("0", "crashes in 9 MCL runs"), ("3", "intro labs rebuilt below")])}
</section>

<section id="labs" data-toc="Intro labs (try it)">
<span class="sn">02 · Intro labs</span><h2>The three behaviours every car needs</h2>
<p data-a="up">The intro labs are where you learn to trust a car around walls. I set up the stack and worked through all three. Below is an in-browser re-creation of the same algorithms on a simulated 270° LiDAR. Switch modes, and click the track to drop an obstacle.</p>
<div class="sim" data-sim data-a="zoom">
<div class="sim-bar"><div class="sim-modes" role="group" aria-label="Algorithm"><button type="button" data-mode="wall" aria-pressed="true">PID wall follow</button><button type="button" data-mode="gap" aria-pressed="false">Follow-the-Gap</button><button type="button" data-mode="aeb" aria-pressed="false">iTTC braking</button></div><button type="button" class="sim-play" aria-pressed="true">Pause</button></div>
<canvas width="960" height="540" aria-label="Top-down simulation of a car with LiDAR rays driving around a track"></canvas>
<div class="sim-read"><span>speed <b data-r="v">0</b> m/s</span><span>steer <b data-r="d">0</b>°</span><span>min TTC <b data-r="ttc">∞</b> s</span><span class="sim-state" data-r="state">driving</span></div>
<p class="sim-note">Re-creation for illustration; real labs ran in ROS 2 against the simulator. Click the track to drop an obstacle.</p>
</div>
{beats([("PID wall following", "Two LiDAR beams on the right give the wall's distance and angle. Project that distance a little ahead, compare with the target, and steer with proportional and derivative terms so the car tracks the wall without oscillating."),
        ("Follow-the-Gap", "Find the closest obstacle, blank out a safety bubble around it, then steer toward the deepest point of the widest remaining gap. Purely reactive: no map, no plan."),
        ("Instantaneous time-to-collision", "For every beam, divide its range by how fast that range is shrinking. If any beam's TTC drops under a threshold, brake. It's the safety layer that sits under everything else.")])}
</section>

<section id="stack" data-toc="The team stack">
<span class="sn">03 · Team stack</span><h2>From reacting to racing</h2>
<p data-a="up">Reactive behaviours keep a car alive; racing needs a map, a position on it, and a line to follow. In the fall the team moved to the <b>AutoDRIVE</b> simulator and built that pipeline, comparing methods at each step before committing.</p>
{chain([("Mapping", "wall-follow mapping runs"), ("Localization", "Cartographer vs MCL"), ("Raceline", "min-time optimisation"), ("Control", "pure pursuit · adaptive lookahead")])}
<figure class="hero-video" data-a="zoom"><img src="media/f1t-autodrive-lap.gif" width="560" height="348" alt="Team car lapping in the AutoDRIVE simulator" loading="lazy"><figcaption>Our car lapping in AutoDRIVE with pure pursuit. <span class="credit">SIGRobotics F1TENTH team</span></figcaption></figure>
{fig("media/f1t-iros-raceline.png", 1300, 737, "Minimum-time raceline on the IROS track coloured by speed", "Min-time raceline on the IROS track: 31.89 s lap, up to 9 m/s.", credit="SIGRobotics F1TENTH team")}
{callout("A decision backed by numbers", "Cartographer should beat particle-filter MCL on paper, but ours was worse. The team traced it to odometry (a tilted IMU and a bridge steering bug) and then benchmarked both: on Berlin, MCL had zero crashes in 9 runs versus one for Cartographer. We race on MCL.")}
{fig("media/f1t-localization.jpg", 1400, 990, "Localization benchmark dashboard comparing Cartographer and MCL on the Berlin track", "Cartographer vs MCL benchmark on Berlin.", credit="SIGRobotics F1TENTH team")}
</section>

<section id="real" data-toc="Real track">
<span class="sn">04 · Hardware</span><h2>Off the simulator</h2>
{fig("media/f1t-lab-track.jpg", 1000, 1333, "Indoor race track of orange ducting in the Siebel basement", "The physical track in the Siebel basement, built for testing the real car.", credit="SIGRobotics", cls="narrow")}
<p data-a="up">Next for the team is sim-to-real on this track, plus a look at reinforcement learning in Isaac Sim. The safety layer from the intro labs comes along unchanged: whatever the planner wants, iTTC still gets the last word on the brakes.</p>
</section>
"""

# =================================================================== BEACONMEDAES
S["beaconmedaes"] = f"""
<section id="context" data-toc="Context">
<span class="sn">01 · Context</span><h2>When the alarm has to go off</h2>
<p class="lead" data-a="up">BeaconMedaes, part of Atlas Copco, builds medical gas systems for hospitals. Their alarm panels watch those systems, and an alarm that misses a fault is not an option. I spent the summer on the quality team making sure the firmware behaved exactly as specified, and keeping a production web app's pipeline honest.</p>
{callout("Under NDA", "Product internals, test data and screenshots stay private. Everything here is at the level of my resume.", "muted")}
{numbers([("30+", "Python Modbus test scripts"), ("20+", "hardware test procedures"), ("25%", "faster defect triage"), ("67 → 90%", "green CI builds")])}
</section>

<section id="firmware" data-toc="Firmware validation">
<span class="sn">02 · Firmware</span><h2>Testing the board through its registers</h2>
<p data-a="up">The alarm boards run on STM32 microcontrollers and expose their state over <b>Modbus</b>. I wrote <b>30+ Python Modbus scripts</b> that drive and read those registers to check critical I/O, sensors, relays and secure-register flows, turning a checklist into tests that run the same way every time.</p>
{chain([("Procedure", "what to verify"), ("Python script", "Modbus read / write"), ("STM32 board", "alarm hardware"), ("Timestamped log", "per test cycle"), ("Triage", "root cause")])}
<p data-a="up">Two things made the work stick. I authored <b>20+ hardware test procedures</b> for PCB and microcontroller qualification, which made runs repeatable and cut execution overhead by about <b>30%</b>. And I added <b>timestamped logging</b> that leaves a traceable artifact for every cycle, so when something fails you can see exactly what happened. That made triage about <b>25% faster</b>.</p>
</section>

<section id="ci" data-toc="Web CI pipeline">
<span class="sn">03 · Software</span><h2>Making CI something people trust</h2>
<p data-a="up">On the application side, I automated regression tests for a production web app using <b>Python, Playwright and Gherkin BDD</b>, where tests read like the behaviour they check. The <b>Azure DevOps</b> pipeline went from <b>67% to 90%</b> successful builds and its runtime dropped <b>20.1%</b>.</p>
{quote("Firmware and web looked like two jobs. They were the same job: make the expected behaviour executable, and make failures easy to explain.")}
</section>
"""

# =================================================================== CS124H
S["cs124h"] = f"""
<section id="arc" data-toc="The arc">
<span class="sn">01 · The arc</span><h2>From one team to the whole course</h2>
<p class="lead" data-a="up">CS 124 Honors is Illinois' largest undergraduate-run CS course. Over a year I went from managing one project team, to leading the web team, to co-leading the course.</p>
{numbers([("200+", "students"), ("20+", "PMs and developers managed"), ("150+", "students on check-in"), ("5+", "workshops on LLMs and agents")])}
</section>

<section id="nutriillini" data-toc="NutriIllini (PM)">
<span class="sn">02 · Fall 2025 · Project Manager</span><h2>NutriIllini</h2>
<p data-a="up">My first role: leading six engineers building an <b>Android</b> calorie tracker in Java for four UIUC dining halls. The app is only as good as its menu data, so I built that part myself: a <b>Python</b> scraper that pulls the weekly menus, serialises them to JSON, and syncs them through REST APIs, keeping <b>100+ menu items</b> current every week.</p>
{chain([("Dining hall menus", "4 halls, weekly"), ("Python scraper", "extract + clean"), ("JSON", "structured records"), ("REST sync", "backend"), ("Android app", "track meals")])}
</section>

<section id="checkin" data-toc="Check-in system (Web lead)">
<span class="sn">03 · Web Developer Team Lead</span><h2>Attendance that counts itself</h2>
<p data-a="up">Events earn students points, and tracking that by hand across <b>20+ technical events</b> didn't scale. We built a QR-based check-in system on <b>Next.js, React and Supabase (PostgreSQL)</b>: students scan in, attendance turns into points automatically, and staff see it in protected admin dashboards. Sign-in uses <b>Google OAuth</b> with <b>role-based access control</b>, so students, PMs and admins each see only what they should.</p>
{chain([("QR at event", "scan to check in"), ("Illinois sign-in", "Google OAuth"), ("Supabase", "PostgreSQL + RLS roles"), ("Points engine", "attendance → points"), ("Admin dashboard", "staff only")])}
{gallery([fig("media/cs124-signin.jpg", 1200, 750, "CS124H sign-in page: Sign in with Illinois", "Sign-in with the university account; roles decide what each user sees."),
          fig("media/cs124-timeline.jpg", 1200, 750, "CS124H timeline page with embedded course calendar", "The course timeline with the shared calendar.")])}
</section>

<section id="lead" data-toc="Course Lead">
<span class="sn">04 · Spring – Summer 2026 · Course Lead</span><h2>Running the course</h2>
<p data-a="up">As course lead I co-ran the course for <b>200+ students</b> and managed <b>20+ project managers and developers</b> using structured sprint planning and Git workflows. I led development of the production <b>Next.js / React</b> platform the course runs on, and organised <b>5+ technical workshops</b> on LLM systems, AI agents and full-stack architecture.</p>
{fig("media/cs124-home.jpg", 1200, 750, "CS124 Honors platform home page", "The course platform's front door.")}
{gallery([fig("media/cs124-hall_of_fame.jpg", 1200, 750, "Hall of Fame page with past student projects", "Hall of Fame: past projects, by semester."),
          fig("media/cs124-resources.jpg", 1200, 750, "Lecture video library", "Student-taught lecture library, from BERTopic to RAG.")])}
{quote("Managing developers and managing a codebase turned out to be the same skill: make the structure obvious so people can move fast without breaking each other's work.")}
</section>
"""

# =================================================================== INVENTORY
S["inventory"] = f"""
<section id="problem" data-toc="The problem">
<span class="sn">01 · The problem</span><h2>Too much data, not enough decisions</h2>
<p class="lead" data-a="up">Warehouses don't lack data; they lack decisions made from it. Working with John Deere logistics data through URSA, I built the analytics that turn inventory records into alerts, and the sensors that watch the shelves themselves.</p>
{numbers([("3,204", "SKUs analysed"), ("3,084", "KPI alerts"), ("96.3%", "coverage"), ("~40%", "faster reorder decisions")])}
</section>

<section id="analytics" data-toc="Analytics">
<span class="sn">02 · Software</span><h2>From records to alerts</h2>
<p data-a="up">A Python analytics pipeline, with AI-assisted analysis, scores every SKU against KPIs and flags three kinds of trouble: <b>stockout risk</b>, <b>demand mismatch</b> and <b>zone imbalance</b>. That produced <b>3,084 alerts across 3,204 SKUs</b>, 96.3% coverage. Then I connected forecasted demand and reorder-point logic to a <b>Node-RED</b> workflow, so an alert leads straight to a replenishment decision. Decision time dropped by about <b>40%</b>.</p>
{chain([("Inventory records", "3,204 SKUs"), ("Python analytics", "KPIs + forecasts"), ("Alerts", "stockout · mismatch · zone"), ("Node-RED", "reorder workflow")])}
</section>

<section id="edge" data-toc="Edge sensing">
<span class="sn">03 · Hardware</span><h2>Watching the shelf</h2>
<p data-a="up">Records lag reality, so I built an <b>Arduino</b> edge monitor on custom-wired boards: <b>load cells</b> weigh what's on a shelf and <b>ultrasonic sensors</b> measure fill level. Raw readings drift, so I applied calibration, signal conditioning and impedance matching, cutting sensor variance by <b>10–15%</b>. The device classifies stock level in real time and shows it on on-device LEDs, so anyone walking past can read it.</p>
{chain([("Load cell", "weight"), ("Ultrasonic", "fill level"), ("Conditioning", "calibrate · filter · match"), ("Arduino", "classify stock"), ("LEDs", "status at the shelf")])}
<div class="placeholder" data-a="up">Photos of the shelf rig coming soon.</div>
</section>
"""

# =================================================================== HACKILLINOIS
S["hackillinois"] = f"""
<section id="brief" data-toc="The brief">
<span class="sn">01 · The brief</span><h2>36 hours, one rover, uneven ground</h2>
<p class="lead" data-a="up">John Deere's hardware track at HackIllinois 2026 asked for something that works in the field. We built a small rover that looks at terrain, decides where it's uneven, and levels it with a loader bucket we designed and 3D-printed during the event.</p>
{numbers([("36 h", "build time"), ("3", "processors talking"), ("1", "3D-printed bucket"), ("100%", "manual override")])}
</section>

<section id="system" data-toc="System">
<span class="sn">02 · Architecture</span><h2>Eye, brain, muscles</h2>
{chain([("ESP32-CAM", "terrain images"), ("Raspberry Pi", "vision + decisions"), ("Serial / GPIO", "commands"), ("Arduino UNO", "C firmware · motors"), ("Loader bucket", "level the ground")])}
<p data-a="up">The <b>Raspberry Pi</b> is the onboard computer, pulling frames from an <b>ESP32-CAM</b> over serial/GPIO for real-time terrain analysis. It sends commands to an <b>Arduino UNO</b> running my C firmware for motor control and sensing. The base is a SunFounder GalaxyRVR, which we assembled and wired ourselves.</p>
{callout("Always keep a way out", "Autonomous leveling runs the loop on its own, but a manual override can take control at any time. In a 36-hour build, that fallback is what lets you demo even when the autonomy is having a bad minute.")}
{gallery([fig("media/hack-rover.jpg", 1400, 1049, "GalaxyRVR rover on the assembly manual, wired to the controller board with blue underglow", "Mid-build: the GalaxyRVR chassis wired up on top of its own assembly manual."),
          fig("media/hack-rover-cam.jpg", 720, 1280, "Close-up of the rover's ESP32-CAM, ultrasonic sensor and IR sensor modules", "The rover's eyes: ESP32-CAM above the ultrasonic and IR sensor modules.")])}
</section>
"""

# =================================================================== ECE 385
S["ece385"] = f"""
<section id="path" data-toc="The path">
<span class="sn">01 · The path</span><h2>Every lab added one layer</h2>
<p class="lead" data-a="up">ECE 385 starts with chips on a breadboard and ends with a system-on-chip. Each lab added one layer of abstraction, and each one shows up somewhere in <a href="strike-urbana.html">Strike Urbana</a>.</p>
{chain([("TTL logic", "4-bit processor"), ("RTL", "8-bit SystemVerilog"), ("Timing", "adder study"), ("CPU", "multi-cycle LC-3"), ("SoC", "MicroBlaze + AXI")])}
</section>

<section id="logic" data-toc="Breadboard to RTL">
<span class="sn">02 · Logic processor</span><h2>From wires to code</h2>
<p data-a="up">A bit-serial logic processor: two shift registers, one shared compute stage, and a control FSM that pushes one bit through per cycle. A smaller circuit traded for more cycles. Built first as 4-bit TTL on a breadboard, then rebuilt as 8-bit SystemVerilog.</p>
</section>

<section id="adders" data-toc="Timing study">
<span class="sn">03 · Timing</span><h2>Three adders, one race</h2>
<p data-a="up">Ripple-carry, carry-select and carry-lookahead adders, each implemented in Vivado and compared on post-implementation timing. Carry-lookahead was fastest, at a cost.</p>
<div class="bars" data-a="up"><h3>Critical path · shorter is better</h3>
<div class="row"><span>Ripple</span><div class="track"><div class="fill" style="--w:89"></div></div><span class="v">7.121 ns</span></div>
<div class="row"><span>Select</span><div class="track"><div class="fill" style="--w:71.3"></div></div><span class="v">5.705 ns</span></div>
<div class="row best"><span>Lookahead</span><div class="track"><div class="fill" style="--w:57.6"></div></div><span class="v">4.611 ns</span></div></div>
<p data-a="up">About 35% faster for 23 extra LUTs: the first time I saw timing as a design choice rather than a number on a report.</p>
</section>

<section id="cpu" data-toc="Multi-cycle CPU">
<span class="sn">04 · CPU</span><h2>An LC-3 that runs real programs</h2>
<p data-a="up">I completed the SLC-3.2 datapath (register file, ALU, PC, IR and memory registers on a shared 16-bit bus) and the control FSM that walks each instruction through fetch, decode and execute. Verification meant running whole programs, like a sort, and reading the trace.</p>
</section>

<section id="soc" data-toc="AXI HDMI peripheral">
<span class="sn">05 · SoC</span><h2>My first custom AXI peripheral</h2>
<p data-a="up">With my lab partner I packaged an 80×30 colour text controller as an <b>AXI4-Lite</b> peripheral for MicroBlaze, with video memory in dual-port BRAM so the bus and the 640×480 HDMI renderer never contend. That register-map pattern became the backbone of Strike Urbana.</p>
{fig("video-pipeline.png", 900, 408, "Text controller datapath with AXI, dual-port BRAM, glyph lookup and HDMI", "The text controller's datapath.")}
</section>
"""

# =================================================================== ECE 364
S["ece364"] = f"""
<section id="why" data-toc="Why it matters">
<span class="sn">01 · Context</span><h2>The math under the models</h2>
<p class="lead" data-a="up">ECE 364 is where the models I'd been using in robotics stopped being black boxes. Four experiments I keep coming back to:</p>
</section>
<section id="optimization" data-toc="Optimization">
<span class="sn">L4</span><h2>Follow the gradient</h2>
<p data-a="up">A non-convex loss has several basins. Where you start, and how big your steps are, decides which one you end up in.</p>
{fig("optimization.png", 1470, 448, "Gradient descent on a nonconvex objective", "Gradient descent paths on a non-convex objective.")}
</section>
<section id="regression" data-toc="Regression">
<span class="sn">L7</span><h2>Two ways to fit a line</h2>
<p data-a="up">Iterative updates vs the closed-form least-squares solution. The closed form is a free correctness check for the iterative one.</p>
{fig("regression.png", 1489, 590, "Iterative linear regression output", "Iterative fit checked against least squares.")}
</section>
<section id="vision" data-toc="Segmentation">
<span class="sn">L16</span><h2>Read the mask, not the score</h2>
<p data-a="up">Segmentation labels every pixel. Looking at where predicted masks differ from the target taught me more than the aggregate metric did. That habit carried straight into evaluating YOLOv8.</p>
{fig("vision.png", 1132, 895, "Segmentation predictions for example scenes", "Predicted masks vs targets.")}
</section>
<section id="sequence" data-toc="Positional encoding">
<span class="sn">L20</span><h2>Where am I in the sequence?</h2>
<p data-a="up">Sinusoidal position features at different frequencies give attention layers a sense of order alongside token embeddings.</p>
{fig("sequence.png", 687, 393, "Heatmap of sinusoidal position encodings", "Sinusoidal positional encodings.")}
</section>
"""
