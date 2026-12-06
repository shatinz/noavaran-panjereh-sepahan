import json
from pathlib import Path

path = Path(r"C:\Users\PC\Downloads\rea_143_out\review_answers.json")
with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

data["by"] = "Antigravity"

# Top level cast
data["cast"] = {
    "style": "Clean industrial 3D CAD architectural product animation, exploded mechanical assembly, high-key studio lighting, technical callout annotations and orthographic architectural schematics.",
    "characters": [
        {
            "id": "product_ts143",
            "name": "TS143 Thermal Break Sliding Window & Door System",
            "kind": "product",
            "look": "Architectural heavy-duty aluminium sliding / lift-and-slide system with 143 mm frame depth, 70 mm sash depth, olive-green anodized finish, polyamide PA66 GF25 thermal barrier strips (orange highlight), double glazed IGU, stainless steel roller tracks and internal multi-chamber cavities.",
            "role": "Central architectural product demonstrated through engineering CAD animation",
            "voice": "",
            "shots": list(range(2, 28))
        }
    ],
    "scenes": [
        {
            "id": "scene_cad_studio",
            "where": "Virtual CAD / 3D Product Engineering Studio",
            "when": "High-key studio lighting",
            "look": "Pure white infinity cyclorama background with soft directional ground contact shadow, clean technical engineering aesthetic.",
            "shots": list(range(2, 28))
        },
        {
            "id": "scene_title_slate",
            "where": "Corporate Motion Graphics Slate",
            "when": "Solid black ground",
            "look": "High-contrast minimalist branding with AKPAi ALUMINIUM red-and-white vector identity.",
            "shots": [1, 28]
        }
    ],
    "props": [
        {
            "name": "TS143 Outer Frame Extrusion",
            "note": "143 mm system depth, multi-chamber aluminum profile (2.0–2.2 mm wall) with dual polyamide thermal break tracks.",
            "shots": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
        },
        {
            "name": "TS143 Sash Extrusion",
            "note": "70 mm profile depth, multi-chamber design with dual polyamide thermal barriers and EPDM glazing rebate.",
            "shots": [2, 13, 14, 15, 16, 17, 18, 21, 22, 25, 26, 27]
        },
        {
            "name": "Polyamide Thermal Break Bars (PA66 GF25)",
            "note": "Continuous insulating polyamide barriers crimped into profile dovetails (orange colored in CAD).",
            "shots": [2, 3, 4, 7, 8, 9, 14, 18, 19, 22, 26, 27]
        },
        {
            "name": "Stainless Steel Roller Track 20068",
            "note": "Part No. 20068 (ریل زیر چرخ بلبرینگ 20068), heavy-duty runner rail fitted into frame sill channel.",
            "shots": [10, 11, 17, 18, 23, 26]
        },
        {
            "name": "Die-Cast Mechanical Corner Cleats (Fixers)",
            "note": "Part No. 20021 / 21689, corner alignment keys inserted into extrusion cavities for rigid 45° miter joint.",
            "shots": [7, 8, 14, 15]
        },
        {
            "name": "Meeting Stile Interlock 3-Sash End Cap 10444",
            "note": "Part No. 10444 (درپوش سه لنگه وسط بازشو 10444), sealing cap for labyrinth interlock stiles.",
            "shots": [16, 22]
        },
        {
            "name": "EPDM Sealing Gaskets",
            "note": "Perimeter frame seals, glazing wedge gaskets, and interlock weatherstrips.",
            "shots": [7, 8, 15, 16, 18, 22]
        },
        {
            "name": "Double Glazed Insulated Glass Unit (IGU)",
            "note": "Double glazing with green solar tint and AKPA protective film in 28–52 mm glazing pocket.",
            "shots": [2, 15, 16, 18, 26, 27]
        },
        {
            "name": "Heavy-Duty Lift-and-Slide Roller Carriage",
            "note": "Tandem roller bogies with precision bearings running on stainless rail 20068.",
            "shots": [18]
        },
        {
            "name": "AKPAi ALUMINIUM Corporate Logo",
            "note": "Official corporate trademark with red monogram and bold logotype.",
            "shots": [1, 2, 7, 8, 10, 12, 14, 15, 16, 18, 20, 22, 26, 27, 28]
        }
    ]
}

# Top level aspects
data["aspects"] = {
    "camera": {
        "setups": "Virtual 3D camera orbits, macro panning along profile axes, smooth perspective zooms, and orthographic architectural viewports.",
        "gear_guess": "3D CAD modeling & animation software (SolidWorks / Autodesk Inventor / 3ds Max / Blender) rendered in high resolution."
    },
    "lighting": {
        "lighting_overall": "High-key industrial studio lighting, pure white background cyclorama, soft directional ground contact shadow, crisp reflections on anodized aluminum and glass."
    },
    "grade": {
        "grade_overall": "Neutral technical palette, olive-green anodized aluminum (#4a5340), vibrant orange thermal break (#f58220), silver stainless steel track (#e0e0e0), and soft green tinted glass."
    },
    "editing": {
        "editing": "Analytical instructional pacing: establishing overview -> extrusion cross-section -> frame miter fabrication -> track insertion -> sash assembly -> glazing -> interlocks -> kinematic operation -> orthographic architectural summary."
    },
    "format": {
        "format": "Technical 3D architectural product assembly & engineering demonstration video."
    }
}

# Update each shot
shot_data = [
    {
        "id": "shot_001",
        "probs": {"code_render": 0.9, "static_hold": 0.1},
        "src": "graphic",
        "desc": "Opening corporate title sequence on black ground displaying official AKPAi ALUMINIUM logo and bilingual title 'سیستم ترمال بریک کشویی TS 143' / 'Thermal Break Sliding door & windoow'.",
        "ev": ["Solid black background with high-contrast text and corporate vector logo", "Motion graphics title card introducing TS143 thermal break system"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPAi ALUMINIUM corporate trademark"}]
    },
    {
        "id": "shot_002",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Smooth 3D orbit around the complete TS143 double sliding window unit transitioning from 2D elevation schema to 3D perspective in high-key studio lighting.",
        "ev": ["Clean 3D CAD mesh geometry with precise bevels and anodized olive finish", "Continuous smooth camera rotation around 3D architectural assembly", "Ground contact shadow on white floor"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA logo watermark and protective glass film text"}]
    },
    {
        "id": "shot_003",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "3D camera approaches the TS143 sill extrusion cross-section on white cyclorama, establishing profile geometry.",
        "ev": ["3D CAD extruded solid geometry with distinct internal chambers", "Camera tracking along extrusion axis"],
        "assets": []
    },
    {
        "id": "shot_004",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Dynamic cut skimming across the cut face of the 143 mm frame extrusion, revealing internal web walls and thermal break grooves.",
        "ev": ["Fast perspective camera move over extruded 3D geometry"],
        "assets": []
    },
    {
        "id": "shot_005",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Rapid transition shot tracking along the exterior aluminum wall.",
        "ev": ["3D CAD camera motion along profile surface"],
        "assets": []
    },
    {
        "id": "shot_006",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Kinetic cut repositioning to the multi-chamber profile cut.",
        "ev": ["3D CAD cutaway visualization"],
        "assets": []
    },
    {
        "id": "shot_007",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Detailed 3D mechanical demonstration of the TS143 frame extrusion: showing orange PA66 GF25 polyamide thermal break bars, hollow chamber insulation blocks sliding into position, 45° miter cut, and corner joint sealant membrane.",
        "ev": ["Precise 3D CAD mechanical assembly animation", "Independent parts sliding into extrusion cavities with true geometric tolerances", "Distinct material rendering: aluminum, polyamide (orange), foam block, and red sealant"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPAi ALUMINIUM watermark"}]
    },
    {
        "id": "shot_008",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "3D orbiting inspection of the assembled 45-degree frame miter joint showing flush mechanical corner cleat crimping, continuous red sealant layer, and Persian banner 'آکپا ، مرز سکوت و صدا'.",
        "ev": ["Smooth 3D orbit around corner miter junction", "Physical depth and internal screw bosses visible", "Graphic text banner composited over 3D background"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA IRAN branding"}]
    },
    {
        "id": "shot_009",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Quick transition cut framing the bottom sill track groove.",
        "ev": ["3D camera positioning over threshold sill"],
        "assets": []
    },
    {
        "id": "shot_010",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Technical callout animation showing stainless steel roller rail insert sliding into sill channel with Persian label 'ریل زیر چرخ بلبرینگ 20068' (Roller Bearing Sub-Rail Track Part No. 20068).",
        "ev": ["3D CAD assembly: metallic stainless rail translating into extruded sill groove", "Graphic technical callout leader line with part number"],
        "assets": []
    },
    {
        "id": "shot_011",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "3D inspection pan along the completed sill assembly showing seated stainless steel rail track and drainage channels.",
        "ev": ["Smooth 3D camera pan along sill rail", "Consistent geometry and material reflections"],
        "assets": []
    },
    {
        "id": "shot_012",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Vertical 3D pan tracking up the outer frame jamb extrusion to the top corner with AKPA watermark.",
        "ev": ["3D camera translation along vertical aluminum jamb"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA watermark"}]
    },
    {
        "id": "shot_013",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Establishment transition introducing the 70 mm sliding sash fabrication phase.",
        "ev": ["3D perspective view establishing sash assembly"],
        "assets": []
    },
    {
        "id": "shot_014",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Comprehensive step-by-step 3D assembly of the TS143 sash frame (70 mm profile depth): dual polyamide thermal breaks, insertion of die-cast corner cleats into outer/inner chambers, and mechanical fastening into a rigid rectangular frame.",
        "ev": ["Multi-stage 3D CAD mechanical assembly sequence", "Separate corner cleat hardware components inserting into mitered ends", "Accurate 45-degree miter corner closure"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPAi ALUMINIUM logo"}]
    },
    {
        "id": "shot_015",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Glazing and hardware installation into sash: EPDM base gasket seating, upper guide bracket fitting, double-glazed IGU insertion (green tint with AKPA protective film), and snap-in glazing bead securing.",
        "ev": ["Sequential 3D CAD insertion of glass unit into sash glazing pocket", "Deformable EPDM gasket geometry and rigid glazing bead snap-in profile", "Accurate glass reflections and refraction"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA protective glass film branding"}]
    },
    {
        "id": "shot_016",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Integration of glazed sash into outer 143 mm frame, highlighting meeting stile end cap callout 'درپوش سه لنگه وسط بازشو 10444' and frame EPDM weatherseal 'لاستیک فریم'.",
        "ev": ["3D mechanical fitting of sash into outer frame guide tracks", "Technical callout labels with exact factory part numbers"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA branding"}]
    },
    {
        "id": "shot_017",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Quick framing cut focusing on sill track and roller engagement point.",
        "ev": ["3D CAD camera move to bottom roller track"],
        "assets": []
    },
    {
        "id": "shot_018",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Kinematic mechanism demonstration: transparent ghosted x-ray view revealing internal heavy-duty roller bogie carriage running on stainless rail 20068, smooth sliding kinematics, and top guide tracking with 'DIRECTED BY AKPA iran' credits.",
        "ev": ["3D CAD ghosted transparent x-ray shader revealing internal roller bogie assembly", "Smooth sliding motion along the rail complying with physical kinematics", "Top guide block tracking in upper channel"],
        "assets": []
    },
    {
        "id": "shot_019",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Macro 3D tracking shot skimming along the top frame profile with orange thermal break line.",
        "ev": ["Close-up 3D camera pan along extrusion face"],
        "assets": []
    },
    {
        "id": "shot_020",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Dynamic panning shot along the anodized profile surface with credit overlay.",
        "ev": ["3D CAD camera motion with motion blur"],
        "assets": []
    },
    {
        "id": "shot_021",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Fast tracking cut over the meeting stile interlock section.",
        "ev": ["3D CAD camera trajectory"],
        "assets": []
    },
    {
        "id": "shot_022",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Technical top-down 3D inspection of the central meeting stile labyrinth interlock joint, showing asymmetric male/female interlocking profiles, dual polyamide thermal barriers, EPDM weatherseal fins, and fastening screws.",
        "ev": ["Detailed overhead cross-section CAD view of interlocking stiles", "Accurate labyrinth weatherstripping geometry and polyamide alignment", "Screw bosses and fastener positions clearly visible"],
        "assets": []
    },
    {
        "id": "shot_023",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "High-speed sweep shot along the stainless steel runner rail with dynamic motion blur.",
        "ev": ["Fast linear 3D camera move creating directional motion blur along the metal rail"],
        "assets": []
    },
    {
        "id": "shot_024",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Kinetic sweep transition tracking the vertical frame extrusion.",
        "ev": ["3D CAD camera movement"],
        "assets": []
    },
    {
        "id": "shot_025",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Transition camera repositioning toward wide perspective.",
        "ev": ["3D perspective camera interpolation"],
        "assets": []
    },
    {
        "id": "shot_026",
        "probs": {"cg_3d": 1.0},
        "src": "graphic",
        "desc": "Grand 3D showcase orbit around the complete, fully assembled and operating TS143 double sliding window unit in high-key studio cyclorama.",
        "ev": ["Complete 3D architectural window model operating smoothly", "High-key studio cyclorama with soft ground shadow", "Reflective glass and anodized aluminum shaders"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA watermark"}]
    },
    {
        "id": "shot_027",
        "probs": {"cg_3d": 0.8, "code_render": 0.2},
        "src": "graphic",
        "desc": "Technical architectural orthographic specification sheet displaying closed front elevation, side cross-section showing 143 mm frame depth and central thermal break, open front elevation, isometric 3D view, and factory phone 'شماره تماس: 3103-041'.",
        "ev": ["Architectural CAD multi-view orthographic drawing sheet", "Dimensional callouts, profile section views, and factory contact telephone number"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPA branding"}]
    },
    {
        "id": "shot_028",
        "probs": {"static_hold": 0.9, "code_render": 0.1},
        "src": "graphic",
        "desc": "Official corporate closing slate holding the AKPAi ALUMINIUM trademark logo on solid black ground.",
        "ev": ["Static high-resolution graphic slate with official corporate branding on black"],
        "assets": [{"kind": "logo", "is_real_material": True, "description": "AKPAi ALUMINIUM corporate trademark"}]
    }
]

for s_entry in data["shots"]:
    sid = s_entry["id"]
    match = next((item for item in shot_data if item["id"] == sid), None)
    if match:
        for k in s_entry["label_probs"]:
            s_entry["label_probs"][k] = match["probs"].get(k, 0.0)
        s_entry["image_source"] = match["src"]
        s_entry["description"] = match["desc"]
        s_entry["evidence"] = match["ev"]
        s_entry["embedded_assets"] = match["assets"]
        # Prompts for 3D/replication
        s_entry["replication"] = {
            "image_prompt": f"3D CAD technical architectural rendering of TS143 aluminium sliding window system, {match['desc']}, high-key studio lighting, pure white background, photorealistic industrial finish",
            "video_prompt": f"3D CAD technical animation of TS143 aluminium sliding window, {match['desc']}, smooth camera move, photorealistic CAD materials",
            "video_prompt_en": f"3D CAD technical animation of TS143 aluminium sliding window, {match['desc']}, smooth camera move, photorealistic CAD materials"
        }
        s_entry["aspects"] = {
            "framing": {"shot_size": "medium close-up", "camera_angle": "eye-level", "composition": "centered"},
            "camera": {"camera_support": "virtual 3D camera", "lens": "telephoto / orthographic CAD", "speed": "normal"},
            "lighting": {
                "location": "virtual studio",
                "key_light": "overhead high-key diffuse",
                "light_quality": "soft light",
                "fill_light": "omnidirectional white bounce",
                "rim_light": "soft edge sheen",
                "catchlight": "n/a",
                "practicals": "none",
                "color_temp": "neutral cool daylight",
                "lighting_setup": "High-key CAD product studio setup"
            },
            "grade": {"color_grade": "clean technical industrial"}
        }

# Stickers: these are 3D parts and text callouts, not post-production 2D sticker memes
for st in data["packaging"]["stickers"]:
    st["is_overlay"] = False
    st["what"] = "3D CAD mechanical component or assembly highlight"

with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("Updated review_answers.json successfully for all 28 shots!")
