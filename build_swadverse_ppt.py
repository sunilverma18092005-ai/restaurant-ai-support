"""Build an English PowerPoint deck for the SWADVERSE AI website.

The project environment does not include python-ppptx, so this script writes a
minimal valid PPTX package using only the Python standard library.
"""

from __future__ import annotations

import html
import os
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "SWADVERSE_AI_Website_Presentation.pptx"

SLIDE_W = 13_333_333
SLIDE_H = 7_500_000


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def emu(inches: float) -> int:
    return int(inches * 914_400)


def text_box(
    shape_id: int,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str | list[str],
    size: int = 22,
    color: str = "F8FAFC",
    bold: bool = False,
    name: str = "TextBox",
    fill: str | None = None,
) -> str:
    paragraphs = text if isinstance(text, list) else [text]
    bold_attr = 'b="1"' if bold else ""
    fill_xml = (
        f"<a:solidFill><a:srgbClr val=\"{fill}\"/></a:solidFill>"
        if fill
        else "<a:noFill/>"
    )
    lines = []
    for para in paragraphs:
        if para.startswith("- "):
            body = para[2:]
            bullet = "<a:buChar char=\"•\"/>"
            mar = ' marL="342900" indent="-171450"'
        else:
            body = para
            bullet = "<a:buNone/>"
            mar = ""
        lines.append(
            f"<a:p><a:pPr{mar}>{bullet}</a:pPr>"
            f"<a:r><a:rPr lang=\"en-US\" sz=\"{size * 100}\" "
            f"{bold_attr}><a:solidFill><a:srgbClr val=\"{color}\"/>"
            f"</a:solidFill></a:rPr><a:t>{esc(body)}</a:t></a:r><a:endParaRPr "
            f"lang=\"en-US\" sz=\"{size * 100}\"/></a:p>"
        )
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{shape_id}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom>{fill_xml}<a:ln><a:noFill/></a:ln></p:spPr>
      <p:txBody><a:bodyPr wrap="square" anchor="mid"/><a:lstStyle/>{''.join(lines)}</p:txBody>
    </p:sp>"""


def image_box(shape_id: int, r_id: str, x: float, y: float, w: float, h: float) -> str:
    return f"""
    <p:pic>
      <p:nvPicPr><p:cNvPr id="{shape_id}" name="Project visual"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>
      <p:blipFill><a:blip r:embed="{r_id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
      <p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
    </p:pic>"""


def slide_xml(title: str, subtitle: str | None, bullets: list[str], image_rel: str | None = None) -> str:
    shapes = [
        text_box(2, 0.55, 0.35, 12.2, 0.75, title, 32, "FDE68A", True, "Title"),
    ]
    if subtitle:
        shapes.append(text_box(3, 0.6, 1.05, 11.7, 0.45, subtitle, 15, "CBD5E1"))

    if image_rel:
        shapes.append(text_box(4, 0.65, 1.75, 7.1, 4.75, bullets, 20, "F8FAFC", False, "Bullets", "132033"))
        shapes.append(image_box(5, image_rel, 8.05, 1.65, 4.65, 4.95))
    else:
        shapes.append(text_box(4, 0.85, 1.65, 11.75, 4.95, bullets, 21, "F8FAFC", False, "Bullets", "132033"))

    shapes.append(text_box(20, 0.55, 6.95, 12.0, 0.25, "SWADVERSE AI | Restaurant Customer Support Website", 9, "94A3B8"))
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="050816"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>
    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
    <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    {''.join(shapes)}
  </p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def rels_xml(image_target: str | None = None) -> str:
    rels = [
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
    ]
    if image_target:
        rels.append(
            f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{image_target}"/>'
        )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{''.join(rels)}</Relationships>"""


SLIDES = [
    {
        "title": "SWADVERSE AI",
        "subtitle": "Premium AI-powered restaurant customer support web application",
        "bullets": [
            "- Built for an Indian restaurant experience with AI support, menu discovery, booking, order tracking, reviews, contact support, and admin operations.",
            "- Uses a futuristic dark glassmorphism UI with animation, food visuals, responsive navigation, and dashboard analytics.",
            "- The project is beginner-friendly: run the Flask server, auto-create the SQLite database, and use seeded demo data immediately.",
        ],
        "image": "static/images/photos/restaurant-table.jpg",
    },
    {
        "title": "Project Purpose",
        "subtitle": "What problem the website solves",
        "bullets": [
            "- Customers can quickly find restaurant information, ask support questions, browse dishes, reserve tables, track orders, and submit feedback.",
            "- Restaurant staff get an admin dashboard to manage reservations, menu items, orders, offers, reviews, and contact messages.",
            "- The website works as a complete restaurant support demo, not just a static landing page.",
        ],
    },
    {
        "title": "Technology Stack",
        "subtitle": "Main tools and where they are used",
        "bullets": [
            "- Python Flask powers routing, templates, form handling, API endpoints, and app startup.",
            "- SQLite stores users, reservations, menu items, orders, reviews, offers, and contact messages.",
            "- SQLAlchemy provides database models and query logic.",
            "- Flask-Login manages login sessions for customer/admin users.",
            "- Tailwind CSS, custom CSS, Bootstrap Icons, AOS, GSAP, Chart.js, and vanilla JavaScript build the UI and interactions.",
        ],
    },
    {
        "title": "Application Architecture",
        "subtitle": "How the code is organized",
        "bullets": [
            "- app.py creates the Flask application, registers blueprints, initializes extensions, creates tables, and seeds demo data.",
            "- config.py stores configuration such as the SQLite database path and app secrets.",
            "- models.py defines all SQLAlchemy tables and helper methods.",
            "- routes/ separates auth, chatbot, booking, menu/customer pages, and admin logic.",
            "- templates/ contains Jinja pages, while static/css and static/js contain the frontend styling and behavior.",
        ],
    },
    {
        "title": "Main Website Pages",
        "subtitle": "Customer-facing navigation",
        "bullets": [
            "- Home: hero section, AI preview, featured dishes, stats, active offers, and reviews.",
            "- About: restaurant story, chefs, timeline, and gallery-style content.",
            "- AI Support: full chatbot page with quick prompts and live responses.",
            "- Menu: searchable and category-filtered dish listing.",
            "- Booking, Tracking, Reviews, Contact, Login, Signup, and Forgot Password complete the customer journey.",
        ],
        "image": "static/images/photos/spice-kitchen.jpg",
    },
    {
        "title": "AI Support Chatbot",
        "subtitle": "How the chatbot works",
        "bullets": [
            "- The chatbot is intent-based: it checks keywords for timings, reservations, vegetarian options, recommendations, tracking, pricing, offers, location, and allergies.",
            "- /api/chat receives a JSON message and returns a reply with a timestamp.",
            "- If the message matches a dish name, it queries MenuItem and returns price, diet, category, and description.",
            "- chatbot.js handles chat bubbles, typing animation, quick prompt chips, and the floating support widget.",
        ],
    },
    {
        "title": "Menu System",
        "subtitle": "Dynamic browsing and customer actions",
        "bullets": [
            "- The menu page reads dishes from the MenuItem table and shows only available items.",
            "- Customers can search by dish name, description, or diet, and filter by category.",
            "- Seeded Indian dishes include starters, mains, breads, desserts, drinks, street food, and regional items.",
            "- JavaScript adds favorite toggles and add-to-cart UI feedback for a more app-like experience.",
        ],
        "image": "static/images/photos/hyderabadi-biryani.jpg",
    },
    {
        "title": "Table Booking",
        "subtitle": "Reservation workflow",
        "bullets": [
            "- Customers submit name, email, phone, guest count, date, time, and notes.",
            "- The booking route creates a Reservation row in SQLite with Pending status by default.",
            "- Flash messages confirm that the reservation was received.",
            "- Admin users can later update booking status to Pending, Confirmed, or another status from the dashboard.",
        ],
    },
    {
        "title": "Order Tracking",
        "subtitle": "Live status demo",
        "bullets": [
            "- Customers enter a tracking code such as SVA-2048, SVA-3141, or SVA-7777.",
            "- main.js calls /api/order/<tracking_code> and renders the order status, items, ETA, and total.",
            "- The backend searches the Order table and returns JSON.",
            "- Invalid codes show a friendly error message with valid demo examples.",
        ],
    },
    {
        "title": "Authentication",
        "subtitle": "Customer and admin sessions",
        "bullets": [
            "- Signup creates a customer user and stores a hashed password using Werkzeug security helpers.",
            "- Login checks email and password, then uses Flask-Login to start the session.",
            "- Admin users are redirected to the admin dashboard, while customers go back to the normal website.",
            "- Forgot Password is a demo UI that can later be connected to Flask-Mail SMTP.",
        ],
    },
    {
        "title": "Database Models",
        "subtitle": "Tables used by the website",
        "bullets": [
            "- User: customer/admin accounts, email, password hash, role, and created date.",
            "- Admin: extra admin profile information.",
            "- Reservation: booking details and confirmation status.",
            "- MenuItem: dishes, category, description, price, diet, badge, image, featured, and availability.",
            "- Order, Review, Offer, and ContactMessage support tracking, feedback, promotions, and support queries.",
        ],
    },
    {
        "title": "Admin Dashboard",
        "subtitle": "Restaurant management features",
        "bullets": [
            "- Protected by login_required and a custom admin_required decorator.",
            "- Shows analytics cards for customers, orders, revenue, reservations, reviews, and pending bookings.",
            "- Staff can update reservations, add/delete menu items, update order status, add offers, and moderate reviews.",
            "- Chart.js renders revenue and guest distribution charts.",
            "- Admin can export booking data as CSV through /admin/export/bookings.",
        ],
    },
    {
        "title": "Frontend Experience",
        "subtitle": "Design and interaction layer",
        "bullets": [
            "- base.html defines the shared layout, navigation, footer, loader, floating chatbot, and imported frontend libraries.",
            "- style.css, animations.css, dashboard.css, food-images.css, about-images.css, and contact-map.css style different screens.",
            "- main.js controls loader hiding, mobile navigation, active nav links, cursor glow, particles, animated counters, favorites, cart feedback, and order tracking.",
            "- AOS and GSAP support animated reveal effects and a modern premium feel.",
        ],
        "image": "static/images/photos/paneer-tikka.jpg",
    },
    {
        "title": "Important API and Routes",
        "subtitle": "Backend endpoints used by pages and JavaScript",
        "bullets": [
            "- / renders the home page with specials, offers, and approved reviews.",
            "- /menu supports query and category filters.",
            "- /booking stores reservations.",
            "- /ai-support opens the chatbot page.",
            "- /api/chat powers chatbot replies.",
            "- /api/recommendations returns simple food recommendations.",
            "- /api/order/<tracking_code> powers the tracking widget.",
            "- /admin/ and /admin/export/bookings handle dashboard operations and CSV export.",
        ],
    },
    {
        "title": "How to Run the Website",
        "subtitle": "Local setup and demo credentials",
        "bullets": [
            "- Create and activate a virtual environment.",
            "- Install dependencies with: python -m pip install -r requirements.txt",
            "- Start the Flask server with: python app.py",
            "- Open http://127.0.0.1:5000 in the browser.",
            "- Admin login: admin@swadverse.ai / admin123",
            "- The app creates and seeds instance/database.db automatically on first run.",
        ],
    },
    {
        "title": "Future Improvements",
        "subtitle": "What can be added next",
        "bullets": [
            "- Connect a real LLM provider for generative AI support.",
            "- Add real cart, checkout, and payment flow.",
            "- Send reservation/contact emails through Flask-Mail.",
            "- Add role-based staff accounts and audit logs.",
            "- Add image upload support for menu items.",
            "- Add automated tests and production deployment configuration.",
        ],
    },
]


def static_part(name: str, content: str) -> tuple[str, bytes]:
    return name, content.encode("utf-8")


def build() -> None:
    image_files: list[Path | None] = []
    for slide in SLIDES:
        image = slide.get("image")
        image_files.append(ROOT / image if image and (ROOT / image).exists() else None)

    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        content_types = [
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
            '<Default Extension="xml" ContentType="application/xml"/>',
            '<Default Extension="jpg" ContentType="image/jpeg"/>',
            '<Default Extension="jpeg" ContentType="image/jpeg"/>',
            '<Default Extension="png" ContentType="image/png"/>',
        ]
        for i in range(1, len(SLIDES) + 1):
            content_types.append(
                f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
            )
        content_types.extend(
            [
                '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
                '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
                '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
                '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
                '</Types>',
            ]
        )
        zf.writestr("[Content_Types].xml", "".join(content_types))
        zf.writestr(
            "_rels/.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/></Relationships>',
        )

        slide_ids = "".join(
            f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, len(SLIDES) + 1)
        )
        zf.writestr(
            "ppt/presentation.xml",
            f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId{len(SLIDES)+1}"/></p:sldMasterIdLst>
  <p:sldIdLst>{slide_ids}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>""",
        )
        presentation_rels = [
            f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
            for i in range(1, len(SLIDES) + 1)
        ]
        presentation_rels.append(
            f'<Relationship Id="rId{len(SLIDES)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
        )
        presentation_rels.append(
            f'<Relationship Id="rId{len(SLIDES)+2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
        )
        zf.writestr(
            "ppt/_rels/presentation.xml.rels",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(presentation_rels)}</Relationships>',
        )

        zf.writestr(
            "ppt/slideMasters/slideMaster1.xml",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:sldLayoutIdLst><p:sldLayoutId id="1" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>""",
        )
        zf.writestr(
            "ppt/slideMasters/_rels/slideMaster1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/></Relationships>',
        )
        zf.writestr(
            "ppt/slideLayouts/slideLayout1.xml",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank"><p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld></p:sldLayout>""",
        )
        zf.writestr(
            "ppt/slideLayouts/_rels/slideLayout1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>',
        )
        zf.writestr(
            "ppt/theme/theme1.xml",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="SWADVERSE"><a:themeElements><a:clrScheme name="Dark"><a:dk1><a:srgbClr val="050816"/></a:dk1><a:lt1><a:srgbClr val="F8FAFC"/></a:lt1><a:dk2><a:srgbClr val="132033"/></a:dk2><a:lt2><a:srgbClr val="FDE68A"/></a:lt2><a:accent1><a:srgbClr val="F59E0B"/></a:accent1><a:accent2><a:srgbClr val="22C55E"/></a:accent2><a:accent3><a:srgbClr val="38BDF8"/></a:accent3><a:accent4><a:srgbClr val="FB7185"/></a:accent4><a:accent5><a:srgbClr val="A78BFA"/></a:accent5><a:accent6><a:srgbClr val="F97316"/></a:accent6><a:hlink><a:srgbClr val="38BDF8"/></a:hlink><a:folHlink><a:srgbClr val="A78BFA"/></a:folHlink></a:clrScheme><a:fontScheme name="Inter"><a:majorFont><a:latin typeface="Aptos Display"/></a:majorFont><a:minorFont><a:latin typeface="Aptos"/></a:minorFont></a:fontScheme><a:fmtScheme name="Default"><a:fillStyleLst/><a:lnStyleLst/><a:effectStyleLst/><a:bgFillStyleLst/></a:fmtScheme></a:themeElements></a:theme>""",
        )

        media_index = 1
        for i, (slide, image_path) in enumerate(zip(SLIDES, image_files), start=1):
            image_name = None
            rel = None
            if image_path:
                image_name = f"image{media_index}{image_path.suffix.lower()}"
                zf.write(image_path, f"ppt/media/{image_name}")
                rel = "rId2"
                media_index += 1
            zf.writestr(
                f"ppt/slides/slide{i}.xml",
                slide_xml(slide["title"], slide.get("subtitle"), slide["bullets"], rel),
            )
            zf.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", rels_xml(image_name))

    print(f"Created {OUT.name} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
