# Bloom page sections, organised around the problems the design had to solve.

CALLOUTS = [
    (1, 417, 437, 550, 87, "Extension springs, two in parallel"),
    (2, 683, 417, 933, 183, "Linear actuator, pushes the spring anchor to set the preload"),
    (3, 267, 287, 67, 67, "Spring anchor, moved by the actuator"),
    (4, 908, 675, 717, 933, "Moving pulleys on the carriage"),
    (5, 1175, 642, 1167, 350, "Cord, 5:1 block"),
    (6, 1198, 524, 1290, 240, "Load cell on the cord's dead end, inside the carriage"),
    (7, 1320, 620, 1420, 400, "Encoder on the fixed-pulley shaft"),
    (8, 1717, 583, 1625, 400, "Selector dial"),
    (9, 1813, 537, 1917, 383, "E-stop"),
    (10, 1200, 925, 933, 1150, "Electronics enclosure"),
    (11, 550, 603, 233, 750, "Dovetailed floor tiles"),
]

def sections(system_svg):
    return [
      ("overview", "Overview", [
        ("p", "Strength drops with age, and that loss is what makes stairs and getting out of a chair hard. "
              "Resistance training slows it, but plate-loaded machines ask you to lift and swap weights to change "
              "the load, and they tell you nothing about how you did. Bloom replaces the plates with springs and a "
              "linear actuator: you turn a dial between sets and the machine moves to the new load by itself. "
              "Every rep is measured, and a separate display called the HomePot shows the week's progress as a "
              "flower that opens a little more each workout day."),
        ("p", "I did all of the mechanical design: the spring carriage, the pulley block, the frame and floor tiles, "
              "the electronics enclosure and the HomePot flower mechanism. I also worked on the electronics."),
        ("fig", "images/bloom/prototype.jpg", "The finished training unit. The handle cord runs from the pulley block on the right to the spring carriage on the left."),
        ("specs", [("Resistance", "Two extension springs, 6.6 lbf/in each, through a 5:1 pulley block"),
                   ("Handle travel", "400 mm (carriage moves 80 mm)"),
                   ("Actuator", "OK648 linear actuator, 1500 N, 150 mm stroke"),
                   ("Sensing", "600 PPR quadrature encoder; 20 kg load cell with HX711 24-bit ADC"),
                   ("Controllers", "Two ESP32-S3 boards running MicroPython"),
                   ("Safety", "5 A fuse, hardware E-stop, boot pull-downs on the H-bridge")])]),

      ("how", "How it works", [
        ("callouts", "images/bloom/trainer-lineart.png", 2000, 1258, CALLOUTS, "The training unit."),
        ("p", "You pull a D-grip handle on a cord. The cord runs through a 5:1 pulley block to a carriage held back "
              "by two extension springs. A linear actuator pushes the springs' back anchor to stretch them before you "
              "start, which is how the machine changes the load. The fifth strand of the block ends at a load cell inside the carriage."),
        ("p", "Bloom is two devices. The trainer's ESP32-S3 reads the encoder, load cell and selector dial and drives "
              "the actuator. The HomePot's ESP32-S3 drives the display and the flower servo. The only link between "
              "them is ESP-NOW, so the HomePot can sit anywhere in the room without a cable."),
        ("svgfig", system_svg, "System block diagram. Solid arrows are wired; the dashed arrow is the wireless link."),
        ("p", "A workout runs as a short loop. You set the resistance with the dial, the actuator moves to the "
              "matching spring preload, and you do a set. During the set the trainer counts reps and records "
              "force, then sends events to the HomePot: <i>workout start</i>, <i>rep update</i>, <i>set complete</i> "
              "and <i>workout complete</i>.")]),

      ("feel", "Changing the load without changing the feel", [
        ("p", "The goal was a load you can adjust in small steps where every setting feels like the same exercise, "
              "just heavier. Extension springs follow Hooke's law with an initial tension:"),
        ("eq", r"F = F_{init} + k\,\Delta x"),
        ("p", r"With \(x_0\) the installed stretch, \(p\) the preload set by the actuator, and \(x\) the handle travel, "
              r"the force at the handle (ignoring friction) is:"),
        ("eq", r"F_{handle} \approx \frac{F_{init} + k\left(x_0 + p + x/5\right)}{5}"),
        ("p", r"The preload \(p\) only appears as an offset. The slope at the handle is always \(k/25\) per mm, "
              r"whatever the setting, so the actuator shifts the whole force curve up or down without changing its "
              r"shape. The two springs act in parallel, so \(k = 2 \times 6.6 = 13.2\) lbf/in, or 2.31 N/mm. Over "
              r"one full pull the force rises by \(2.31 \times 80 / 5 = 37\) N (8.3 lbf) at every setting, and each "
              r"millimetre of preload adds \(2.31/5 = 0.46\) N at the handle."),
        ("p", "The 5:1 ratio is what keeps the machine compact. 400 mm of handle travel needs only 80 mm of spring "
              "stretch, so the springs, carriage and actuator fit in a short frame. The actuator never moves under "
              "load; it only changes the setting between sets."),
        ("p", "With the springs' 13.4 lbf combined initial tension and 0.5 in of installed stretch, the handle starts "
              "at 4.0 lbf with the actuator at home. The actuator has 86 mm of stroke left beyond home."),
        ("table", ["Preload", "Start of pull", "End of pull", "End of pull, with friction"],
                  [["0 mm (home)", "17.8 N (4.0 lbf)", "54.8 N (12.3 lbf)", "67 N (15.0 lbf)"],
                   ["25 mm", "29.4 N (6.6 lbf)", "66.3 N (14.9 lbf)", "81 N (18.2 lbf)"],
                   ["50 mm", "40.9 N (9.2 lbf)", "77.9 N (17.5 lbf)", "95 N (21.4 lbf)"],
                   ["75 mm", "52.5 N (11.8 lbf)", "89.5 N (20.1 lbf)", "109 N (24.5 lbf)"],
                   ["86 mm (full stroke)", "57.8 N (13.0 lbf)", "94.8 N (21.3 lbf)", "116 N (26.0 lbf)"]],
                  "Handle force across the preload range. The friction column uses the estimate below."),
        ("p", r"Friction matters because the cord wraps several pulleys. Taking 95% efficiency per pulley (typical "
              r"for a 608 bearing), the block's real advantage is \((1 - 0.95^5)/(1 - 0.95) = 4.52\) instead of 5, "
              r"and the exit pulley and roller after it cost another \(0.95^2 = 0.90\). On the pull, the handle force "
              r"comes out about 22% above the ideal value, which is how the top setting reaches about 25 lbf. The "
              r"return stroke feels lighter by about the same amount."),
        ("fig", "images/bloom/springs.jpg", "Extension springs and the linear actuator that sets their preload.")]),

      ("frame", "Carrying 25 lbf through printed parts", [
        ("p", "Most of the structure is printed, so every part in the load path "
              "was checked at the 25 lbf (111 N) design limit. At that limit the springs carry 5 &times; 111 = "
              "556 N in total (278 N each), and every strand of the block carries 111 N."),
        ("table", ["Part", "Load", "Capacity", "Margin"],
                  [["Carriage and fixed pulleys (180&deg; wrap)", "2T = 222 N, about 270 N with friction", "608 bearing, about 1,370 N static", "5 to 6"],
                   ["Exit pulley (90&deg; wrap)", "&radic;2 &times; T = 157 N", "608 bearing", "about 9"],
                   ["Roller (10&deg; bend)", "2 &times; 111 &times; sin 5&deg; = 19 N", "608 bearing", "large"],
                   ["Linear actuator", "556 N holding", "1,500 N rated", "2.7"],
                   ["Load cell", "111 N = 11.3 kgf", "20 kg", "57% of range"]],
                  "Loads at the 25 lbf design limit."),
        ("p", "The cord's bend ratio is the pulley pitch diameter over the cord diameter: 42.8 / 2.8 = 15. Synthetic "
              "cord wants at least 8 to 10, so the pulleys are large enough not to wear it through."),
        ("p", "The frame is longer than any printer bed, so the base is a row "
              "of printed floor tiles joined with dovetails. Every pulley has a cord keeper so the cord can't jump the "
              "groove when it goes slack on the return, and the handle is a printed D-grip."),
        ("p", "During assembly the cord exit turned out to be 34 mm off its design height. Rather than reprint parts, "
              "I added a clip-on roller that bends the cord about 10&deg; back into line. It carries only 19 N at "
              "full load.")]),

      ("reps", "Measuring every rep", [
        ("p", "A 600 PPR quadrature encoder sits on a pulley shaft driven by the cord. Its two channels are a quarter "
              "cycle apart, so the firmware counts every edge on both channels, 2400 counts per revolution, and uses "
              "their order for direction. Decoding runs in an interrupt handler so counts aren't missed during a "
              r"fast pull. For \(n\) counts on a pulley of radius \(r\):"),
        ("eq", r"\theta = \frac{2\pi n}{2400}, \qquad x = r\,\theta"),
        ("p", "The encoder pulley's pitch radius is 21.4 mm, so one count is 0.056 mm of cord. The encoder pulley "
              "sits after the third strand of the block, where the cord moves at 3/5 of handle speed, so one count "
              "is 0.093 mm at the handle: 10.7 counts per millimetre of handle travel, and about 4,280 counts over a full 400 mm pull."),
        ("p", "A rep is an extension and return of the cord. The firmware counts one when the handle goes out at "
              "least 2 in and comes back within 1 in of the start, and ignores anything shorter than 250 ms. The "
              "extent of each rep gives range of motion and its duration gives speed, so slowing reps show fatigue "
              "within a set."),
        ("p", "The load cell sits inside the far end of the carriage, on the dead end of the cord, so it reads the tension in that strand, which is the "
              "handle force when friction is ignored. Its millivolt bridge output goes through an HX711 24-bit ADC, "
              "and the scale factor comes from hanging known masses. At the design limit it reads 11.3 kgf, 57% of "
              "its 20 kg range.")]),

      ("safety", "Safe to use alone", [
        ("p", "Bloom is meant for older adults training at home, often with nobody else in the room, and it has a "
              "motor that stretches springs. So the safety layers don't depend on the firmware behaving."),
        ("p", "The actuator runs from a 12 V supply through a 5 A fuse and the emergency stop before it reaches the "
              "IBT-2 H-bridge. The E-stop cuts motor power in hardware, so it works even if the code hangs. "
              "10 k&Omega; pull-downs hold the H-bridge inputs low while the ESP32 boots, when its pins float, so the "
              "actuator can't twitch at power-up. The ESP32, HX711 and the encoder's 4.7 k&Omega; pull-ups run on "
              "3.3 V logic, and every supply shares one ground."),
        ("p", "In software, the actuator only moves between sets, so the load never changes in the middle of a pull. "
              "If the encoder reports a cable position outside the physical range, the trainer stops, asks the user "
              "to release the cable and restart, and sends nothing to the HomePot. The E-stop and the selector dial "
              "are 22 mm panel switches on top of the enclosure."),
        ("fig", "images/bloom/enclosure.jpg", "Electronics enclosure with the E-stop, selector dial, encoder and H-bridge.", "natural")]),

      ("progress", "Showing progress", [
        ("p", "Numbers on a screen are easy to ignore, so the HomePot shows progress as something physical. It's a "
              "separate ESP32-S3 with a TFT display and a servo-driven flower. The display shows the weekly goal, "
              "the last workout and the current set, switches to a summary when a workout ends, and tracks the "
              "heaviest load each session against the first one."),
        ("p", "The flower is a rack and pinion. The servo drives a 20-tooth rack up through the centre of the pot, "
              "about 3 in of travel, and the rack turns a pinion at the root of each of the seven petals. As workout "
              "days add up, the rack rises and the petals open."),
        ("p", "Each packet from the trainer is JSON. The HomePot checks every field's type and range, ignores a "
              "session it has already logged, and drops anything malformed instead of displaying it."),
        ("fig", "images/bloom/homepot.jpg", "HomePot during a workout: set 1 of 2, rep 1 of 3, at 7.3 lb. The flower is still closed.", "natural")]),

      ("next", "Results and what I'd change", [
        ("p", "The trainer and HomePot worked together end to end: the dial set the resistance, the actuator moved "
              "to the new preload between sets, reps and sets were counted, and the HomePot updated over ESP-NOW."),
        ("p", "What I'd change:"),
        ("list", ["Add position feedback to the actuator, so the preload is measured instead of inferred from run time.",
                  "Cap the preload in firmware by force rather than by stroke. With friction, full stroke lands at about 26 lbf on the pull, just over the 25 lbf target.",
                  "Calibrate the load cell through the handle instead of on the dead end, so the reading includes pulley friction.",
                  "Use a stronger drive for the flower."])]),
    ]
