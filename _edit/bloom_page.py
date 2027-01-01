# Bloom project page content. Imported by build.py.

SYSTEM_SVG = r'''<svg viewBox="0 0 760 320" role="img" aria-label="Block diagram: the trainer ESP32-S3 reads the encoder, load cell and selector and drives the actuator through an IBT-2 H-bridge; 12 V power passes a 5 A fuse and the E-stop before the H-bridge; the trainer talks to the HomePot ESP32-S3 over ESP-NOW, which drives the display and flower servo." style="font: 500 13px/1 Archivo, system-ui, sans-serif; color: currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>
<g fill="none" stroke="currentColor" stroke-width="1.2">
  <rect x="10" y="34" width="500" height="276" stroke-dasharray="3 4" opacity=".55"/>
  <rect x="530" y="34" width="220" height="168" stroke-dasharray="3 4" opacity=".55"/>
  <rect x="28" y="52" width="142" height="34"/><rect x="28" y="102" width="142" height="34"/><rect x="28" y="152" width="142" height="34"/>
  <rect x="230" y="52" width="130" height="134" stroke-width="1.8"/>
  <rect x="230" y="238" width="130" height="46"/><rect x="392" y="238" width="102" height="46"/>
  <rect x="22" y="238" width="72" height="46"/><rect x="108" y="238" width="54" height="46"/><rect x="176" y="238" width="44" height="46"/>
  <rect x="546" y="82" width="98" height="66" stroke-width="1.8"/>
  <rect x="666" y="60" width="72" height="34"/><rect x="666" y="136" width="72" height="34"/>
</g>
<g fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ah)">
  <path d="M170 69H228"/><path d="M170 119H228"/><path d="M170 169H228"/>
  <path d="M295 186V236"/><path d="M360 261H390"/>
  <path d="M94 261H106"/><path d="M162 261H174"/><path d="M220 261H228"/>
  <path d="M644 104L664 80"/><path d="M644 126L664 150"/>
  <path d="M360 115H544" stroke-dasharray="6 5"/>
</g>
<g fill="currentColor" text-anchor="middle">
  <text x="99" y="74">Rotary encoder</text><text x="99" y="124">Load cell + HX711</text><text x="99" y="174">Selector dial</text>
  <text x="295" y="112">Trainer</text><text x="295" y="130">ESP32-S3</text>
  <text x="295" y="258">IBT-2</text><text x="295" y="275">H-bridge</text>
  <text x="443" y="258">Linear</text><text x="443" y="275">actuator</text>
  <text x="58" y="258">12 V</text><text x="58" y="275">supply</text>
  <text x="135" y="258">5 A</text><text x="135" y="275">fuse</text>
  <text x="198" y="266">E-stop</text>
  <text x="595" y="112">HomePot</text><text x="595" y="130">ESP32-S3</text>
  <text x="702" y="82">Display</text><text x="702" y="158">Servo</text>
  <text x="452" y="106">ESP-NOW</text><text x="316" y="215" text-anchor="start">PWM</text>
</g>
<g fill="currentColor" opacity=".7"><text x="20" y="24">Training unit</text><text x="540" y="24">HomePot</text></g>
</svg>'''

from bloom_sections import sections as _sections
SECTIONS = _sections(SYSTEM_SVG)

BLOOM = dict(slug="bloom", title="Project Bloom", field="Mechatronics", year="2026",
    org="ME 100",
    hero="images/bloom/lineart.png",
    dek="A spring-based strength trainer for older adults that sets its own resistance, counts every rep, "
        "and opens a flower on a bedside display as the week's workouts add up.",
    stats=[("25 lbf", "max handle force"), ("5:1", "pulley block"), ("400 mm", "handle travel")],
    block=[("Role", "All mechanical design, part of the electronics"), ("Team", "With Ali Karim"),
           ("Course", "ME 100, UC Berkeley"), ("Date", "December 2026"),
           ("Tools", "Onshape, 3D printing, ESP32-S3, MicroPython")],
    sections=SECTIONS)
