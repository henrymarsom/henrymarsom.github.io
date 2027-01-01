# QubeSat project page
FONT = 'style="font: 500 13px/1 Archivo, system-ui, sans-serif; color: currentColor"'
ARROW = '<defs><marker id="{id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>'

SEQUENCE_SVG = f'''<svg viewBox="0 0 760 170" role="img" aria-label="One measurement: a laser pulse polarizes the spins, a pi-over-two radio pulse starts free precession for a time tau, a second pi-over-two pulse stops it, and a laser pulse reads the result." {FONT}>
<g fill="none" stroke="currentColor" stroke-width="1.2">
  <path d="M90 62H130V30H230V62H560V30H660V62H740"/>
  <path d="M90 132H270V100H300V132H490V100H520V132H740"/>
  <path d="M308 150H482" stroke-dasharray="3 4"/>
</g>
<g fill="currentColor">
  <text x="14" y="50">Laser</text><text x="14" y="120">Radio</text>
  <g text-anchor="middle">
    <text x="180" y="22">Polarize</text><text x="610" y="22">Read</text>
    <text x="285" y="92">&#960;/2</text><text x="505" y="92">&#960;/2</text>
    <text x="395" y="125" font-style="italic">&#964;</text>
    <text x="395" y="166" opacity=".7">free precession</text>
  </g>
</g>
</svg>'''

PAYLOAD_SVG = f'''<svg viewBox="0 0 760 250" role="img" aria-label="Payload section: a 520 nanometre laser diode shines through two lenses into the diamond, which sits between two ring magnets with a loop antenna beside it; red fluorescence passes a 600 nanometre longpass filter to the photodiode." {FONT}>
<g fill="none" stroke="currentColor" stroke-width="1.2">
  <rect x="20" y="104" width="90" height="42"/>
  <path d="M170 92Q182 125 170 158Q158 125 170 92Z"/><path d="M230 92Q242 125 230 158Q218 125 230 92Z"/>
  <rect x="305" y="60" width="140" height="26"/><rect x="305" y="164" width="140" height="26"/>
  <rect x="363" y="113" width="24" height="24" stroke-width="1.8"/>
  <circle cx="375" cy="125" r="30" stroke-dasharray="4 3"/><path d="M397 104L470 62"/>
  <rect x="520" y="96" width="10" height="58"/>
  <rect x="608" y="104" width="90" height="42"/>
  <rect x="292" y="44" width="166" height="160" rx="2" opacity=".45" stroke-dasharray="2 4"/>
</g>
<path d="M110 125H363" stroke="#3a9a4a" stroke-width="3" fill="none"/>
<path d="M387 125H608" stroke="#c4473a" stroke-width="3" fill="none" stroke-dasharray="8 5"/>
<g fill="currentColor" text-anchor="middle">
  <text x="65" y="122">520 nm</text><text x="65" y="138">laser diode</text>
  <text x="200" y="182">Lenses</text>
  <text x="375" y="78">SmCo ring magnet</text><text x="375" y="182">SmCo ring magnet</text>
  <text x="375" y="230">Diamond, 3 &#215; 3 mm, in an aluminum block</text>
  <text x="510" y="58">Loop antenna</text>
  <text x="525" y="182">600 nm</text><text x="525" y="198">longpass filter</text>
  <text x="653" y="130">Photodiode</text>
</g>
<g opacity=".7" fill="currentColor"><text x="20" y="24">Simplified section. Green: laser light. Red: fluorescence.</text></g>
</svg>'''

WIRING_SVG = f'''<svg viewBox="0 0 760 250" role="img" aria-label="Simplified wiring: the battery feeds the PyCubed flight computer through three deployment switches; PyCubed powers and talks to the payload board, the LoRa radio and the burn wires; the payload board runs the laser, microwaves, photodiode, heaters and temperature sensors." {FONT}>
{ARROW.format(id="aw")}
<g fill="none" stroke="currentColor" stroke-width="1.2">
  <rect x="14" y="100" width="118" height="50"/>
  <rect x="166" y="100" width="104" height="50"/>
  <rect x="306" y="96" width="132" height="58" stroke-width="1.8"/>
  <rect x="486" y="20" width="118" height="50"/><rect x="486" y="100" width="118" height="50" stroke-width="1.8"/><rect x="486" y="180" width="118" height="50"/>
  <rect x="636" y="20" width="114" height="40"/><rect x="636" y="80" width="114" height="40"/><rect x="636" y="140" width="114" height="40"/>
</g>
<g fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#aw)">
  <path d="M132 125H164"/><path d="M270 125H304"/>
  <path d="M438 112H460V45H484"/><path d="M438 125H484"/><path d="M438 138H460V205H484"/>
  <path d="M604 112H620V40H634"/>
  <path d="M604 125H620V100H634" stroke-dasharray="5 4"/><path d="M604 138H620V160H634"/>
</g>
<g fill="currentColor" text-anchor="middle">
  <text x="73" y="121">Battery</text><text x="73" y="137">6 cells, 7.2 V</text>
  <text x="218" y="121">3 switches</text><text x="218" y="137" opacity=".7">off in deployer</text>
  <text x="372" y="121">PyCubed</text><text x="372" y="137">flight computer</text>
  <text x="545" y="41">LoRa radio</text><text x="545" y="57">70 cm band</text>
  <text x="545" y="121">Payload board</text><text x="545" y="137">ESP32-S3</text>
  <text x="545" y="201">Burn wires</text><text x="545" y="217">antenna release</text>
  <text x="693" y="44">Laser, microwaves</text><text x="693" y="104">Photodiode</text><text x="693" y="164">Heaters, 7 RTDs</text>
</g>
</svg>'''

QUBESAT = dict(slug="qubesat", title="QubeSat", field="Spacecraft", year="2025\u201327",
    org="Space Technologies at Cal",
    hero="images/qubesat/lineart.png",
    dek="A 2U satellite that will test a diamond gyroscope in low Earth orbit. I'm the project manager: I lead "
        "integration, and I qualified the battery and built the solar array, harness and inhibit "
        "switches.",
    stats=[("~4%", "first spin resonance dip"), ("76.3 Wh", "battery, under the 80 Wh limit"), ("48", "solar cells on four sides")],
    block=[],
    sections=[
      ("overview", "Overview", [
        ("p", "Defects in diamond glow red under a green laser, and how brightly depends on a spin that also "
              "responds to rotation. QubeSat is built to test that idea in orbit. On the bench, the payload has "
              "already measured its first spin resonance. The satellite is in final assembly, with delivery planned "
              "for March 2027 and release from the ISS in August 2027, through NASA's CubeSat Launch Initiative."),
        ("p", "I'm the project manager for a team of 15 in Space Technologies at Cal. I lead systems integration, "
              "and the parts of the satellite this page goes deepest on are the ones I built and tested myself: the "
              "battery qualification, the solar array, the harness and the inhibit switches. "
              "The payload physics is the payload team's work; I explain it here because every other subsystem is "
              "sized around it."),
        ("specs", [("Size", "2U, 100 \u00d7 100 \u00d7 227 mm"), ("Mass", "2.25 kg in CAD"),
                   ("Sensor", "NV diamond, 3 \u00d7 3 mm, 520 nm laser, silicon photodiode"),
                   ("Reference", "Bosch BMX160 MEMS gyroscope"),
                   ("Computers", "PyCubed for the satellite, ESP32-S3 for the payload"),
                   ("Power", "Six 18650 cells, 2S3P, 7.2 V; 48 solar cells on four sides"),
                   ("Radio", "1 W LoRa, 70 cm band, about 1 kbps"),
                   ("Structure", "7075-T651 aluminum"),
                   ("Orbit", "About 400 km, 51.6\u00b0, released from the ISS")])]),

      ("gyroscope", "Measuring rotation with a diamond", [
        ("p", "Small satellites sense rotation with MEMS gyroscopes, which drift over hours. A gyroscope built on "
              "atomic spins should drift far less, because the spins' frequency is set by the crystal, not by a "
              "machined part. The original proposal estimates ten times better sensitivity and a hundred times less "
              "drift, from published theory. Neither has been shown here yet, so the first flight has a narrower "
              "goal: run the diamond's spin resonance in orbit and track how temperature, radiation and magnetic "
              "field change it. The satellite has no attitude control. Its rotation is whatever tumble it has after "
              "release, measured by the MEMS gyroscope as a reference."),
        ("p", "A nitrogen-vacancy (NV) centre is a nitrogen atom next to a missing carbon atom. Green light puts its "
              "electrons into a known spin state, and the red light that comes back is brighter in one state than "
              "the others, so one laser and one photodiode can both set and read the spin. The full gyroscope uses "
              "the nitrogen nucleus. In a field of about 500 G the laser polarizes the nucleus along with the "
              "electrons. A radio pulse near 5 MHz starts it precessing, a second pulse stops it after a time "
              r"\(\tau\), and the brightness gives the phase it reached."),
        ("p", r"The diamond turns with the satellite and the spins don't, so rotation at a rate \(\omega\) about the "
              "NV axis adds straight to the phase. Published nuclear coherence times are 0.5 to 0.8 ms, so at 0.1 "
              "rad/s, the test rate in the original plan, the signal is tiny:"),
        ("eq", r"\Delta\varphi = \omega\tau = 0.1\ \text{rad/s} \times 0.5\ \text{ms} = 50\ \mu\text{rad}"),
        ("p", "That is why the design uses the nucleus. Its resonance moves about 2,000 times less with temperature "
              "than the electrons' does, which would otherwise bury a signal this small. The method follows Jarmola, "
              "Budker and others, who showed the nucleus can be read out with contrast comparable to the "
              "electrons'.")]),

      ("payload", "Reading a spin with light", [
        ("p", "The payload fills about 1U. A 520 nm laser diode shines through two lenses into the diamond, and a "
              "loop antenna beside it delivers the microwave and radio pulses. A 600 nm longpass filter blocks the "
              "green, so the photodiode sees only the red. Two samarium-cobalt ring magnets set the field, in a grade "
              "chosen because its strength changes little with temperature."),
        ("pair", ("images/qubesat/payload-section.png", "Payload in section: laser below, diamond and filter in the middle, photodiode on top."),
                 ("images/qubesat/payload-cad.png", "The payload on the satellite's bottom plate.")),
        ("p", "Everything runs from one custom board. An ESP32-S3 times the pulses, a transimpedance amplifier turns "
              "the photodiode current into a voltage, and two 24-bit converters read it along with seven "
              "temperature sensors. The laser and amplifier rails switch off between runs to save power.")]),

      ("resonance", "Finding the first resonance", [
        ("p", "The first test of the whole chain is to sweep the microwave frequency and look for a dip in "
              "brightness where the microwaves flip the electron spins. With no magnet, theory puts it at 2,870 MHz. "
              "The benchtop payload shows two dips, at about 2,866 and 2,874 MHz, centred near 2,870 MHz."),
        ("fig", "images/qubesat/resonance-plot.png", "The team's frequency sweep, from the project poster.", "natural"),
        ("p", "At the deepest point the brightness falls about 4% below its level off resonance, and the repeated "
              "sweeps, drawn in different colours, land almost on top of each other. A split like this one, about "
              "8 MHz, is expected, since strain in the crystal and stray magnetic field both separate the two "
              "transitions, but the two causes haven't been told apart yet. Later tests "
              "build on this one: timed electron pulses, then the nuclear resonance at 500 G, then rotation on a "
              "rate table.")]),

      ("battery", "Qualifying the battery", [
        ("p", "Lithium cells are a safety concern for anything riding to the ISS, so Nanoracks sets acceptance tests "
              "the pack has to pass before it can fly. Ours is the PyCubed battery board with six LG MJ1 18650 cells, "
              "two in series and three in parallel: four on top of the board and two underneath."),
        ("pair", ("images/qubesat/battery-board-top.jpg", "Battery board, top: four of the six cells."),
                 ("images/qubesat/battery-board-bottom.jpg", "Underside, with the other two cells.")),
        ("p", "The cell count wasn't only about runtime. Above 80 Wh, Nanoracks requires a thermal-runaway "
              "propagation test or isolated enclosures. Three cells in parallel gives 10.5 Ah at 7.27 V nominal:"),
        ("eq", r"E = 3 \times 3.5\ \text{Ah} \times 7.27\ \text{V} \approx 76.3\ \text{Wh} < 80\ \text{Wh}"),
        ("p", "so the pack stays just under the line, in a single enclosure."),
        ("specs", [("Short circuit", "Protection IC opened in 40 ms on a 50 m\u03a9 short (limit 100 ms), held 3 h"),
                   ("Over-discharge", "Protection circuit opened as required"),
                   ("Vacuum", "0.1 psia for 6 h; mass 353 g before and after"),
                   ("Pass criteria", "Open-circuit voltage and mass within 0.1%; capacity within 5%")]),
        ("p", "Each criterion catches a different failure. A cell that vents or leaks under vacuum loses mass, a cell "
              "damaged inside loses voltage, and lost capacity shows the cells were stressed. Measuring all three "
              "before and after the environmental tests is what lets the pack count as unchanged."),
        ("fig", "images/qubesat/battery-vacuum.jpg", "The pack in the vacuum chamber during the 6 h hold.", "natural"),
        ("p", "The battery runs cold in orbit, and these cells can't be charged below 0 &deg;C. Each cell carries a "
              "1 &times; 2 in Kapton film heater, about 0.6 W, and three platinum RTDs bonded near the heaters close "
              "the loop: the heaters turn on at 7 &deg;C and off at 15 &deg;C."),
        ("p", "The pack passed these tests in November 2025, and the obvious move was to fly those cells. I decided "
              "to buy a fresh set and repeat every test instead. The tested cells had then sat for a year, and with "
              "a semester still left before delivery there was time to requalify. A battery problem can't be "
              "fixed once the satellite is in orbit. The new cells are going through the full test sequence before delivery.")]),

      ("inhibits", "Staying off until it's safe", [
        ("p", "A satellite in the deployer must be completely dead: no power, no radio, nothing that could fire. "
              "Three Metrol plunger switches on the +Z rail are held down by the deployer: one breaks the battery "
              "ground and two break the positive side, so no single switch failing closed can turn it on. Once out, the flight computer waits 30 minutes "
              "before releasing the antenna and 45 minutes before transmitting, so it is clear of the station "
              "first. I verified the inhibit switches on the integrated stack."),
        ("p", "The flight computer and battery board are PyCubed, an open-source design with a MEMS gyroscope, a "
              "LoRa radio and burn-wire drivers built in. I integrated the payload, battery and avionics with an "
              "18-bundle harness:"),
        ("table", ["Bundles", "What they connect"],
                  [["5", "Battery, deployment switches and payload power"],
                   ["4", "Solar panels"],
                   ["2", "Antenna release"],
                   ["2", "Data between the payload board and the flight computer"],
                   ["5", "Payload sensors, heaters and microwaves"]],
                  "The harness, by bundle."),
        ("p", "It uses JST PH, Molex PicoBlade, Pico-Lock, Milli-Grid and KK connectors, plus a D-sub, screw "
              "terminals and coax. The payload board uses 1.25 mm PicoBlade and the flight computer side uses "
              "2.0 mm JST PH, so no stock cable joined them and those links needed custom cables. The structure is built in sections: each one on its own plate, the sections "
              "bolted to one wall and wired, and the other three walls closed around them. I cut the 1.6 mm "
              "aluminum plates on a Fablight laser cutter."),
        ("fig", "images/qubesat/stacked-sections.jpg", "Sections stacked on one wall during integration: the battery board, with a Kapton heater on each cell, above the payload.", "natural")]),

      ("antenna", "Getting the antenna out", [
        ("p", "The antenna has to fit inside the deployer envelope and then stand straight once it's out. It's two "
              "strips of steel tape measure, folded down the sides of the satellite and tied with fishing line. A "
              "nichrome burn wire melts the line and the strips spring straight, forming a dipole. Each strip is a "
              "quarter wavelength:"),
        ("eq", r"\ell = \frac{c}{4f} = \frac{3.00\times10^{8}\ \text{m/s}}{4 \times 433\ \text{MHz}} = 173\ \text{mm}"),
        ("p", "The strips are cut to that length and trimmed to the assigned frequency during the range test. The "
              "antenna was another team member's; I helped with it.")]),

      ("solar", "Power from the sides", [
        ("p", "With no attitude control, the satellite can't point a panel at the Sun, so the 48 solar cells "
              "cover four sides and whichever faces are lit share the charging. They're on eight boards of six, two "
              "boards per side. Each board is three parallel strings of two cells in series, so one cracked cell "
              "takes out a string rather than the whole board."),
        ("p", "I assembled and validated the array. Each board goes together in order: the components with solder "
              "paste, then the cells, and last the component on the back. "
              "None of the 48 cells cracked in assembly. The best recorded load sweep peaked at 0.90 W, at 8.9 V and 102 mA. Sunlight wasn't "
              "measured during that sweep, so it can't be scaled to orbit yet."),
        ("fig", "images/qubesat/solar-panels.jpg", "One of the solar boards: six cells in three strings, with the electronics down the middle.", "natural")]),

      ("thermal", "Surviving the cold", [
        ("p", "The satellite runs cold. A Thermal Desktop model covered 56 combinations of sun angle, orientation, "
              "surface properties and duty cycle, and the design was changed until every part had a positive "
              "temperature margin in every case. The changes were heaters on "
              "the battery cells and the photodiode block, aluminum tape on bare surfaces, and plastic standoffs "
              "that insulate the boards. The predicted extremes:"),
        ("table", ["Part", "Hottest", "Coldest"],
                  [["Radio module", "50&nbsp;&deg;C", "&minus;6&nbsp;&deg;C"],
                   ["Photodiode", "19&nbsp;&deg;C", "0&nbsp;&deg;C"],
                   ["Solar cells", "48&nbsp;&deg;C", "&minus;24&nbsp;&deg;C"],
                   ["Batteries", "24&nbsp;&deg;C", "10&nbsp;&deg;C"]],
                  "Predicted temperature range of each part across the 56 cases."),
        ("p", "The coldest cases are also the ones with the least sunlight, so there the heaters can use more energy "
              "than the panels make. If that never improves, the battery still lasts at least 20 hours, or 13 "
              "orbits, so ground commands can change the heater setpoints and how often each system runs. The "
              "model's two extremes:"),
        ("table", ["Case", "Payload on / off", "Radio on / off"],
                  [["Hottest, constant sun", "30 s / 550 s", "20 s / 150 s"],
                   ["Coldest, longest eclipse", "Stays off", "20 s / 1,030 s"]],
                  "Duty cycles at the two thermal extremes.")]),

      ("data", "Getting 8.6 MB through a 1 kbps radio", [
        ("p", "The radio sets how much science comes down. The original plan was to send raw readings from both "
              "gyroscopes, one axis each at 4 bytes and 100 Hz, for 3 hours at a time. At 1 kbps, an 11-minute pass carries about "
              "83 kB before overhead:"),
        ("eq", r"\frac{2 \times 4\ \text{B} \times 100\ \text{Hz} \times 10{,}800\ \text{s}}{83\ \text{kB}} = \frac{8.6\ \text{MB}}{83\ \text{kB}} \approx 100\ \text{passes}"),
        ("p", "So the satellite has to do the analysis itself. The plan is to send the Allan deviation, which shows "
              "how the error changes with averaging time, along with the mean and spread of temperature, field and "
              "radiation. The ground station is a steerable antenna on the roof of Cory Hall.")]),

      ("next", "What's left", [
        ("fig", "images/qubesat/fit-check.jpg", "Fit check of the assembled frame, before the solar panels, with the antenna deployed.", "natural"),
        ("p", "As of December 2026, each system works on its own on the bench, the hardware is in hand and the "
              "software is written. The radio frequency has been coordinated with the IARU. Before delivery:"),
        ("list", ["Final assembly and wiring, in January.",
                  "Software tests on the assembled satellite.",
                  "Antenna range test and final trim.",
                  "Acceptance tests on the fresh flight cells.",
                  "FCC license.",
                  "Whole-satellite vibration and vacuum testing with Nanoracks in Texas, by mid-February."])]),
    ])
