# Project pages for J3D, OpenCal, FSAE Front-Wing Mount and BAY-MAX. Imported by build.py.

# ---------------------------------------------------------------- J3D
J3D = dict(slug="j3d", title="Project J3D: Wearable Gripper", field="Product design", year="2025",
    org="E 29",
    hero="images/j3d/lineart.png",
    dek="A forearm-mounted base with snap-in modules (a hook, a phone holder, a cup holder, a container and a "
        "stationery holder) that click on with one push and release with two buttons.",
    stats=[("5", "snap-in modules"), ("\u00b1.005 in", "general print tolerance"), ("3\u00d7", "thinner base than the first version")],
    block=[("Role", "Chief CAD engineer")],
    sections=[
      ("overview", "Overview", [
        ("p", "Sometimes you need to carry more than your hands allow. Pockets, bags and keychains add capacity, "
              "but they aren't built for quick access or for a specific task. J3D straps to the forearm and holds "
              "whatever the task needs, hands-free: a hook, a phone, a cup, a small container or pens. Every "
              "module uses the same buckle, so a new attachment only has to copy one interface."),
        ("p", "This was a six-person project in E 29. I was the chief CAD engineer: I designed the anchor base, "
              "buckle, buttons, handles and the modules, printed and tested every part, and assembled the "
              "prototype for the showcase."),
        ("fig", "images/j3d/prototype.jpg", "The prototype on the wrist, with the modules in front.", "natural")]),

      ("iterations", "From a puck to a plate", [
        ("p", "The first base was a solid puck, 57 mm across and 26 mm tall, with a bulky side clip. It worked "
              "as a proof of concept, but it stood well off the arm and wasted plastic. Over the next versions I "
              "kept the 57 mm (2.25 in) footprint and cut the base down to a plate .313 in (8 mm) thick, about a "
              "third of the original height, with the buckle slot and handle mounts built into it."),
        ("pair", ("images/j3d/old-base-lineart.png", "First version: a 57 mm by 26 mm puck with a side clip."),
                 ("images/j3d/final-lineart.png", "Final version: an 8 mm anchor base with handles and strap.")),
        ("p", "Printing drove most of the smaller changes. Deep internal pockets needed support that was hard to "
              "remove, and some features were too small to print accurately. Instead of making the parts bigger, "
              "I reshaped those features so they printed cleanly. The buckle also moved from an angled design to "
              "a horizontal one, which made it easier to print.")]),

      ("buckle", "One buckle for every module", [
        ("p", "The universal modular interface (drawing UMA-00) fixes the buckle geometry, and every module "
              "references it. Two cantilevered prongs on the module flex inward as they pass through the slot "
              "in the anchor base, then spring out behind it. That gives one-way insertion: push and it "
              "clicks, and it can't pull out until you press the two side buttons together."),
        ("fig", "images/j3d/buckle-closeup.jpg", "The buckle on a printed module: two prongs with barbs at the tips.", "natural"),
        ("p", "The prongs are 1.000 &plusmn; .005 in across and the slot is .875 &plusmn; .005 in, so each prong "
              "deflects about 1/16 in on the way in. Treating each prong as a cantilever, the peak strain at its "
              "root is:"),
        ("eq", r"\varepsilon = \frac{3\,t\,\delta}{2\,L^2} = \frac{3(0.16)(0.0625)}{2(0.57)^2} \approx 0.046"),
        ("p", "Here t is the prong width measured from the 1:1 drawing, about .16 in, and L is its free length, "
              ".568 in. A strain of about 4.6% is more than PLA takes before it starts to yield, which is why the "
              "early, thicker buckles deformed and why I shrank the buckle and thinned the prongs over several "
              "prints. It also explains the material results: PETG tolerates more strain, so it gave the "
              "cleanest click."),
        ("p", "I printed the buckle in PLA, PETG and TPU. PLA and PETG both snap in with a clean click, and "
              "PETG gives the cleanest. TPU is the most flexible, so the module slides in with a soft, rubbery "
              "fit instead of a click.")]),

      ("buttons", "Buttons that can't fall out", [
        ("p", "The release buttons sit loose in the base with no fasteners. Each button is .451 &plusmn; .005 in "
              "tall in a .486 &plusmn; .005 in pocket, and its shape only clears the opening at one specific "
              "angle. You tilt it in, it drops flat, and from then on its geometry stops it from coming back "
              "out. Pressing both buttons releases the module."),
        ("p", "The handles that hold the strap press into the base: a &Oslash;.170 &plusmn; .001 in pin in a "
              "&Oslash;.172 &plusmn; .001 in hole. It goes in easily, resists coming out, and can still be "
              "removed to change the strap.")]),

      ("phone", "A phone clamp driven by one gear", [
        ("p", "The phone holder is the module I'm proudest of. Two L-shaped jaws ride in a printed base, each "
              "on a rack along its bottom edge, and one long gear runs between the two racks. Turn the cross "
              "knob on the end of the gear and both jaws move at once, in opposite directions, so the phone is "
              "always clamped on the centre line of the module, whatever its width."),
        ("fig", "images/j3d/phone-holder-exploded.png", "Phone holder: left rack (1), base (2), right rack (3) and central gear (4).", "natural"),
        ("table", ["Feature", "Value"],
                  [["Central gear", "16 teeth, tip radius .360 in, root radius .270 in"],
                   ["Linear pitch", ".126 in"],
                   ["Pressure angle", "20.7&deg;"],
                   ["Tooth depth", ".080 in"],
                   ["Racks", "19 teeth each, .250 in thick, 3.938 in wide"],
                   ["Jaw travel", "2.389 in per rack (the toothed length)"],
                   ["Gear journal", "&Oslash;.365 &plusmn; .005 in in &Oslash;.375 +.007/&minus;.003 in, RC3"]],
                  "Gear and rack geometry from drawings UMA-05-02, -03 and -04."),
        ("p", "Sixteen teeth at a .126 in pitch put the gear's pitch circle at 2.016 in around, so its pitch "
              "radius is:"),
        ("eq", r"r_p = \frac{N\,p}{2\pi} = \frac{16 \times 0.126}{2\pi} = 0.321\ \text{in}\ (8.15\ \text{mm})"),
        ("p", "Each turn of the knob moves each jaw 2.016 in, so the gap closes by about 4 in per turn, and a "
              "little over one turn takes the jaws from fully open to closed. The teeth run across the full "
              "3.938 in width of the racks, so the gear is long and the jaws stay square instead of twisting."),
        ("p", "For grip strength, the gear drives both racks at once, so a twist T on the knob splits between "
              "the two jaws. Assuming a firm fingertip twist of about 0.2 N&middot;m:"),
        ("eq", r"F_{jaw} = \frac{T}{2\,r_p} = \frac{0.2}{2 \times 0.00815} \approx 12\ \text{N}"),
        ("p", "Each jaw squeezes the phone with about 12 N. With a friction coefficient of about 0.4 between the "
              "printed jaws and a phone case, the two faces can hold 2 &times; 0.4 &times; 12 &asymp; 10 N, "
              "about 1 kg. A typical phone weighs 0.2 kg, so the clamp holds about five times its weight."),
        ("p", "The teeth are nowhere near their limit. Using the Lewis bending equation with the 1.02 mm module "
              "(.126 in / &pi;), the 100 mm face width, a form factor of 0.296 for 16 teeth and a conservative "
              "30 MPa for printed PLA:"),
        ("eq", r"F_t = \sigma\, b\, m\, Y = 30 \times 100 \times 1.02 \times 0.296 \approx 900\ \text{N}"),
        ("p", "That's about 75 times the force a hand puts through the knob, so the limit on grip is how hard you "
              "twist, not the plastic. The wide face that keeps the jaws square is also what makes the teeth so "
              "strong.")]),

      ("fits", "Fits for printed parts", [
        ("p", "Most dimensions carry &plusmn;.005 in, which is what our printers could repeat. Features that "
              "set how parts go together got their own fits:"),
        ("table", ["Joint", "Fit", "Critical dimensions"],
                  [["Module buckle into anchor base", "Snap fit", "1.000 &plusmn; .005 in into .875 &plusmn; .005 in"],
                   ["Release button in base", "Geometric interlock", ".451 &plusmn; .005 in in .486 &plusmn; .005 in"],
                   ["Handle pin in base", "RC3", "&Oslash;.170 &plusmn; .001 in in &Oslash;.172 &plusmn; .001 in"],
                   ["Container lid pivot", "RC9", "#6-32 screw (&Oslash;.138 in) in .150 &plusmn; .005 in"],
                   ["Lid pivot alignment", "RC7", "&Oslash;.138 in in &Oslash;.141 +.001/&minus;.003 in"],
                   ["#10-32 screw in printed hole", "RC5, partial thread", "&Oslash;.190 in in &Oslash;.191 +.003/&minus;.001 in"],
                   ["Phone holder gear in base", "RC3", "&Oslash;.365 &plusmn; .005 in in &Oslash;.375 +.007/&minus;.003 in"]],
                  "Selected fits from the fits tables."),
        ("p", "The anchor base got the tightest control because every other part stacks on it, and any error "
              "there carries through the assembly. Perpendicularity on its side faces keeps the handle loads "
              "balanced. Symmetry keeps the two buckle prongs engaging evenly. True position on the handle holes "
              "matters because a few hundredths of an inch of drift would leave a wall too thin. Flatness on the "
              "mating faces of the base and the universal module lets them seat without interference."),
        ("fig", "images/j3d/print-batch.jpg", "A batch of test prints: anchor bases and modules, still on their brims.", "natural")]),

      ("drawings", "Drawings", [
        ("gallery", [("images/j3d/drawing-anchor-base.png", "Anchor base (B-00)"),
                     ("images/j3d/drawing-universal-modular.png", "Universal modular interface (UMA-00)"),
                     ("images/j3d/drawing-buckle-release-button.png", "Buckle release button (B-01)"),
                     ("images/j3d/drawing-base-strap-subassembly.png", "Base and strap subassembly (BS-00)"),
                     ("images/j3d/drawing-phone-holder-subassembly.png", "Phone holder subassembly (PH-00)"),
                     ("images/j3d/drawing-phone-modular-base.png", "Phone modular base (UMA-05-01)"),
                     ("images/j3d/drawing-left-pinion-rack.png", "Left pinion rack (UMA-05-02)"),
                     ("images/j3d/drawing-central-gear.png", "Central gear (UMA-05-04)")],
         "Detail drawings for parts I designed. Click a drawing to open it full size.")]),

      ("next", "What I'd change", [
        ("list", ["Add a detent or ratchet to the phone clamp's gear, so the grip is locked rather than held by friction.",
                  "Measure the buckle's insertion and release force, and the load a module holds before it lets go.",
                  "Taper the prongs so the strain spreads along their length instead of peaking at the root.",
                  "Design the base and buckle for injection molding, which is how this would be made in volume."])]),
    ])

# ---------------------------------------------------------------- OpenCal
CENTRIFUGE_CALLOUTS = [
    (1, 1230, 220, 1700, 110, "Hand crank"),
    (2, 635, 483, 180, 150, "Gearbox cover, with a 4:1 planetary gearbox inside"),
    (3, 1520, 580, 1820, 430, "Carrying handle"),
    (4, 694, 1372, 170, 1600, "Perforated spinner basket"),
    (5, 754, 1000, 180, 1050, "Housing, printed in three segments"),
]

OPENCAL = dict(slug="opencal", title="OpenCal", field="Precision mechanisms", year="2025",
    org="Prof. Hayden Taylor's lab, UC Berkeley",
    hero="images/opencal/lineart.png",
    dek="An open-source computed axial lithography printer. I designed the vial rotation, cut the vial's runout "
        "from about 200 \u00b5m to about 20 \u00b5m, and redesigned the post-processing centrifuge.",
    stats=[("20 \u00b5m", "vial runout, from 200"), ("4:1", "centrifuge gearbox"), ("~20 g", "at the spinner basket")],
    block=[("Role", "Mechanical design researcher")],
    sections=[
      ("overview", "Overview", [
        ("p", "Computed axial lithography prints a whole part at once. A vial of resin spins while a projector "
              "shines a computed sequence of images through it, and the light dose adds up to cure the part in "
              "minutes, with no layers and no supports. OpenCal takes the CAL technology developed at UC Berkeley "
              "and makes it open source: a printer anyone can build, with documentation, printable parts and "
              "live CAD."),
        ("p", "I was one of the undergraduate engineers on OpenCAL V2, in Prof. Hayden Taylor's lab. I designed "
              "the vial rotation, the bearing stage that holds the vial on a true axis, and the centrifuge used "
              "to clean parts after printing."),
        ("fig", "images/opencal/printer.jpg", "OpenCal V2: controls on the left, the vial behind the amber window, projector and optics on the right."),
        ("fig", "images/opencal/inside-lineart.png", "Inside, with the front and top panels removed.", "natural")]),

      ("runout", "Getting the vial to spin true", [
        ("p", "CAL assumes the vial turns about one fixed axis. The images are computed for that axis, so if "
              "the vial wobbles, each image lands in the wrong place and the dose smears, which blurs fine "
              "features. Runout was the number to beat."),
        ("p", "I measured it with a dial indicator against the vial wall, turning the vial through a full "
              "revolution and reading the total swing. The starting setup read about 200 &micro;m."),
        ("p", "In the earlier stage the vial was held at its ends, by a coupling to the motor above it and by "
              "printed caps top and bottom. Its position on the axis depended on every one of those fits lining "
              "up, and on the coupling running straight."),
        ("p", "The fix was to stop relying on the vial's own fit and carry it on bearings instead. The vial "
              "rides on ball bearings set on printed posts around its base, each seated flush with no play, so "
              "together they locate the vial on the rotation axis. The stepper motor turns the vial through a hex "
              "shaft that keys into a hex in the vial lid. With the bearing stage the dial indicator read about 20 &micro;m, a tenfold "
              "improvement."),
        ("pair", ("images/opencal/old-vial-stage-section.png", "Before: the earlier stage, cut in half. The vial is carried between a motor coupling and printed end caps."),
                 ("images/opencal/bearing-ring.jpg", "After: a printed bearing ring prototype. The vial seats on the bearings around its base."))]),

      ("vials", "Vials of any size", [
        ("p", "The vial system is parametric. A vial can be up to 153 mm tall and 100 mm across; the lid is "
              "always 5 mm wider than the vial, and the plug that seals it uses a set diametral clearance. For "
              "the large 100 mm vial that clearance is 0.254 mm."),
        ("p", "The lid seals with an O-ring, sized for about 2% stretch over its groove: divide the groove "
              "diameter by 1.02 and pick the nearest standard size. For the large vial, 3.496 in / 1.02 = "
              "3.427 in, which is a dash-238 O-ring. If a plug is too tight, the fix is one number: raise the "
              "clearance and reprint."),
        ("eq", r"d_{O\text{-}ring} \approx \frac{d_{groove}}{1.02}"),
        ("table", ["Parameter", "Type", "Value"],
                  [["Vial height", "Variable", "up to 153 mm (150 mm large vial)"],
                   ["Vial diameter", "Variable", "up to 100 mm"],
                   ["Vial wall thickness", "Variable", "2.5 mm (large vial)"],
                   ["Diametral clearance", "Variable", "0.254 mm (large vial)"],
                   ["Lid diameter", "Derived", "vial diameter + 5 mm"],
                   ["Lid, plug, hex key heights", "Fixed", "4 mm, 8 mm, 3 mm"],
                   ["O-ring cross-section, groove width", "Fixed", "3.531 mm, 4.953 mm"]],
                  "The vial table in Onshape. Changing the variable rows regenerates the lid, plug and holder.")]),

      ("centrifuge", "Spinning off the resin", [
        ("p", "A CAL part comes out of the vial coated in uncured resin, which has to come off before the part "
              "is washed and post-cured. Spinning the part throws the excess resin off, so I redesigned the "
              "hand-powered centrifuge used for post-processing."),
        ("callouts", "images/opencal/centrifuge-lineart-callouts.png", 1924, 2060, CENTRIFUGE_CALLOUTS, "The centrifuge with the door and front housing removed."),
        ("p", "A crank on the lid drives the carrier of a planetary gearbox. The sun gear and the three planets "
              "are the same size, so the fixed ring gear is three times the sun, and the sun, which drives the "
              "spinner shaft, turns four times as fast as the crank:"),
        ("eq", r"\omega_{sun} = \left(1 + \frac{Z_{ring}}{Z_{sun}}\right)\omega_{carrier} = (1 + 3)\,\omega_{carrier} = 4\,\omega_{carrier}"),
        ("p", "The part sits in a perforated basket that lets the resin fly out through the holes. The "
              "acceleration it feels at radius r is:"),
        ("eq", r"a = \omega^2 r"),
        ("table", ["Crank speed", "Basket speed", "Acceleration at r = 80 mm"],
                  [["1 rev/s", "240 rpm", "51 m/s&sup2; (5 g)"],
                   ["1.5 rev/s", "360 rpm", "114 m/s&sup2; (12 g)"],
                   ["2 rev/s", "480 rpm", "202 m/s&sup2; (21 g)"]],
                  "Estimated spin at comfortable cranking speeds."),
        ("p", "Because acceleration grows with the square of speed, the 4:1 gearbox is what makes a hand crank "
              "useful: four times the speed gives sixteen times the acceleration. The housing is about 260 mm "
              "across, so the base, upper ring and lid are each printed in three segments. A hinged door gives "
              "access to the basket, and two handles let you hold the centrifuge steady while you crank."),
        ("fig", "images/opencal/centrifuge-lineart.png", "The assembled centrifuge.", "natural")]),

      ("projectors", "Built for any projector", [
        ("p", "A lab building OpenCal won't have the team's exact projector, so the projector mount in the "
              "OpenCal CAD is driven by a parametric table in Onshape. Seven values describe the projector: "
              "H_F, H_S, L_B, L_S, Width, Hole_Size and Y_flip. Changing them regenerates the projector "
              "interface, base, locators and shroud. The lens angle stays fixed at 13.18&deg;, set by a 1.2:1 "
              "throw ratio, and projectors whose lens sits on the other side, like the Optoma ML1080, use an "
              "X_flip variable that mirrors the layout.")]),

      ("next", "What I'd change", [
        ("list", ["Make the large-vial lid fully reliable; the current design still needs work.",
                  "Add a runout check with a dial indicator to the build guide, so every builder can verify their own stage.",
                  "Add a one-way clutch to the centrifuge so the basket can coast down when you stop cranking."])]),
    ])

# ---------------------------------------------------------------- FSAE front-wing mount
WING = dict(slug="wing-mount", title="FSAE Front-Wing Mount", field="Structures", year="2026",
    org="Personal project",
    hero="images/wing-mount/lineart.png",
    dek="A personal project: a mount that hangs a front wing off a Formula SAE chassis. I sized it by hand, "
        "used topology optimization and FEA to cut it down through three versions, and braced it with cables "
        "for cornering.",
    stats=[("~70%", "less material than V1"), ("1.6", "minimum factor of safety"), ("<$200", "parts cost")],
    block=[("Role", "Everything")],
    sections=[
      ("overview", "Overview", [
        ("p", "A front wing makes its downforce well ahead of the chassis, so whatever holds it has to carry "
              "that load forward without adding much weight. The goal was a mount that fully constrains the wing, "
              "attaches only to the existing chassis tubes, stays inside the rules box, and can actually be "
              "made. I did all of it: loads, hand calcs, topology optimization, FEA, CAD and hardware selection, "
              "plus a CFD study of the wing on the side."),
        ("fig", "images/wing-mount/cad-installed.jpg", "Pylons and cables mounted on the chassis, above the wing."),
        ("specs", [("Material", "6061-T6 aluminum (yield 275 MPa, E = 68.9 GPa)"),
                   ("Design loads", "320 N downforce and 40 N drag at the centre of pressure; 1.6 g lateral on a 4 kg wing"),
                   ("Load factor", "1.5 on aero loads"),
                   ("Analysis", "Hand calcs, Fusion 360 shape optimization, SOLIDWORKS Simulation, Ansys Fluent"),
                   ("Lateral bracing", "Shackles, swaged wire and turnbuckles"),
                   ("Cost", "Under $200 for the whole assembly")])]),

      ("loads", "Loads", [
        ("p", "The wing sees three loads: downforce pushing it down, drag pushing it back, and a sideways load "
              "when the car corners. Downforce and drag act together at the wing's centre of pressure. Each "
              "pylon carries half the wing, and I applied a 1.5 factor to the aero loads, so each pylon is "
              "designed for:"),
        ("eq", r"F_v = 320 \times 0.5 \times 1.5 = 240\ \text{N}, \qquad F_d = 40 \times 0.5 \times 1.5 = 30\ \text{N}"),
        ("p", "For cornering I used 1.6 g through the centre of mass of the 4 kg wing assembly, which is 62.8 N."),
        ("fig", "images/wing-mount/fbd.jpg", "Free-body sketch: downforce and drag on the wing (red), reactions at the mounts (blue), and the cornering load.", "natural")]),

      ("drag", "Why drag sized the pylon, not downforce", [
        ("p", "Each pylon is a thin plate, about 1.5 mm thick and 125 mm deep, with the wing load acting about "
              "250 mm from the mount. Both loads bend it, but about different axes:"),
        ("eq", r"\sigma = \frac{M c}{I}, \qquad I_{strong} = \frac{t h^3}{12} = 2.44\times10^{-7}\ \text{m}^4, \qquad I_{weak} = \frac{h t^3}{12} = 3.52\times10^{-11}\ \text{m}^4"),
        ("p", r"Downforce bends the plate through its 125 mm depth, the stiff way: "
              r"\(\sigma_v = (240 \times 0.25)(0.0625)/2.44\times10^{-7} = 15.4\) MPa. Drag is eight times smaller, "
              r"but it bends the plate through its 1.5 mm thickness, the weak way: "
              r"\(\sigma_d = (30 \times 0.25)(0.00075)/3.52\times10^{-11} \approx 160\) MPa."),
        ("p", "So drag, not downforce, sets the size. Together the two give about 175 MPa, a factor of safety of "
              "275 / 175 = 1.57 against yield. That told me where material mattered: depth in the direction of "
              "travel, not more plate.")]),

      ("shape", "Three versions", [
        ("p", "Version 1 used plates running from the chassis down to the wing's rib pylons, bolted to the "
              "chassis through tabs. The mounting points weren't secure enough, and a flat plate is an "
              "inefficient way to carry these loads."),
        ("fig", "images/wing-mount/v1-plates.jpg", "Version 1: flat plates from the chassis to the wing's rib pylons."),
        ("p", "For version 2 I made the plate deliberately oversized and ran a shape optimization on it in "
              "Fusion 360, with the aero loads applied at the wing mounts. The optimizer kept 32% of the design "
              "space, about 0.33 kg, and the material it kept formed a triangulated frame: a leg up to the "
              "chassis, a cross-brace, and an arm out to the wing."),
        ("fig", "images/wing-mount/topology.jpg", "Shape optimization of the version 2 plate: the optimizer kept 32% of the design space."),
        ("p", "Version 2 followed that result, with double-shear joints at the wing's rib pylons, mounts welded "
              "to the chassis tubes with threaded inserts, and tension cables through the pylon for lateral "
              "support. In FEA it peaked at 54 MPa, a factor of safety of 5.1, with 0.18 mm of deflection. It "
              "was still far stronger than it needed to be."),
        ("pair", ("images/wing-mount/fea-v2-stress.jpg", "Version 2: von Mises stress, peak 54 MPa."),
                 ("images/wing-mount/fea-v2-disp2.jpg", "Version 2: displacement, peak 0.18 mm.")),
        ("p", "Version 3 removed the material the stress plots showed doing almost nothing. What's left is a slim "
              "L-shaped pylon: one leg down from the chassis and a short arm out to the two wing mounts. Peak "
              "von Mises stress is 174 MPa against a 275 MPa yield, a minimum factor of safety of 1.6, with "
              "0.28 mm of peak deflection."),
        ("pair", ("images/wing-mount/fea-v3-stress.jpg", "Final version: von Mises stress, peak 174 MPa."),
                 ("images/wing-mount/fea-v3-displacement.jpg", "Final version: displacement, peak 0.28 mm.")),
        ("p", "Each study fixed the plate at its bolt holes and applied the aero loads at the wing mount, with a "
              "fine mesh, on the order of 100,000 elements, refined at the bend and around the holes. The hand "
              "calculation predicted about 175 MPa and a factor of safety of 1.57; the FEA found 174 MPa and "
              "1.58. Getting the same answer two independent ways is what made me trust the final shape."),
        ("p", "Comparing the models at the same plate thickness, the final pylon uses roughly 70% less material "
              "than version 1.")]),

      ("bolts", "Bolted joints", [
        ("p", "Each pylon bolts to the wing through two holes and to a 3 mm aluminum tab on the chassis. I checked the "
              "joints assuming M6 grade 8.8 bolts. The worst bolt carries its share of the direct load plus the "
              "couple from the bending moment, with the two wing-end holes about 90 mm apart:"),
        ("eq", r"F_{bolt} \approx \frac{F}{n} + \frac{M}{s} = \frac{242}{2} + \frac{240 \times 0.25}{0.09} \approx 790\ \text{N}"),
        ("table", ["Check", "Stress", "Allowable", "Margin"],
                  [["Bolt shear, M6 8.8, single shear", "790 / 28.3 mm&sup2; = 28 MPa", "about 384 MPa", "14"],
                   ["Bearing, 3 mm tab", "790 / (6 &times; 3) = 44 MPa", "about 386 MPa (6061-T6)", "8.8"],
                   ["Bearing, 1.5 mm pylon plate", "790 / (6 &times; 1.5) = 88 MPa", "about 386 MPa (6061-T6)", "4.4"],
                   ["Tear-out, 3 mm tab, 12 mm edge distance", "790 / (2 &times; 3 &times; 12) = 11 MPa", "about 207 MPa", "19"]],
                  "Joint checks at the design load, with estimated bolt size and hole spacing."),
        ("p", "The thin pylon plate in bearing is the weakest link, and it still has more than four times the "
              "margin it needs. The joints were never the limit; the plate's bending was.")]),

      ("cables", "Taking cornering loads with cables", [
        ("p", "A thin pylon is weak sideways, so instead of thickening it I braced the wing with two crossed "
              "cables between the pylons, built from off-the-shelf parts: a shackle at each end, swaged wire, "
              "and a turnbuckle to set the preload. For the cable tension, with the cable about 23&deg; off the "
              "line of the load and a dynamic factor of 2 on the 62.8 N lateral load:"),
        ("eq", r"T = \frac{F}{\cos\theta} = \frac{2 \times 62.8}{0.921} = 136\ \text{N}\ (30.6\ \text{lbf})"),
        ("p", "The cable breaks at 100 lbf and the turnbuckle has a 100 lbf working load limit, so the bracing "
              "has a factor of safety of about 3."),
        ("pair", ("images/wing-mount/hardware-turnbuckle.jpg", "Turnbuckle and rod end at the pylon."),
                 ("images/wing-mount/hardware-shackle.jpg", "Shackle at the cable end.")),
        ("fig", "images/wing-mount/cad-pylons.jpg", "Both pylons on the wing, with the cable bracing between them.", "natural")]),

      ("cfd", "Side study: angle of attack in CFD", [
        ("p", "After finishing the mount, I used Ansys Fluent to see how a single wing element's pressure field "
              "changes with angle of attack, as a baseline before comparing airfoil designs. I swept the angle "
              "from 0&deg; to 15&deg;, 30&deg; and 50&deg; in a freestream and compared the pressure on the top "
              "and bottom surfaces."),
        ("fig", "images/wing-mount/cfd-aoa.jpg", "Static pressure on the top and bottom surfaces at each angle of attack.", "natural"),
        ("list", ["The pressure difference between the two surfaces, and so the force, grows with angle.",
                  "The jump from 0&deg; to 15&deg; is much larger than from 15&deg; to 30&deg;: diminishing returns.",
                  "At 50&deg; the pressure difference drops below the 30&deg; case. The flow has separated and the wing has stalled."])]),

      ("next", "What I'd change", [
        ("list", ["Test the lateral load path on the car. Cables only carry tension, so they can't be dropped into a linear FEA study as solid members; a pull test with a load cell on the wing tip would show how much side load the cables actually take.",
                  "Rebalance the pylon profile toward drag, since drag sets the stress and the current shape favours vertical load.",
                  "Run a fatigue check, since the load cycles every lap.",
                  "Write a manufacturing plan and timeline for every part."])]),
    ])

WIRING_SVG = r'''<svg viewBox="0 0 760 196" role="img" aria-label="Signal wiring: two LiDARs and two ultrasonic sensors feed the Raspberry Pi; the Pi sends commands to an STM32, which drives the steering servo and two motor controllers, each driving one drive motor." style="font: 500 13px/1 Archivo, system-ui, sans-serif; color: currentColor">
<defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>
<g fill="none" stroke="currentColor" stroke-width="1.2">
  <rect x="14" y="52" width="140" height="40"/><rect x="14" y="128" width="140" height="40"/>
  <rect x="208" y="52" width="120" height="116" stroke-width="1.8"/>
  <rect x="382" y="52" width="110" height="116" stroke-width="1.8"/>
  <rect x="546" y="40" width="112" height="34"/>
  <rect x="546" y="110" width="112" height="44"/><rect x="680" y="110" width="70" height="44"/>
</g>
<g fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah2)">
  <path d="M154 72H206"/><path d="M154 148H206"/><path d="M328 110H380"/>
  <path d="M492 80H520V57H544"/><path d="M492 132H544"/><path d="M658 132H678"/>
</g>
<g fill="currentColor" text-anchor="middle">
  <text x="84" y="76">LiDAR &#215;2</text><text x="84" y="144">Ultrasonic</text><text x="84" y="160">sensors &#215;2</text>
  <text x="268" y="114">Raspberry Pi</text><text x="437" y="114">STM32</text>
  <text x="602" y="61">Steering servo</text>
  <text x="602" y="128">Motor</text><text x="602" y="144">controllers &#215;2</text>
  <text x="715" y="128">Drive</text><text x="715" y="144">motors &#215;2</text>
</g>
<g fill="currentColor" opacity=".7"><text x="14" y="26">Sensing</text><text x="208" y="26">Navigation</text><text x="382" y="26">Control</text><text x="546" y="26">Steering and drive</text></g>
</svg>'''

# ---------------------------------------------------------------- BAY-MAX
BAYMAX_CALLOUTS = [
    (1, 1521, 469, 1900, 400, "Shallow drawers: 2 \u00d7 57 mm, 2 \u00d7 70 mm"),
    (2, 1521, 822, 1900, 760, "Medium drawers: 2 \u00d7 95 mm"),
    (3, 1521, 1091, 1900, 1040, "Deep drawer: 143 mm"),
    (4, 1134, 1441, 1900, 1640, "Side-by-side drawers: 2 \u00d7 183 mm"),
    (5, 1534, 1394, 1900, 1330, "Tall compartment with door: 371 mm"),
    (6, 445, 919, 150, 560, "Cabinet module"),
    (7, 581, 1771, 80, 1900, "Locating frame on the drive base"),
    (8, 1105, 1837, 560, 2340, "Drive base"),
]
BASE_CALLOUTS = [
    (1, 900, 840, 1150, 140, "Electronics case"),
    (2, 717, 704, 560, 140, "Steering servo"),
    (3, 634, 691, 250, 300, "Steering pivot, belt-driven at 3:1"),
    (4, 968, 1400, 650, 1580, "Drive wheel: 150 W brushless motor, 30:1"),
    (5, 1600, 1100, 2120, 1250, "Charging dock"),
    (6, 577, 1093, 200, 1300, "Tube frame"),
    (7, 1446, 761, 2120, 500, "Locating frame for the cargo module"),
]

BAYMAX = dict(slug="baymax", title="BAY-MAX", field="Robotics", year="2026",
    org="Autodesk x Cal Hacks CADathon",
    hero="images/baymax/lineart.png",
    dek="An autonomous hospital robot that carries supplies from the stock room to the bedside. It won first "
        "place at the Autodesk x Cal Hacks CADathon. I co-designed the modular cabinet system and the "
        "electronics case, and worked on the drivetrain.",
    stats=[("1st", "place, CADathon"), ("1.2 mph", "top speed, below walking pace"), ("1.3 h", "runtime at full draw")],
    block=[("Role", "Modular cabinets, electronics case, drivetrain")],
    sections=[
      ("overview", "Overview", [
        ("p", "Nurses lose a surprising share of their shift walking to get supplies: the brief we worked from "
              "put it at 28% of nursing activity, about 17,000 hours a year at a single hospital. Supplies "
              "already reach the ward in med rooms, carts and dispensing cabinets; what eats the time is the last "
              "leg to the bed. BAY-MAX takes that leg. It's a fixed drive base that carries one swappable cargo "
              "module, drives itself to the bedside, and returns to a dock to charge."),
        ("p", "We were a team of four with a short CADathon sprint. With Henry Lee, I designed the modular "
              "cabinet system that carries the payload. I also designed the electronics case and worked on the "
              "drivetrain's CAD and architecture. The sections below cover the whole robot, since every "
              "subsystem had to fit around the others."),
        ("specs", [("Drive", "Two driven wheels, each a 24 V, 150 W brushless motor with a 30:1 reduction"),
                   ("Steering", "Pivoting axle, digital RC servo through a 3:1 belt"),
                   ("Speed", "1.2 mph on 4 in wheels"),
                   ("Chassis", "Tube frame with 1/4 in aluminum plate"),
                   ("Cargo", "Swappable cabinet modules; 304 stainless drawers with actuator locks"),
                   ("Sensing", "Two LiDARs, ultrasonic sensors, a camera reading AprilTags"),
                   ("Compute", "Raspberry Pi for navigation, STM32 for motor control"),
                   ("Power", "24 V, 25 Ah battery, charged at the dock")])]),

      ("requirements", "What it had to handle", [
        ("list", ["Smooth indoor floors with slight slopes, narrow corridors, and people and carts on every side.",
                  "RFID-locked doors and elevators between floors.",
                  "Cargo that has to stay cold, sterile or stable.",
                  "Critical supplies, so failing safe matters more than arriving fast."]),
        ("p", "In use, staff load a module in the stock room, and a delivery starts on a schedule or when a nurse "
              "asks. The robot badges through doors and calls elevators on its way. At the bed, the nurse badges "
              "in with RFID, and the drawer holding their order lights up and unlocks. Then the robot heads to "
              "the next stop or back to the dock.")]),

      ("layout", "Modular cabinets", [
        ("callouts", "images/baymax/baymax-lineart-callouts.png", 2045, 2400, BAYMAX_CALLOUTS, "The cabinet module on the drive base."),
        ("p", "Every module shares one drawer design, so a ward can swap the module and keep the robot. We "
              "planned three: a cooled module for medicine that has to stay cold, a foam-insulated module for "
              "medicine that has to stay stable, and a sterile module for PPE and surgical tools, with surfaces "
              "that are easy to clean and an airtight lock. The drawers are 304 stainless steel, each locked by "
              "a linear actuator and marked by an LED."),
        ("p", "A tall robot that stops and turns in hallways has to stay upright when it's loaded, so the drawer "
              "layout is a stability decision as much as a storage one. The drawers get deeper from top to "
              "bottom: two 57 mm and two 70 mm drawers at the top for small items, two 95 mm and one 143 mm "
              "drawer in the middle, then two 183 mm half-width drawers and a 371 mm compartment with a door at "
              "the bottom. The biggest bays, which carry the most, sit lowest. Every drawer runs on 700 mm "
              "slides, nearly the full depth of the cabinet."),
        ("fig", "images/baymax/drawers-open.png", "Drawers pulled out on their 700 mm slides.", "natural"),
        ("p", "A module drops into a rectangular locating frame on top of the drive base, which lines it up and "
              "keeps it from sliding, so any of the three modules fits the same base.")]),

      ("loads", "Load and stability estimates", [
        ("p", "We never weighed a loaded robot, so I estimated the loads. I assumed each bay is filled with "
              "light medical supplies at 150 kg/m&sup3;, which puts about 76 kg in the cabinet. The heaviest "
              "drawer is the 143 mm one at about 12 kg, and the door compartment holds about 13 kg."),
        ("table", ["Bay", "Estimated load", "Height of centre"],
                  [["4 shallow drawers", "3.9 to 5.1 kg each", "1.19 to 1.40 m"],
                   ["2 medium drawers", "7.4 to 7.5 kg each", "1.00 to 1.11 m"],
                   ["Deep drawer", "11.9 kg", "0.88 m"],
                   ["2 half-width drawers", "9.2 kg each", "0.52 to 0.71 m"],
                   ["Door compartment", "13.2 kg", "0.62 m"],
                   ["Total payload", "76.5 kg", "0.90 m"]],
                  "Estimated payload, assuming 150 kg/m\u00b3 in every bay."),
        ("p", "If the slides are a common 45 kg-per-pair rating, the heaviest drawer has a margin of almost 4."),
        ("p", "The loaded robot's centre of gravity sits 12 to 16 in (0.30 to 0.41 m) off the floor. The robot "
              "tips when its centre of gravity passes over the wheel it's leaning on. Across the narrower axle "
              "the wheels are 556 mm apart, so:"),
        ("eq", r"\theta_{tip} = \arctan\!\left(\frac{t/2}{h}\right) = \arctan\!\left(\frac{0.278}{0.30\text{ to }0.41}\right) \approx 34^\circ \text{ to } 42^\circ"),
        ("p", "Put another way, it would take a sideways acceleration of 0.68 to 0.91 g to tip it, and fore and aft, "
              "with the wheels 660 mm apart, 0.81 to 1.08 g. A turn at top speed (0.54 m/s) on a 1 m radius is "
              "0.03 g, and accessible ramps are no steeper than about 5&deg;."),
        ("p", "The layout is what keeps the centre of gravity that low. If the same 76.5 kg were packed the other "
              "way round, with the heaviest bays at the top, the payload's centre would rise from 0.90 m to "
              "1.12 m, and the whole robot's centre of gravity would rise with it.")]),

      ("drive", "Drive base", [
        ("callouts", "images/baymax/drive-base-callouts.png", 2220, 1632, BASE_CALLOUTS, "The drive base with the cargo module and top plate removed."),
        ("p", "Two wheels drive and two steer. Each driven wheel has its own motor and controller, and its 30:1 "
              "reduction is a 15:1 planetary gearbox followed by a 2:1 belt. The team chose torque over speed on "
              "purpose, so the robot starts smoothly under a full load and stays below walking pace:"),
        ("eq", r"v = 100\ \text{rpm} \times \pi \times 4\ \text{in} = 1257\ \text{in/min} \approx 1.2\ \text{mph}"),
        ("p", "The steering axle pivots about its centre, turned by a digital RC servo through a 3:1 belt, which "
              "gives the fine steering control narrow corridors need. The electronics case sits low in the "
              "middle of the frame, between the axles, where it adds to the low centre of gravity and stays "
              "clear of the wheels and steering.")]),

      ("navigation", "Finding its way", [
        ("p", "The robot localizes with a camera reading printed AprilTags placed at intersections, on door "
              "frames and inside elevators, so nothing has to be mounted on hospital ceilings. Between tags, "
              "LiDAR and ultrasonic sensors watch all four sides. The cargo module would block a single 360&deg; "
              "LiDAR on the roof, so the robot uses two LiDARs with narrower fields of view instead. Doors open "
              "with an RFID credential issued by the hospital, and elevators are called over Wi-Fi through the "
              "building's dispatch system, or by a button presser on the panel where there isn't one.")]),

      ("electronics", "Electronics and power", [
        ("p", "The control is split in two. A Raspberry Pi runs navigation and reads the two LiDARs and the "
              "ultrasonic sensors. It hands commands to an STM32 microcontroller, which does the timing-critical "
              "work: it drives the steering servo and commands the two motor controllers, one for each drive "
              "wheel."),
        ("fig", "images/baymax/wiring-diagram.png", "The team's wiring diagram, from our presentation.", "natural"),
        ("p", "A 24 V, 25 Ah battery runs everything. The motors and drawer actuators run straight off the 24 V "
              "rail, a 5 V rail feeds the Pi, sensors and servo, and a 3.3 V rail feeds the STM32:"),
        ("table", ["Rail", "Loads", "Draw", "Budget"],
                  [["24&nbsp;V", "Two drive motors at 8 A, two drawer actuators at 0.44 A", "16.9&nbsp;A", "20&nbsp;A"],
                   ["5&nbsp;V", "Raspberry Pi 2 A, two LiDARs 0.2 A, two ultrasonic sensors 0.02 A, steering servo", "2.44&nbsp;A plus servo", "10&nbsp;A"],
                   ["3.3&nbsp;V", "STM32 microcontroller", "under 0.1&nbsp;A", "&ndash;"]],
                  "Power budget at full draw."),
        ("p", "At full draw on everything, the battery lasts about 1.3 hours; real deliveries draw far less on "
              "average, and a cooled module would cut into it. The robot charges on its own: spring-loaded copper "
              "contacts on the dock still meet when it parks slightly off, and a regulated 29.2 V supply, running "
              "off 120 V wall power, charges the battery. All of the boards sit in the electronics case low in the "
              "middle of the drive base.")]),

      ("next", "What I'd change", [
        ("list", ["Weigh a loaded prototype to check the payload estimate and the centre of gravity.",
                  "Add a positive latch to the locating frame so a module can't lift off over a bump.",
                  "Size the battery around a cooled module, which the current runtime estimate doesn't include."])]),
    ])
