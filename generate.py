# Build script — generates index.html, forks/*.html, parts.html, training.html,
# company.html, contact.html from shared templates. Run with: python3 generate.py
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "rob@meisterliftsupply.com"
PHONE = "[Phone Number Placeholder]"

ICONS = {
  "ita-forks": '<path d="M3 18h7v-7H3v7Zm9 0h8M12 3h8v4h-8V3Zm0 8h8v4h-8v-4Z"/>',
  "shaft-pin-forks": '<circle cx="12" cy="12" r="3"/><line x1="12" y1="2" x2="12" y2="9"/><line x1="12" y1="15" x2="12" y2="22"/><line x1="2" y1="12" x2="9" y2="12"/><line x1="15" y1="12" x2="22" y2="12"/>',
  "bucket-forks": '<path d="M4 8h16l-2 10H6L4 8Z"/><path d="M2 8h20"/><line x1="9" y1="11" x2="9.6" y2="17"/><line x1="15" y1="11" x2="14.4" y2="17"/>',
  "full-taper-forks": '<path d="M4 6h12l4 12H4V6Z"/><line x1="4" y1="12" x2="16" y2="12"/>',
  "block-forks": '<rect x="3" y="5" width="8" height="6"/><rect x="13" y="5" width="8" height="6"/><rect x="3" y="14" width="18" height="5"/>',
  "blank-forks": '<rect x="4" y="10" width="16" height="4"/><line x1="4" y1="5" x2="4" y2="10"/>',
  "carriage-bars": '<line x1="3" y1="12" x2="21" y2="12" stroke-width="3"/><circle cx="3" cy="12" r="2.5" fill="currentColor"/><circle cx="21" cy="12" r="2.5" fill="currentColor"/>',
  "fork-extensions": '<rect x="3" y="9" width="12" height="6"/><rect x="11" y="10.5" width="10" height="3"/>',
  "frames": '<rect x="4" y="3" width="16" height="18"/><line x1="9" y1="3" x2="9" y2="21"/><line x1="15" y1="3" x2="15" y2="21"/>',
  "tires": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/>',
  "batteries": '<rect x="3" y="7" width="16" height="11" rx="1"/><path d="M19 10h2v5h-2M7 4v3m4-3v3"/>',
  "parts": '<path d="M14.7 6.3a4 4 0 0 1 0 5.7L9 17.7 5 14l5.7-5.7a4 4 0 0 1 5.7 0Z"/><path d="M9 5l-1.5-1.5M15 19.5 13.5 18M5 14l-1.5 1.5"/>',
  "accessories": '<path d="M4 17h7v-6H4v6Zm9-2h7M4 7h16"/>',
  "maintenance": '<path d="M12 2 3 6v6c0 5 4 8 9 10 5-2 9-5 9-10V6l-9-4Z"/><path d="M9 12l2 2 4-4"/>',
  "inspection": '<rect x="45" y="25" width="110" height="150" rx="4" transform="scale(0.12)"/>',
  "checklist": '<rect x="3" y="2" width="14" height="20" rx="1"/><path d="M7 7l1.5 1.5L11 6M7 12l1.5 1.5L11 11M7 17l1.5 1.5L11 16"/>',
}

# Images that are too tightly cropped — show with object-fit: contain on a white
# background so the full product is visible instead of being cropped/zoomed.
CONTAIN_SLUGS = {"ita-forks", "shaft-pin-forks"}

PRODUCT_IMAGES = {
  "ita-forks": ["ita-forks-1.png"],
  "shaft-pin-forks": ["shaft-pin-forks-1.jpg", "shaft-pin-forks-2.jpg"],
  "bucket-forks": ["bucket-forks-1.png"],
  "full-taper-forks": ["full-taper-forks-1.png"],
  "block-forks": ["block-forks-1.jpg"],
  "blank-forks": ["blank-forks-1.webp", "blank-forks-2.webp", "blank-forks-3.webp", "blank-forks-4.webp"],
  "carriage-bars": ["carriage-bars-1.webp", "carriage-bars-2.webp"],
  "fork-extensions": ["fork-extensions-1.webp"],
  # NOTE: user specified the "4048 utility skid steer fork extension" photo
  # for the Frames section/page, despite its filename referring to fork
  # extensions — verify this is the intended product photo for Frames.
  "frames": ["frames-1.jpg"],
}

FORKS = [
  {
    "slug": "ita-forks", "name": "ITA Forks",
    "tagline": "Standard hook-type replacement forks built to fit ITA-class carriages.",
    "description": [
      "ITA forks are the most common replacement fork style on industrial forklifts, using a hook-style top that engages directly with ITA-class carriages.",
      "We help customers match the correct ITA class, length, and capacity to their forklift so the new forks fit and perform exactly as expected."
    ],
    "applications": ["General warehouse pallet handling", "Distribution and fulfillment centers", "Manufacturing and production facilities", "Multi-shift, high-cycle operations"],
    "features": ["Forged steel construction for long service life", "Precision-machined hooks for secure carriage engagement", "Available in ITA Class II, III, and IV", "Wide range of lengths and load capacities"],
    "specs": [
      ("ITA Class", "II, III, or IV"),
      ("Capacity Range", "2,000 &ndash; 15,000+ lbs"),
      ("Length Options", "36\" &ndash; 96\""),
      ("Hook Type", "ITA standard hook"),
      ("Material", "Forged carbon steel"),
    ],
    "faqs": [
      ("How do I know what ITA class my forklift uses?", "ITA class is determined by your forklift's carriage and mast size. Send us your forklift's make, model, and capacity, or a photo of your current forks, and we'll help confirm the correct class."),
      ("Can you match forks to my exact capacity rating?", "Yes. We work with you to match capacity, length, and class so the replacement forks meet your equipment's rated specifications."),
      ("What if my current forks are worn or damaged?", "Send us the dimensions or a photo of your existing forks, including any markings on the shank, and we'll help identify a matching replacement."),
    ],
    "related": ["full-taper-forks", "blank-forks", "carriage-bars"],
  },
  {
    "slug": "shaft-pin-forks", "name": "Shaft / Pin Type Forks",
    "tagline": "Replacement forks for forklifts using shaft or pin-style carriage mounting.",
    "description": [
      "Shaft and pin type forks are designed for forklifts and specialty equipment that use a shaft or pin mounting system rather than the standard hook-style carriage.",
      "These configurations are common on older equipment and certain specialty material handling machines, and finding the correct match can be difficult without the right reference dimensions."
    ],
    "applications": ["Older or legacy forklift models", "Specialty and industrial material handling equipment", "Niche or custom-built equipment setups", "Equipment with non-standard carriage mounting"],
    "features": ["Shaft-mount design for secure, stable attachment", "Available in multiple shaft diameters", "Durable construction for heavy daily use", "Sourcing support for hard-to-find sizes"],
    "specs": [
      ("Mounting Type", "Shaft / pin"),
      ("Shaft Diameter", "1\" &ndash; 2.5\" (common range)"),
      ("Capacity Range", "Varies by equipment"),
      ("Length Options", "Multiple lengths available"),
      ("Material", "Heavy-duty steel"),
    ],
    "faqs": [
      ("My forklift doesn't use hook-style forks &mdash; can you still help?", "Yes. Shaft and pin type forks are common on older and specialty equipment. Send us the shaft diameter and overall dimensions of your current forks and we'll help find a match."),
      ("How do I measure shaft diameter?", "Measure the diameter of the round mounting shaft on your current forks. If you're unsure, a photo with a tape measure for scale is helpful."),
      ("Are these available in heavy-duty capacities?", "Yes, shaft and pin type forks are available across a range of capacities depending on the equipment they're being matched to."),
    ],
    "related": ["ita-forks", "block-forks", "frames"],
  },
  {
    "slug": "bucket-forks", "name": "Bucket Forks",
    "tagline": "Fork attachments that mount to loader and skid steer buckets for pallet handling.",
    "description": [
      "Bucket forks attach to the bucket of a skid steer or loader, allowing equipment that wasn't originally designed for pallet handling to safely move palletized loads.",
      "They're a practical option for operations where a dedicated forklift isn't always available, or where equipment needs to serve multiple purposes."
    ],
    "applications": ["Construction sites", "Agricultural operations", "Landscaping and grounds maintenance", "Equipment rental fleets"],
    "features": ["Mounts to standard bucket lips", "Heavy-duty tine construction", "Multiple length options available", "Quick attach and detach for multi-use equipment"],
    "specs": [
      ("Compatible Equipment", "Skid steers, loaders"),
      ("Mounting", "Bucket-mount bracket"),
      ("Capacity Range", "Varies by model"),
      ("Length Options", "Multiple lengths available"),
      ("Material", "Heavy-duty steel"),
    ],
    "faqs": [
      ("Will bucket forks fit my skid steer bucket?", "Bucket forks are designed to fit standard bucket lip widths. Send us your bucket's width and your equipment's make and model and we'll help confirm fit."),
      ("Can bucket forks handle the same loads as forklift forks?", "Capacity depends on both the fork rating and your equipment's lift capacity. We'll help match a set that's appropriate for your machine."),
      ("Are bucket forks easy to remove when not needed?", "Yes, they're designed to attach and detach from the bucket lip without modifying the bucket itself."),
    ],
    "related": ["fork-extensions", "ita-forks", "block-forks"],
  },
  {
    "slug": "full-taper-forks", "name": "Full Taper & Polished Forks",
    "tagline": "Tapered, polished forks designed for smooth pallet entry in high-cycle operations.",
    "description": [
      "Full taper and polished forks feature a gradual taper along the entire blade and a polished finish, making it easier to slide into pallets and reducing wear on both the forks and the product being handled.",
      "These are a strong fit for operations running high volumes of pallet movements throughout the day."
    ],
    "applications": ["High-volume warehousing and distribution", "Cold storage and refrigerated facilities", "Food and beverage handling", "Narrow-aisle and automated operations"],
    "features": ["Full-length taper for smooth pallet entry", "Polished surface reduces friction and product wear", "Reduced drag across repetitive cycles", "Available in standard ITA classes"],
    "specs": [
      ("Taper Type", "Full taper"),
      ("Finish", "Polished"),
      ("Capacity Range", "2,000 &ndash; 15,000+ lbs"),
      ("Length Options", "36\" &ndash; 96\""),
      ("ITA Class", "II, III, or IV"),
    ],
    "faqs": [
      ("What's the benefit of a full taper over a standard fork?", "A full taper makes it easier to enter tight or damaged pallets and reduces the chance of snagging, which is especially useful in high-cycle operations."),
      ("Will polished forks work in cold storage environments?", "Yes, the polished finish is well suited to cold storage and refrigerated environments where reduced friction helps protect both equipment and product."),
      ("Can these be matched to my existing ITA class?", "Yes. Full taper and polished forks are available across standard ITA classes &mdash; send us your current fork specifications and we'll match accordingly."),
    ],
    "related": ["ita-forks", "blank-forks", "fork-extensions"],
  },
  {
    "slug": "block-forks", "name": "Block Forks",
    "tagline": "Wide-profile forks built for handling concrete block, brick, and masonry units.",
    "description": [
      "Block forks feature a wide blade profile designed to support concrete block, brick, and other masonry materials without the need for a pallet.",
      "Built for the demands of block yards and building material distribution, these forks provide stable support for dense, heavy loads."
    ],
    "applications": ["Masonry and block yards", "Building material distribution", "Concrete product manufacturing", "Heavy material handling operations"],
    "features": ["Extra-wide blade for stable load support", "Reinforced construction for dense, heavy materials", "Available in multiple widths and lengths", "Compatible with standard ITA carriages"],
    "specs": [
      ("Blade Width", "Wide-profile (multiple options)"),
      ("Capacity Range", "3,000 &ndash; 15,000+ lbs"),
      ("Length Options", "42\" &ndash; 72\""),
      ("ITA Class", "II, III, or IV"),
      ("Material", "Reinforced forged steel"),
    ],
    "faqs": [
      ("How wide are block forks compared to standard forks?", "Block forks use a wider blade profile than standard pallet forks, providing more surface area to support block, brick, and masonry units directly."),
      ("Can block forks be used for general pallet work too?", "Yes, though their wider profile is specifically suited to block and masonry handling. We can help determine if they're the right fit for your mix of loads."),
      ("Are these available in heavy-duty capacities for dense materials?", "Yes, block forks are available in reinforced, heavy-duty capacities to support dense masonry materials."),
    ],
    "related": ["ita-forks", "shaft-pin-forks", "frames"],
  },
  {
    "slug": "blank-forks", "name": "Blank Forks",
    "tagline": "Forks supplied without a top hook, for fitting to custom or non-standard carriages.",
    "description": [
      "Blank forks are supplied without a top hook installed, giving flexibility to fit them to custom or non-standard carriage configurations.",
      "This option is useful when equipment uses a mounting style that doesn't match standard ITA hook dimensions."
    ],
    "applications": ["Custom equipment setups", "Specialty or modified carriages", "Replacement for non-standard mounting configurations", "Equipment rebuilds and refurbishments"],
    "features": ["Flexible mounting &mdash; hook fitted to match your carriage", "Standard blade and shank dimensions", "Available in common capacities and lengths", "Sourcing support to match your equipment"],
    "specs": [
      ("Hook", "Not pre-installed"),
      ("Capacity Range", "2,000 &ndash; 15,000+ lbs"),
      ("Length Options", "36\" &ndash; 96\""),
      ("Shank Thickness", "Multiple options available"),
      ("Material", "Forged carbon steel"),
    ],
    "faqs": [
      ("Why would I need forks without a hook?", "If your equipment uses a non-standard or custom carriage, a blank fork allows a hook to be fitted to match your specific mounting configuration."),
      ("Can you help determine the right shank thickness?", "Yes &mdash; send us the dimensions of your current forks or carriage and we'll help match the correct shank thickness and overall size."),
      ("Are blank forks available in the same capacities as standard forks?", "Yes, blank forks are available across the same general range of capacities and lengths as standard ITA forks."),
    ],
    "related": ["ita-forks", "carriage-bars", "full-taper-forks"],
  },
  {
    "slug": "carriage-bars", "name": "Carriage Bars",
    "tagline": "Replacement bars for forklift fork carriages and carriage rebuilds.",
    "description": [
      "Carriage bars are the top and bottom bars that forks hook onto and rest against on a fork carriage. Over time these bars can wear, bend, or crack from repeated fork engagement.",
      "We help source replacement carriage bars matched to your carriage class and dimensions to support repairs and rebuilds."
    ],
    "applications": ["Carriage repair and rebuilds", "Replacing worn or damaged top and bottom bars", "Maintenance support for aging carriages", "Equipment refurbishment projects"],
    "features": ["Precision sizing to match common carriage classes", "Hardened steel for long service life", "Available for top and bottom carriage positions", "Sourcing support based on carriage class and dimensions"],
    "specs": [
      ("Carriage Class", "II, III, or IV"),
      ("Bar Position", "Top or bottom"),
      ("Diameter", "Matched to carriage class"),
      ("Length", "Matched to carriage width"),
      ("Material", "Hardened steel"),
    ],
    "faqs": [
      ("How do I know if I need a carriage bar replacement?", "Signs include visible wear grooves, bending, or cracking on the bar where the fork hooks engage. If forks no longer sit securely, the bar may need replacement."),
      ("Can you match a bar to my existing carriage?", "Yes &mdash; send us your carriage class and the dimensions of the bar you're replacing and we'll help source a matching part."),
      ("Do you offer both top and bottom carriage bars?", "Yes, both top and bottom carriage bars are available depending on what your carriage requires."),
    ],
    "related": ["frames", "ita-forks", "blank-forks"],
  },
  {
    "slug": "fork-extensions", "name": "Fork Extensions",
    "tagline": "Slip-on extensions for safely handling longer or oversized loads.",
    "description": [
      "Fork extensions slide over your existing forks to temporarily increase their effective length, allowing your forklift to safely handle longer or bulkier loads.",
      "They're a practical option for operations that occasionally need extra reach without investing in a longer set of permanent forks."
    ],
    "applications": ["Handling long lumber, pipe, or bundled materials", "Occasional oversized or irregular loads", "Rental and multi-use equipment fleets", "Seasonal or project-based material handling"],
    "features": ["Slide-on design for quick attachment and removal", "Retention pins or straps to secure in place during use", "Available in multiple extension lengths", "Fits common fork blade widths"],
    "specs": [
      ("Extension Length Options", "48\" &ndash; 96\""),
      ("Compatible Blade Width", "Multiple widths available"),
      ("Capacity", "Rated to base fork capacity"),
      ("Retention", "Pin or strap secured"),
      ("Material", "Heavy-duty steel"),
    ],
    "faqs": [
      ("Will fork extensions reduce my forklift's lifting capacity?", "Yes, extending the effective length of a fork shifts the load center and can reduce safe lifting capacity. We can help you understand the impact for your equipment and typical loads."),
      ("How do I choose the right extension length?", "Extension length should be based on the load sizes you commonly handle and the dimensions of your existing forks. Send us those details and we'll help recommend options."),
      ("Are fork extensions safe for regular daily use?", "Fork extensions are intended primarily for occasional or specific load types. For frequent use with long loads, a longer set of permanent forks may be a better long-term fit &mdash; we can help you weigh the options."),
    ],
    "related": ["full-taper-forks", "bucket-forks", "ita-forks"],
  },
  {
    "slug": "frames", "name": "Frames",
    "tagline": "Fork carriage frames that mount to your forklift's lift carriage.",
    "description": [
      "Carriage frames hold the forks in place and mount directly to your forklift's lift carriage. Whether you're replacing a damaged frame or changing carriage classes, getting the right frame is essential for proper fork fit and operation.",
      "We help source carriage frames matched to your mast, carriage class, and fork type."
    ],
    "applications": ["Carriage replacement and upgrades", "Changing fork class to match new forks", "Equipment refurbishment and rebuilds", "Matching frames to mast specifications"],
    "features": ["Available in standard ITA carriage classes", "Designed for secure fork hook engagement", "Compatible with standard hook-type forks", "Sourcing support based on mast and carriage specifications"],
    "specs": [
      ("Carriage Class", "II, III, or IV"),
      ("Width Options", "Matched to mast width"),
      ("Mounting", "Mast-mount"),
      ("Compatible Fork Type", "Hook-type (ITA)"),
      ("Material", "Heavy-duty steel"),
    ],
    "faqs": [
      ("How do I know what carriage class my forklift uses?", "Carriage class is determined by your mast and forklift specifications. Send us your forklift's make, model, and capacity and we'll help confirm the correct class."),
      ("Can I upgrade to a different carriage class?", "In some cases, yes &mdash; but it depends on your mast and forklift's compatibility. We can help you understand what's possible for your equipment."),
      ("Do frames come with forks included?", "Frames are sourced separately from forks. We can help put together a matched frame and fork set based on your equipment's specifications."),
    ],
    "related": ["carriage-bars", "ita-forks", "shaft-pin-forks"],
  },
]

PARTS_CATEGORIES = [
  {"id": "tires", "name": "Forklift Tires", "icon": "tires",
   "desc": "Replacement tires for industrial forklifts and material-handling equipment, including pneumatic and cushion options. Send us your equipment's make, model, and current tire size and we'll help source the right match."},
  {"id": "batteries", "name": "Forklift Batteries", "icon": "batteries",
   "desc": "Battery sourcing support for electric forklift fleets, including help identifying the correct voltage, capacity, and dimensions for your equipment."},
  {"id": "replacement-parts", "name": "Replacement Parts", "icon": "parts",
   "desc": "General forklift parts and wear items to keep your equipment running, sourced based on your equipment's make, model, and the part you need."},
  {"id": "accessories", "name": "Equipment Accessories", "icon": "accessories",
   "desc": "Accessories and add-ons that support day-to-day forklift operation, sourced to match your equipment and application."},
  {"id": "maintenance", "name": "Maintenance Support", "icon": "maintenance",
   "desc": "Practical support to help keep your fleet operating efficiently and reduce unplanned downtime, from parts sourcing to general equipment guidance."},
  {"id": "inspection", "name": "Inspection Support", "icon": "checklist",
   "desc": "Equipment evaluations and OSHA readiness support to help your operation stay safe, compliant, and ready for inspection."},
]

# ---------------------------------------------------------------------------

def icon(name, viewbox="0 0 24 24"):
    return f'<svg viewBox="{viewbox}" fill="none" stroke="currentColor" stroke-width="1.6" xmlns="http://www.w3.org/2000/svg">{ICONS[name]}</svg>'

def product_gallery(f):
    images = PRODUCT_IMAGES.get(f["slug"], [])
    if not images:
        return f'<div class="product-visual" role="img" aria-label="{f["name"]} illustration">{icon(f["slug"], "0 0 24 24")}</div>'
    contain_cls = " contain" if f["slug"] in CONTAIN_SLUGS else ""
    main = f'<div class="product-visual product-gallery-main"><img id="gallery-main-img" class="{contain_cls.strip()}" src="../images/forks/{images[0]}" alt="{f["name"]} product photo"></div>'
    if len(images) == 1:
        return main
    thumbs = "".join(
        f'<button class="gallery-thumb{" active" if i == 0 else ""}" data-src="../images/forks/{img}" aria-label="Show image {i+1} of {f["name"]}"><img class="{contain_cls.strip()}" src="../images/forks/{img}" alt=""></button>'
        for i, img in enumerate(images)
    )
    return f'<div class="product-gallery">{main}<div class="gallery-thumbs">{thumbs}</div></div>'

def thumb(slug, alt, img_prefix="images/forks/"):
    """Returns an <img> if a real product image exists for this fork slug, else an SVG icon."""
    images = PRODUCT_IMAGES.get(slug, [])
    if images:
        cls = " contain" if slug in CONTAIN_SLUGS else ""
        return f'<img class="{cls.strip()}" src="{img_prefix}{images[0]}" alt="{alt}" loading="lazy">'
    return icon(slug)

def head(title, desc, canonical, p=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://meisterliftsupply.com/{canonical}">
<link rel="stylesheet" href="{p}styles.css">
</head>
<body>
<a href="#main" class="skip-link">Skip to main content</a>
"""

def header(p=""):
    fork_items = "".join(
        f'<li><a href="{p}forks/{f["slug"]}.html">{f["name"]}</a></li>' for f in FORKS
    )
    part_items = "".join(
        f'<li><a href="{p}parts.html#{c["id"]}">{c["name"]}</a></li>' for c in PARTS_CATEGORIES
    )
    return f"""
<div class="top-bar">
  <div class="container">
    <div class="top-bar-links">
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <span>{PHONE}</span>
    </div>
    <span>Oklahoma</span>
  </div>
</div>

<header class="site-header">
  <div class="header-inner">
    <a href="{p}index.html" class="brand">Meister <span>Lift Supply</span></a>
    <button class="nav-toggle" aria-label="Toggle navigation" aria-expanded="false" aria-controls="main-nav">
      <span></span><span></span><span></span>
    </button>
    <nav class="main-nav" id="main-nav" aria-label="Primary">
      <ul class="nav-links">
        <li class="has-dropdown">
          <a href="{p}index.html#forks">Forks <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></a>
          <ul class="dropdown">{fork_items}</ul>
        </li>
        <li class="has-dropdown">
          <a href="{p}parts.html">Parts &amp; Accessories <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></a>
          <ul class="dropdown">{part_items}</ul>
        </li>
        <li><a href="{p}training.html">Training &amp; Safety</a></li>
        <li><a href="{p}company.html">Company</a></li>
        <li><a href="{p}contact.html">Contact</a></li>
      </ul>
      <a href="{p}contact.html" class="btn btn-primary">Request a Quote</a>
    </nav>
  </div>
</header>
"""

def footer(p=""):
    fork_links = "".join(
        f'<li><a href="{p}forks/{f["slug"]}.html">{f["name"]}</a></li>' for f in FORKS[:5]
    )
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-cta">
      <p>Questions about forks, parts, training, or equipment support?</p>
      <a href="mailto:{EMAIL}">Email {EMAIL}</a>
    </div>
    <div class="footer-inner">
      <div class="footer-col">
        <div class="footer-brand">Meister <span>Lift Supply</span></div>
        <p>Forklift forks, parts, accessories, batteries, inspections, and training.</p>
      </div>
      <div class="footer-col">
        <h4>Forks</h4>
        <ul>{fork_links}</ul>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="{p}parts.html">Parts &amp; Accessories</a></li>
          <li><a href="{p}training.html">Training &amp; Safety</a></li>
          <li><a href="{p}company.html">Company</a></li>
          <li><a href="{p}contact.html">Contact</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 Meister Lift Supply. All rights reserved.</span>
      <span>Oklahoma</span>
    </div>
  </div>
</footer>

<script src="{p}script.js"></script>
</body>
</html>
"""

def mini_form(form_id, prefill_product=""):
    hidden = f'<input type="hidden" name="product" value="{prefill_product}">' if prefill_product else ""
    return f"""
        <div class="form-confirmation" id="{form_id}-confirmation" role="status" style="display:none;">
          Thank you. Your request has been received &mdash; we'll be in touch shortly.
        </div>
        <form class="mini-form" data-quote-form data-confirm-target="{form_id}-confirmation" action="#" method="POST">
          {hidden}
          <div class="form-row">
            <div class="form-group">
              <label for="{form_id}-name">Name</label>
              <input type="text" id="{form_id}-name" name="name" required>
            </div>
            <div class="form-group">
              <label for="{form_id}-email">Email</label>
              <input type="email" id="{form_id}-email" name="email" required>
            </div>
            <div class="form-group">
              <label for="{form_id}-phone">Phone</label>
              <input type="tel" id="{form_id}-phone" name="phone">
            </div>
            <div class="form-group">
              <label for="{form_id}-equipment">Equipment Make / Model</label>
              <input type="text" id="{form_id}-equipment" name="equipment" placeholder="e.g. Toyota 8FGU25">
            </div>
            <div class="form-group full">
              <label for="{form_id}-message">Message</label>
              <textarea id="{form_id}-message" name="message" rows="4"></textarea>
            </div>
          </div>
          <div class="form-actions">
            <button type="submit" class="btn btn-primary">Request Quote</button>
          </div>
        </form>
"""

# add small style for .form-confirmation.visible reuse of #form-confirmation styles via class
EXTRA_CSS = """
.form-confirmation {
  background: #e8f3ec; border: 1px solid #b9dcc6; color: #2c5e3f;
  padding: 16px 20px; border-radius: var(--radius); margin-bottom: 20px; font-weight: 600;
}
.form-confirmation.visible { display: block !important; }
"""

# ---------------------------------------------------------------------------
# FORK PAGES

def fork_page(f, idx):
    related = []
    for slug in f["related"]:
        rf = next(x for x in FORKS if x["slug"] == slug)
        related.append(f"""
        <a class="related-card" href="{rf['slug']}.html">
          <div class="related-thumb">{thumb(rf['slug'], rf['name'], img_prefix="../images/forks/")}</div>
          <div class="related-card-body">
            <h4>{rf['name']}</h4>
            <span>View Details &rarr;</span>
          </div>
        </a>""")

    applications = "".join(f"<li><svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2'><path d='M5 13l4 4L19 7'/></svg> {a}</li>" for a in f["applications"])
    features = "".join(f"<li><svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2'><path d='M5 13l4 4L19 7'/></svg> {a}</li>" for a in f["features"])
    specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in f["specs"])
    desc_p = "".join(f"<p>{d}</p>" for d in f["description"])
    faqs = ""
    for q, a in f["faqs"]:
        faqs += f"""
        <div class="faq-item">
          <button class="faq-question">{q}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"/></svg></button>
          <div class="faq-answer"><p>{a}</p></div>
        </div>"""

    content = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#forks">Forks</a> / {f['name']}</p>
      <h1>{f['name']}</h1>
      <p>{f['tagline']}</p>
    </div>
  </section>

  <section class="section">
    <div class="container product-hero">
      {product_gallery(f)}
      <div class="product-intro">
        <p class="section-eyebrow">{f['name']}</p>
        <h2>Built to Fit Your Equipment</h2>
        {desc_p}
        <div class="product-actions">
          <a href="#quote" class="btn btn-primary">Request Fork Quote</a>
          <a href="../contact.html" class="btn btn-secondary">Contact Us</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container two-col-lists">
      <div>
        <h3>Applications</h3>
        <ul class="feature-list">{applications}</ul>
      </div>
      <div>
        <h3>Features</h3>
        <ul class="feature-list">{features}</ul>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-header left">
        <p class="section-eyebrow">Specifications</p>
        <h2>{f['name']} Specifications</h2>
      </div>
      <table class="specs-table">{specs}</table>
      <p class="specs-note">Specifications vary by application. Send us your equipment details or photos and we'll help confirm the right fit for your forklift.</p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-header left">
        <p class="section-eyebrow">Common Questions</p>
        <h2>Frequently Asked Questions</h2>
      </div>
      <div class="faq-list">{faqs}</div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-header left">
        <p class="section-eyebrow">Related Products</p>
        <h2>You May Also Need</h2>
      </div>
      <div class="related-grid">{"".join(related)}</div>
    </div>
  </section>

  <section class="section section-alt" id="quote">
    <div class="container" style="max-width: 720px;">
      <div class="section-header left">
        <p class="section-eyebrow">Request a Quote</p>
        <h2>Get a Quote on {f['name']}</h2>
        <p>Send your equipment details, fork dimensions, or photos and we'll follow up with options and pricing.</p>
      </div>
      {mini_form(f['slug'], prefill_product=f['name'])}
    </div>
  </section>
</main>
"""
    html = head(
        f"{f['name']} | Meister Lift Supply",
        f"{f['tagline']} Sourcing, specifications, and quote support from Meister Lift Supply &mdash; Oklahoma.",
        f"forks/{f['slug']}.html",
        p="../"
    ) + header(p="../") + content + footer(p="../")
    return html

# ---------------------------------------------------------------------------
# INDEX

FEATURED_SLUGS = {"fork-extensions", "frames", "carriage-bars"}

def index_page():
    fork_cards = ""
    for f in FORKS:
        if f["slug"] in FEATURED_SLUGS:
            continue
        fork_cards += f"""
        <div class="category-card">
          <div class="category-thumb">{thumb(f['slug'], f['name'])}</div>
          <div class="category-body">
            <h3>{f['name']}</h3>
            <p>{f['tagline']}</p>
            <a href="forks/{f['slug']}.html" class="category-link">View Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          </div>
        </div>"""

    featured_cards = ""
    for slug in ["fork-extensions", "frames", "carriage-bars"]:
        f = next(x for x in FORKS if x["slug"] == slug)
        featured_cards += f"""
        <div class="category-card">
          <div class="category-thumb">{thumb(f['slug'], f['name'])}</div>
          <div class="category-body">
            <h3>{f['name']}</h3>
            <p>{f['tagline']}</p>
            <a href="forks/{f['slug']}.html" class="category-link">View Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          </div>
        </div>"""

    parts_cards = ""
    for c in PARTS_CATEGORIES:
        parts_cards += f"""
        <div class="category-card">
          <div class="category-thumb">{icon(c['icon'])}</div>
          <div class="category-body">
            <h3>{c['name']}</h3>
            <p>{c['desc'][:110]}&hellip;</p>
            <a href="parts.html#{c['id']}" class="category-link">View Details <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
          </div>
        </div>"""

    content = f"""
<main id="main">
  <!-- HERO -->
  <section class="hero" id="home">
    <div class="container hero-inner">
      <div>
        <p class="hero-eyebrow">Oklahoma</p>
        <h1>Forklift Forks, Parts &amp; Industrial Support You Can Count On</h1>
        <p>Replacement forks, attachments, forklift parts, tires, batteries, inspections, and operator training backed by more than 40 years of industry experience.</p>
        <div class="hero-actions">
          <a href="contact.html" class="btn btn-primary">Request a Quote</a>
          <a href="#forks" class="btn btn-outline-light">View Forks</a>
        </div>
      </div>
      <div class="hero-visual" role="img" aria-label="Forklift moving pallets in an industrial warehouse">
        <img src="images/hero-forklift.png" alt="Forklift moving pallets in an industrial warehouse" class="hero-photo">
      </div>
    </div>
  </section>

  <!-- FORKS & ATTACHMENTS -->
  <section class="section" id="forks">
    <div class="container">
      <div class="section-header">
        <p class="section-eyebrow">Our Core Focus</p>
        <h2>Forklift Forks</h2>
        <p>Replacement forks and attachments across the classes, lengths, and styles used throughout industrial, warehouse, construction, and agricultural operations.</p>
      </div>
      <div class="category-grid">{fork_cards}</div>
      <div class="note-box" style="max-width: 760px; margin: 36px auto 0;">
        Not sure what size or class you need? Send equipment details or photos and we'll help identify the right option.
      </div>

      <div class="section-header" style="margin-top: 56px;">
        <p class="section-eyebrow">Extend Your Capability</p>
        <h2>Extensions, Frames &amp; Carriage Bars</h2>
        <p>Slip-on extensions, replacement carriage frames, and carriage bars to extend reach, maintain fit, and keep your forks securely mounted.</p>
      </div>
      <div class="featured-grid">{featured_cards}</div>
    </div>
  </section>

  <!-- PARTS & ACCESSORIES -->
  <section class="section section-alt" id="parts-overview">
    <div class="container">
      <div class="section-header">
        <p class="section-eyebrow">Beyond Forks</p>
        <h2>Parts, Accessories &amp; Equipment Support</h2>
        <p>Everything else your fleet needs to keep moving &mdash; tires, batteries, replacement parts, accessories, and ongoing support.</p>
      </div>
      <div class="category-grid">{parts_cards}</div>
    </div>
  </section>

  <!-- WHY WORK WITH US -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <p class="section-eyebrow">Why Meister Lift Supply</p>
        <h2>Built on Relationships, Backed by Experience</h2>
      </div>
      <div class="why-grid">
        <div class="why-item">
          <p class="why-number">01</p>
          <h3>40+ Years of Experience</h3>
          <p>Decades in the forklift and heavy equipment industry mean we know how to find the right fit, fast.</p>
        </div>
        <div class="why-item">
          <p class="why-number">02</p>
          <h3>Fast Response</h3>
          <p>Downtime costs money. We move quickly to get you the parts and support you need.</p>
        </div>
        <div class="why-item">
          <p class="why-number">03</p>
          <h3>Trusted Relationships</h3>
          <p>Many customers have worked with us for years, built on consistency and follow-through.</p>
        </div>
        <div class="why-item">
          <p class="why-number">04</p>
          <h3>Industry Knowledge</h3>
          <p>Deep familiarity with forklift makes, models, and equipment needs across industries.</p>
        </div>
        <div class="why-item">
          <p class="why-number">05</p>
          <h3>Practical Solutions</h3>
          <p>We focus on what actually works for your operation, not unnecessary upsells.</p>
        </div>
        <div class="why-item">
          <p class="why-number">06</p>
          <h3>No Fluff</h3>
          <p>Straight answers, honest pricing, and dependable service every time.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- CTA BAND -->
  <section class="cta-band">
    <div class="container">
      <div>
        <h2>Need a fork, part, or piece of equipment sourced?</h2>
        <p>Send us your equipment details and we'll help find the right fit.</p>
      </div>
      <a href="contact.html" class="btn btn-light">Request a Quote</a>
    </div>
  </section>

  <!-- COMPANY TEASER -->
  <section class="section section-alt">
    <div class="container about-inner">
      <div class="about-portrait">
        <img src="images/rob-meister.jpeg" alt="Rob Meister, owner of Meister Lift Supply" width="600" height="750">
        <p class="about-portrait-caption">Rob Meister<span>Owner, Meister Lift Supply</span></p>
      </div>
      <div class="about-content">
        <p class="section-eyebrow">Company</p>
        <h2>Built on 40+ Years of Forklift Industry Experience</h2>
        <p>Rob Meister has spent more than four decades in the forklift and heavy equipment industry, building trusted relationships across Oklahoma and surrounding states.</p>
        <p>Known for practical knowledge, responsiveness, and dependable support, he founded Meister Lift Supply to help businesses source the right forks, parts, support, and training.</p>
        <a href="company.html" class="btn btn-secondary">More About Us</a>
      </div>
    </div>
  </section>
</main>
"""
    html = head(
        "Meister Lift Supply | Forklift Forks, Parts & Industrial Support — Oklahoma",
        "Meister Lift Supply provides forklift forks, attachments, fork extensions, parts, tires, batteries, equipment inspection support, and operator safety training in Oklahoma.",
        "index.html"
    ) + header() + content + footer()
    return html

# ---------------------------------------------------------------------------
# PARTS PAGE

def parts_page():
    blocks = ""
    for i, c in enumerate(PARTS_CATEGORIES):
        reverse = " reverse" if i % 2 == 1 else ""
        blocks += f"""
  <section class="section{' section-alt' if i % 2 == 0 else ''}" id="{c['id']}">
    <div class="container split{reverse}">
      <div class="split-content">
        <p class="section-eyebrow">Parts &amp; Accessories</p>
        <h2>{c['name']}</h2>
        <p style="color:var(--text-light); margin-bottom: 24px;">{c['desc']}</p>
        <a href="contact.html" class="btn btn-primary">Ask About Availability</a>
      </div>
      <div class="split-visual" role="img" aria-label="{c['name']} illustration">{icon(c['icon'])}</div>
    </div>
  </section>"""

    content = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="breadcrumb"><a href="index.html">Home</a> / Parts &amp; Accessories</p>
      <h1>Parts, Accessories &amp; Equipment Support</h1>
      <p>Tires, batteries, replacement parts, accessories, maintenance, and inspection support to keep your fleet running.</p>
    </div>
  </section>
  {blocks}
  <section class="cta-band">
    <div class="container">
      <div>
        <h2>Don't see what you're looking for?</h2>
        <p>Send us your equipment details and the part you need &mdash; we'll help source it.</p>
      </div>
      <a href="contact.html" class="btn btn-light">Request a Quote</a>
    </div>
  </section>
</main>
"""
    html = head(
        "Forklift Parts & Accessories | Meister Lift Supply",
        "Forklift tires, batteries, replacement parts, equipment accessories, maintenance support, and inspection support from Meister Lift Supply &mdash; Oklahoma.",
        "parts.html"
    ) + header() + content + footer()
    return html

# ---------------------------------------------------------------------------
# TRAINING PAGE

def training_page():
    content = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="breadcrumb"><a href="index.html">Home</a> / Training &amp; Safety</p>
      <h1>Forklift Safety Training &amp; Inspection Support</h1>
      <p>Practical, real-world forklift safety training for warehouse teams, operators, and businesses &mdash; backed by more than 40 years of industry experience.</p>
    </div>
  </section>

  <section class="section">
    <div class="container about-inner">
      <div class="about-portrait">
        <img src="images/rob-meister.jpeg" alt="Rob Meister, owner of Meister Lift Supply" width="600" height="750">
        <p class="about-portrait-caption">Rob Meister<span>Owner, Meister Lift Supply</span></p>
      </div>
      <div class="about-content">
        <p class="section-eyebrow">Training &amp; Safety</p>
        <h2>Real-World Training, Not Just a Checklist</h2>
        <p>Rob Meister brings more than 40 years of forklift and heavy equipment industry experience. Meister Lift Supply offers practical forklift safety training designed for warehouse teams, operators, and businesses that need clear, real-world instruction.</p>
        <p>Training is tailored to your equipment and environment, with an emphasis on safe operating habits that hold up on the floor &mdash; not just on paper.</p>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container two-col-lists">
      <div>
        <h3>Training Programs</h3>
        <ul class="feature-list">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Private forklift safety classes</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Forklift operator training</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Handler / operator permit support</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> On-site staff training</li>
        </ul>
      </div>
      <div>
        <h3>Safety &amp; Inspection Support</h3>
        <ul class="feature-list">
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> OSHA readiness support</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Equipment inspection support</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Workplace safety guidance</li>
          <li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 13l4 4L19 7"/></svg> Ongoing support as your team changes</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-header left">
        <p class="section-eyebrow">Overview</p>
        <h2>Training Overview Video</h2>
      </div>
      <div class="video-placeholder" role="img" aria-label="Training overview video coming soon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="10"/><path d="M10 8l6 4-6 4V8Z" fill="currentColor"/></svg>
        <span>Training Overview Video Coming Soon</span>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="quote">
    <div class="container" style="max-width: 720px;">
      <div class="section-header left">
        <p class="section-eyebrow">Schedule Training</p>
        <h2>Schedule Training for Your Team</h2>
        <p>Tell us about your team size, equipment, and scheduling needs and we'll follow up to set up training.</p>
      </div>
      {mini_form('training', prefill_product='Operator Training')}
    </div>
  </section>
</main>
"""
    html = head(
        "Forklift Safety Training & Inspection Support | Meister Lift Supply",
        "Private forklift operator safety classes, handler/operator permit support, OSHA readiness, and equipment inspection support from Meister Lift Supply &mdash; Oklahoma.",
        "training.html"
    ) + header() + content + footer()
    return html

# ---------------------------------------------------------------------------
# COMPANY PAGE

def company_page():
    content = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="breadcrumb"><a href="index.html">Home</a> / Company</p>
      <h1>Built on 40+ Years of Forklift Industry Experience</h1>
      <p>A dependable source for forklift forks, parts, equipment support, and safety training in Oklahoma and surrounding states.</p>
    </div>
  </section>

  <section class="section">
    <div class="container about-inner">
      <div class="about-portrait">
        <img src="images/rob-meister.jpeg" alt="Rob Meister, owner of Meister Lift Supply" width="600" height="750">
        <p class="about-portrait-caption">Rob Meister<span>Owner, Meister Lift Supply</span></p>
      </div>
      <div class="about-content">
        <p class="section-eyebrow">About Meister Lift Supply</p>
        <h2>Meet Rob Meister</h2>
        <p>Rob Meister has spent more than four decades in the forklift and heavy equipment industry, building trusted relationships across Oklahoma and surrounding states.</p>
        <p>Known for practical knowledge, responsiveness, and dependable support, he founded Meister Lift Supply to help businesses source the right forks, parts, support, and training.</p>
        <div class="about-stats">
          <div class="about-stat"><strong>40+</strong><span>Years Experience</span></div>
          <div class="about-stat"><strong>OK</strong><span>Oklahoma-Based</span></div>
          <div class="about-stat"><strong>1:1</strong><span>Direct Support</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="cta-band">
    <div class="container">
      <div>
        <h2>Have a question about your equipment?</h2>
        <p>Reach out directly &mdash; we're happy to help.</p>
      </div>
      <a href="contact.html" class="btn btn-light">Contact Us</a>
    </div>
  </section>
</main>
"""
    html = head(
        "Company | Meister Lift Supply",
        "Meister Lift Supply was founded by Rob Meister, bringing more than 40 years of forklift and heavy equipment industry experience to Oklahoma and surrounding states.",
        "company.html"
    ) + header() + content + footer()
    return html

# ---------------------------------------------------------------------------
# CONTACT PAGE

def contact_page():
    content = f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <p class="breadcrumb"><a href="index.html">Home</a> / Contact</p>
      <h1>Need Forks, Parts, or Equipment Support?</h1>
      <p>Tell us about your equipment and what you need &mdash; we'll follow up quickly with options and pricing.</p>
    </div>
  </section>

  <section class="section">
    <div class="container contact-inner">
      <div class="contact-info">
        <p class="section-eyebrow">Contact Information</p>
        <h2>Get In Touch</h2>
        <p>Rob Meister &middot; Meister Lift Supply</p>
        <ul class="contact-list">
          <li>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 6.5 12 13l9-6.5M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Z"/></svg>
            <div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div>
          </li>
          <li>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.68 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.32 1.85.55 2.81.68A2 2 0 0 1 22 16.92Z"/></svg>
            <div><strong>Phone</strong><span class="value">{PHONE}</span></div>
          </li>
          <li>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 21s-7-5.5-7-11a7 7 0 1 1 14 0c0 5.5-7 11-7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg>
            <div><strong>Service Area</strong><span class="value">Oklahoma</span></div>
          </li>
        </ul>
      </div>

      <div>
        <div class="form-confirmation" id="contact-confirmation" role="status" style="display:none;">
          Thank you. Your request has been received &mdash; we'll be in touch shortly.
        </div>
        <form class="contact-form" data-quote-form data-confirm-target="contact-confirmation" action="#" method="POST">
          <div class="form-row">
            <div class="form-group">
              <label for="c-name">Name</label>
              <input type="text" id="c-name" name="name" required>
            </div>
            <div class="form-group">
              <label for="c-company">Company</label>
              <input type="text" id="c-company" name="company">
            </div>
            <div class="form-group">
              <label for="c-phone">Phone</label>
              <input type="tel" id="c-phone" name="phone" required>
            </div>
            <div class="form-group">
              <label for="c-email">Email</label>
              <input type="email" id="c-email" name="email" required>
            </div>
            <div class="form-group">
              <label for="c-equipment">Equipment Make / Model</label>
              <input type="text" id="c-equipment" name="equipment" placeholder="e.g. Toyota 8FGU25">
            </div>
            <div class="form-group">
              <label for="c-product">Product Needed</label>
              <input type="text" id="c-product" name="product" placeholder="e.g. Replacement forks, battery">
            </div>
            <div class="form-group full">
              <label for="c-fork-spec">Fork Class / Size, if known</label>
              <input type="text" id="c-fork-spec" name="fork-spec" placeholder="e.g. Class III, 48 inch">
            </div>
            <div class="form-group full">
              <label for="c-photos">Upload Photos</label>
              <input type="file" id="c-photos" name="photos" accept="image/*" multiple>
            </div>
            <div class="form-group full">
              <label for="c-message">Message</label>
              <textarea id="c-message" name="message" rows="5"></textarea>
            </div>
          </div>
          <div class="form-actions">
            <button type="submit" class="btn btn-primary">Request Quote</button>
          </div>
          <p class="form-note">We typically respond within one business day.</p>
        </form>
      </div>
    </div>
  </section>
</main>
"""
    html = head(
        "Contact | Meister Lift Supply",
        f"Contact Meister Lift Supply at {EMAIL} for forklift forks, parts, accessories, batteries, inspections, and training in Oklahoma.",
        "contact.html"
    ) + header() + content + footer()
    return html

# ---------------------------------------------------------------------------

def main():
    # append extra css if not present
    css_path = os.path.join(ROOT, "styles.css")
    with open(css_path) as fh:
        css = fh.read()
    if ".form-confirmation" not in css:
        with open(css_path, "a") as fh:
            fh.write("\n" + EXTRA_CSS)

    with open(os.path.join(ROOT, "index.html"), "w") as fh:
        fh.write(index_page())

    with open(os.path.join(ROOT, "parts.html"), "w") as fh:
        fh.write(parts_page())

    with open(os.path.join(ROOT, "training.html"), "w") as fh:
        fh.write(training_page())

    with open(os.path.join(ROOT, "company.html"), "w") as fh:
        fh.write(company_page())

    with open(os.path.join(ROOT, "contact.html"), "w") as fh:
        fh.write(contact_page())

    forks_dir = os.path.join(ROOT, "forks")
    os.makedirs(forks_dir, exist_ok=True)
    for i, f in enumerate(FORKS):
        with open(os.path.join(forks_dir, f"{f['slug']}.html"), "w") as fh:
            fh.write(fork_page(f, i))

    print("Generated:", len(FORKS) + 5, "pages")

if __name__ == "__main__":
    main()
