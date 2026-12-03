# Portfolio design plan · v3 (story-first)

Working notes for aryan47230.github.io. Every page follows this file.

## What changed from v2 and why

v2 was an FPGA lab notebook: timing diagrams, lab figures, RTL detail on every page. Aryan's feedback:
it reads narrow and the lab figures are filler. His real range is **hardware ↔ AI**: embedded firmware,
autonomy, validation, full-stack leadership, plus ECE 385 / ECE 364.

v3 rules:
1. **Stories, not notes.** Every experience page reads like a short article: the problem, what made it hard,
   what Aryan did, what broke, what he'd do next. Facts from LinkedIn + resume only.
2. **One showcase.** Strike Urbana (ECE 385 final project) is the hero project. Two more are direct links on
   the home page: **LoRa voice radio** (EV Concept embedded) and **YOLOv8 autonomy stack** (EV Concept autonomy).
3. **Visuals that explain.** Real photos/videos from the team Discords and the bench. Where there is no photo,
   draw the system as an inline SVG diagram (signal chain, ROS graph). No lab-report screenshots as decoration.
4. **The resume is generated for the role.** `/resume.html?role=<id>` renders a one-page, printable resume from
   the same data, choosing and ordering bullets by role tags. No single "portfolio resume".
5. **Lenses, not separate sites.** Home leads with the through-line (*building where hardware meets AI*),
   role pages (`/for/<role>`) reorder the same content for a recruiter.
6. NDA: BeaconMedaes internship is described only at resume level (no screenshots, no internals).

## Role families (drive lenses + resumes)

| id | Label | Roles it covers | Lead stories |
|---|---|---|---|
| `hw` | Hardware & FPGA | FPGA, ASIC/RTL, design verification, post-silicon validation | Strike Urbana, ECE 385, BeaconMedaes validation |
| `embedded` | Embedded & firmware | Embedded SW, firmware, HIL test | LoRa radio, BeaconMedaes, Inventory edge sensing |
| `ai` | AI / ML engineering | ML eng, CV, AI eng, MLOps | YOLOv8 stack, ECE 364, Inventory analytics |
| `robotics` | Robotics | Robotics, autonomy, CV | YOLOv8 stack, SIGRobotics, HackIllinois rover |
| `swe` | Software & platforms | SWE, full-stack, FDE, infra | CS124H platform, Web lead, BeaconMedaes CI |

## Content inventory

| Story | Org | When | Family tags |
|---|---|---|---|
| Strike Urbana (showcase) | ECE 385 | Fall 2026 | hw, embedded |
| ECE 385 lab series (CPU, adders, AXI HDMI) | ECE 385 | Fall 2026 | hw |
| LoRa driver radio (Codec2 on STM32) | Illini EV Concept | Jan 2026 – now | embedded, hw |
| Autonomous driving stack (YOLOv8, A*) | Illini EV Concept | Jan – Dec 2025 | ai, robotics |
| Safety stack (PID, Follow-the-Gap, iTTC) | SIGRobotics | Jan 2026 – now | robotics, embedded |
| Firmware & software QA (NDA) | BeaconMedaes | Jun – Aug 2026 | embedded, hw, swe |
| CS124H course lead + platform | Siebel School | Jan – Aug 2026 | swe, ai |
| Web dev team lead (check-in system) | Siebel School | Aug 2025 – Aug 2026 | swe |
| NutriIllini PM | CS124H | Aug – Dec 2025 | swe |
| AI inventory automation | URSA / John Deere data | Aug – Dec 2025 | ai, embedded |
| HackIllinois rover | John Deere track | Feb 2026 | robotics, embedded |
| ECE 364 ML notebook | ECE 364 | Fall 2026 | ai |

Dropped: Game of Life, exoplanets, standalone lab pages (folded into one ECE 385 story).

## Visual system (kept from v2)

Archivo / IBM Plex, Illini-orange band, blueprint paper, dark mode, view transitions, scroll reveals.
Removed: AXI timing diagram, skills-by-FPGA-project matrix. Added: role switcher, story layout
(pull quotes, "what broke" callouts, numbered beats), inline SVG system diagrams, media gallery.

## Build

`python tools/build.py` renders every page from `tools/content.py`. Assets are cache-busted with a content hash.
