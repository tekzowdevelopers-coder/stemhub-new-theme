# Generates the static pages for the Tekzow STEMHub redesign.
import sys, os, html
OUT = sys.argv[1]
import time
VER = time.strftime("%Y%m%d%H%M")  # cache-buster for CSS/JS
IMG = "https://www.tekzowstemhub.com/assets/img/"
PHONE = "+91 93458 95217"; TEL = "tel:+919345895217"
EMAIL = "joinus@tekzowstemhub.com"
DEMO = "https://calendar.app.google/otV3XHzySAvD9siz5"
from urllib.parse import quote as _q
WA = "https://wa.me/919345895217?text=" + _q("Hi Tekzow STEMHub! I'd like to book a free demo class for my child.")
IG_MAIN = "https://www.instagram.com/tekzowstemhub/"
IG_HOSUR = "https://www.instagram.com/tekzow_stemhub_hosur/"
HOSUR_FORM = "https://forms.gle/L8waCp4uwAfzbFNF8"

def ic(name, extra=""):
    p = {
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
     "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
     "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
     "x": '<path d="M6 6l12 12M18 6L6 18"/>',
     "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
     "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/>',
     "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
     "cube": '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
     "chat": '<path d="M21 12a8 8 0 0 1-11.7 7.1L3 21l1.9-6.3A8 8 0 1 1 21 12z"/>',
     "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
     "yt": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z"/>',
     "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
     "wa": '<path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1.2-1.6-2-1-1 1c-1.3-.5-2.4-1.6-2.9-2.9l1-1-1-2z"/>',
     "gift": '<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M3 13h18M12 9v12M12 9c-2-4-7-5-7-2 0 2 4 2 7 2zM12 9c2-4 7-5 7-2 0 2-4 2-7 2z"/>',
     "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{p}</svg>'

TRACKS = [
 dict(key="robotics", slug="robotics.html", name="STEM & Robotics", short="Robotics", icon="bot", grades="Grades 1–9",
      img=IMG+"service/sr-1-1.jpg", cls=IMG+"class/cl-1-1.jpg",
      tag="Build. Test. Improve.",
      blurb="Build robots, explore sensors, and learn engineering through fun, practical activities.",
      sub="Hands-on robotics and STEM learning for future innovators.",
      overview=["The STEM & Robotics program introduces students to engineering through hands-on robot building, coding and real-world problem solving. Students learn how machines work, how sensors interact with the environment, and how logic and programming bring robots to life.",
                "The program follows a structured, age-wise curriculum that progresses from basic mechanical models to advanced robotic systems using sensors, motors and controllers.",
                "Students work individually and in teams to design, build, test and improve robotic models — building creativity, collaboration and analytical thinking along the way."],
      provide=[("hand","Hands-on Robotics","Build real robotic models using motors, gears and sensors with step-by-step guided activities."),
               ("code","Coding Integration","Learn block-based and text-based coding to control robot movement, logic and automation."),
               ("flask","STEM Projects","Real-world challenges that improve problem-solving, creativity and engineering thinking."),
               ("award","Expert Mentorship","Guided by certified STEM instructors with continuous feedback and learning support.")],
      learn=["Gears, motors & simple machines","Sensors and how robots ‘see’","Block & text coding for robots","Team design challenges"]),
 dict(key="coding", slug="coding-ai.html", name="Coding & AI", short="Coding & AI", icon="code", grades="Grades 3–9",
      img=IMG+"service/sr-1-2.jpg", cls=IMG+"class/cl-1-2.jpg",
      tag="Think like a programmer.",
      blurb="Learn block coding, Python and AI tools that build logical and computational thinking.",
      sub="Build logic, creativity and intelligence through coding and AI.",
      overview=["The Coding & AI Skills program introduces students to logical thinking, programming concepts and artificial intelligence through interactive, engaging projects. Students begin with block-based coding and gradually move to text-based programming.",
                "The course builds strong foundations in algorithms, problem-solving, game development, AI tools and real-world applications of artificial intelligence.",
                "Students work on real coding challenges, AI-based mini projects and creative applications, growing their confidence and computational thinking."],
      provide=[("code","Coding Foundations","Scratch, Python basics, logic building, loops, conditions and functions."),
               ("spark","AI Tools & Concepts","An introduction to artificial intelligence, machine-learning ideas and AI-powered tools."),
               ("layers","Project-Based Learning","Build games, apps, chatbots and logic-based applications through guided projects."),
               ("users","Expert Guidance","Live mentoring, doubt-solving sessions and continuous skill assessment.")],
      learn=["Scratch → Python progression","Games, apps & chatbots","How AI and ML ideas work","Algorithms & problem solving"]),
 dict(key="iot", slug="electronics-iot.html", name="Electronics & IoT", short="Electronics & IoT", icon="chip", grades="Grades 4–9",
      img=IMG+"service/sr-1-3.jpg", cls=IMG+"class/cl-1-3.jpg",
      tag="Wire it. Code it. Connect it.",
      blurb="Hands-on learning with circuits, sensors, motors and IoT projects that build real-world skills.",
      sub="Learn electronics, sensors and smart IoT systems through hands-on projects.",
      overview=["The Electronics & IoT program introduces students to the fundamentals of electronics, circuits and smart systems. Students learn how components work together and how devices communicate using sensors and controllers.",
                "The course covers basic electronics, microcontrollers, IoT concepts and real-world applications such as smart homes, automation and sensor-based systems.",
                "Students build circuits, connect sensors, program controllers and create IoT mini projects that mirror real-world technology."],
      provide=[("chip","Electronics Basics","Resistors, LEDs, sensors, motors, circuits and power concepts through experiments."),
               ("cube","Microcontrollers","Work with Arduino-compatible boards to control sensors, outputs and automated systems."),
               ("wifi","IoT Applications","Build smart projects like home automation, weather monitoring and sensor-based alerts."),
               ("hand","Hands-on Projects","Real-world IoT projects that strengthen innovation, logic and technical confidence.")],
      learn=["Circuits, LEDs & sensors","Arduino-compatible boards","Smart-home & weather projects","Automation logic"]),
 dict(key="arvr", slug="ar-vr.html", name="AR / VR & Creative AI", short="AR / VR", icon="vr", grades="Grades 5–9",
      img=IMG+"service/sr-1-4.jpg", cls=IMG+"class/cl-1-4.jpg",
      tag="Design new worlds.",
      blurb="Immersive Augmented & Virtual Reality modules that make STEM concepts come alive.",
      sub="Explore immersive technologies and creative AI through hands-on innovation.",
      overview=["The AR / VR & Creative AI program introduces students to immersive technologies and AI-driven creativity. Learners explore how digital worlds are designed, how virtual environments work, and how AI can be used for content creation.",
                "The course blends technology with creativity: students build AR experiences, VR environments, 3D models and AI-generated designs using industry-relevant tools.",
                "Students design interactive AR scenes, explore virtual worlds, and experiment with AI tools for image generation, animation and digital storytelling."],
      provide=[("vr","AR & VR Fundamentals","The basics of augmented and virtual reality, including environments, interactions and design."),
               ("cube","3D Design & Modeling","Create 3D objects and scenes for AR/VR applications using beginner-friendly tools."),
               ("spark","Creative AI Tools","Use AI tools for image generation, animation, storytelling and digital content."),
               ("rocket","Innovation Projects","Build immersive AR/VR experiences and AI-powered creative projects.")],
      learn=["AR scenes & VR worlds","3D modelling basics","AI image & animation tools","Digital storytelling"]),
]

LEVELS = [("1","Junior Robotics & STEM","4–5 yrs"),("2","Robotics & Coding Basics","6–8 yrs"),
          ("3","Intermediate Robotics & AI","8–9 yrs"),("4","Advanced Robotics & Electronics","10–11 yrs"),
          ("5","AI, IoT & AR/VR Innovators","12–13 yrs")]

GUIDE = [("Level 1","Grades 1–2","STEM Foundation","Students explore basic robotics, fun science activities, simple coding games and creativity-based experiments to build early STEM interest.",["Basic robotics","Science activities","Coding games","Creative experiments"]),
         ("Level 2","Grades 3–4","Robotics & Coding Basics","Children build their first working robots and move from play to purposeful block coding — learning sequences, loops and simple sensors through guided projects.",["Robot building","Block coding","Simple sensors","Team challenges"]),
         ("Level 3","Grades 5–6","Advanced Robotics & Electronics","Students combine mechanics with circuits — wiring sensors and motors, programming controllers and building more complex robotic systems.",["Circuits","Motors & sensors","Controllers","Engineering design"]),
         ("Level 4","Grades 7–9","Coding, AI & Innovation","Learners write real code in Python, explore AI tools and IoT, and work in AR/VR to create innovation projects they can showcase.",["Python","AI tools","IoT projects","AR / VR"])]

# ---- Branches -------------------------------------------------------------
# Sources: tekzowstemhub.com, Instagram @tekzowstemhub and @tekzow_stemhub_hosur (Dec 2026).
# Hosur address + phone are from the Hosur launch flyer. RR Nagar has no published
# street address yet: fill in "address" (and optionally "map") and rerun this script.
from urllib.parse import quote_plus
BRANCHES = [
 dict(key="ecity", name="Electronic City", tag="Head office", city="Electronic City, Bengaluru, Karnataka",
      address="", map="", phones=[PHONE], hours="After school &amp; weekends", demo=DEMO,
      note="Robotics, Coding, AI, IoT &amp; AR/VR · Grades 1–9"),
 dict(key="rrnagar", name="RR Nagar", tag="Branch", city="RR Nagar, Bengaluru, Karnataka",
      address="", map="", phones=[PHONE], hours="Call to book a free centre visit", demo=DEMO,
      note="Robotics, AI &amp; Coding · Ages 5+ · Certificate on completion"),
 dict(key="hosur", name="Hosur", tag="Branch", city="Hosur, Tamil Nadu",
      address="2nd Floor, Plot 15, Nandhavanam Phase 1, Hello Kids Preschool, near Venkateshwara Temple, Gokul Nagar, Hosur, Tamil Nadu",
      map="", demo=HOSUR_FORM, phones=["+91 73972 96153", PHONE], hours="Weekend classes · Every Saturday &amp; Sunday",
      note="Robotics, AI &amp; Coding · Ages 5+"),
]
def map_link(b):
    q = b["address"] or f'Tekzow STEMHub {b["city"]}'
    return b["map"] or "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q.replace("&amp;", "&"))
def tel(p): return "tel:" + p.replace(" ", "")

def branches_section(white=False):
    cards = ""
    for b in BRANCHES:
        addr = b["address"] or b["city"]
        phones = "".join(f'<li>{ic("phone")}<a href="{tel(p)}">{p}</a></li>' for p in b["phones"])
        cards += f'''<article class="branch reveal">
  <div class="branch-top"><span class="icon-box">{ic("pin")}</span><span class="branch-tag">{b["tag"]}</span></div>
  <h3>{b["name"]}</h3>
  <p class="branch-addr">{addr}</p>
  <p class="branch-note">{b["note"]}</p>
  <ul class="branch-meta">
    <li>{ic("clock")}<span>{b["hours"]}</span></li>
    {phones}
  </ul>
  <div class="branch-actions">
    <a class="btn btn--ghost" href="{map_link(b)}" target="_blank" rel="noopener">Get directions</a>
    <a class="link-arrow" href="#book-demo" data-demo data-centre="{b["name"]}">Book demo <span>→</span></a>
  </div>
</article>'''
    return f'''<section class="section{' section--white' if white else ''}" id="centres"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">Our centres</span><h2>Visit a STEMHub near you</h2></div>
  <p class="lead">Hands-on classes at three centres across Bengaluru and Hosur, plus live online classes from anywhere. Ages 5 and up.</p></div>
  <div class="cards-3">{cards}</div>
</div></section>
'''

QUOTES = [("Anitha R","Parent","Honestly very happy with STEMHub. My son waits the whole week for robotics class. Trainers are very patient and explain concepts clearly. His interest in science has really improved after joining.","var(--robotics)"),
          ("Suresh K","Whitefield","We were searching for a good after-school STEM program in Bengaluru and STEMHub was the right choice. Classes are very interactive and practical. My child enjoys coding sessions a lot.","var(--coding)"),
          ("Priya M","Electronic City","My daughter attends online AI classes. Teachers are friendly and give individual attention even in online sessions. Projects are simple, practical and easy to understand.","var(--iot)"),
          ("Ravi & Deepa","Yelahanka","STEMHub is doing a really good job. Robotics kits, experiments and hands-on activities are excellent. They also update parents regularly. We have already recommended this to our friends.","var(--arvr)")]

FAQ = [("What after-school STEM programs do you offer?","We offer Robotics, Coding, AI, Electronics, AR/VR and hands-on STEM activities as after-school programs for Grades 1–9. Sessions focus on practical learning and real-world project development."),
       ("Do you provide online robotics & coding classes?","Yes. We offer online classes in Coding, Python, AI tools, Robotics Simulation, 3D Design and STEM Virtual Labs. Students join from anywhere and complete guided projects with live mentors."),
       ("My child is a beginner. Can they join without experience?","Absolutely. Our beginner levels need no prior experience. We start with simple concepts and gradually introduce advanced topics through fun, interactive projects."),
       ("How are online and after-school classes conducted?","Classes run in small groups with live instructors, project-based learning and activity kits for offline sessions. Online classes use interactive tools and simulations to keep learning hands-on."),
       ("How are levels assigned?","Levels are matched to your child's grade and age, and our trainers adjust placement after the free demo class based on your child's comfort and prior exposure."),
       ("What outcomes can parents expect?","Students build creativity, problem-solving, coding skills, robotics knowledge and confidence. They complete real projects they can showcase in competitions, portfolios and future learning.")]

def jsonld():
    import json
    locs = []
    for b in BRANCHES:
        addr = {"@type": "PostalAddress", "addressLocality": "Hosur" if b["key"] == "hosur" else "Bengaluru",
                "addressRegion": "Tamil Nadu" if b["key"] == "hosur" else "Karnataka", "addressCountry": "IN"}
        if b["address"]: addr["streetAddress"] = b["address"].replace("&amp;", "&")
        else: addr["streetAddress"] = b["city"].split(",")[0]
        locs.append({"@type": "EducationalOrganization", "name": f'Tekzow STEMHub – {b["name"]}',
                     "telephone": b["phones"][0].replace(" ", ""), "address": addr, "url": "https://www.tekzowstemhub.com/"})
    data = {"@context": "https://schema.org", "@type": "EducationalOrganization", "name": "Tekzow STEMHub",
            "url": "https://www.tekzowstemhub.com/", "logo": IMG + "logo.png", "email": EMAIL,
            "telephone": PHONE.replace(" ", ""), "sameAs": [IG_MAIN, IG_HOSUR],
            "description": "Robotics, Coding, AI, Electronics, IoT and AR/VR classes for kids aged 5+.",
            "subOrganization": locs}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'

def head(title, desc, canonical, ld=False):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.tekzowstemhub.com/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{IMG}hero/hero-1-1.jpg">
<meta name="theme-color" content="#0c183c">
<link rel="icon" href="{IMG}logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=JetBrains+Mono:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={VER}">
{jsonld() if ld else ""}</head>
<body>
'''

def header(active):
    def cur(k): return ' aria-current="page"' if k == active else ''
    dd = "".join(f'<a class="dd-item" href="{t["slug"]}"><span class="dd-icon bg-{t["key"]}">{ic(t["icon"])}</span><span><strong>{t["name"]}</strong><small>{t["grades"]}</small></span></a>' for t in TRACKS)
    return f'''<a href="#main" class="sr-only" style="position:absolute;left:-9999px">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div class="tb-items"><a href="{TEL}">{PHONE}</a><a href="mailto:{EMAIL}" class="tb-hide">{EMAIL}</a></div>
  <div class="tb-items"><span class="tb-hide">Centres: Electronic City · RR Nagar · Hosur</span></div>
</div></div>
<header class="site-header"><div class="wrap nav">
  <a class="brand" href="index.html" aria-label="Tekzow STEMHub home"><img src="{IMG}logo.png" alt="Tekzow STEMHub" width="160" height="54"></a>
  <ul class="menu">
    <li><a href="index.html"{cur("home")}>Home</a></li>
    <li><a href="about.html"{cur("about")}>About</a></li>
    <li class="has-dd"><button type="button" aria-expanded="false"{' style="box-shadow:inset 0 -2px 0 var(--blue)"' if active=="programs" else ''}>Programs {ic("chev",' class="chev"')}</button>
      <div class="dropdown">{dd}
        <div class="dd-foot"><a href="programs.html">All programs</a><a href="programs.html#online">Online classes</a><a href="programs.html#levels">Learning levels</a></div>
      </div></li>
    <li><a href="school-tieup-registration.html"{cur("schools")}>For Schools</a></li>
    <li><a href="registration.html"{cur("contact")}>Contact</a></li>
  </ul>
  <div class="nav-cta">
    <a class="btn btn--sun" href="#book-demo" data-demo>Book free demo</a>
    <button class="burger" type="button" aria-label="Open menu" aria-expanded="false"><span></span></button>
  </div>
</div></header>
<main id="main">
'''

def footer():
    tl = "".join(f'<li><a href="{t["slug"]}">{t["name"]}</a></li>' for t in TRACKS)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap f-grid">
    <div>
      <a class="f-logo" href="index.html"><img src="{IMG}logo.png" alt="Tekzow STEMHub"></a>
      <p>Future-ready STEM education for kids. Robotics, Coding, AI, Electronics, IoT and AR/VR — through after-school programs, online classes and school partnerships across Bengaluru and Hosur.</p>
      <div class="socials">
        <a href="{IG_MAIN}" target="_blank" rel="noopener" aria-label="Instagram @tekzowstemhub">{ic("ig")}</a>
        <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic("wa")}</a>
        <a href="https://www.youtube.com/watch?v=_sI_Ps7JSEk" target="_blank" rel="noopener" aria-label="YouTube">{ic("yt")}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a>
      </div>
    </div>
    <div><h4>Programs</h4><ul>{tl}<li><a href="programs.html#online">Online classes</a></li></ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="about.html">About STEMHub</a></li>
      <li><a href="school-tieup-registration.html">School partnerships</a></li>
      <li><a href="about.html#labs">STEM lab setup</a></li>
      <li><a href="registration.html">Admissions</a></li>
      <li><a href="registration.html#faq">Parent FAQ</a></li>
    </ul></div>
    <div><h4>Get in touch</h4><ul class="f-contact">
      {"".join(f'<li>{ic("pin")}<a href="{map_link(b)}" target="_blank" rel="noopener"><strong style="color:#fff">{b["name"]}</strong><br>{b["address"] or b["city"]}</a></li>' for b in BRANCHES)}
      <li>{ic("clock")}<span>After school &amp; weekends</span></li>
      <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{ic("phone")}<a href="{TEL}">{PHONE}</a></li>
      <li>{ic("ig")}<span><a href="{IG_MAIN}" target="_blank" rel="noopener">@tekzowstemhub</a><br><a href="{IG_HOSUR}" target="_blank" rel="noopener">@tekzow_stemhub_hosur</a></span></li>
    </ul></div>
  </div>
  <div class="wrap f-bottom"><span>© <span data-year>2025</span> Tekzow STEMHub. All rights reserved.</span><span>Build · Code · Innovate</span></div>
  <div class="f-big" aria-hidden="true">STEMHub</div>
</footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("wa")}<span>WhatsApp us</span></a>
<nav class="mbar" aria-label="Quick actions">
  <a href="{TEL}">{ic("phone")}<span>Call</span></a>
  <a href="{WA}" target="_blank" rel="noopener">{ic("wa")}<span>WhatsApp</span></a>
  <a class="mbar-cta" href="#book-demo" data-demo>{ic("cal")}<span>Free demo</span></a>
</nav>
<div class="modal" id="modal-ok" role="dialog" aria-modal="true" aria-labelledby="mok"><div class="modal-box">
  <div class="icon-box ok">{ic("check")}</div><h3 id="mok">Thank you!</h3><p>We've received your details. Our team will contact you soon.</p>
  <button class="btn" type="button" data-close>Done</button></div></div>
<div class="modal" id="modal-err" role="dialog" aria-modal="true" aria-labelledby="merr"><div class="modal-box">
  <div class="icon-box err">{ic("x")}</div><h3 id="merr">Something went wrong</h3><p>Please try again, or call us on {PHONE}.</p>
  <button class="btn" type="button" data-close>Close</button></div></div>
{GIFT}
{DEMO_MODAL}
<script src="assets/js/main.js?v={VER}"></script>
</body>
</html>
'''

# ---- Scratch-card gift --------------------------------------------------------
# Offers shown on the card are set in assets/js/main.js (GIFT_PRIZES).
GIFT_SVG = '''<svg viewBox="0 0 64 64" aria-hidden="true">
  <rect x="9" y="28" width="46" height="30" rx="5" fill="#2f6fc0"/>
  <rect x="9" y="28" width="46" height="8" fill="#1f4f99"/>
  <g class="gift-lid"><rect x="5" y="18" width="54" height="12" rx="4" fill="#24c0f0"/>
    <path d="M32 18c-4-9-15-11-15-4 0 5 9 4 15 4zM32 18c4-9 15-11 15-4 0 5-9 4-15 4z" fill="#ffc83d" stroke="#0c183c" stroke-width="2"/></g>
  <rect x="28" y="18" width="8" height="40" fill="#ffc83d"/>
  <rect x="9" y="28" width="46" height="30" rx="5" fill="none" stroke="#0c183c" stroke-width="2.5"/>
</svg>'''
GIFT = f'''<button class="gift" type="button" id="gift-btn" aria-haspopup="dialog" aria-controls="gift-modal">
  <span class="gift-box">{GIFT_SVG}</span><span class="gift-label">Tap to play</span><span class="gift-dot" aria-hidden="true"></span>
</button>
<div class="modal gift-modal" id="gift-modal" role="dialog" aria-modal="true" aria-labelledby="gift-title"><div class="modal-box gift-card">
  <button class="gift-x" type="button" data-close aria-label="Close">{ic("x")}</button>
  <img class="gift-logo" src="{IMG}logo.png" alt="Tekzow STEMHub">
  <span class="eyebrow">Scratch &amp; win</span>
  <h3 id="gift-title">A surprise for your little innovator!</h3>
  <p class="gift-hint" id="gift-hint">Scratch the card to reveal your reward.</p>
  <div class="scratch" id="scratch">
    <div class="scratch-prize" aria-live="polite"><small>You've unlocked</small><strong id="prize-title">&nbsp;</strong><span id="prize-sub">&nbsp;</span></div>
    <canvas id="scratch-canvas" aria-hidden="true"></canvas>
  </div>
  <button class="gift-reveal" type="button" id="gift-reveal">Can't scratch? Tap to reveal</button>
  <div class="gift-actions" id="gift-actions" hidden>
    <a class="btn" id="gift-claim" href="{WA}" target="_blank" rel="noopener">{ic("wa")} Claim on WhatsApp</a>
    <a class="btn btn--ghost" href="#book-demo" data-demo data-from-gift>Book your class</a>
  </div>
  <p class="gift-terms">For new enrolments only · One offer per child · Share this screen when you book.</p>
</div></div>'''


# ---- Demo booking pop-up (posts to demo-mail.php, which emails the team) --------
DEMO_MODAL = f'''<div class="modal demo-modal" id="demo-modal" role="dialog" aria-modal="true" aria-labelledby="demo-title"><div class="demo-card">
  <button class="gift-x" type="button" data-close aria-label="Close">{ic("x")}</button>
  <div class="demo-head">
    <div class="demo-logo"><img src="{IMG}logo.png" alt="Tekzow STEMHub"></div>
    <span class="demo-kicker">100% free · No obligation</span>
    <h3 id="demo-title">Book a FREE demo class</h3>
    <p>Robotics, AI &amp; Coding for ages 5+. We'll call you within one working day to confirm your slot.</p>
    <span class="demo-orb o1"></span><span class="demo-orb o2"></span><span class="demo-orb o3"></span>
  </div>
  <form class="demo-form" id="demo-form" data-demo-form novalidate>
    <div class="demo-offer" id="demo-offer" hidden>{ic("gift")}<span></span></div>
    <input type="hidden" name="offer" id="demo-offer-input">
    <input type="hidden" name="page" id="demo-page">
    <div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="form-grid">
      <div class="field"><label for="d-parent">Parent's name <span class="req">*</span></label><input id="d-parent" name="parent_name" required autocomplete="name"></div>
      <div class="field"><label for="d-phone">Phone / WhatsApp <span class="req">*</span></label><input id="d-phone" name="phone" type="tel" required inputmode="tel" autocomplete="tel" placeholder="10-digit mobile" pattern="[+0-9 ]{{10,15}}"></div>
      <div class="field"><label for="d-child">Child's name <span class="req">*</span></label><input id="d-child" name="child_name" required></div>
      <div class="field"><label for="d-age">Child's age <span class="req">*</span></label><select id="d-age" name="child_age" required><option value="">Select age</option><option>5 years</option><option>6 years</option><option>7 years</option><option>8 years</option><option>9 years</option><option>10 years</option><option>11 years</option><option>12 years</option><option>13 years</option><option>14+ years</option></select></div>
      <div class="field full"><span class="flabel">Preferred centre <span class="req">*</span></span><div class="opts"><label class="opt"><input type="radio" name="centre" value="Electronic City" required><span>Electronic City</span></label><label class="opt"><input type="radio" name="centre" value="RR Nagar" required><span>RR Nagar</span></label><label class="opt"><input type="radio" name="centre" value="Hosur" required><span>Hosur</span></label><label class="opt"><input type="radio" name="centre" value="Online" required><span>Online</span></label></div></div>
      <div class="field"><label for="d-program">Interested in</label><select id="d-program" name="program"><option>Robotics</option><option>Coding &amp; AI</option><option>Electronics &amp; IoT</option><option>AR / VR</option><option>Not sure yet</option></select></div>
      <div class="field"><label for="d-time">Preferred time</label><select id="d-time" name="preferred_time"><option>Weekend morning</option><option>Weekend afternoon</option><option>Weekday evening</option><option>Any time</option></select></div>
      <div class="field full"><label for="d-email">Email <small>(optional)</small></label><input id="d-email" name="email" type="email" autocomplete="email"></div>
    </div>
    <p class="demo-error" id="demo-error" role="alert" hidden></p>
    <button class="btn demo-submit" type="submit"><span class="lbl">Book my free demo</span>{ic("arrow")}</button>
    <p class="form-note">Your details are only used to arrange the demo class.</p>
  </form>
  <div class="demo-done" id="demo-done" hidden>
    <svg class="tick" viewBox="0 0 52 52" aria-hidden="true"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg>
    <h3>You're booked in!</h3>
    <p>Thanks <strong id="demo-done-name"></strong>! Our team will call you shortly to confirm the demo slot.</p>
    <div class="btn-row" style="justify-content:center"><a class="btn" href="{WA}" target="_blank" rel="noopener">{ic("wa")} Chat on WhatsApp</a><button class="btn btn--ghost" type="button" data-close>Done</button></div>
  </div>
</div></div>'''

def page_hero(crumb, eyebrow, title, lead):
    return f'''<section class="page-hero grid-bg"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
  <span class="eyebrow">{eyebrow}</span>
  <h1>{title}</h1>
  <p class="lead">{lead}</p>
</div></section>
'''

def track_cards(exclude=None):
    out = ""
    for t in TRACKS:
        if t["key"] == exclude: continue
        out += f'''<a class="track c-{t["key"]} reveal" href="{t["slug"]}">
  <div class="track-img"><img src="{t["img"]}" alt="{t["name"]} class at STEMHub" loading="lazy"><span class="track-tag">{t["grades"]}</span></div>
  <div class="track-body"><h3>{t["name"]}</h3><p>{t["blurb"]}</p><span class="link-arrow">Explore program <span>→</span></span></div>
</a>'''
    return out

def levels_section(sid="levels"):
    lv = "".join(f'<div class="level reveal"><div class="level-dot">{n}</div><span class="lv">Level {n}</span><h3>{name}</h3><span class="age">{age}</span></div>' for n, name, age in LEVELS)
    return f'''<section class="section section--ink" id="{sid}"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">Learning path by age</span><h2>Five levels, one clear path from curious to creator</h2></div>
  <p class="lead">Every child starts where they are. Each level builds on the last, from first robots at 4 to AI, IoT and AR/VR projects by 13.</p></div>
  <div class="path">{lv}</div>
</div></section>
'''

def guide_section():
    tabs = ""; panels = ""
    for i, (lv, gr, name, desc, pills) in enumerate(GUIDE):
        sel = "true" if i == 0 else "false"
        tabs += f'<button class="guide-tab" role="tab" id="gt{i}" aria-controls="gp{i}" aria-selected="{sel}" tabindex="{0 if i==0 else -1}"><span><small>{lv} · {gr}</small><strong>{name}</strong></span>{ic("arrow", " width=18 height=18")}</button>'
        ps = "".join(f'<span class="pill">{p}</span>' for p in pills)
        panels += f'''<div class="guide-panel" role="tabpanel" id="gp{i}" aria-labelledby="gt{i}"{"" if i==0 else " hidden"}>
  <span class="eyebrow">{lv} · {gr}</span><h3 style="font-size:2rem">{name}</h3><p class="lead" style="font-size:1.08rem">{desc}</p>
  <div class="pill-row">{ps}</div>
  <div class="btn-row"><a class="btn" href="#book-demo" data-demo>Book a free demo</a><a class="btn btn--ghost" href="registration.html">Apply now</a></div>
</div>'''
    return f'''<section class="section" id="guide"><div class="wrap">
  <div class="head"><span class="eyebrow">Choose your grade</span><h2>STEM program guide</h2><p class="lead">Pick your child's grade to see what they'll learn. Not sure? Our trainers confirm the right level after a free demo class.</p></div>
  <div class="guide" data-tabs><div class="guide-tabs" role="tablist" aria-label="Grade levels">{tabs}</div><div>{panels}</div></div>
</div></section>
'''

def online_section():
    cards = "".join(f'''<article class="class-card reveal"><img src="{t["cls"]}" alt="{t["name"]} online class" loading="lazy">
  <div class="cc-body"><h3>{t["short"] if t["key"]!="arvr" else "AR / VR & Creativity Lab"}</h3>
  <div class="meta"><span class="live">● Live online</span><span>{t["grades"]}</span><span>Limited seats</span></div>
  <a class="btn btn--ghost" href="#book-demo" data-demo>Free demo</a></div></article>''' for t in TRACKS)
    return f'''<section class="section section--white" id="online"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">STEMHub online classes</span><h2>Live, interactive STEM from anywhere</h2></div>
  <p class="lead">Small live batches with expert mentors, guided projects and doubt-solving sessions — the same hands-on approach, at home.</p></div>
  <div class="cards-4">{cards}</div>
</div></section>
'''

def quotes_section():
    q = "".join(f'''<figure class="quote reveal"><div class="stars" role="img" aria-label="5 out of 5"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4-4.7-4.4 6.4-.8z"/></svg></div><blockquote>“{txt}”</blockquote>
  <figcaption class="who"><span class="avatar" style="background:{c}">{name[0]}</span><span><strong>{name}</strong><span>{loc}, Bengaluru</span></span></figcaption></figure>''' for name, loc, txt, c in QUOTES)
    return f'''<section class="section"><div class="wrap">
  <div class="head head--center"><span class="eyebrow">Testimonials</span><h2>What Bengaluru parents say</h2></div>
  <div class="quotes">{q}</div>
</div></section>
'''

def cta_section():
    return f'''<section class="section--tight" style="padding-bottom:110px"><div class="wrap">
  <div class="cta-strip reveal"><div><h2>Book a free STEM demo class today</h2><p>See your child build, code and create — in a single session.</p></div>
  <div class="btn-row"><a class="btn" href="#book-demo" data-demo>{ic("cal")} Book free demo</a><a class="btn btn--ghost" href="{TEL}">{ic("phone")} Call now</a></div></div>
</div></section>
'''

def school_form(heading="Request a school partnership"):
    return f'''<form class="form-card" data-endpoint="school-mail.php">
  <span class="eyebrow">Get in touch</span><h3>{heading}</h3>
  <p style="color:var(--ink-3)">Tell us about your school and we'll set up a campus visit or virtual demo.</p>
  <div class="form-grid">
    <div class="field full"><label for="sf-school">School name <span class="req">*</span></label><input id="sf-school" name="firstname" required placeholder="e.g. Green Valley Public School"></div>
    <div class="field"><label for="sf-name">Contact person</label><input id="sf-name" name="lastname" placeholder="Full name"></div>
    <div class="field"><label for="sf-phone">Phone number</label><input id="sf-phone" name="number" type="tel" placeholder="+91"></div>
    <div class="field full"><label for="sf-email">Official email <span class="req">*</span></label><input id="sf-email" name="email" type="email" required placeholder="principal@school.edu.in"></div>
    <div class="field full"><label for="sf-msg">Your requirement</label><textarea id="sf-msg" name="message" placeholder="Grades, student strength, lab or trainer needs…"></textarea></div>
  </div>
  <button class="btn" type="submit">Submit request {ic("arrow")}</button>
  <p class="form-note">We usually respond within one working day.</p>
</form>'''

def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", name)

# ======================= HOME =======================
def home():
    marq = "".join(f"<span>{w}</span>" for w in ["Robotics","Coding","Artificial Intelligence","Electronics","IoT","AR / VR","Design Thinking","Maker Learning"]*2)
    values = [("hand","Hands-on STEM learning","Every child learns by building robots, coding apps, exploring circuits and experimenting with technology."),
              ("award","Expert STEM trainers","Certified, experienced trainers deliver high-quality STEM, Robotics, Coding and AI sessions."),
              ("shield","Safe & supportive","A friendly, encouraging space where students feel confident to experiment, learn and innovate."),
              ("rocket","Future-ready programs","A structured curriculum in Robotics, AI, Coding, Electronics and AR/VR for Grades 1–9.")]
    vc = "".join(f'<div class="card reveal"><div class="icon-box">{ic(i)}</div><h3>{h}</h3><p>{p}</p></div>' for i,h,p in values)
    return head("Tekzow STEMHub Bengaluru | Robotics, Coding, AI & STEM Classes for Kids",
                "Hands-on Robotics, Coding, AI, Electronics, IoT and AR/VR programs for Grades 1–9 in Bengaluru (Electronic City, RR Nagar) and Hosur — after-school, online and in partner schools.", "index.html", ld=True) + header("home") + f'''
<section class="hero grid-bg"><div class="wrap">
  <div>
    <span class="eyebrow">STEM classes · Bengaluru &amp; Hosur</span>
    <h1>Transform classrooms into <span class="grad-text">innovation labs</span>.</h1>
    <p class="lead">Robotics, AI and coding that kids learn by building. Hands-on classes for ages 5+ at our centres in Electronic City, RR Nagar and Hosur, live online, and inside partner schools.</p>
    <div class="btn-row">
      <a class="btn" href="#book-demo" data-demo>{ic("cal")} Book a free demo class</a>
      <a class="btn btn--ghost" href="school-tieup-registration.html">{ic("school")} Become a STEM partner</a>
    </div>
    <div class="hero-proof">
      <div><strong>Ages 5+</strong>level-wise curriculum</div>
      <div><strong>3 centres</strong>+ live online classes</div>
      <div><strong>15+</strong>certified trainers</div>
    </div>
  </div>
  <div class="hero-visual">
    <div class="hero-sticker"><span><b>Free</b>demo<br>class</span></div>
    <div class="hero-photo"><img src="{IMG}hero/hero-1-1.jpg" alt="Students building a robot in a STEMHub class" fetchpriority="high"></div>
    <div class="chip-float chip-1"><span class="dot bg-robotics">{ic("bot")}</span><span>Robotics<small>Build &amp; program</small></span></div>
    <div class="chip-float chip-2"><span class="dot bg-coding">{ic("code")}</span><span>Coding &amp; AI<small>Scratch → Python</small></span></div>
    <div class="chip-float chip-3"><span>Weekday &amp; weekend batches</span></div>
  </div>
</div></section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marq}</div></div>

<section class="section"><div class="wrap split">
  <div class="photo-stack reveal">
    <img class="tall" src="{IMG}about/ab-1-1.jpg" alt="Child working on a STEM project" loading="lazy">
    <img class="sq" src="{IMG}about/ab-1-2.jpg" alt="Students in a robotics lab" loading="lazy">
    <img class="sq" src="{IMG}about/ab-1-3.jpg" alt="Hands-on electronics activity" loading="lazy">
    <div class="stat-badge"><strong data-count="50" data-suffix="+">50+</strong><span>hands-on activities</span></div>
  </div>
  <div class="reveal">
    <span class="eyebrow">About Tekzow STEMHub</span>
    <h2>Build. Code. Innovate. The future starts here.</h2>
    <p class="lead">A future-ready learning ecosystem that inspires young minds through STEM, Robotics, AI, Coding, Electronics, AR/VR and maker-based learning.</p>
    <p>We partner with schools, STEM centres and franchises to deliver hands-on learning that builds creativity, problem-solving and innovation skills. Our curriculum runs as a 9-month academic cycle or a 12-month year-round program — ideal for institutions of every size.</p>
    <ul class="ticks"><li>Learn-by-building in every single session</li><li>Small groups with certified trainers</li><li>Real projects kids can show off</li></ul>
    <a class="link-arrow" href="about.html">More about us <span>→</span></a>
  </div>
</div></section>

<section class="section section--white"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">Explore programs</span><h2>Four tracks. Endless things to build.</h2></div>
  <a class="btn btn--ghost" href="programs.html">View all programs</a></div>
  <div class="tracks">{track_cards()}</div>
</div></section>

{levels_section()}

<section class="section"><div class="wrap">
  <div class="head head--center"><span class="eyebrow">Why choose us</span><h2>Our core values</h2><p class="lead" style="margin-inline:auto">Our mission is to make students creators, problem-solvers and innovators through hands-on learning.</p></div>
  <div class="cards-4">{vc}</div>
</div></section>

{online_section()}

{guide_section()}

<section class="section--tight"><div class="wrap">
  <div class="partner reveal">
    <div class="p-copy on-dark">
      <span class="eyebrow" style="color:var(--sun)">For schools</span>
      <h2>Upgrade STEM education in your school</h2>
      <p>Bring Robotics, Coding, AI, Electronics and innovation programs straight into your school. We provide turnkey setup, trainers, curriculum, learning kits and year-round support.</p>
      <ul class="ticks" style="color:#fff"><li style="color:#e6ebf5">Complete Robotics &amp; STEM lab setup</li><li style="color:#e6ebf5">Certified trainers for regular &amp; after-school programs</li><li style="color:#e6ebf5">Customised curriculum for Grades 1–9</li><li style="color:#e6ebf5">AI, Coding, IoT &amp; AR/VR learning modules</li></ul>
      <div class="btn-row"><a class="btn btn--sun" href="school-tieup-registration.html">Register your school</a><a class="btn btn--ghost" href="about.html#labs">See lab setups</a></div>
    </div>
    <div class="p-img"><img src="{IMG}about/faq-1-1.jpg" alt="Students in a school STEM lab" loading="lazy"></div>
  </div>
</div></section>

{branches_section(white=True)}
{quotes_section()}
{cta_section()}
''' + footer()

# ======================= ABOUT =======================
def about():
    labs = [("robotics","bot","Robotics Lab",["Educational robot kits","Sensors & motors","Hands-on practice area"]),
            ("coding","code","Coding & AI Lab",["Scratch & Python setup","AI learning tools","Student coding stations"]),
            ("iot","chip","Electronics & IoT Lab",["Circuit & component kits","IoT device models","Real-world experiments"]),
            ("arvr","vr","AR / VR Innovation Lab",["AR/VR learning modules","3D design tools","Immersive STEM learning"])]
    lc = "".join(f'<div class="lab c-{k} reveal"><div class="icon-box bg-{k}">{ic(i)}</div><h3>{n}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for k,i,n,items in labs)
    gal = [("hero/hero-1-2.jpg","g-wide g-tall"),("about/ab-1-4.jpg",""),("about/ab-2-1.jpg",""),("git/git-8-1.jpg","g-wide"),("about/ab-1-3.jpg",""),("git/git-8-2.jpg",""),("about/ab-1-2.jpg","g-wide")]
    gc = "".join(f'<img class="{c}" src="{IMG}{s}" alt="STEMHub students learning" loading="lazy">' for s,c in gal)
    return head("About Tekzow STEMHub | Hands-on STEM Learning in Bengaluru",
                "Tekzow STEMHub is a future-ready learning ecosystem for Robotics, Coding, AI, Electronics and AR/VR — for students, schools and STEM centres.", "about.html") + header("about") + page_hero(
        "About", "About Tekzow STEMHub", "Empowering young minds to build the future.",
        "STEM, Robotics, Coding, AI and innovation — taught the way kids learn best: by making things.") + f'''
<section class="section"><div class="wrap split">
  <div class="reveal">
    <span class="eyebrow">Who we are</span>
    <h2>A learning ecosystem, not just a class.</h2>
    <p class="lead">Tekzow STEMHub inspires young minds through STEM, Robotics, AI, Coding, Electronics, AR/VR and maker-based learning.</p>
    <p>We partner with schools, STEM centres and franchises to deliver world-class, hands-on learning experiences that build creativity, problem-solving and innovation skills.</p>
    <p>Our curriculum is structured for both 9-month academic cycles and 12-month year-round programs, making it a fit for institutions of all sizes.</p>
  </div>
  <div class="photo-stack reveal">
    <img class="tall" src="{IMG}about/ab-1-4.jpg" alt="STEMHub student" loading="lazy">
    <img class="sq" src="{IMG}about/ab-1-1.jpg" alt="Robotics project" loading="lazy">
    <img class="sq" src="{IMG}about/ab-2-1.jpg" alt="Classroom activity" loading="lazy">
  </div>
</div>
<div class="wrap" style="margin-top:70px"><div class="stats-row reveal">
  <div><strong data-count="50" data-suffix="+">50+</strong><span>Hands-on activities</span></div>
  <div><strong data-count="15" data-suffix="+">15+</strong><span>Certified trainers</span></div>
  <div><strong>1–9</strong><span>Grades covered</span></div>
  <div><strong data-count="5">5</strong><span>Learning levels</span></div>
</div></div></section>

<section class="section section--ink"><div class="wrap">
  <div class="head"><span class="eyebrow">How we teach</span><h2>Every session ends with something that works.</h2></div>
  <div class="steps">
    <div class="step reveal"><h3>Explore</h3><p>A real-world question or challenge kicks off every session.</p></div>
    <div class="step reveal"><h3>Build</h3><p>Students assemble robots, circuits and models with their own hands.</p></div>
    <div class="step reveal"><h3>Code</h3><p>They program what they built — from blocks to Python.</p></div>
    <div class="step reveal"><h3>Showcase</h3><p>Projects are tested, improved and presented with pride.</p></div>
  </div>
</div></section>

<section class="section" id="labs"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">STEM lab setup</span><h2>End-to-end STEM labs for schools and learning centres</h2></div>
  <a class="btn" href="school-tieup-registration.html">Plan a lab</a></div>
  <div class="cards-4">{lc}</div>
</div></section>

<section class="section section--white"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">Gallery</span><h2>Inside STEMHub</h2></div><p class="lead">Hands-on, engaging, future-ready learning.</p></div>
  <div class="gallery reveal">{gc}</div>
</div></section>

{branches_section()}
{quotes_section()}
{cta_section()}
''' + footer()

# ======================= PROGRAMS =======================
def programs():
    return head("STEM Programs for Grades 1–9 | Robotics, Coding, AI, IoT, AR/VR | Tekzow STEMHub",
                "Explore Tekzow STEMHub programs: STEM & Robotics, Coding & AI, Electronics & IoT and AR/VR — after-school and live online for Grades 1–9.", "programs.html") + header("programs") + page_hero(
        "Programs", "STEM programs", "Programs for every learner, Grades 1–9.",
        "Hands-on Robotics, Coding, AI, Electronics and AR/VR — after school, on weekends, live online or in your child's school.") + f'''
<section class="section"><div class="wrap">
  <div class="tracks">{track_cards()}</div>
</div></section>
{levels_section()}
{guide_section()}
{online_section()}
<section class="section" id="faq"><div class="wrap split" style="align-items:start">
  <div><span class="eyebrow">Parent FAQ</span><h2>Questions parents ask us</h2><p class="lead">Still unsure? Call us on <a href="{TEL}" style="color:var(--blue);font-weight:700">{PHONE}</a>.</p></div>
  <div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)}</div>
</div></section>
{cta_section()}
''' + footer()

# ======================= TRACK PAGES =======================
def track(t):
    pv = "".join(f'<div class="card reveal"><div class="icon-box bg-{t["key"]}" style="color:#fff;border:0">{ic(i)}</div><h3>{h}</h3><p>{p}</p></div>' for i,h,p in t["provide"])
    ov = "".join(f"<p>{p}</p>" for p in t["overview"])
    learn = "".join(f"<li>{x}</li>" for x in t["learn"])
    return head(f'{t["name"]} Classes for Kids in Bengaluru | Tekzow STEMHub',
                f'{t["name"]} program for {t["grades"]}: {t["blurb"]} After-school and live online classes.', t["slug"]) + header("programs") + f'''
<section class="page-hero page-hero--track c-{t["key"]}"><div class="grid-bg-light"></div><div class="wrap track-hero">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="programs.html">Programs</a><span aria-hidden="true">/</span><span>{t["short"]}</span></nav>
    <span class="eyebrow" style="color:#fff">{t["tag"]}</span>
    <h1>{t["name"]}</h1>
    <p class="lead">{t["sub"]}</p>
    <div class="facts"><span>{t["grades"]}</span><span>After-school &amp; online</span><span>Small groups</span></div>
    <div class="btn-row on-dark" style="margin-top:30px"><a class="btn btn--sun" href="#book-demo" data-demo>Book a free demo</a><a class="btn btn--ghost" href="registration.html">Apply now</a></div>
  </div>
  <div class="hero-photo"><img src="{t["img"]}" alt="{t["name"]} class at STEMHub"></div>
</div></section>

<section class="section c-{t["key"]}"><div class="wrap overview">
  <div class="prose reveal"><span class="eyebrow" style="color:var(--c)">Overview</span><h2>What this program is about</h2>{ov}
    <h3 style="margin-top:34px">What your child will learn</h3><ul class="ticks">{learn}</ul></div>
  <aside class="aside-card">
    <h3>Program at a glance</h3>
    <dl><div><dt>Suitable for</dt><dd>{t["grades"]}</dd></div><div><dt>Format</dt><dd>Offline &amp; live online</dd></div>
        <div><dt>Timings</dt><dd>After school &amp; weekends</dd></div><div><dt>Batch</dt><dd>Small groups</dd></div><div><dt>Seats</dt><dd>Limited</dd></div></dl>
    <a class="btn" href="#book-demo" data-demo>Book a free demo</a>
    <a class="btn btn--ghost" href="{TEL}">{ic("phone")} {PHONE}</a>
  </aside>
</div></section>

<section class="section section--white"><div class="wrap">
  <div class="head"><span class="eyebrow">What we provide</span><h2>Everything needed to learn by doing</h2></div>
  <div class="cards-4">{pv}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head head--split"><div><span class="eyebrow">Keep exploring</span><h2>Related programs</h2></div><a class="btn btn--ghost" href="programs.html">All programs</a></div>
  <div class="cards-3">{track_cards(exclude=t["key"])}</div>
</div></section>
{cta_section()}
''' + footer()

# ======================= SCHOOLS =======================
def schools():
    steps = [("Submit an inquiry","Share your school's vision, student strength and STEM requirements through the form."),
             ("Campus visit or virtual demo","We showcase our Robotics, Coding, AI, Electronics and AR/VR programs and implementation models."),
             ("Custom proposal","You receive a tailored plan: curriculum, trainer model, lab setup requirements and pricing."),
             ("Launch & support","We set up the lab, deploy trainers and support you through the academic year.")]
    st = "".join(f'<div class="step reveal"><h3>{h}</h3><p>{p}</p></div>' for h,p in steps)
    offer = [("book","Curriculum aligned with the syllabus","Complements CBSE, ICSE and State Board frameworks without adding academic pressure."),
             ("layers","Grade-wise STEM modules","Structured modules for Grades 1–9 with hands-on projects and assessments."),
             ("flask","Turnkey lab setup","Robotics, Coding & AI, Electronics & IoT and AR/VR labs — set up and managed."),
             ("users","Certified trainers","Trainers for regular timetable periods and after-school programs."),
             ("school","Flexible models","In-school and after-school implementation, including ATL lab activities."),
             ("spark","Skill-based learning","Problem-solving, logical thinking, creativity and innovation through real projects.")]
    oc = "".join(f'<div class="card reveal"><div class="icon-box">{ic(i)}</div><h3>{h}</h3><p>{p}</p></div>' for i,h,p in offer)
    return head("School Partnership & STEM Lab Setup | Tekzow STEMHub Bengaluru",
                "Partner with Tekzow STEMHub to bring Robotics, Coding, AI, Electronics, ATL lab activities and AR/VR into your school with curriculum, trainers and lab setup.", "school-tieup-registration.html") + header("schools") + f'''
<section class="hero grid-bg" style="padding-bottom:90px"><div class="wrap">
  <div>
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>For schools</span></nav>
    <span class="eyebrow">School partnerships</span>
    <h1>Future-ready STEM, <span class="grad-text">built into your school</span>.</h1>
    <p class="lead">Curriculum integration aligned with CBSE, ICSE and State Board frameworks — plus labs, trainers and year-round support.</p>
    <ul class="ticks"><li>Turnkey STEM &amp; Robotics lab setup and management</li><li>Certified trainers for regular and after-school programs</li><li>Custom curriculum for Grades 1–9 covering STEM, AI, IoT &amp; more</li></ul>
    <a class="btn" href="#school-tieup">Request a partnership {ic("arrow")}</a>
  </div>
  <div class="hero-visual"><div class="hero-photo"><img src="{IMG}hero/hero-1-2.jpg" alt="Students in a school STEM lab"></div>
    <div class="chip-float chip-2"><span class="dot bg-iot">{ic("school")}</span><span>CBSE · ICSE · State<small>Curriculum aligned</small></span></div></div>
</div></section>

<section class="section section--white"><div class="wrap">
  <div class="head"><span class="eyebrow">What we offer</span><h2>Everything your school needs to run STEM well</h2><p class="lead">Tekzow STEMHub integrates Robotics, Coding, AI, Electronics and AR/VR into the academic curriculum through hands-on, project-based learning.</p></div>
  <div class="cards-3">{oc}</div>
</div></section>

<section class="section section--ink"><div class="wrap">
  <div class="head"><span class="eyebrow">Partnership process</span><h2>From first call to first robot in four steps</h2></div>
  <div class="steps">{st}</div>
</div></section>

<section class="section" id="school-tieup"><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="eyebrow">Let's talk</span>
    <h2>Partner with STEMHub</h2>
    <p class="lead">Collaborate with us to bring Robotics, Coding, AI, Electronics, STEM Labs, ATL Lab activities and AR/VR learning directly to your school.</p>
    <div class="contact-list">
      <a class="contact-item" href="{TEL}"><span class="icon-box">{ic("phone")}</span><span><small>Call us</small><strong>{PHONE}</strong></span></a>
      <a class="contact-item" href="mailto:{EMAIL}"><span class="icon-box">{ic("mail")}</span><span><small>Email</small><strong>{EMAIL}</strong></span></a>
      <div class="contact-item"><span class="icon-box">{ic("pin")}</span><span><small>Our centres</small><strong>Electronic City · RR Nagar · Hosur</strong></span></div>
    </div>
  </div>
  <div class="reveal">{school_form()}</div>
</div></section>
''' + footer()

# ======================= CONTACT / ADMISSION =======================
def contact():
    return head("Admissions & Contact | Tekzow STEMHub Bengaluru",
                "Apply for STEMHub after-school and online STEM classes, book a free demo, or visit Tekzow STEMHub in Electronic City, RR Nagar (Bengaluru) or Hosur.", "registration.html", ld=True) + header("contact") + page_hero(
        "Contact", "Admissions & contact", "Let's get your child building.",
        "Apply for a seat, book a free demo class, or just ask us a question — we're happy to help.") + f'''
<section class="section"><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="eyebrow">Reach us</span>
    <h2>Talk to the STEMHub team</h2>
    <p class="lead">Classes run after school and on weekends at our Electronic City, RR Nagar and Hosur centres, and live online.</p>
    <div class="contact-list">
      <a class="contact-item" href="#book-demo" data-demo><span class="icon-box" style="background:var(--sun)">{ic("cal")}</span><span><small>Fastest way</small><strong>Book a free demo class</strong></span></a>
      <a class="contact-item" href="{TEL}"><span class="icon-box">{ic("phone")}</span><span><small>Call</small><strong>{PHONE}</strong></span></a>
      <a class="contact-item" href="mailto:{EMAIL}"><span class="icon-box">{ic("mail")}</span><span><small>Email</small><strong>{EMAIL}</strong></span></a>
      <a class="contact-item" href="#centres"><span class="icon-box">{ic("pin")}</span><span><small>Our centres</small><strong>Electronic City · RR Nagar · Hosur</strong></span></a>
      <div class="contact-item"><span class="icon-box">{ic("clock")}</span><span><small>Class timings</small><strong>After school &amp; weekends</strong></span></div>
    </div>
    <p style="margin-top:26px">Are you a school? <a class="link-arrow" href="school-tieup-registration.html" style="color:var(--blue)">Partnership enquiries <span>→</span></a></p>
  </div>
  <form class="form-card reveal" data-endpoint="student-mail.php" id="apply">
    <span class="eyebrow">Apply for admission</span><h3>Student application</h3>
    <div class="form-grid">
      <div class="field"><label for="a-child">Child's name <span class="req">*</span></label><input id="a-child" name="child_name" required></div>
      <div class="field"><label for="a-dob">Child's date of birth <span class="req">*</span></label><input id="a-dob" name="child_dob" type="date" required></div>
      <div class="field"><label for="a-parent">Parent's name <span class="req">*</span></label><input id="a-parent" name="parent_name" required></div>
      <div class="field"><label for="a-desig">Parent's designation <span class="req">*</span></label><input id="a-desig" name="parent_designation" required></div>
      <div class="field"><label for="a-email">Email <span class="req">*</span></label><input id="a-email" name="email" type="email" required></div>
      <div class="field"><label for="a-phone">Phone number</label><input id="a-phone" name="phone" type="tel" placeholder="+91"></div>
      <label class="check full"><input type="checkbox" name="notice" value="yes"> Send me my child's weekly progress</label>
    </div>
    <button class="btn" type="submit">Apply now {ic("arrow")}</button>
    <p class="form-note">Our admissions team will contact you soon.</p>
  </form>
</div></section>

{branches_section(white=True)}
<section class="section" id="faq"><div class="wrap split" style="align-items:start">
  <div><span class="eyebrow">Parent queries</span><h2>After-school &amp; online classes, explained</h2></div>
  <div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)}</div>
</div></section>
''' + footer()

write("index.html", home())
write("about.html", about())
write("programs.html", programs())
for t in TRACKS: write(t["slug"], track(t))
write("school-tieup-registration.html", schools())
write("registration.html", contact())
