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


ARCH_ICONS = {
    "cam": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/></svg>',
    "cpu": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></svg>',
    "servo": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="12" width="13" height="9" rx="1.5"/><circle cx="9.5" cy="12" r="2.5"/><path d="M9.5 12L19 5"/><circle cx="19.5" cy="4.5" r="1.6"/></svg>',
    "rover": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="18" height="7" rx="2"/><path d="M8 8V5h8v3"/><circle cx="7.5" cy="17.5" r="2.5"/><circle cx="16.5" cy="17.5" r="2.5"/></svg>',
}


def arch(uid, nodes, links, hint, start=0):
    """Clickable system architecture: a row of component buttons (tabs) joined by labelled
    arrows, and one detail panel per component. Without JS every panel is shown."""
    flow = []
    for i, n in enumerate(nodes):
        sel = "true" if i == start else "false"
        flow.append(f'<button type="button" class="arch-node" role="tab" id="{uid}-t{i}" aria-controls="{uid}-p{i}" aria-selected="{sel}">'
                    f'{ARCH_ICONS[n["icon"]]}<b>{n["name"]}</b><span>{n["sub"]}</span></button>')
        if i < len(links):
            lab, d = links[i]
            flow.append(f'<span class="arch-link arch-{d}" aria-hidden="true"><i>{lab}</i><span class="ln"></span></span>')
    panels = []
    for i, n in enumerate(nodes):
        steps = "".join(f"<li>{x}</li>" for x in n["steps"])
        specs = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in n["specs"])
        code = f'<pre class="arch-code"><code>{n["code"]}</code></pre>' if n.get("code") else ""
        note = f'<p class="arch-note">{n["note"]}</p>' if n.get("note") else ""
        panels.append(f'<div class="arch-panel" role="tabpanel" id="{uid}-p{i}" aria-labelledby="{uid}-t{i}">'
                      f'<p class="arch-kicker">{n["name"]}</p><h3>{n["title"]}</h3><p class="arch-role">{n["role"]}</p>'
                      f'<div class="arch-cols"><div><p class="arch-h">How it works</p><ol>{steps}</ol></div>'
                      f'<div><p class="arch-h">Specs</p><dl class="arch-specs">{specs}</dl>{code}</div></div>{note}</div>')
    return (f'<div class="arch" data-arch data-a="up" data-start="{start}"><div class="arch-flow" role="tablist" aria-label="System components">{"".join(flow)}</div>'
            f'<p class="arch-hint">{hint}</p>{"".join(panels)}</div>')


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
<span class="sn">01 · The idea</span><h2>Make the swing the hard part</h2>
<p class="lead" data-a="up">Most ECE 385 final projects take keyboard input and draw sprites. My partner and I wanted Wii Bowling: you hold a Nunchuk, swing your arm, let go, and the FPGA works out how fast, which way and with how much spin, then the pins react the way real pins do.</p>
<p data-a="up">Everything that has a deadline lives in hardware on an AMD Spartan-7: reading the controller over I²C, a true-scale physics engine, and a renderer that draws a 3D lane in real time. There is no processor in the final build. It took 23 hardware revisions to get there.</p>
{numbers([("23", "bitstream revisions"), ("240 Hz", "physics substeps"), ("66", "physics dry runs per Hard CPU throw"), ("+4.9 ns", "timing slack at 25.2 MHz")])}
<figure class="hero-video" data-a="zoom"><video controls playsinline preload="none" width="1054" height="594" poster="media/su3-impact.jpg" aria-label="Strike Urbana gameplay recorded from the board's HDMI output"><source src="strike-urbana-demo-1.mp4" type="video/mp4"></video><figcaption>Recorded straight off the board's HDMI output: menu, aim, swing, pin action and scoring.</figcaption></figure>
<p data-a="up">The final system, rev 23: input on the left, gameplay and physics at the top, video in the middle and audio along the bottom. Everything inside the dashed box is SystemVerilog on the FPGA.</p>
{fig("media/su23-system-diagram.jpg", 1800, 1278, "Rev 23 block diagram: Nunchuk reader, swing detector, game controller, CPU opponent, physics engine, HUD, 3D renderer, HDMI and a three-source audio mixer, all on the Spartan-7", "Rev 23 system block diagram.")}
</section>

<section id="v1" data-toc="Version 1">
<span class="sn">02 · Evolution</span><h2>Version 1 worked. It just wasn't bowling.</h2>
<p data-a="up">Our first playable build had a flat lane, fixed-size sprites, a power meter and five on-screen phases. It ran, but playing it exposed the real problems, and we wrote them down before touching any code:</p>
{gallery([fig("media/su-release.jpg", 1054, 596, "Version 1: flat lane, power meter and prompts", "Version 1: flat 2D lane, power meter, button-driven phases."),
          fig("media/su-strike.jpg", 1054, 596, "Version 1 after a throw", "Version 1 after a throw: almost every hit cleared the rack.")])}
{beats([("Flat graphics", "Fixed-size sprites and no camera: nothing looked like a lane receding into the distance."),
        ("A strike on every hit", "The pins were packed too close and had no pin-to-pin physics, so touching any pin cleared the rack."),
        ("Spin did nothing", "There was no spin state and no lane friction, so there was no hook."),
        ("Unreliable swings", "A raw acceleration threshold with no filtering, and the Nunchuk clips near 2 g, so releases fired late or not at all.")])}
<p data-a="up">Those four problems became the spec for version 2: a real camera, real geometry, a friction model, and a swing detector built on physics instead of thresholds.</p>
</section>

<section id="swing" data-toc="Swing detection">
<span class="sn">03 · Input</span><h2>Reading a swing without a gyroscope</h2>
<p data-a="up">The Nunchuk only has an accelerometer, so the detector reasons about the physics of a pendulum. Hold Z, swing back, swing forward, let go:</p>
{chain([("I²C read", "~200 Hz, validated"), ("|a| − g", "excess acceleration"), ("Forward surge", "bottom of the arc"), ("Speed", "√excess → 12–22 mph"), ("Spin", "wrist roll, atan2"), ("Release", "let go of Z")])}
{beats([("Speed from physics", "At the bottom of a swing the acceleration along your arm is g + v²/r, so the peak excess over 1 g measures hand speed squared. A bit-serial square root maps it onto 12 to 22 mph, with a bonus for samples that hit the sensor's 2 g rail."),
        ("Spin from a twist", "Spin is the wrist roll angle, atan2 of two axes, computed by a CORDIC unit and averaged over the last eight samples while the arm is loaded. Turning your wrist like a doorknob hooks the ball."),
        ("Mistakes count", "Letting go without swinging does nothing; letting go mid-backswing shows YOU DROPPED THE BALL; letting go late pulls the ball off line and flags LATE RELEASE."),
        ("Robust link", "Every I²C report is validated; three bad reports reinitialise the controller, and buttons are debounced across three consistent samples.")])}
{gallery([fig("media/su3-swing.jpg", 1054, 594, "Mid-swing: the blue bar under the ball shows live wrist twist", "Mid-swing: the bar under the ball shows the live twist."),
          fig("media/su3-dropped.jpg", 1054, 594, "YOU DROPPED THE BALL message after an early release", "Let go mid-backswing and you drop the ball.")])}
</section>

<section id="physics" data-toc="Physics engine">
<span class="sn">04 · Physics</span><h2>A 60-foot lane in fixed point</h2>
<p data-a="up">The physics engine runs at true scale: a 60 ft lane, an 8.5 in ball and ten pins on real 12 in spacing, in fixed-point inches. It steps at <b>240 Hz</b> (four substeps per video frame), all finishing inside the vertical blanking interval so the renderer never sees a half-updated world.</p>
{beats([("Skid, hook, roll", "Each oil pattern ends at a different distance: House at 40 ft, Long Hook at 38 ft, Sport at 44 ft, with a 5 ft transition. On the oil the ball skids; past it, friction turns spin into hook."),
        ("Pins that behave like pins", "Every pin moves through standing, wobbling, toppling, down and off the deck. A falling pin becomes a capsule along its fall direction, so lying pins sweep their neighbours: messenger pins."),
        ("Collisions with mass", "Ball–pin and pin–pin impulses use the real mass ratio and restitution, with kickback walls and a little random jitter, so the same throw doesn't always leave the same pins."),
        ("One multiplier", "The whole engine shares a single DSP multiplier, with bit-serial square root and divide, trading clock cycles for area.")])}
<p data-a="up">To know the numbers were right, I wrote the engine twice: once in Python as a golden model and once in SystemVerilog with the same operations, order, widths and rounding. The RTL is cross-checked <b>bit-exact</b> against the model in simulation. The model also told us whether the game felt real:</p>
<div class="tablewrap" data-a="up"><table class="data"><thead><tr><th>Throw (40 runs each)</th><th>Strikes</th><th>Most common leave</th></tr></thead><tbody>
<tr class="best"><td>Pocket hit, medium spin, 17 mph</td><td>97%</td><td>strike</td></tr>
<tr><td>Pocket hit, heavy spin, 20 mph</td><td>52%</td><td>10 pin</td></tr>
<tr><td>Brooklyn (1–2 side)</td><td>32%</td><td>6 pin</td></tr>
<tr><td>Straight ball, head on, 17 mph</td><td>0%</td><td>4-6-7 split</td></tr>
<tr><td>Light pocket hit</td><td>0%</td><td>7 pin</td></tr>
<tr><td>Gutter</td><td>0%</td><td>all ten</td></tr></tbody></table></div>
{callout("Why this matters", "Version 1 struck on every hit. Version 2 rewards the same things real bowling does: hit the pocket with hook and you strike almost every time; go straight at the head pin and you leave splits.")}
<p data-a="up">One thing playtesting still got wrong: slow balls knocked over too many pins. Rev 23 makes the impulse a pin needs to wobble or fall depend on ball speed, so a 12 mph roll down the middle no longer scatters the rack. The simulation below shows three throws through the real RTL. A 17.5 mph hook knocks down 6, a 12 mph centre roll only 2, and an 18 mph head-on ball 7, with the fall and wobble limits rising from 600 and 150 to 2,999 and 1,349 for the slow throw.</p>
{fig("media/su23-ann-phys-rev23.jpg", 1800, 972, "Vivado simulator waveform of three throws: speed, spin, fall and wobble limits, ball position, pin events and the standing-pin mask", "Physics testbench, rev 23: speed-dependent fall and wobble limits across three throws (annotated by hand).")}
{gallery([fig("media/su3-impact.jpg", 1054, 594, "Pin camera: the ball reaching the pins", "The pin camera at impact."),
          fig("media/su3-split.jpg", 1054, 594, "A split left standing after a throw", "Not every hit is a strike anymore.")])}
</section>

<section id="renderer" data-toc="3D renderer">
<span class="sn">05 · Graphics</span><h2>3D with no frame buffer</h2>
<p data-a="up">There's no frame buffer and no pre-drawn lane. The renderer <b>races the beam</b>: it computes each pixel's color just before the HDMI output needs it. A pinhole camera looks down the lane, and because every row of the floor sits at a single depth, the hardware only needs one divide and one multiply per row, done during the previous line.</p>
{chain([("Per frame", "project ball + 10 pins"), ("Per row", "depth, world Y, board step"), ("Per pixel", "board, gutter, lane, wall"), ("Objects", "sphere ball, lathe-profile pins"), ("Depth rank", "nearest first"), ("HDMI", "5-clock latency")])}
<p data-a="up">The ball is a shaded sphere with a highlight and three rolling finger holes; pins are drawn from a lathe profile, so they can tilt and lie down; every object casts an ellipse shadow. The camera follows the ball down the lane, and strikes replay in slow motion from a low pin camera. Because the physics is deterministic, the replay reproduces exactly the same pin action.</p>
{gallery([fig("media/su3-rtlsim-setup.png", 640, 480, "Frame rendered by the RTL simulation: aim view with scoreboard", "Before it ever ran on the board: a frame rendered by the RTL in simulation."),
          fig("media/su3-rtlsim-pins.png", 640, 480, "Simulated pin-deck frame with the ball among falling pins", "The same simulation at the pin deck: 17.2 mph, ball among falling pins.")])}
</section>

<section id="cpu" data-toc="CPU opponent">
<span class="sn">06 · Opponent</span><h2>A CPU that plans with physics</h2>
<p data-a="up">The menu offers practice, two-player, versus-CPU and Chaos mode, plus a settings page. The CPU works like a person: pick an aim, then execute it with human-like error.</p>
{beats([("Easy", "Aims straight at the head pin, with a lot of error."),
        ("Medium", "Plays the pocket with a hook and has a spare plan that targets the front-most standing pin."),
        ("Hard", "Freezes the screen and tries 33 candidate throws (start line, angle, speed and spin) in the real physics engine, each with two random seeds: 66 dry runs. It keeps the throw whose worse result is best, breaking ties on the total, so it picks throws that work reliably instead of ones that got lucky once.")])}
{fig("media/su23-phys-cpu-diagram.jpg", 1800, 1111, "Diagram: one 240 Hz physics substep on the left, and the Hard CPU THINK loop that reuses the same engine on the right", "Left: one physics substep. Right: the Hard CPU's THINK loop, which reuses the same engine for its dry runs.")}
{fig("media/su23-ann-cpu-A.jpg", 1800, 972, "Vivado simulator waveform of a CPU turn: stage enters THINK, display_hold and dry assert, cand counts to 66, best_pins reaches 10", "CPU testbench: in THINK (stage 8) the display is held while the candidate counter runs through all 66 simulations; the best plan knocks down all 10 pins.")}
{fig("media/su3-menu.jpg", 1054, 594, "Menu: mode CPU demo, CPU hard, oil long hook", "The menu: mode, CPU level and oil pattern.")}
</section>

<section id="rev23" data-toc="Rev 23">
<span class="sn">07 · Rev 23</span><h2>Cutting the processor, finishing the game</h2>
<p data-a="up">Rev 12 was playable but full: 91% of the LUTs and under a nanosecond of timing slack. The last eleven revisions went into making room and then spending it on the parts that make it a game.</p>
{beats([("No processor", "The MicroBlaze, USB and UART from the Lab 6 starting point were removed. Nothing in the game needed them. Dropping them and their clock wizard, plus rewrites of the game, physics and renderer, took the design from 29,773 LUTs to 22,872."),
        ("Chaos mode", "Four arcade levels with walls, ice and a jump, each with its own target score, a lives counter and a LEVEL CLEAR card. The same physics engine handles the hazards."),
        ("Real audio", "A 12 kHz mixer combines three sources: lossless Rice-coded effects (a rolling sound whose pitch follows ball speed, pin impacts whose volume follows the hit, and strike and gutter clips), a 22.9 s recorded song decoded from block RAM by an IMA ADPCM decoder, and our own FM melody. Music ducks under the effects, then echo and volume are applied before an 8-bit PWM output."),
        ("Feel fixes", "Speed-dependent pin limits for slow balls, an inverted and wider spin range, a SETTINGS screen and full tenth-frame bonus-ball scoring.")])}
{fig("media/su23-chaos-frame.jpg", 640, 480, "Chaos mode level 3, Hop Over: a hazard barrier across the lane, lives as hearts, score 18 in 3 shots", "Chaos level 3, rendered by the RTL in simulation: jump the barrier.", cls="narrow")}
{fig("media/su23-ann-audio-A.jpg", 1800, 972, "Vivado simulator waveform of the audio mixer: ball speed rising from 12 to 20 mph, hit and impact cues, and the PWM output", "Audio testbench: raising ball speed from 12 to 20 mph speeds up the rolling sound, then hit and impact cues play.")}
</section>

<section id="process" data-toc="How we built it">
<span class="sn">08 · Process</span><h2>23 revisions, measured every time</h2>
<p data-a="up">Every revision was a numbered bitstream with its own timing and utilization report, so we always knew what a change cost. Rev 12 nearly filled the chip; rev 23 does more with less. DSP use rose from 27 to 88 with the rewrites:</p>
<div class="bars" data-a="up"><h3>FPGA usage, final build (rev 23)</h3>
<div class="row"><span>LUTs</span><div class="track"><div class="fill" style="--w:70.2"></div></div><span class="v">22,872 · 70%</span></div>
<div class="row"><span>Block RAM</span><div class="track"><div class="fill" style="--w:74.7"></div></div><span class="v">56 of 75</span></div>
<div class="row best"><span>DSP slices</span><div class="track"><div class="fill" style="--w:73.3"></div></div><span class="v">88 of 120</span></div></div>
{beats([("Golden model first", "Python models for physics and swing detection came before the RTL, so every hardware result had something to be checked against."),
        ("Regression tests", "xsim testbenches for the I²C link, swing detection, game flow, physics, the CPU's THINK loop, Chaos mode, the renderer and audio, plus native C tests covering every legal tenth-frame score. Every waveform on this page comes from those runs."),
        ("Telemetry on a switch", "Through revision 11, flipping SW0 streamed raw Nunchuk data over UART at 200 Hz with no change to the game build. Rev 12 dropped the logger to fit the chip."),
        ("Timing closed", "The first rev 12 build needed 34,055 LUTs, more than the chip has, and closed at +0.711 ns after trimming. Rev 23 uses 6,901 fewer LUTs and meets timing with +4.882 ns of slack on the 25.2 MHz pixel clock (about 28.7 MHz maximum), at 0.394 W instead of 0.550 W.")])}
<h3 data-a="up">Swing Lab: seeing the acceleration</h3>
<p data-a="up">Three axes of raw accelerometer counts are hard to reason about, and the swing detector had to turn them into a speed, a spin and a release moment. So I built Swing Lab, my own real-time 3-axis acceleration simulator. It reads the board's 200 Hz UART stream and drives a 3D bowler live: g-force, arm angle and wrist roll, with the swing phase tracked from aim through backswing, forward swing, follow-through and release. Two poses calibrate it (arm down, arm forward), and every throw is scored for speed, spin and release angle.</p>
<p data-a="up">The other half of the tool is data. Each swing can be recorded, labeled by throw type and exported as CSV, and those recordings are what I fit the Python golden model's swing detection to. The RTL was then checked against that model, so the thresholds on the board trace back to real throws rather than guesses.</p>
<figure class="hero-video" data-a="zoom"><video controls playsinline muted preload="none" width="1440" height="750" poster="media/su-telemetry.jpg" aria-label="Swing Lab visualizing a live swing from the FPGA's UART stream"><source src="strike-urbana-demo-2.mp4" type="video/mp4"></video><figcaption>Swing Lab connected to the board at 200 Hz: the bowler follows the real arm while the panel tracks g-force, arm and wrist angle and records the labeled throw.</figcaption></figure>
<p class="note" data-a="up">Some modules and tools were AI-assisted and are cited in the code, per course policy.</p>
</section>

<section id="bench" data-toc="On the bench">
<span class="sn">09 · Hardware</span><h2>On the bench</h2>
{fig("strike-urbana-board.jpg", 1284, 1712, "Urbana FPGA board wired to the Nunchuk breakout", "The Urbana board with the Nunchuk breakout on its I²C header.")}
</section>

<section id="lessons" data-toc="What I learned">
<span class="sn">10 · Reflection</span><h2>What I'd tell myself at version 1</h2>
{beats([("Write down what's wrong before fixing it", "The four problems from version 1 became the spec for version 2, and every module traces back to one of them."),
        ("Model it in software, then prove the hardware matches", "A bit-exact golden model made a 500-line physics engine debuggable. Without it, 'the pins look wrong' has no answer."),
        ("Next: learn the swing", "Train a classifier on the recorded swings and run it in fixed point on the FPGA, replacing hand-tuned thresholds.")])}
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
{callout("What broke, and why it wasn't the codec", "The first encode/decode round trip kept the <em>shape</em> of our test signals (superimposed sine waves) but shrank their amplitude by roughly 100×. Codec2 is a speech model, not a general audio codec: it reconstructs voices, not tones. Once we fed it real speech, voice came through intelligibly. The lesson: test a model with the kind of data it was built for before debugging it.", "warn")}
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
{beats([("Codec2 is in the firmware build", "Cross-compiled with CMake into the F446RE project, and intelligible on real speech."),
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
{fig("media/evc-vehicle-architecture.jpg", 1600, 708, "Vehicle architecture: ZED 2i stereo camera and planned LiDAR into an NVIDIA Jetson Nano running teleop, controls and camera nodes, linked over 2.4 GHz Wi-Fi to an Ubuntu PC running perception and planning nodes, and over CAN to the car or simulator", "The car's compute split: the Jetson Nano on the vehicle runs teleop, controls and the ZED camera; perception and planning run on a GPU PC over Wi-Fi; CAN reaches the car or the simulator.", credit="Illini EV Concept autonomous team")}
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
{fig("media/evc-nav2-costmap.jpg", 1412, 812, "RViz with Nav2 active: costmap rings around obstacles, a cloud of AMCL particles around the robot, and a planned path curving to the goal", "What checking a path looks like in RViz. Obstacles are inflated into cost rings, the green cloud is AMCL's guess at where the robot is, and the red line is the global plan. This run: 2.87 m to go, zero recoveries.", credit="Illini EV Concept applied group, spring 2025")}
</section>

<section id="applied" data-toc="Applied &amp; EOH">
<span class="sn">05 · Applied</span><h2>Making the stack something people could watch</h2>
<p data-a="up">In spring 2025 the subteam split into a research group, which compared detectors (YOLO, RetinaNet, CenterNet), and an applied group, which built the ROS 2 side. I was on the applied side: getting ROS 2 Humble running on Ubuntu 22.04, learning the node and topic tooling, and preparing the simulated navigation demo the team showed at its Engineering Open House booth in April 2025.</p>
{callout("Why simulation first", "A full-size car is slow and expensive to test on. In simulation you can replay the same scene, change one thing, and see exactly what the planner does, which is the only way to check paths for collisions one by one.")}
</section>

<section id="next" data-toc="What came next">
<span class="sn">06 · Next</span><h2>From the car to the radio</h2>
<p data-a="up">After a year in autonomy I moved to the embedded subteam to work on hardware that ships on the car: the <a href="lora-radio.html">driver radio over LoRa</a>. Autonomy continued separately at SIGRobotics, where I race 1/10-scale cars in <a href="f1tenth.html">F1TENTH</a>.</p>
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
{fig("media/bm-intern-team.jpg", 1600, 900, "Summer 2026 intern class in front of the Atlas Copco and BeaconMedaes building", "The summer 2026 intern class outside the Rock Hill office.")}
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
<span class="sn">01 · The problem</span><h2>Warehouses have data, not decisions</h2>
<p class="lead" data-a="up">Through URSA (Undergraduate Research in Scientific Advancement), four of us, mentored by Reva Baglane in Industrial Engineering, asked a simple question: can a low-cost Arduino and Python system monitor a warehouse in real time, without RFID tags or cloud platforms?</p>
{numbers([("3,204", "inventory items analysed"), ("3,084", "alerts generated (96.3%)"), ("870", "items at stockout risk"), ("10–15%", "sensor variation found")])}
{fig("media/ursa-poster.jpg", 1600, 1037, "Supply Chain Monitoring System research poster", "Our URSA poster: Supply Chain Monitoring System.")}
</section>
<section id="award" data-toc="Best Presentation">
<span class="sn">02 · Recognition</span><h2>Best Presentation</h2>
<p data-a="up">Only 28 of 506 applicants (about 5.5%) were selected for URSA's Fall 2025 cohort. After 16 weeks of work, our project won <b>Best Presentation</b> at the URSA Research Symposium on December 8, 2025.</p>
{gallery([fig("media/ursa-award.jpg", 800, 1200, "The team receiving the Best Presentation award on stage", "Receiving the award with our mentor and the URSA organisers."),
          fig("media/ursa-team.jpg", 800, 600, "The team beside the poster", "Presenting the poster: Jacob Blakely, Reyna Alam, Chetan Tripathi and me."),
          fig("media/ursa-certificate.jpg", 800, 619, "Best Presentation certificate dated December 8, 2025", "The certificate.")])}
{fig("media/ursa-symposium.jpg", 800, 533, "The URSA symposium floor with posters and attendees", "The symposium floor.")}
</section>
<section id="analytics" data-toc="Phase 1 · Analytics">
<span class="sn">03 · Phase 1</span><h2>Simulating the warehouse in Python</h2>
<p data-a="up">We started with warehouse inventory data (stock levels, reorder points, reorder frequency, lead times and daily demand) and wrote rule-based checks that tag each item with an alert and a reason. Five alert types came out: <b>stockout risk</b>, <b>chronic understock</b>, <b>excess carrying cost</b>, <b>layout / picking issues</b> and <b>reorder now</b>.</p>
{chain([("Inventory data", "stock · demand · lead time"), ("Python rules", "pandas masks"), ("Alerts", "5 types, with reasons"), ("Node-RED", "reorder workflow")])}
<p data-a="up">The rules flagged <b>3,084 of 3,204 items (96.3%)</b>. Stockout risk was the most common problem (870 items, where the 7-day forecast exceeded current stock), driven by unstable demand and inconsistent reorder behaviour. Zone usage was uneven too: Zone D held 833 items against 775 in Zone C. Feeding forecasts and reorder points into a Node-RED workflow cut replenishment decision time by about 40%.</p>
</section>
<section id="edge" data-toc="Phase 2–3 · Sensors">
<span class="sn">04 · Phase 2–3</span><h2>Sensing the shelf itself</h2>
<p data-a="up">Records lag reality, so we built a physical prototype: an <b>HX711 load cell</b> and an <b>HC-SR04 ultrasonic sensor</b> on an Arduino detect item presence from weight and distance, with a green/red LED and a push button for local feedback. A cardboard warehouse bin stood in for a real shelf so we could test placement and environmental constraints.</p>
{chain([("HX711 load cell", "weight"), ("HC-SR04", "distance"), ("Arduino", "classify stock"), ("LEDs + button", "status at the bin"), ("MQTT", "to the dashboard")])}
{callout("What the prototype taught us", "Sensor placement and threshold calibration decided everything: readings varied 10–15% until calibrated. Once tuned, the load cell reliably distinguished full, partial and empty, and two LEDs turned out to be all the interface a shelf needs.")}
</section>
<section id="next" data-toc="What's next">
<span class="sn">05 · Next</span><h2>Adding eyes</h2>
<p data-a="up">The planned next step is visual verification: an Arducam SPI camera streaming JPEG frames over serial alongside sensor data, with OpenCV object detection cross-checking the visual count against weight. All on-device, so the system stays cheap and keeps data off the cloud.</p>
</section>
"""

# =================================================================== HACKILLINOIS
HK_ARCH = arch("hk", [
  dict(icon="rover", name="Arduino UNO", sub="motors · safety", title="Drives the rover and refuses to crash", role="Turns one-letter commands into motor PWM, and overrides them when something is in the way.",
       steps=["Listens on UART at 9600 baud for <code>F</code>, <code>B</code>, <code>L</code>, <code>R</code> or <code>S</code> and ignores every other byte. The last valid command keeps running.",
              "Drives two DC motors through a dual H-bridge. IN1–IN4 on pins 8–11 set direction, and ENA/ENB on PWM pins 5 and 6 set speed at 200/255 (about 78% duty).",
              "Fires the ultrasonic sensor every loop with a 30 ms echo timeout. Under 20 cm it overrides any command: stop, pivot right for 500 ms, stop again.",
              "Green LED while moving, red while stopped, so the state is readable from across the room."],
       specs=[("MCU", "Arduino UNO"), ("Driver", "Dual H-bridge, 4 direction + 2 PWM enable pins"), ("Speed", "PWM 200 / 255"), ("Sensor", "Ultrasonic, trig A0 · echo A1"), ("Safety", "Stop and turn under 20 cm"), ("Input", "UART 9600, 1 char per command")],
       code="if (distance &gt; 0 &amp;&amp; distance &lt; 20) {\n  stopMoving();  delay(200);\n  turnRight90(); delay(500);\n  stopMoving();  delay(300);\n}",
       note="Turns are timed, not measured. With no wheel encoders or IMU, a 500 ms pivot is roughly 90° on firm ground and less in loose sand."),
  dict(icon="cam", name="ESP32-CAM", sub="camera · Wi-Fi", title="Streams the sandbox and relays drive commands", role="The only board on Wi-Fi: it serves the camera feed and forwards drive commands to the Arduino.",
       steps=["Starts the OV2640 on the AI-Thinker pinout with a 20 MHz XCLK, capturing QVGA (320×240) JPEG frames at quality 10 into a single frame buffer.",
              "Joins Wi-Fi and serves an MJPEG stream on port 81 at <code>/stream</code>, sending each frame as one part of a <code>multipart/x-mixed-replace</code> response.",
              "Runs a second HTTP server on port 80. <code>/move?dir=F|B|L|R|S</code> is validated and forwarded to the Arduino as one UART byte. Anything else gets HTTP 400."],
       specs=[("Board", "AI-Thinker ESP32-CAM"), ("Sensor", "OV2640"), ("Frames", "QVGA JPEG, quality 10, 1 buffer"), ("Stream", "HTTP :81/stream, MJPEG"), ("Control", "HTTP :80/move"), ("Out", "UART, 1 byte per command")],
       code="if (dir == \"F\" || dir == \"L\" || dir == \"R\" ||\n    dir == \"S\" || dir == \"B\") {\n  Serial.write(dir.charAt(0));\n  server.send(200, \"text/plain\", \"Sent \" + dir);\n}",
       note="One frame buffer keeps latency low: each frame is grabbed, sent and returned before the next capture."),
  dict(icon="cpu", name="Raspberry Pi 5", sub="OpenCV · 16 GB", title="Finds the high ground in the contour colours", role="A Python and OpenCV loop that segments the warm contour bands, picks one target, and turns where it sits in the frame into servo angles.",
       steps=["Captures 640×480 at 30 fps with exposure and white balance locked, so the projected colours don't shift as the camera adapts.",
              "Converts to HSV and thresholds red in two bands (hue 0–10 and 170–180), because red wraps around the hue circle.",
              "Cleans the mask with a median blur, a morphological open and close, and one dilation.",
              "Finds contours and keeps blobs of 550–200,000 px² with aspect ratio 0.25–4 and circularity of at least 0.25.",
              "Scores each blob as area × circularity, minus 2 per pixel of distance from the last target, so it holds one high spot instead of jumping.",
              "Smooths the target with an exponential moving average (α = 0.7), ignores errors under 6 px, and converts pixel error to degrees using the lens's 60° × 45° field of view.",
              "Applies a 0.55 gain, rate-limits to 85°/s pan and 70°/s tilt, and sends <code>A,pan,tilt</code> at most 30 times a second, only when an angle moves by 0.05° or more.",
              "After losing the target for 0.45 s, it sweeps pan end to end at 35°/s while easing tilt back to centre."],
       specs=[("Stack", "Python · OpenCV · NumPy · pySerial"), ("Input", "640×480 @ 30 fps, fixed exposure/WB"), ("Segment", "HSV red, two hue bands"), ("Filter", "Area · aspect · circularity"), ("Control", "Gain 0.55 · EMA 0.7 · 6 px deadzone"), ("Out", "USB serial 115200, ≤ 30 Hz")],
       code="angle_x = (err_x / (w / 2)) * (H_FOV / 2)\nangle_y = (err_y / (h / 2)) * (V_FOV / 2)\npan  += PAN_DIR  * angle_x * 0.55\ntilt += TILT_DIR * angle_y * 0.55",
       note="Converting pixels to degrees through the field of view makes the gain lens-independent: the same 0.55 works whether the target is near the centre or the edge."),
  dict(icon="servo", name="ESP32", sub="servo PWM", title="Turns angles into servo pulses", role="A dedicated PWM board, so camera aiming never competes with Wi-Fi or vision for CPU time.",
       steps=["Reads serial into a line buffer, and throws the line away if it passes 80 characters (a corrupted or runaway line).",
              "Parses <code>A,pan,tilt</code>, rejects anything malformed, and clamps both angles to 0–180°.",
              "Drives two servos with hardware PWM through ESP32Servo at 50 Hz, mapping 0–180° to 500–2500 µs pulses on GPIO 18 (pan) and GPIO 19 (tilt).",
              "Replies <code>OK,pan,tilt</code> so the Pi can confirm what was applied."],
       specs=[("Library", "ESP32Servo, LEDC timers 0 and 1"), ("PWM", "50 Hz, 500–2500 µs"), ("Pins", "GPIO 18 pan · GPIO 19 tilt"), ("Protocol", "<code>A,PAN,TILT</code> @ 115200"), ("Power", "External regulated 5 V, common ground")],
       code="panServo.setPeriodHertz(50);\npanServo.attach(PAN_SERVO_PIN, 500, 2500);\n// A,92.50,88.70  -&gt;  clamp  -&gt;  write()",
       note="The servos run from their own 5 V supply with a shared ground. On the ESP32's rail, two servos starting at once can brown out the board."),
], [("F·B·L·R·S<br>UART", "l"), ("MJPEG<br>Wi-Fi", "r"), ("A,pan,tilt<br>USB serial", "r")],
"Click a board to see how it works.<span class=\"arch-dsk\"> Arrows show which way data flows.</span>", start=2)

S["hackillinois"] = f"""
<section id="brief" data-toc="The challenge">
<span class="sn">01 · The challenge</span><h2>Flatten a sandbox you can't see under</h2>
<p class="lead" data-a="up">John Deere Construction &amp; Forestry ran a sand-leveling challenge at HackIllinois 2026. Before anything gets built on a site, the ground has to be graded flat. The brief scaled that down: start from a hobby robot kit, add whatever motors, 3D-printed parts and compute you want, and level a sandbox hiding a mystery terrain shape underneath. We had about 36 hours, and our kit was the Easy tier, a SunFounder GalaxyRVR.</p>
{beats([("Levelness · 50 pts", "Judged 0–10 on how flat the sand ends up. A score under 5 means speed points don't count at all."),
        ("Speed · 30 pts", "Ranked against teams on the same kit, with a 10-minute cap."),
        ("Autonomy bonus", "+10 for an autonomous component, +20 if the machine levels entirely on its own."),
        ("Every touch costs", "−2 each time someone has to fix, swap or reposition anything mid-run, and the clock keeps running.")])}
{fig("media/hack-sandbox.jpg", 1200, 696, "The challenge sandbox with a projected colour height map showing raised sand and low pits, a GalaxyRVR rover at the far edge", "The judging sandbox. The projected colours show sand height, so you can see the hidden terrain. The rover at the back is a GalaxyRVR, the same kit we used.")}
</section>

<section id="system" data-toc="System">
<span class="sn">02 · Architecture</span><h2>See the high spots, then drive to them</h2>
<p data-a="up">Four boards, each with one job. The judging sandbox projects contour colours onto the sand by height, with blue in the pits and warm red–brown on the highest ground. An <b>ESP32-CAM</b> streams that view over Wi-Fi to a <b>Raspberry Pi 5 (16 GB)</b>, which runs an OpenCV pipeline to find the red high spots and keep the camera locked on them. The Pi sends pan and tilt angles to a second <b>ESP32</b> that generates the servo PWM. Drive commands go through the ESP32-CAM's web endpoint to the <b>Arduino</b> that runs the motors and the ultrasonic safety stop.</p>
{HK_ARCH}
<p data-a="up">We built it as modules so the plow, camera mount and electronics could each be swapped on their own. The judges' design notes credited the framing (leveling is a real problem in construction and farming), our research into how industry grades ground, and our planned and simulated path for the rover.</p>
{callout("Always keep a way out", "The rover drives its path autonomously, but a manual override can take control at any time. In a 36-hour build, that fallback is what lets you finish a run when the autonomy gets stuck.")}
{gallery([fig("media/hack-rover.jpg", 1400, 1049, "GalaxyRVR rover on the assembly manual, wired to the controller board with blue underglow", "Mid-build: the GalaxyRVR chassis wired up on top of its own assembly manual."),
          fig("media/hack-rover-cam.jpg", 720, 1280, "Close-up of the rover's ESP32-CAM, ultrasonic sensor and IR sensor modules", "The rover's eyes: ESP32-CAM above the ultrasonic and IR sensor modules.")])}
</section>

<section id="results" data-toc="Results">
<span class="sn">03 · Results</span><h2>Level and fast, but we touched it too often</h2>
<p data-a="up">Our run finished in 6:35. From the judges' scoring sheet:</p>
{numbers([("36.4 / 50", "levelness"), ("28 / 30", "speed"), ("+10", "autonomy bonus"), ("73.0", "total score")])}
{callout("What cost us", "We had to step in 9 times during the run, at −2 each. That's 18 points lost, nearly double what the autonomy bonus earned us. The rover could level, but it couldn't get itself out of trouble.", "warn")}
<p data-a="up"><b>What I'd change:</b> close the loop. The contour map already knew where the sand was still high, but recovery wasn't automatic. Stall detection from motor current, a scripted back-off-and-retry when the plow digs in, and re-planning from the latest contour map would have saved most of those touches. Those 18 points would have taken us from 73.0 to 91.0, ahead of every team but the winner.</p>
</section>
"""

# =================================================================== ECE 385
S["ece385"] = f"""
<section id="path" data-toc="The path">
<span class="sn">01 · The path</span><h2>Every lab added one layer</h2>
<p class="lead" data-a="up">ECE 385 starts with chips on a breadboard and ends with a system-on-chip. Each lab added one layer of abstraction, and the final project, <a href="strike-urbana.html">Strike Urbana</a>, started from the Lab 6 MicroBlaze, USB and HDMI system and ended with no processor at all.</p>
{chain([("Lab 2 · Logic", "TTL → 8-bit RTL"), ("Lab 3 · Timing", "16-bit adders"), ("Lab 5 · CPU", "SLC-3.2"), ("Lab 6 · SoC", "MicroBlaze + USB/HDMI"), ("Lab 7 · AXI", "HDMI text IP")])}
</section>

<section id="logic" data-toc="Breadboard to RTL">
<span class="sn">02 · Logic processor</span><h2>From wires to code</h2>
<p data-a="up">Lab 2.1 had no FPGA at all: a bit-serial logic processor built from <b>13 TTL chips</b> on a breadboard. Two 74HC194 shift registers hold the 4-bit operands A and B. Each clock, one bit from each goes through NAND, NOR and XOR gates plus inverters, and a <b>74HC151 8:1 multiplexer</b> picks one of <b>8 bitwise operations</b> with the function switches F2–F0. A 74HC153 dual 4:1 multiplexer routes the result back: keep both registers, write it into A or B, or swap them. A 74HC161 counter and a 74HC74 flip-flop form a two-state Mealy FSM, derived with K-maps and built in NAND logic, that runs exactly four shifts per Execute press. A smaller circuit, traded for more cycles.</p>
<p data-a="up">Lab 2.2 rebuilt the same architecture at 8 bits in SystemVerilog on the Urbana board's FPGA, checked in simulation and with a Vivado debug core on the hardware.</p>
{gallery([fig("media/ece385-ttl-fritzing.jpg", 400, 268, "Fritzing breadboard layout of the logic processor", "The plan: the full wiring laid out in Fritzing before touching a wire."),
          fig("media/ece385-ttl-board.jpg", 320, 330, "The physical breadboard with labelled TTL chips", "The reality: the same circuit on a Digilent breadboard, every chip hand-labelled.")])}
<p data-a="up">Wiring it by hand is the best argument for RTL I know. All three bugs were physical: the NOR output never reached the multiplexer, F2–F0 were wired to its select lines in reverse order, and wires worked loose as the board filled up. I found each one by building and testing one unit at a time, with hardwired inputs, and probing chip by chip.</p>
</section>

<section id="adders" data-toc="Timing study">
<span class="sn">03 · Timing</span><h2>Three adders, one race</h2>
<p data-a="up">Lab 3, now on the FPGA: three <b>16-bit adders</b> in SystemVerilog (ripple-carry, carry-select and carry-lookahead), each taken through Vivado synthesis, implementation, timing and power analysis on the Urbana board's Spartan-7. Carry-lookahead was fastest, at a cost.</p>
<div class="bars" data-a="up"><h3>Critical path · shorter is better</h3>
<div class="row"><span>Ripple</span><div class="track"><div class="fill" style="--w:89"></div></div><span class="v">7.121 ns</span></div>
<div class="row"><span>Select</span><div class="track"><div class="fill" style="--w:71.3"></div></div><span class="v">5.705 ns</span></div>
<div class="row best"><span>Lookahead</span><div class="track"><div class="fill" style="--w:57.6"></div></div><span class="v">4.611 ns</span></div></div>
<p data-a="up">With a 10 ns clock, the slack works out to <b>140, 166 and 211.6 MHz</b> maximum frequency, for <b>88, 95 and 111 LUTs</b>. Power was a wash at about 0.083 W each. A 35% shorter critical path for 23 extra LUTs: the first time I saw timing as a design choice rather than a number on a report.</p>
</section>

<section id="cpu" data-toc="Multi-cycle CPU">
<span class="sn">04 · CPU</span><h2>An LC-3 that runs real programs</h2>
<p data-a="up">I completed the SLC-3.2 datapath (register file, ALU, PC, IR and memory registers on a shared 16-bit bus) and the control FSM that walks each instruction through fetch, decode and execute. Verification meant running whole programs, like a sort, and reading the trace.</p>
<p data-a="up"><a href="slc3.html">Read the full CPU write-up →</a></p>
</section>

<section id="soc" data-toc="AXI HDMI peripheral">
<span class="sn">05 · SoC</span><h2>My first custom AXI peripheral</h2>
<p data-a="up">Lab 7, with my lab partner: an 80×30 text display controller packaged as our own <b>AXI4-Lite</b> IP for MicroBlaze, driven by a C driver in Vitis. Week 1 (IP v1.0) kept the text in 600 register-backed VRAM words with two global colours. Week 2 (IP v2.0) moved it into a <b>1,200-word dual-port BRAM</b>, one port for AXI reads and byte-enabled writes and one for the pixel clock, so the bus and the 640×480 HDMI renderer never contend, and added a 16-entry RGB444 palette at 0x2000 with per-character foreground and background colours.</p>
{fig("video-pipeline.png", 900, 408, "Text controller datapath with AXI, dual-port BRAM, glyph lookup and HDMI", "The text controller's datapath.")}
</section>
"""

# =================================================================== SLC-3 (ECE 385 Lab 5)
S["slc3"] = f"""
<section id="goal" data-toc="The goal">
<span class="sn">01 · The goal</span><h2>Make a CPU run real programs</h2>
<p class="lead" data-a="up">Lab 5 hands you an incomplete core for the SLC-3.2, a cut-down LC-3, and a stack of test programs. The job is to finish the datapath and the instruction state machine until the board runs them: reading switches, writing the hex display, multiplying numbers and sorting a list in memory. I built it alone in SystemVerilog and Vivado for an AMD Spartan-7 board.</p>
{numbers([("16-bit", "datapath"), ("9", "instructions"), ("26", "FSM states"), ("100 MHz", "timing met")])}
</section>

<section id="datapath" data-toc="Datapath">
<span class="sn">02 · Datapath</span><h2>One bus, four drivers, no tristates</h2>
<p data-a="up">Every register transfer goes over one shared 16-bit bus. The textbook LC-3 drives that bus with four tristate buffers. FPGA fabric has no internal tristates, so I built it as a priority mux: whichever of <b>GatePC</b>, <b>GateMDR</b>, <b>GateALU</b> or <b>GateMARMUX</b> the control unit raises picks the value on the bus.</p>
<p data-a="up">Around the bus sit an 8×16 register file, an ALU (add, and, not, pass-through), the PC with a three-way next-PC mux (PC+1, branch target, or bus value), and an address adder fed by sign-extended 6-, 9- and 11-bit offsets from the instruction. Condition codes (N, Z, P) are set from whatever lands on the bus, and the branch-enable bit is computed during decode, so a branch only needs one extra state to decide.</p>
{fig("lc3-datapath.png", 1233, 1307, "SLC-3 datapath: PC, register file, ALU, address adder, MAR/MDR and the shared bus", "The course's reference datapath for SLC-3 (ECE 385 handout). The RTL that implements it is mine.")}
</section>

<section id="control" data-toc="Control FSM">
<span class="sn">03 · Control</span><h2>A state machine that waits for memory</h2>
<p data-a="up">The control unit is a Moore FSM. Each state sets the load enables, bus gate and mux selects for one clock, and every signal has a default so no latches are inferred. Every instruction starts with the same fetch:</p>
{chain([("State 18", "MAR ← PC, PC ← PC+1"), ("33 ×3", "wait for BRAM"), ("State 35", "IR ← MDR"), ("State 32", "decode, compute BEN"), ("Execute", "1–4 states")])}
{callout("Block RAM isn't instant", "On-chip memory is synchronous and has an output register, so data shows up cycles after the address does. The starter code hinted at this, so I gave both memory reads (instruction fetch and LDR) three wait states before MDR is used.")}
{callout("What broke", "The first simulations still fetched from the wrong addresses and produced wrong results. I traced PC, MAR, the bus and the register file cycle by cycle in the waveform, found where the datapath was routing the wrong value, and fixed it until every test program's checkpoints matched.", "warn")}
<p data-a="up">The decoder supports <b>ADD</b> and <b>AND</b> (register or 5-bit immediate), <b>NOT</b>, conditional <b>BR</b>, <b>JMP</b>, <b>JSR</b>, <b>LDR</b>, <b>STR</b>, and a <b>PAUSE</b> instruction that shows a checkpoint on the LEDs and waits for the Continue button. Unknown opcodes halt the core.</p>
</section>

<section id="verify" data-toc="Verification">
<span class="sn">04 · Verification</span><h2>Seven programs, each with a known answer</h2>
<p data-a="up">One testbench runs any of the seven lab programs. It loads the start address, presses Run, sets the switches and presses Continue at each PAUSE checkpoint, like a person at the board would, then waits for the expected value on the hex display.</p>
{beats([("XOR from AND and NOT", "x00F0 XOR x0F0F must display x0FFF."),
        ("Multiplier", "7 × 59 must display 413 (x019D)."),
        ("Self-modifying code", "The program rewrites its own PAUSE instruction, so checkpoint xC02 must come back as xC03."),
        ("Bubble sort", "Sorts 16 words in memory, then steps through the display. The bench checks all 16 values in ascending order.")])}
<p data-a="up">Tests 3–7 run on an accelerated simulation clock so they finish inside Vivado's default 1,000 ns run.</p>
{fig("lc3-waveform.png", 2048, 1065, "Simulation waveform of the sort program: PC and IR stepping through the loop, with the 16 sorted values in memory", "Sort program in simulation. The memory row near the bottom holds the 16 values in sorted order.")}
{callout("What I'd change", "The bench waits for the right value instead of asserting on it, so a bug shows up as a simulation that never finishes, not a clear failure. Next time: a timeout and an $error on every checkpoint.", "warn")}
</section>

<section id="impl" data-toc="On the FPGA">
<span class="sn">05 · Implementation</span><h2>Small, and closes timing at 100 MHz</h2>
<p data-a="up">Implemented on a Spartan-7 (xc7s50) with a 100 MHz clock, the design meets timing with <b>+0.566 ns</b> of worst-case setup slack and no failing endpoints out of 963. The whole CPU, including the I/O bridge and hex display drivers, uses a sliver of the chip.</p>
{numbers([("400", "LUTs (1.2%)"), ("349", "flip-flops (0.5%)"), ("1", "block RAM tile"), ("85 mW", "total on-chip power")])}
<p data-a="up">Figures are from Vivado's post-route timing, utilization and power reports. The source code isn't public because of course policy, but it's <a href="mailto:aryan15@illinois.edu?subject=SLC-3%20source%20code">available on request</a>.</p>
</section>

<section id="next" data-toc="Where it led">
<span class="sn">06 · Next</span><h2>From writing a CPU to integrating one</h2>
<p data-a="up">After building a processor by hand, the next labs swapped it for AMD's MicroBlaze and moved to memory-mapped peripherals. Knowing what a bus transaction costs in cycles made the <a href="ece385.html#soc">AXI4-Lite HDMI controller</a> much easier to reason about. <a href="strike-urbana.html">Strike Urbana</a> then went the other way: its game runs entirely in RTL, with the MicroBlaze kept only for USB and UART.</p>
</section>
"""

# =================================================================== ECE 364
S["ece364"] = f"""
<section id="why" data-toc="Why it matters">
<span class="sn">01 · Context</span><h2>The math under the models</h2>
<p class="lead" data-a="up">ECE 364 is where the vision models I'd been using in robotics stopped being black boxes. The image-classification labs in PyTorch asked one question over and over: <em>what does the network actually learn, and when does it break?</em></p>
{fig("media/ece364-resnet-filters.png", 1306, 350, "64 first-layer filters of a pretrained ResNet-18", "The 64 first-layer filters of a pretrained ResNet-18: edge detectors at every angle and colour blobs, learned, not designed.")}
</section>
<section id="shift" data-toc="Why CNNs win">
<span class="sn">02 · Architecture</span><h2>Move the picture, break the MLP</h2>
<p data-a="up">Train on clothing images at one position, then test them shifted. A multilayer perceptron starts near 87% and collapses toward chance (~15%) after a four-pixel shift, because every pixel has its own weight. A CNN flattened into a fully connected layer fails the same way. Add global average pooling and the CNN holds around 80% at every shift: convolution plus pooling makes it care <em>what</em> is in the image, not <em>where</em>.</p>
{fig("media/ece364-shift.png", 978, 525, "Test accuracy versus diagonal shift for MLP and CNN variants", "Trained at one position, tested shifted: only the CNNs with global average pooling survive.")}
{fig("media/ece364-augment.png", 1198, 515, "Grid of augmented clothing images", "Augmentation is the other fix: show the model the variations you expect it to see.")}
</section>
<section id="adversarial" data-toc="Fooling the model">
<span class="sn">03 · Robustness</span><h2>A 5% nudge in the wrong direction</h2>
<p data-a="up">The most unsettling result: a model that calls an image a <b>pullover with 92% confidence</b> calls it a <b>shirt with 94% confidence</b> after a change of at most 0.05 per pixel, invisible to a person. The trick (FGSM) pushes every pixel slightly in the direction that increases the loss.</p>
{fig("media/ece364-adversarial.png", 1045, 373, "Original pullover image, the amplified adversarial change, and the adversarial image classified as a shirt", "Original, the change (amplified), and the fooled prediction.")}
<p data-a="up">Random noise of the same size barely matters: accuracy only falls from about 88% to 85% at ε = 0.10. In the adversarial direction it falls to 18%, and to near zero at 0.20. Direction matters far more than size, which is exactly why I evaluate perception models on more than one clean test set.</p>
{fig("media/ece364-fgsm.png", 978, 503, "Accuracy versus perturbation size for FGSM and random directions", "Accuracy under a tiny, targeted change vs. random noise of the same size.")}
</section>
<section id="carry" data-toc="Where it carries">
<span class="sn">04 · Takeaway</span><h2>Where this shows up in my work</h2>
{beats([("Perception on the car", "Checking YOLOv8 by IoU and mAP, then looking at where boxes fail, comes straight from these labs."),
        ("Swing classification", "The labeled swings recorded off the Strike Urbana FPGA are the dataset for the next model I want to build.")])}
</section>
"""
