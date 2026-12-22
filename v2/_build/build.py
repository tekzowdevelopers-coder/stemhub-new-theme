# Tekzow STEMHub v2 — page generator.  Run from the project root:  python v2/_build/build.py v2
import sys, os, time, json
from urllib.parse import quote, quote_plus

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
VER = time.strftime("%Y%m%d%H%M")
LOGO = "https://www.tekzowstemhub.com/assets/img/logo.png"
PHONE = "+91 93458 95217"; TEL = "tel:+919345895217"
EMAIL = "joinus@tekzowstemhub.com"
WA = "https://wa.me/919345895217?text=" + quote("Hi Tekzow STEMHub! I'd like to book a free demo class for my child.")
IG_MAIN = "https://www.instagram.com/tekzowstemhub/"
IG_HOSUR = "https://www.instagram.com/tekzow_stemhub_hosur/"
YT = "https://www.youtube.com/watch?v=_sI_Ps7JSEk"

# ---------------------------------------------------------------- icons
P = {
 "bot": '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4M9 4h6"/><circle cx="9" cy="14" r="1.3"/><circle cx="15" cy="14" r="1.3"/><path d="M2 13v3M22 13v3"/>',
 "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 "vr": '<path d="M3 8.5A2.5 2.5 0 0 1 5.5 6h13A2.5 2.5 0 0 1 21 8.5v6a2.5 2.5 0 0 1-2.5 2.5H16l-2-2.5h-4L8 17H5.5A2.5 2.5 0 0 1 3 14.5z"/><circle cx="8" cy="11.5" r="1.6"/><circle cx="16" cy="11.5" r="1.6"/>',
 "hand": '<path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V10M10 9.5V4a1.5 1.5 0 0 1 3 0v6M13 9V5.5a1.5 1.5 0 0 1 3 0V12M16 10.5a1.5 1.5 0 0 1 3 0V15a7 7 0 0 1-7 7h-.6a7 7 0 0 1-5.3-2.4L3.4 16.6a1.6 1.6 0 0 1 2.3-2.2L7 15.5V11"/>',
 "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 13.9L7 22l5-3 5 3-1.5-8.1"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "rocket": '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2c.8-.8.8-2.2 0-3s-2.2-.8-3 0z"/><path d="M12 15l-3-3a20 20 0 0 1 2-4A12 12 0 0 1 21 3c0 3-1 8-5 10.5a20 20 0 0 1-4 1.5z"/><circle cx="15.5" cy="8.5" r="1.5"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "school": '<path d="M3 10l9-6 9 6-9 6z"/><path d="M7 12.5V17c0 1.5 2.5 3 5 3s5-1.5 5-3v-4.5M21 10v6"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.2A5 5 0 0 1 22 19"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M19 19v2H6"/>',
 "flask": '<path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "cube": '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
 "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
 "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
 "yt": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z"/>',
 "wa": '<path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1.2-1.6-2-1-1 1c-1.3-.5-2.4-1.6-2.9-2.9l1-1-1-2z"/>',
 "gift": '<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M3 13h18M12 9v12M12 9c-2-4-7-5-7-2 0 2 4 2 7 2zM12 9c2-4 7-5 7-2 0 2-4 2-7 2z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 6H4v2a3 3 0 0 0 3 3M17 6h3v2a3 3 0 0 1-3 3"/>',
 "bulb": '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
}
def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'
STAR = '<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg>'
STARS = f'<div class="stars" role="img" aria-label="5 out of 5">{STAR*5}</div>'

def media(slot, cls, icon, alt, eager=False):
    """Image slot: shows branded art until assets/img/<slot>.webp exists (Gemini images)."""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<div class="media {cls}"><div class="ph">{ic(icon)}</div>'
            f'<img src="assets/img/{slot}.webp" alt="{alt}" {load} onerror="this.remove()"></div>')

# ---------------------------------------------------------------- data
TRACKS = [
 dict(key="robotics", slug="robotics.html", name="STEM & Robotics", short="Robotics", icon="bot", grades="Grades 1–9", ages="Ages 5+",
      color="#1d75f3", tag="Build. Test. Improve.",
      blurb="Build robots, explore sensors and learn engineering through fun, practical activities.",
      sub="Hands-on robotics and STEM learning for future innovators.",
      overview=["Our STEM & Robotics program introduces children to engineering through hands-on robot building, coding and real-world problem solving. They learn how machines work, how sensors read the world around them, and how logic and code bring a robot to life.",
                "The curriculum is level-wise: children progress from simple mechanical models to advanced robotic systems with sensors, motors and controllers.",
                "Working alone and in teams, students design, build, test and improve their robots, growing creativity, collaboration and analytical thinking."],
      provide=[("hand","Hands-on robotics","Real robotic models with motors, gears and sensors, built step by step."),
               ("code","Coding integration","Block-based and text-based coding to control movement, logic and automation."),
               ("flask","STEM projects","Real-world challenges that build problem-solving and engineering thinking."),
               ("award","Expert mentors","Certified STEM instructors with continuous feedback and support.")]),
 dict(key="coding", slug="coding-ai.html", name="Coding & AI", short="Coding & AI", icon="code", grades="Grades 3–9", ages="Ages 8+",
      color="#7b61ff", tag="Think like a programmer.",
      blurb="Block coding, Python and AI tools that build logical and computational thinking.",
      sub="Build logic, creativity and intelligence through coding and AI.",
      overview=["Coding & AI introduces children to logical thinking, programming and artificial intelligence through interactive projects. Students start with block-based coding and move confidently to text-based programming.",
                "They build strong foundations in algorithms, problem-solving, game development and the real-world uses of AI.",
                "Through coding challenges, AI mini-projects and creative apps, students gain confidence and computational thinking skills."],
      provide=[("code","Coding foundations","Scratch, Python basics, logic, loops, conditions and functions."),
               ("spark","AI tools & ideas","What AI is, how machines learn, and kid-friendly AI tools."),
               ("layers","Project-based","Games, apps, chatbots and logic projects built with guidance."),
               ("users","Live guidance","Mentoring, doubt-solving sessions and regular skill checks.")]),
 dict(key="iot", slug="electronics-iot.html", name="Electronics & IoT", short="Electronics & IoT", icon="chip", grades="Grades 4–9", ages="Ages 9+",
      color="#0fa98c", tag="Wire it. Code it. Connect it.",
      blurb="Circuits, sensors, motors and IoT projects that build real-world skills.",
      sub="Learn electronics, sensors and smart IoT systems through hands-on projects.",
      overview=["Electronics & IoT teaches the fundamentals of electronics, circuits and smart systems. Children learn how components work together and how devices talk to each other through sensors and controllers.",
                "The course covers basic electronics, microcontrollers, IoT concepts and real uses like smart homes, automation and sensor-based systems.",
                "Students build circuits, connect sensors, program controllers and create IoT mini-projects that mirror real technology."],
      provide=[("chip","Electronics basics","Resistors, LEDs, sensors, motors and power, through experiments."),
               ("cube","Microcontrollers","Program boards to control sensors, outputs and automated systems."),
               ("wifi","IoT applications","Smart-home, weather-monitoring and sensor-alert projects."),
               ("hand","Hands-on builds","Real IoT projects that grow logic and technical confidence.")]),
 dict(key="arvr", slug="ar-vr.html", name="AR / VR & Creative AI", short="AR / VR", icon="vr", grades="Grades 5–9", ages="Ages 10+",
      color="#ff7a59", tag="Design new worlds.",
      blurb="Immersive AR & VR modules that make STEM concepts come alive.",
      sub="Explore immersive technologies and creative AI through hands-on innovation.",
      overview=["AR / VR & Creative AI introduces children to immersive technology and AI-powered creativity. They explore how digital worlds are designed, how virtual environments work, and how AI can help create content.",
                "Technology meets creativity: students build AR experiences, VR environments, 3D models and AI-generated designs with industry-relevant tools.",
                "They design interactive AR scenes, explore virtual worlds and experiment with AI for images, animation and storytelling."],
      provide=[("vr","AR & VR fundamentals","Augmented and virtual reality basics: environments, interactions and design."),
               ("cube","3D design","Create 3D objects and scenes for AR/VR with beginner-friendly tools."),
               ("spark","Creative AI","AI tools for images, animation, storytelling and digital content."),
               ("rocket","Innovation projects","Immersive AR/VR experiences and AI-powered creative projects.")]),
]
TK = {t["key"]: t for t in TRACKS}

LEVELS = [
 dict(n=1, name="Junior Robotics & STEM", ages="Ages 4–5", grades="Pre-primary", min=5, max=5,
      desc="First robots, playful science activities, simple coding games and creative experiments that spark an early love for STEM.",
      chips=["Basic robotics","Science play","Coding games","Creativity"]),
 dict(n=2, name="Robotics & Coding Basics", ages="Ages 6–8", grades="Grades 1–3", min=6, max=7,
      desc="Children build their first working robots and move from play to block coding: sequences, loops and simple sensors through guided projects.",
      chips=["Robot building","Block coding","Simple sensors","Team challenges"]),
 dict(n=3, name="Intermediate Robotics & AI", ages="Ages 8–9", grades="Grades 3–4", min=8, max=9,
      desc="Mechanics meet logic: sensors and motors, smarter robot behaviour, and a first look at how AI works.",
      chips=["Sensors & motors","Logic building","Intro to AI","Design challenges"]),
 dict(n=4, name="Advanced Robotics & Electronics", ages="Ages 10–11", grades="Grades 5–6", min=10, max=11,
      desc="Students wire circuits, program controllers and build more complex robotic systems with real engineering thinking.",
      chips=["Circuits","Microcontrollers","Advanced builds","Engineering"]),
 dict(n=5, name="AI, IoT & AR/VR Innovators", ages="Ages 12–13+", grades="Grades 7–9", min=12, max=14,
      desc="Real Python, AI tools, IoT systems and AR/VR worlds, ending in innovation projects children can proudly showcase.",
      chips=["Python","AI tools","IoT projects","AR / VR"]),
]

QUOTES = [("Anitha R","Parent","Honestly very happy with STEMHub. My son waits the whole week for robotics class. Trainers are very patient and explain concepts clearly. His interest in science has really improved after joining.","#1d75f3"),
          ("Suresh K","Whitefield","We were searching for a good after-school STEM program in Bengaluru and STEMHub was the right choice. Classes are very interactive and practical. My child enjoys coding sessions a lot.","#7b61ff"),
          ("Priya M","Electronic City","My daughter attends online AI classes. Teachers are friendly and give individual attention even in online sessions. Projects are simple, practical and easy to understand.","#0fa98c"),
          ("Ravi & Deepa","Yelahanka","STEMHub is doing a really good job. Robotics kits, experiments and hands-on activities are excellent. They also update parents regularly. We have already recommended this to our friends.","#ff7a59")]

FAQ = [("What after-school STEM programs do you offer?","Robotics, Coding, AI, Electronics, AR/VR and hands-on STEM activities for children aged 5 and up. Every session focuses on practical learning and real projects."),
       ("Do you provide online robotics & coding classes?","Yes. Live online classes cover Coding, Python, AI tools, Robotics simulation, 3D design and STEM virtual labs, with guided projects and live mentors."),
       ("My child is a beginner. Can they join?","Absolutely. Beginner levels need no prior experience. We start with simple ideas and build up through fun, interactive projects."),
       ("How are classes conducted?","Small groups with live instructors and project-based learning. Centre classes use activity kits; online classes use interactive tools and simulations."),
       ("How is my child's level decided?","Levels follow age and grade, and our trainers confirm the right level after the free demo class based on your child's comfort and experience."),
       ("What outcomes can parents expect?","Creativity, problem-solving, coding skills, robotics knowledge and confidence, plus real projects your child can show in competitions and portfolios.")]

BRANCHES = [
 dict(name="Electronic City", badge="Head office", city="Electronic City, Bengaluru, Karnataka", address="",
      phones=[PHONE], hours="After school & weekends", note="Robotics, Coding, AI, IoT & AR/VR", img="centre-ecity"),
 dict(name="RR Nagar", badge="Branch", city="RR Nagar, Bengaluru, Karnataka", address="",
      phones=[PHONE], hours="Call to book a free centre visit", note="Robotics, AI & Coding · Ages 5+ · Certificate", img="centre-rrnagar"),
 dict(name="Hosur", badge="Branch", city="Hosur, Tamil Nadu",
      address="2nd Floor, Plot 15, Nandhavanam Phase 1, Hello Kids Preschool, near Venkateshwara Temple, Gokul Nagar, Hosur, Tamil Nadu",
      phones=["+91 73972 96153", PHONE], hours="Every Saturday & Sunday", note="Robotics, AI & Coding · Ages 5+", img="centre-hosur"),
]
def maplink(b): return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(b["address"] or f'Tekzow STEMHub {b["city"]}')
def tel(p): return "tel:" + p.replace(" ", "")

# ---------------------------------------------------------------- shell
def head(title, desc, canon, ld=False):
    j = ""
    if ld:
        subs = [{"@type": "EducationalOrganization", "name": f'Tekzow STEMHub – {b["name"]}', "telephone": tel(b["phones"][0])[4:],
                 "address": {"@type": "PostalAddress", "streetAddress": b["address"] or b["city"].split(",")[0],
                             "addressLocality": "Hosur" if b["name"] == "Hosur" else "Bengaluru",
                             "addressRegion": "Tamil Nadu" if b["name"] == "Hosur" else "Karnataka", "addressCountry": "IN"}} for b in BRANCHES]
        data = {"@context": "https://schema.org", "@type": "EducationalOrganization", "name": "Tekzow STEMHub",
                "url": "https://www.tekzowstemhub.com/", "logo": LOGO, "email": EMAIL, "telephone": "+919345895217",
                "sameAs": [IG_MAIN, IG_HOSUR], "description": "Robotics, Coding, AI, Electronics, IoT and AR/VR classes for kids aged 5+.",
                "subOrganization": subs}
        j = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.tekzowstemhub.com/{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.tekzowstemhub.com/assets/img/hero.webp">
<meta name="theme-color" content="#001b48">
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={VER}">
{j}</head>
<body>
'''

def nav(active):
    def cur(k): return ' aria-current="page"' if k == active else ""
    dd = "".join(f'<a href="{t["slug"]}"><span class="ico" style="background:{t["color"]}">{ic(t["icon"])}</span><span><b>{t["name"]}</b><small>{t["ages"]} · {t["grades"]}</small></span></a>' for t in TRACKS)
    return f'''<header class="nav-wrap"><nav class="nav" aria-label="Main">
  <a class="brand" href="index.html" aria-label="Tekzow STEMHub home"><img src="{LOGO}" alt="Tekzow STEMHub" width="140" height="46"></a>
  <ul class="menu">
    <li><a href="index.html"{cur("home")}>Home</a></li>
    <li><a href="about.html"{cur("about")}>About</a></li>
    <li class="has-dd"><button type="button" aria-expanded="false">Programs {ic("chev","chev")}</button>
      <div class="dd">{dd}<a class="dd-all" href="programs.html"><span><b>All programs, levels &amp; online classes</b></span>{ic("arrow")}</a></div></li>
    <li><a href="school-tieup-registration.html"{cur("schools")}>For Schools</a></li>
    <li><a href="registration.html"{cur("contact")}>Contact</a></li>
  </ul>
  <div class="nav-cta">
    <a class="btn btn-sm" href="#book-demo" data-demo>Book free demo</a>
    <button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span></button>
  </div>
</nav></header>
<main id="main">
'''

GIFT_SVG = '''<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="10" y="28" width="44" height="28" rx="6" fill="#fff"/><rect x="6" y="19" width="52" height="11" rx="4" fill="#fec624"/><rect x="28" y="19" width="8" height="37" fill="#001b48" opacity=".85"/><path d="M32 19c-4-9-15-11-15-4 0 5 9 4 15 4zM32 19c4-9 15-11 15-4 0 5-9 4-15 4z" fill="#fec624" stroke="#001b48" stroke-width="2.4"/></svg>'''

def foot():
    tl = "".join(f'<li><a href="{t["slug"]}">{t["name"]}</a></li>' for t in TRACKS)
    br = "".join(f'<li>{ic("pin")}<a href="{maplink(b)}" target="_blank" rel="noopener"><b>{b["name"]}</b><br>{b["address"] or b["city"]}</a></li>' for b in BRANCHES)
    ages = "".join(f"<option>{a} years</option>" for a in range(5, 14)) + "<option>14+ years</option>"
    centres = "".join(f'<label class="opt"><input type="radio" name="centre" value="{c}" required><span>{c}</span></label>' for c in ["Electronic City","RR Nagar","Hosur","Online"])
    return f'''</main>
<footer class="footer">
  <div class="glow"></div>
  <div class="wrap f-top">
    <div>
      <a class="f-logo" href="index.html"><img src="{LOGO}" alt="Tekzow STEMHub"></a>
      <p>Future-ready STEM education for kids aged 5+. Robotics, Coding, AI, Electronics, IoT and AR/VR at our centres in Bengaluru and Hosur, live online, and in partner schools.</p>
      <div class="socials">
        <a href="{IG_MAIN}" target="_blank" rel="noopener" aria-label="Instagram">{ic("ig")}</a>
        <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("wa")}</a>
        <a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube">{ic("yt")}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a>
      </div>
    </div>
    <div><h4>Programs</h4><ul>{tl}<li><a href="programs.html#online">Online classes</a></li></ul></div>
    <div><h4>Explore</h4><ul>
      <li><a href="about.html">About us</a></li><li><a href="school-tieup-registration.html">School partnerships</a></li>
      <li><a href="about.html#labs">STEM lab setup</a></li><li><a href="registration.html">Admissions</a></li>
      <li><a href="registration.html#faq">Parent FAQ</a></li><li><a href="#book-demo" data-demo>Book a free demo</a></li></ul></div>
    <div><h4>Visit us</h4><ul class="f-contact">{br}
      <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
      <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{ic("ig")}<span><a href="{IG_MAIN}" target="_blank" rel="noopener">@tekzowstemhub</a><br><a href="{IG_HOSUR}" target="_blank" rel="noopener">@tekzow_stemhub_hosur</a></span></li>
    </ul></div>
  </div>
  <div class="wrap f-bottom"><span>&copy; <span data-year>2026</span> Tekzow STEMHub. All rights reserved.</span><span>Build · Code · Create · Innovate</span></div>
  <div class="f-word" aria-hidden="true">STEMHub</div>
</footer>

<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("wa")}<span class="tip">Chat with us</span></a>
<nav class="mbar" aria-label="Quick actions">
  <a href="{TEL}">{ic("phone")}Call</a>
  <a class="wa" href="{WA}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
  <a class="go" href="#book-demo" data-demo>{ic("cal")}Free demo</a>
</nav>

<button class="gift" type="button" id="gift-btn" aria-haspopup="dialog"><span class="box">{GIFT_SVG}<span class="dot"></span></span><span class="lbl">Tap to play</span></button>

<div class="modal" id="gift-modal" role="dialog" aria-modal="true" aria-labelledby="gift-title"><div class="mbox gift-box">
  <button class="x" type="button" data-close aria-label="Close">{ic("x")}</button>
  <img class="glogo" src="{LOGO}" alt="Tekzow STEMHub">
  <h3 id="gift-title">A surprise for your little innovator</h3>
  <p class="hint" id="gift-hint">Scratch the card to reveal your reward.</p>
  <div class="scratch" id="scratch">
    <div class="prize" aria-live="polite"><small>You've unlocked</small><strong id="prize-title">&nbsp;</strong><span id="prize-sub">&nbsp;</span></div>
    <canvas id="scratch-canvas" aria-hidden="true"></canvas>
  </div>
  <button class="reveal-link" type="button" id="gift-reveal">Can't scratch? Tap to reveal</button>
  <div class="gift-acts" id="gift-acts" hidden>
    <a class="btn btn-wa" id="gift-claim" href="{WA}" target="_blank" rel="noopener">{ic("wa")} Claim on WhatsApp</a>
    <a class="btn btn-ghost" href="#book-demo" data-demo>Book your class</a>
  </div>
  <p class="terms">For new enrolments only · One offer per child · Show this screen when you book.</p>
</div></div>

<div class="modal" id="demo-modal" role="dialog" aria-modal="true" aria-labelledby="demo-title"><div class="mbox demo-box">
  <div class="demo-top">
    <span class="bub b1"></span><span class="bub b2"></span>
    <button class="x" type="button" data-close aria-label="Close">{ic("x")}</button>
    <div class="logo"><img src="{LOGO}" alt="Tekzow STEMHub"></div>
    <h3 id="demo-title">Book a free demo class</h3>
    <p>Robotics, AI &amp; Coding for ages 5+. We'll call you within one working day to confirm your slot.</p>
  </div>
  <form class="demo-form" id="demo-form" novalidate>
    <div class="offer-bar" id="offer-bar" hidden>{ic("gift")}<span></span></div>
    <input type="hidden" name="offer" id="offer-input"><input type="hidden" name="page" id="page-input">
    <div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="grid2">
      <div class="field"><label for="d-parent">Parent's name <span class="req">*</span></label><input id="d-parent" name="parent_name" required autocomplete="name"></div>
      <div class="field"><label for="d-phone">Phone / WhatsApp <span class="req">*</span></label><input id="d-phone" name="phone" type="tel" required inputmode="tel" autocomplete="tel" placeholder="10-digit mobile"></div>
      <div class="field"><label for="d-child">Child's name <span class="req">*</span></label><input id="d-child" name="child_name" required></div>
      <div class="field"><label for="d-age">Child's age <span class="req">*</span></label><select id="d-age" name="child_age" required><option value="">Select age</option>{ages}</select></div>
      <div class="field full"><span class="fl">Preferred centre <span class="req">*</span></span><div class="opts">{centres}</div></div>
      <div class="field"><label for="d-prog">Interested in</label><select id="d-prog" name="program"><option>Robotics</option><option>Coding &amp; AI</option><option>Electronics &amp; IoT</option><option>AR / VR</option><option>Not sure yet</option></select></div>
      <div class="field"><label for="d-time">Preferred time</label><select id="d-time" name="preferred_time"><option>Weekend morning</option><option>Weekend afternoon</option><option>Weekday evening</option><option>Any time</option></select></div>
      <div class="field full"><label for="d-email">Email <small>(optional)</small></label><input id="d-email" name="email" type="email" autocomplete="email"></div>
    </div>
    <p class="err-msg" id="demo-err" role="alert" hidden></p>
    <button class="btn" type="submit"><span class="lbl">Book my free demo</span>{ic("arrow","arr")}</button>
    <p class="note">We only use your details to arrange the demo class.</p>
  </form>
  <div class="done" id="demo-done" hidden>
    <svg class="tick" viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg>
    <h3>You're booked in!</h3>
    <p>Thanks <b id="done-name"></b>. Our team will call you shortly to confirm the demo slot.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener">{ic("wa")} Chat on WhatsApp</a><button class="btn btn-ghost" type="button" data-close>Done</button></div>
  </div>
</div></div>

<div class="modal" id="modal-ok" role="dialog" aria-modal="true"><div class="mbox"><div class="ico-ok">{ic("check")}</div><h3>Thank you!</h3><p>We've received your details. Our team will contact you soon.</p><button class="btn" type="button" data-close>Done</button></div></div>
<div class="modal" id="modal-err" role="dialog" aria-modal="true"><div class="mbox"><div class="ico-err">{ic("x")}</div><h3>Something went wrong</h3><p>Please try again, or call us on {PHONE}.</p><button class="btn" type="button" data-close>Close</button></div></div>
<script src="assets/js/main.js?v={VER}"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- sections
def tag(text, icon="spark", cls=""):
    return f'<span class="tag {cls}"><i>{ic(icon)}</i>{text}</span>'

def bento(exclude=None):
    t = [x for x in TRACKS if x["key"] != exclude]
    def tile(x, cls, eager=False):
        return f'''<a class="tile {cls} rv" href="{x["slug"]}">{media(x["key"], "m-"+x["key"], x["icon"], x["name"]+" class at Tekzow STEMHub")}
  <span class="pill">{x["ages"]}</span><span class="go">{ic("arrow")}</span>
  <h3>{x["name"]}</h3><p>{x["blurb"]}</p></a>'''
    if exclude:
        return '<div class="bento" style="grid-template-columns:repeat(3,1fr)">' + "".join(tile(x, "") for x in t) + "</div>"
    return f'''<div class="bento">
  {tile(TK["robotics"], "t-big")}
  {tile(TK["coding"], "")}
  {tile(TK["iot"], "")}
  {tile(TK["arvr"], "t-wide")}
  <div class="tile t-info t-wide rv"><div><span class="big">5</span></div><div><h3>Levels from age 5 to 13+</h3><p>A clear path from first robot to AI and IoT projects. Use the level finder below to see where your child starts.</p></div></div>
  <a class="tile t-wide rv" href="programs.html#online">{media("online", "m-navy", "video", "Child in a live online STEM class")}<span class="pill">Live online</span><span class="go">{ic("arrow")}</span><h3>Online classes</h3><p>Small live batches with expert mentors, from anywhere.</p></a>
</div>'''

def stats():
    items = [("50","+","Hands-on activities"),("15","+","Certified trainers"),("3","","Centres + online"),("5","","Learning levels")]
    return '<div class="stats">' + "".join(f'<div class="stat rv rv-d{i%3}"><b><span data-count="{n}">{n}</span><em>{s}</em></b><span>{l}</span></div>' for i,(n,s,l) in enumerate(items)) + "</div>"

def journey():
    steps = [("cal","Book a free demo","Pick a centre or online, and a time that suits you."),
             ("target","Find the right level","Our trainer matches your child to a level after the demo."),
             ("gear","Build real projects","Robots, code, circuits and apps, every single session."),
             ("trophy","Showcase & certify","Projects to show off, and a certificate on completion.")]
    s = "".join(f'<div class="step rv rv-d{i%3}"><div class="num">{ic(icn)}<i>{i+1}</i></div><h3>{h}</h3><p>{p}</p></div>' for i,(icn,h,p) in enumerate(steps))
    return f'''<div class="journey"><svg class="path" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30 C 160 -10, 220 70, 333 30 S 520 -10, 666 30 S 860 70, 1000 30"/></svg>{s}</div>'''

def finder():
    first = LEVELS[0]
    data = json.dumps([{k: l[k] for k in ("n","name","ages","grades","min","max","desc","chips")} for l in LEVELS])
    dots = "".join(f'<button type="button" aria-label="Level {l["n"]}" data-level="{l["n"]}"{" class=on" if l["n"]==1 else ""}></button>' for l in LEVELS)
    return f'''<div class="finder rv" data-finder='{data}'>
  <div>
    {tag("Level finder","target")}
    <h2>How old is your child?</h2>
    <p class="lead">Slide to their age and we'll show the level they'd start at.</p>
    <div class="age-display"><span id="age-val">5</span><small>years old</small></div>
    <input class="range" id="age-range" type="range" min="5" max="14" value="5" aria-label="Child's age">
    <div class="range-labels"><span>5</span><span>8</span><span>11</span><span>14+</span></div>
  </div>
  <div>
    <div class="level-card" id="level-card" aria-live="polite">
      <span class="lv" id="lv-tag">Level {first["n"]} · {first["ages"]}</span>
      <h3 id="lv-name">{first["name"]}</h3>
      <p id="lv-desc">{first["desc"]}</p>
      <div class="chips" id="lv-chips">{"".join(f"<span>{c}</span>" for c in first["chips"])}</div>
      <a class="btn btn-yellow" href="#book-demo" data-demo>Book a demo for this level {ic("arrow","arr")}</a>
    </div>
    <div class="level-dots">{dots}</div>
  </div>
</div>'''

def online(dark=True):
    cards = "".join(f'''<article class="gcard rv rv-d{i%3}">{media("online-"+t["key"], "m-"+t["key"], t["icon"], t["name"]+" online class")}
  <div class="body"><span class="live">Live online</span><h3>{t["name"]}</h3><span class="meta">{t["ages"]} · Limited seats</span>
  <a class="btn btn-sm btn-ghost" href="#book-demo" data-demo>Free demo</a></div></article>''' for i,t in enumerate(TRACKS))
    return f'''<section class="sec bg-navy" id="online" style="overflow:hidden"><div class="glow"></div><div class="wrap" style="position:relative">
  <div class="head-row"><div>{tag("Online classes","video")}<h2>Live classes, from anywhere</h2></div>
  <p class="lead">Small live batches with expert mentors, guided projects and doubt-solving sessions. Same hands-on approach, at home.</p></div>
  <div class="glass-grid">{cards}</div>
</div></section>'''

def centres(bg="bg-smoke"):
    cards = ""
    for i, b in enumerate(BRANCHES):
        ph = "".join(f'<li>{ic("phone")}<a href="{tel(p)}">{p}</a></li>' for p in b["phones"])
        cards += f'''<article class="centre rv rv-d{i}"><div class="cimg">{media(b["img"], "m-robotics", "pin", "Kids learning at Tekzow STEMHub " + b["name"])}<span class="badge">{b["badge"]}</span></div><div class="pin">{ic("pin")}</div>
  <h3>{b["name"]}</h3><p class="addr">{b["address"] or b["city"]}</p><div class="note">{b["note"]}</div>
  <ul><li>{ic("clock")}<span>{b["hours"]}</span></li>{ph}</ul>
  <div class="acts"><a class="btn btn-sm" href="#book-demo" data-demo data-centre="{b["name"]}">Book demo</a><a class="btn btn-sm btn-ghost" href="{maplink(b)}" target="_blank" rel="noopener">Directions</a></div></article>'''
    return f'''<section class="sec {bg}" id="centres"><div class="wrap">
  <div class="head">{tag("Our centres","pin")}<h2>Visit a STEMHub near you</h2><p class="lead">Hands-on classes at three centres across Bengaluru and Hosur, plus live online classes. Ages 5 and up.</p></div>
  <div class="centres">{cards}</div>
</div></section>'''

def schools_split():
    return f'''<section class="sec"><div class="wrap split">
  <div class="art-card rv">{media("schools", "m-navy", "school", "Modern STEM lab in a partner school")}
    <div class="float-card"><span class="ico">{ic("school")}</span><span><b>CBSE · ICSE</b><br>&amp; State Board aligned</span></div></div>
  <div class="rv rv-d1">
    {tag("For schools","school","yellow")}
    <h2>Bring a future-ready STEM lab to your school</h2>
    <p class="lead">Turnkey robotics and STEM labs, certified trainers, curriculum and kits, with year-round support.</p>
    <ul class="checks">
      <li><i>{ic("check")}</i>Complete Robotics &amp; STEM lab setup and management</li>
      <li><i>{ic("check")}</i>Certified trainers for in-school and after-school programs</li>
      <li><i>{ic("check")}</i>Customised curriculum for Grades 1–9</li>
      <li><i>{ic("check")}</i>AI, Coding, IoT &amp; AR/VR learning modules, plus ATL lab activities</li>
    </ul>
    <div class="btn-row"><a class="btn" href="school-tieup-registration.html">Partner with us {ic("arrow","arr")}</a><a class="link" href="about.html#labs">See lab setups {ic("arrow")}</a></div>
  </div>
</div></section>'''

def reviews():
    def card(n, loc, txt, c):
        return f'<figure class="review">{STARS}<p>"{txt}"</p><figcaption class="who"><span class="av" style="background:{c}">{n[0]}</span><span><b>{n}</b><span>{loc}, Bengaluru</span></span></figcaption></figure>'
    row = "".join(card(*q) for q in QUOTES)
    row2 = "".join(card(*q) for q in QUOTES[::-1])
    return f'''<section class="sec bg-cream" style="overflow:hidden"><div class="wrap"><div class="head">{tag("Parents love it","users","yellow")}<h2>What Bengaluru parents say</h2></div></div>
  <div class="reviews"><div class="rev-row">{row}{row}</div><div class="rev-row rtl">{row2}{row2}</div></div>
</section>'''

def faq(bg=""):
    items = "".join(f'<details class="rv"><summary>{q}<i>{ic("plus")}</i></summary><div class="ans"><p>{a}</p></div></details>' for q, a in FAQ)
    return f'''<section class="sec {bg}" id="faq"><div class="wrap">
  <div class="head">{tag("Parent FAQ","book")}<h2>Questions parents ask us</h2><p class="lead">Still unsure? Call <a class="link" href="{TEL}">{PHONE}</a> or WhatsApp us.</p></div>
  <div class="faq">{items}</div>
</div></section>'''

def cta():
    return f'''<section class="sec-sm"><div class="wrap"><div class="cta rv">
  <div class="on-dark">
    {tag("Free demo class","gift","yellow")}
    <h2>Let your child build their first robot this week</h2>
    <p>One free session is all it takes to see the spark. Book a demo at a centre near you, or join live online.</p>
    <div class="btn-row"><a class="btn btn-yellow" href="#book-demo" data-demo>Book a free demo {ic("arrow","arr")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Call us</a></div>
  </div>
  {media("mascot", "m-yellow mascot", "bot", "Tekzow STEMHub robot mascot")}
</div></div></section>'''

def page_top(crumb, tg, title, lead, slot=None, cls="m-navy", icon="bot", extra=""):
    if slot:
        return f'''<section class="page-top"><div class="blob b1"></div><div class="blob b2"></div><div class="dots"></div><div class="wrap">
  <div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></nav>{tg}<h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>
  <div class="rv">{media(slot, cls, icon, title, eager=True)}</div>
</div></section>'''
    return f'''<section class="page-top solo"><div class="blob b1"></div><div class="blob b2"></div><div class="dots"></div><div class="wrap">
  <div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></nav>{tg}<h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>
</div></section>'''

def write(name, html):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f: f.write(html)
    print("wrote", name)

# ---------------------------------------------------------------- pages
def home():
    tick = "".join(f'<span>{ic(i)}{w}</span>' for i, w in [("bot","Robotics"),("code","Coding"),("spark","Artificial Intelligence"),("chip","Electronics"),("wifi","IoT"),("vr","AR / VR"),("bulb","Design Thinking"),("hand","Maker Learning")] * 2)
    return head("Tekzow STEMHub | Robotics, Coding & AI Classes for Kids in Bengaluru & Hosur",
                "Hands-on Robotics, Coding, AI, Electronics, IoT and AR/VR classes for kids aged 5+ at Electronic City, RR Nagar and Hosur, live online and in partner schools.", "index.html", ld=True) + nav("home") + f'''
<section class="hero"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="dots"></div>
<div class="wrap">
  <div>
    {tag("Robotics · Coding · AI for ages 5+","bot")}
    <h1>Where young minds <span class="squiggle">build</span><br><span class="rotator" aria-hidden="true"><span class="on">robots.</span><span>code.</span><span>AI.</span><span>the future.</span></span><span class="sr">robots, code, AI and the future.</span></h1>
    <p class="lead">Hands-on STEM classes that turn curious kids into confident creators, at our centres in Electronic City, RR Nagar and Hosur, live online, and in partner schools.</p>
    <div class="btn-row"><a class="btn" href="#book-demo" data-demo>Book a free demo {ic("arrow","arr")}</a><a class="btn btn-ghost" href="programs.html">Explore programs</a></div>
    <div class="trust">
      <div class="faces"><span style="background:#1d75f3">A</span><span style="background:#7b61ff">S</span><span style="background:#0fa98c">P</span><span style="background:#ff7a59">R</span></div>
      <div>{STARS}<small><b>Loved by parents</b> across Bengaluru &amp; Hosur</small></div>
    </div>
  </div>
  <div class="hero-art">
    <div class="ring"></div><div class="disc"></div>
    {media("hero", "", "bot", "Children building a robot at Tekzow STEMHub", eager=True)}
    <div class="chip c1"><span class="ico" style="background:#1d75f3">{ic("bot")}</span><span>Build robots<small>Real kits, real code</small></span></div>
    <div class="chip c2"><span class="ico" style="background:#7b61ff">{ic("spark")}</span><span>Learn AI<small>Age-wise levels</small></span></div>
    <div class="chip c3"><span class="ico" style="background:#fec624;color:#001b48">{ic("award")}</span><span>Certified<small>On completion</small></span></div>
  </div>
</div></section>
<div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}</div></div>

<section class="sec"><div class="wrap">
  <div class="head-row"><div>{tag("Our programs","layers")}<h2>Four tracks. Endless things to build.</h2></div>
  <a class="btn btn-ghost" href="programs.html">All programs {ic("arrow","arr")}</a></div>
  {bento()}
</div></section>

<section class="sec-sm bg-smoke"><div class="wrap">{stats()}</div></section>

<section class="sec"><div class="wrap">
  <div class="head">{tag("How it works","rocket")}<h2>From first visit to first robot</h2><p class="lead">A simple, guided path for every child, whatever their starting point.</p></div>
  {journey()}
</div></section>

<section class="sec bg-smoke" id="levels"><div class="wrap">{finder()}</div></section>

{online()}
{centres("")}
{schools_split()}
{reviews()}
{faq()}
{cta()}
''' + foot()

def about():
    labs = [("robotics","bot","Robotics Lab",["Educational robot kits","Sensors & motors","Hands-on practice area"]),
            ("coding","code","Coding & AI Lab",["Scratch & Python setup","AI learning tools","Student coding stations"]),
            ("iot","chip","Electronics & IoT Lab",["Circuit & component kits","IoT device models","Real-world experiments"]),
            ("arvr","vr","AR / VR Innovation Lab",["AR/VR learning modules","3D design tools","Immersive learning"])]
    lc = "".join(f'<div class="lab rv rv-d{i%3}"><div class="limg">{media(k, "m-"+k, icn, n)}</div><div class="ico" style="background:{TK[k]["color"]}">{ic(icn)}</div><h3>{n}</h3><ul>{"".join(f"<li>{x}</li>" for x in it)}</ul></div>' for i,(k,icn,n,it) in enumerate(labs))
    vals = [("hand","Hands-on, always","Children learn by building robots, coding apps and exploring circuits."),
            ("award","Expert trainers","Certified, experienced trainers who explain with patience."),
            ("shield","Safe & supportive","A friendly space where kids feel confident to experiment."),
            ("rocket","Future-ready","A structured curriculum in Robotics, AI, Coding, IoT and AR/VR.")]
    vc = "".join(f'<div class="card rv rv-d{i%3}"><div class="ico">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(vals))
    return head("About Tekzow STEMHub | Hands-on STEM Learning for Kids",
                "Tekzow STEMHub is a future-ready learning ecosystem for Robotics, Coding, AI, Electronics and AR/VR, for children, schools and STEM centres.", "about.html") + nav("about") + page_top(
        "About", tag("About Tekzow STEMHub","users"), 'Build. Code. <span class="grad-text">Innovate.</span>',
        "A future-ready learning ecosystem that inspires young minds through STEM, Robotics, AI, Coding, Electronics, AR/VR and maker-based learning.",
        slot="about", cls="m-robotics", icon="users") + f'''
<section class="sec"><div class="wrap split">
  <div class="rv">{tag("Who we are","spark")}<h2>A learning ecosystem, not just a class</h2>
    <p class="lead">We partner with parents, schools, STEM centres and franchises to deliver world-class, hands-on learning that builds creativity, problem-solving and innovation skills.</p>
    <p>Our curriculum runs as a 9-month academic cycle or a 12-month year-round program, so it fits institutions of every size. Children learn in small groups at our centres in Electronic City, RR Nagar and Hosur, live online, or inside their own school.</p>
    <a class="btn" href="#book-demo" data-demo>Book a free demo {ic("arrow","arr")}</a></div>
  <div class="rv rv-d1">{stats()}</div>
</div></section>
<section class="sec bg-smoke"><div class="wrap"><div class="head">{tag("Our values","shield")}<h2>Why parents choose us</h2></div><div class="cards">{vc}</div></div></section>
<section class="sec"><div class="wrap"><div class="head">{tag("How we teach","gear")}<h2>Every session ends with something that works</h2></div>{journey()}</div></section>
<section class="sec bg-smoke" id="labs"><div class="wrap">
  <div class="head-row"><div>{tag("STEM lab setup","flask")}<h2>End-to-end STEM labs for schools &amp; centres</h2></div><a class="btn" href="school-tieup-registration.html">Plan a lab {ic("arrow","arr")}</a></div>
  <div class="cards">{lc}</div></div></section>
{centres("")}
{reviews()}
{cta()}
''' + foot()

def programs():
    return head("STEM Programs for Kids 5+ | Robotics, Coding, AI, IoT, AR/VR | Tekzow STEMHub",
                "Explore Tekzow STEMHub programs: STEM & Robotics, Coding & AI, Electronics & IoT and AR/VR, at centres and live online for ages 5+.", "programs.html") + nav("programs") + page_top(
        "Programs", tag("Programs","layers"), 'Programs for every <span class="grad-text">young innovator</span>',
        "Hands-on Robotics, Coding, AI, Electronics and AR/VR for ages 5 and up, after school, on weekends, live online or in your child's school.",
        slot="about", cls="m-robotics", icon="layers",
        extra=f'<div class="btn-row" style="margin-top:30px"><a class="btn" href="#book-demo" data-demo>Book a free demo {ic("arrow","arr")}</a><a class="btn btn-ghost" href="#levels">Find my child\'s level</a></div>') + f'''
<section class="sec"><div class="wrap">{bento()}</div></section>
<section class="sec bg-smoke" id="levels"><div class="wrap">{finder()}</div></section>
<section class="sec"><div class="wrap"><div class="head">{tag("How it works","rocket")}<h2>From first visit to first robot</h2></div>{journey()}</div></section>
{online()}
{faq()}
{cta()}
''' + foot()

def track(t):
    pv = "".join(f'<div class="card rv rv-d{i%3}"><div class="ico" style="background:{t["color"]};box-shadow:none">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(t["provide"]))
    ov = "".join(f"<p>{p}</p>" for p in t["overview"])
    extra = f'''<div class="facts"><span>{ic("users")}{t["ages"]}</span><span>{ic("school")}{t["grades"]}</span><span>{ic("pin")}Centres &amp; online</span><span>{ic("award")}Certificate</span></div>
  <div class="btn-row"><a class="btn" href="#book-demo" data-demo>Book a free demo {ic("arrow","arr")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} {PHONE}</a></div>'''
    return head(f'{t["name"]} Classes for Kids | Tekzow STEMHub Bengaluru & Hosur',
                f'{t["name"]} for {t["ages"].lower()}: {t["blurb"]} At our centres and live online.', t["slug"]) + nav("programs") + page_top(
        t["short"], tag(t["tag"], t["icon"]), t["name"], t["sub"], slot=t["key"], cls="m-"+t["key"], icon=t["icon"], extra=extra) + f'''
<section class="sec"><div class="wrap overview">
  <div class="prose rv">{tag("Overview","book")}<h2>What this program is about</h2>{ov}</div>
  <aside class="glance rv rv-d1"><h3>At a glance</h3>
    <dl><div><dt>Suitable for</dt><dd>{t["ages"]} · {t["grades"]}</dd></div><div><dt>Format</dt><dd>Centre &amp; live online</dd></div>
        <div><dt>Centres</dt><dd>E-City · RR Nagar · Hosur</dd></div><div><dt>Timings</dt><dd>After school &amp; weekends</dd></div><div><dt>Batch</dt><dd>Small groups</dd></div></dl>
    <a class="btn btn-yellow" href="#book-demo" data-demo>Book a free demo</a><a class="btn btn-ghost" href="https://wa.me/919345895217" target="_blank" rel="noopener">{ic("wa")} WhatsApp us</a>
  </aside>
</div></section>
<section class="sec bg-smoke"><div class="wrap"><div class="head">{tag("What we provide","gift")}<h2>Everything needed to learn by doing</h2></div><div class="cards">{pv}</div></div></section>
<section class="sec"><div class="wrap"><div class="head-row"><div>{tag("Keep exploring","layers")}<h2>Related programs</h2></div><a class="btn btn-ghost" href="programs.html">All programs</a></div>{bento(exclude=t["key"])}</div></section>
{cta()}
''' + foot()

def schools():
    offer = [("book","Syllabus aligned","Complements CBSE, ICSE and State Board frameworks without extra academic pressure."),
             ("layers","Grade-wise modules","Structured modules for Grades 1–9 with projects and assessments."),
             ("flask","Turnkey labs","Robotics, Coding & AI, Electronics & IoT and AR/VR labs, set up and managed."),
             ("users","Certified trainers","Trainers for timetable periods and after-school programs."),
             ("school","Flexible models","In-school, after-school and ATL lab activity models."),
             ("spark","Skill-based learning","Problem-solving, logic, creativity and innovation through real projects.")]
    oc = "".join(f'<div class="card rv rv-d{i%3}"><div class="ico">{ic(a)}</div><h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(offer))
    steps = [("mail","Send an inquiry","Share your vision, student strength and STEM needs."),("video","Campus visit or demo","We showcase programs and implementation models on-site or online."),
             ("book","Custom proposal","Curriculum plan, trainer model, lab requirements and pricing."),("rocket","Launch & support","We set up the lab, deploy trainers and support you all year.")]
    st = "".join(f'<div class="step rv rv-d{i%3}"><div class="num">{ic(a)}<i>{i+1}</i></div><h3>{b}</h3><p style="color:#9fb0cf">{c}</p></div>' for i,(a,b,c) in enumerate(steps))
    extra = f'<div class="btn-row" style="margin-top:30px"><a class="btn" href="#school-form">Request a partnership {ic("arrow","arr")}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} Talk to us</a></div>'
    return head("School Partnership & STEM Lab Setup | Tekzow STEMHub",
                "Partner with Tekzow STEMHub to bring Robotics, Coding, AI, Electronics, ATL lab activities and AR/VR into your school with curriculum, trainers and lab setup.", "school-tieup-registration.html") + nav("schools") + page_top(
        "For schools", tag("School partnerships","school","yellow"), 'Future-ready STEM, <span class="grad-text">built into your school</span>',
        "Curriculum integration aligned with CBSE, ICSE and State Board frameworks, plus labs, trainers and year-round support.",
        slot="schools", cls="m-navy", icon="school", extra=extra) + f'''
<section class="sec"><div class="wrap"><div class="head">{tag("What we offer","gift")}<h2>Everything your school needs to run STEM well</h2></div><div class="cards three">{oc}</div></div></section>
<section class="sec bg-navy" style="overflow:hidden"><div class="glow"></div><div class="wrap" style="position:relative"><div class="head">{tag("Partnership process","rocket")}<h2>From first call to first robot in four steps</h2></div><div class="journey">{st}</div></div></section>
<section class="sec" id="school-form"><div class="wrap split" style="align-items:start">
  <div class="rv">{tag("Let's talk","phone")}<h2>Partner with STEMHub</h2>
    <p class="lead">Bring Robotics, Coding, AI, Electronics, STEM labs, ATL activities and AR/VR learning directly to your school.</p>
    <div class="contact-tiles">
      <a class="ctile" href="{TEL}"><span class="ico">{ic("phone")}</span><span><small>Call us</small><b>{PHONE}</b></span></a>
      <a class="ctile" href="mailto:{EMAIL}"><span class="ico">{ic("mail")}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
      <div class="ctile"><span class="ico">{ic("pin")}</span><span><small>Centres</small><b>Electronic City · RR Nagar · Hosur</b></span></div>
    </div></div>
  <form class="form-card rv rv-d1" data-endpoint="school-mail.php">
    <h3>Request a school partnership</h3><p style="color:var(--muted)">We'll set up a campus visit or a virtual demo.</p>
    <div class="grid2">
      <div class="field full"><label for="s-school">School name <span class="req">*</span></label><input id="s-school" name="firstname" required></div>
      <div class="field"><label for="s-name">Contact person</label><input id="s-name" name="lastname"></div>
      <div class="field"><label for="s-phone">Phone</label><input id="s-phone" name="number" type="tel"></div>
      <div class="field full"><label for="s-email">Official email <span class="req">*</span></label><input id="s-email" name="email" type="email" required></div>
      <div class="field full"><label for="s-msg">Your requirement</label><textarea id="s-msg" name="message" placeholder="Grades, student strength, lab or trainer needs"></textarea></div>
    </div>
    <button class="btn" type="submit"><span class="lbl">Submit request</span>{ic("arrow","arr")}</button>
    <p class="note">We usually respond within one working day.</p>
  </form>
</div></section>
''' + foot()

def contact():
    return head("Admissions & Contact | Tekzow STEMHub Bengaluru & Hosur",
                "Apply for STEMHub classes, book a free demo, or visit us at Electronic City, RR Nagar (Bengaluru) or Hosur.", "registration.html", ld=True) + nav("contact") + page_top(
        "Contact", tag("Admissions & contact","phone"), 'Let\'s get your child <span class="grad-text">building</span>',
        "Apply for a seat, book a free demo class, or just ask us anything. We're happy to help.", slot="online", cls="m-navy", icon="phone") + f'''
<section class="sec"><div class="wrap split" style="align-items:start">
  <div class="rv">{tag("Reach us","phone")}<h2>Talk to the STEMHub team</h2>
    <p class="lead">Classes run after school and on weekends at our three centres, and live online.</p>
    <div class="contact-tiles">
      <a class="ctile" href="#book-demo" data-demo><span class="ico" style="background:var(--yellow);color:var(--navy)">{ic("cal")}</span><span><small>Fastest way</small><b>Book a free demo class</b></span></a>
      <a class="ctile" href="{WA}" target="_blank" rel="noopener"><span class="ico" style="background:#dcfce7;color:#16a34a">{ic("wa")}</span><span><small>WhatsApp</small><b>{PHONE}</b></span></a>
      <a class="ctile" href="{TEL}"><span class="ico">{ic("phone")}</span><span><small>Call</small><b>{PHONE}</b></span></a>
      <a class="ctile" href="mailto:{EMAIL}"><span class="ico">{ic("mail")}</span><span><small>Email</small><b>{EMAIL}</b></span></a>
    </div></div>
  <form class="form-card rv rv-d1" data-endpoint="student-mail.php" id="apply">
    <h3>Student application</h3><p style="color:var(--muted)">Our admissions team will contact you soon.</p>
    <div class="grid2">
      <div class="field"><label for="a-child">Child's name <span class="req">*</span></label><input id="a-child" name="child_name" required></div>
      <div class="field"><label for="a-dob">Date of birth <span class="req">*</span></label><input id="a-dob" name="child_dob" type="date" required></div>
      <div class="field"><label for="a-parent">Parent's name <span class="req">*</span></label><input id="a-parent" name="parent_name" required></div>
      <div class="field"><label for="a-desig">Parent's occupation <span class="req">*</span></label><input id="a-desig" name="parent_designation" required></div>
      <div class="field"><label for="a-email">Email <span class="req">*</span></label><input id="a-email" name="email" type="email" required></div>
      <div class="field"><label for="a-phone">Phone</label><input id="a-phone" name="phone" type="tel"></div>
      <label class="check full"><input type="checkbox" name="notice" value="yes"> Send me my child's weekly progress</label>
    </div>
    <button class="btn" type="submit"><span class="lbl">Apply now</span>{ic("arrow","arr")}</button>
  </form>
</div></section>
{centres()}
{faq()}
''' + foot()

write("index.html", home())
write("about.html", about())
write("programs.html", programs())
for t in TRACKS: write(t["slug"], track(t))
write("school-tieup-registration.html", schools())
write("registration.html", contact())
