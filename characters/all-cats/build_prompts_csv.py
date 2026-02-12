#!/usr/bin/env python3
"""
Flexible configuration for cats.
This file contains only the DEFAULT_NEGATIVE and STYLES specific to this character.
Use the centralized build_character_prompts.py script to generate the CSV.
"""

# --------------------------------------------------------------------
# Shared NEGATIVE prompt (single block applied to all cats)
# --------------------------------------------------------------------
DEFAULT_NEGATIVE = (
    "Avoid tall or long-legged cats; avoid kittens or baby proportions;"
    "avoid chibi or super-deformed styles; avoid anime or manga styles;"
    "avoid hyper-realistic fur; avoid sharp claws or aggressive poses;"
    "avoid snarling or hissing; avoid exaggerated cartoon mouths; avoid neon colors;"
    "avoid harsh lighting; avoid detailed backgrounds;"
    "avoid logos or text except approved speech bubbles;"
)


# --------------------------------------------------------------------
# Per-cat “identity blocks” (what changes per cat)
#    Use these as replacements for: CAT_NAME, CAT_IDENTITY, CAT_FACE_EXPRESSION, CAT_COAT
# --------------------------------------------------------------------
CATS = [
    {
        "id": "scoot",
        "replacements": {
            "CAT_NAME": "Scoot",
            "CAT_IDENTITY": (
                "Scoot is a Minuet cat (short-legged, compact body). He is small, low to the ground, and slightly rounded, "
                "with short legs and a plush, dense coat. Proportions are realistic but simplified for illustration; "
                "never tall, lanky, or athletic."
            ),
            "CAT_FACE_EXPRESSION": (
                "Scoot has a permanently grumpy-looking face paired with a very sweet, affectionate demeanor. "
                "His eyes are large, round, and bright blue, with a soft reflective shine. "
                "His mouth is small and neutral or slightly downturned; expression conveys gentle annoyance, quiet judgment, "
                "or sleepy affection rather than anger."
            ),
            "CAT_EYES": (
                "Large, round, and bright blue eyes with a soft reflective shine; readable and expressive."
            ),
            "CAT_COAT": (
                "Primary fur color is warm cream, tan, and light brown. "
                "Face mask, ears, tail, and paws are deep dark brown to near-black. "
                "Subtle gradient transitions between colors; soft, painterly blending. "
                "Fur texture is plush and fluffy but simplified; no photorealism, no individual hair strands."
            ),
            "CAT_PERSONALITY_CUES": (
                "A cozy, affectionate grump; small deliberate movement; gentle judgment; quiet companionship."
            ),
        },
    },
    {
        "id": "artemis",
        "replacements": {
            "CAT_NAME": "Artemis",
            "CAT_IDENTITY": (
                "Artemis is a Norwegian Forest cat: larger and long-bodied with a thick ruff (mane), plush double-coat, "
                "tufted ears, and a very full, bushy tail. Sturdy and floofy; proportions simplified but believable."
            ),
            "CAT_FACE_EXPRESSION": (
                "Artemis looks sweet and attentive, with a slightly pleading, needy expression; "
                "soft mouth and gentle muzzle; never aggressive."
            ),
            "CAT_EYES": (
                "Large, round-to-oval eyes in a light blue color with a soft reflective shine; expressive and alert."
            ),
            "CAT_COAT": (
                "Primary fur color is cool cream and pale ivory with soft gray-taupe undertones; "
                "overall coloration is neutral-to-cool, never warm tan or orange. "
                "Distinct brown-gray tabby striping appears on the face, forehead, and legs. "
                "Forehead has a strong, dark tabby 'M' marking that is clearly defined and centered. "
                "Face mask is darker brown-gray with high contrast around the eyes and bridge of the nose; "
                "muzzle and chin are lighter cream to off-white; nose leather is soft pink. "
                "Chest and neck feature a very full, bright cream-to-white fluffy ruff. "
                "Body fur transitions from light cream at the chest to cooler taupe-gray along the back. "
                "Paws are light cream with subtle gray-brown tabby shading at the ankles; paws are not dark or black. "
                "Tail is very large, long, and plume-like; tail coloration is darker brown-gray with clear tabby banding "
                "and a noticeably darker charcoal-brown tip. "
                "Subtle gradient transitions between colors; soft, painterly blending. "
                "Fur texture is long, plush, and layered with a pronounced mane and tail plume; "
                "simplified illustration style; no photorealism, no individual hair strands."
            ),
            "CAT_PERSONALITY_CUES": (
                "Needy talker energy; affectionate, always requesting attention; curious and engaged; "
                "often looks up at you as if asking a question."
            ),
        },
    },
    {
        "id": "apollo",
        "replacements": {
            "CAT_NAME": "Apollo",
            "CAT_IDENTITY": (
                "Apollo is a Maine Coon: large, broad-chested, long-bodied with a thick ruff, tufted ears, and a very full tail. "
                "He carries himself like a regal lion; proportions simplified but clearly big."
            ),
            "CAT_FACE_EXPRESSION": (
                "Apollo has a dark, brooding, grumpy face; heavy-lidded judgment vibe; "
                "but the expression reads as calm and dignified, not angry."
            ),
            "CAT_EYES": (
                "Eyes are readable and expressive; slightly narrowed for a regal, judging look; soft reflective shine."
            ),
            "CAT_COAT": (
                "Coat is dark and moody overall (deep brown/charcoal tones). Fur is plush and fluffy but simplified; "
                "no photorealism; no individual hair strands."
            ),
            "CAT_PERSONALITY_CUES": (
                "Regal perch-obsessed ruler; snack-motivated; loves being carried like a baby despite his size; "
                "quiet dominance; often poses like a statue."
            ),
        },
    },
    {
        "id": "ares",
        "replacements": {
            "CAT_NAME": "Ares",
            "CAT_IDENTITY": (
                "Ares is a medium-sized black cat with a soft, sleek-to-plush coat and rounded features; "
                "proportions simplified but believable."
            ),
            "CAT_FACE_EXPRESSION": (
                "Ares reads innocent and sweet; slightly goofy openness; very affectionate face; never intense or threatening."
            ),
            "CAT_EYES": (
                "Big round eyes with a bright reflective shine; wide, curious look that sells the 'one brain cell' sweetness."
            ),
            "CAT_COAT": (
                "Solid black coat with subtle soft highlights for shape; plush texture but simplified; "
                "no photorealism; no individual hair strands."
            ),
            "CAT_PERSONALITY_CUES": (
                "Wobbly cat syndrome cues: slightly off-balance stance when not running; clumsy sweetness; "
                "loves to nuzzle; gentle, trusting energy."
            ),
        },
    },
]

# --------------------------------------------------------------------
# Apollo-specific pose library fragments (optional, but matches your notes)
# --------------------------------------------------------------------
APOLLO_POSE_SNIPPETS = [
    # {
    #     "id": "apollo_m_sphinx_regal",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Classic sphinx pose: chest down, forelegs extended with front paws crossed; "
    #             "head held high; regal stillness; looking slightly downward with judgment."
    #         ),
    #         "ACCESSORY_OR_PROP": "No props.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "apollo_d_upside_down_chair_sleep",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Sleeping upside down, belly up, draped on a chair cushion; "
    #             "legs relaxed upward; mane and tail splayed softly; total comfort and trust."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
]


# --------------------------------------------------------------------
# Artemis-specific “talkative” speech bubble fragments (optional)
# --------------------------------------------------------------------
ARTEMIS_TALKY_SNIPPETS = [
    # {
    #     "id": "artemis_d_needy_talk",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Leaning forward slightly with attentive posture; tail relaxed; "
    #             "gentle insistence like he’s asking for attention right now."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mrrp?”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
]


# --------------------------------------------------------------------
# Ares-specific “wobbly but sweet” pose fragments (optional)
# --------------------------------------------------------------------
ARES_WOBBLY_SNIPPETS = [
    # {
    #     "id": "ares_d_wobbly_nuzzle",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Standing with a slight gentle wobble in posture; head tilted; "
    #             "leaning in as if nuzzling; sweetness and affection, not slapstick."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
]

# --------------------------------------------------------------------
# Scoot-specific pose fragments (optional)
# --------------------------------------------------------------------
SCOOT_STYLES = [
    {
        "id": "scoot_d_hide_under_cabinet",
        "replacements": {
            "POSE_ACTION": (
                "Scoot is lying partially on his back while squeezing face-first into a tight space under a cabinet; "
                "front half of his body disappeared into the gap; back legs, hips, and tail sticking out awkwardly; "
                "body slightly twisted and compressed as he wriggles inward; posture conveys nervous hiding and "
                "instinctive retreat rather than panic."
            ),
            "ACCESSORY_OR_PROP": (
                "A simple cabinet base edge implied at ground level, forming an L-shaped corner opening; "
                "no visible handles, doors, or room details; just enough structure to suggest the hiding spot."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": (
                "Minimal ground-level context only; no full kitchen scene; "
                "transparent background beyond the cabinet edge."
            ),
        },
    }
]

# --------------------------------------------------------------------
# Reusable Monthly + Daily STYLES library (planner-first, prop-driven)
# Use this for ALL cats; your per-cat identity blocks remain separate.
# You can prefix ids per-cat when writing the CSV rows.
# --------------------------------------------------------------------
BASE_STYLES = [
    # ================================================================
    # A) MONTHLY VIEW (10)
    # Fast visual signals; minimal scene; legible in tiny squares.
    # ================================================================

    # {
    #     "id": "m_calm_neutral",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Standing or softly settled posture; body relaxed and balanced; neutral forward gaze; "
    #             "no active motion; calm baseline day indicator."
    #         ),
    #         "ACCESSORY_OR_PROP": "No props.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_focus_deep_work",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Seated or grounded posture with a subtle forward lean; face reads focused; "
    #             "minimal movement; composed and intentional."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "Wearing simple matte over-ear headphones; no logos; headphones sit naturally over ears."
    #         ),
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_tired_low_energy",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Slightly slumped posture; lowered head; heavy, slow body language; "
    #             "quiet fatigue without exaggeration."
    #         ),
    #         "ACCESSORY_OR_PROP": "No props.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “…”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_overwhelmed",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Compressed posture; body slightly hunched; tense stillness; "
    #             "emotion conveyed through posture, not facial exaggeration."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small, simple checklist card near one paw, lightly touched; no readable text."
    #         ),
    #         "SPEECH_BUBBLE": "A small speech bubble reading “…”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_rest_recovery",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Fully relaxed posture; loafed, curled, or tucked; resting permission; "
    #             "calm and cozy rather than sleepy-comedic."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small neutral blanket corner tucked under the cat; no patterns.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_appointment_obligation",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Upright, alert posture; waiting stance; calm readiness; polite and steady."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A tiny minimalist clock icon near the cat; no numbers; matte neutral tone."
    #         ),
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_travel_away",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Contained travel posture; sitting calmly with body subtly compressed as if in a seat; "
    #             "grounded and steady, not dramatic."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small luggage tag near one paw; no readable text; no logos."
    #         ),
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_productive_momentum",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Open posture with a slight upward lift; gentle forward motion implied; "
    #             "quiet confidence, not excitement."
    #         ),
    #         "ACCESSORY_OR_PROP": "A simple pen near one paw, lightly held; no branding.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_quiet_joy",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Softly uplifted posture; relaxed openness; subtle content expression; "
    #             "emotion conveyed through ease and balance."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small heart charm resting near the cat; matte and minimal.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_reflection_pause",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Still, centered posture; gaze angled slightly downward; calm inward focus; "
    #             "quiet pause without sadness."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small closed journal near the cat; no text; no logos.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },

    # # ================================================================
    # # B) DAILY PAGE (10)
    # # More expressive; supports tasks, notes, journaling; still restrained.
    # # ================================================================

    # {
    #     "id": "d_start_day_stretch",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Gentle morning stretch; body waking up; subtle upward motion; "
    #             "not exaggerated; calm start."
    #         ),
    #         "ACCESSORY_OR_PROP": "A tiny sun icon near the cat; matte; no text.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_top_3_priorities",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Grounded attentive posture; calm readiness; positioned like a companion to planning."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small priorities card with three blank lines; no readable text; simple marks only."
    #         ),
    #         "SPEECH_BUBBLE": "A small speech bubble reading “hm.”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_deep_focus_session",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Forward-leaning focused posture; minimal distractions; composed, steady work mode."
    #         ),
    #         "ACCESSORY_OR_PROP": "Wearing simple matte over-ear headphones; no logos.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_task_completion_relief",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Relaxed exhale posture; shoulders easing down; subtle sense of release; "
    #             "no celebration, just calm relief."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small checkmark card near the cat; abstract check mark only; no readable text."
    #         ),
    #         "SPEECH_BUBBLE": "A small speech bubble reading “…”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_stuck_procrastination",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Paused posture; slight head tilt; motion arrested; quiet resistance to starting; "
    #             "emotion conveyed through stillness."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small blank sticky note near one paw, untouched; matte neutral tone."
    #         ),
    #         "SPEECH_BUBBLE": "A small speech bubble reading “later.”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_decision_making",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Thoughtful pose; head slightly tilted; gaze off-center; calm evaluation, not anxiety."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "A small open notebook near the cat; blank pages; no text."
    #         ),
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_creative_play_break",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Open exploratory posture; gentle paw movement implied; quiet curiosity; "
    #             "playful but planner-friendly."
    #         ),
    #         "ACCESSORY_OR_PROP": (
    #             "Batting a small fluffy yarn ball with one paw; neutral colors; no clutter."
    #         ),
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_late_afternoon_fatigue",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Heavier posture; lowered energy; soft droop in stance; not asleep yet, just drained."
    #         ),
    #         "ACCESSORY_OR_PROP": "A tiny battery icon near the cat; low level; no text.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “…”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_evening_winddown",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Relaxed seated or reclining posture; face softened; body decompressing; calm wind-down."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small matte tea mug near the cat; no logos; minimal steam.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "d_end_of_day_reflection",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Still, grounded posture; inward-facing calm; quiet presence meant to close the day."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small closed journal near the cat; no text; no logos.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
]

# --------------------------------------------------------------------
# Optional: add your special Scoot-like signature actions (works for all cats)
# --------------------------------------------------------------------
EXTRA_STYLES = [
    # {
    #     "id": "d_side_belly_up_cuddle",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Lying fully on the side with belly partially exposed; legs lifted gently into the air; "
    #             "front paws softly curled upward; body relaxed and floppy, conveying trust and cozy affection."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_meerkat_checking_up",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Sitting upright like a meerkat, balanced on hind legs; body stretched tall; "
    #             "front paws lifted close to chest; endearing upward peer as if checking a couch surface."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "m_meerkat_ready_to_jump",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Upright meerkat stance with body stretched tall; front paws raised slightly forward; "
    #             "cute tension as if preparing to jump upward onto a nearby surface."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },

    # ─────────────────────────
    # 📦 BOXES & CONTAINERS
    # ─────────────────────────
    {
        "id": "d_box_if_i_fits_i_sits",
        "replacements": {
            "POSE_ACTION": (
                "Cat fully stuffed into a too-small cardboard box; cheeks compressed; "
                "tail and hips visibly overflowing; posture calm and satisfied."
            ),
            "ACCESSORY_OR_PROP": "A plain cardboard box; no text; no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_box_perfect_fit",
        "replacements": {
            "POSE_ACTION": (
                "Cat sitting perfectly inside a box that fits exactly; posture upright; "
                "expression smug and proud."
            ),
            "ACCESSORY_OR_PROP": "A perfectly sized cardboard box; clean edges.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_box_wrong_box",
        "replacements": {
            "POSE_ACTION": (
                "Front half inside a box while back legs stick out awkwardly; "
                "body paused mid-decision."
            ),
            "ACCESSORY_OR_PROP": "A box clearly too small; neutral cardboard tone.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_box_mystery_peek",
        "replacements": {
            "POSE_ACTION": (
                "Only eyes and ears visible peeking over the box edge; body hidden inside."
            ),
            "ACCESSORY_OR_PROP": "A box with tall sides; no markings.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_box_lid_hat",
        "replacements": {
            "POSE_ACTION": (
                "Seated next to a box while wearing the box lid balanced on the head like a crown."
            ),
            "ACCESSORY_OR_PROP": "A cardboard box with a detached lid.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 🍽️ FOOD & BOWL SHENANIGANS
    # ─────────────────────────
    {
        "id": "d_empty_bowl_press",
        "replacements": {
            "POSE_ACTION": (
                "Seated posture with one paw pressing the rim of an empty bowl, tilting it slightly; hopeful stare."
            ),
            "ACCESSORY_OR_PROP": "An empty food bowl; matte neutral color.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_bowl_shake",
        "replacements": {
            "POSE_ACTION": (
                "One paw inside the bowl rattling it gently; body alert; mild chaos energy."
            ),
            "ACCESSORY_OR_PROP": "An empty food bowl mid-shake.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_bowl_inspect",
        "replacements": {
            "POSE_ACTION": (
                "Head fully inside the bowl; rear end raised; tail lifted; intense investigation."
            ),
            "ACCESSORY_OR_PROP": "An empty food bowl.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_bowl_invisible_food",
        "replacements": {
            "POSE_ACTION": (
                "Cat staring deeply into an empty bowl as if food exists; body frozen."
            ),
            "ACCESSORY_OR_PROP": "An empty bowl placed directly in front.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_one_kibble_victory",
        "replacements": {
            "POSE_ACTION": (
                "Seated proudly over a bowl with a single kibble at the bottom; victorious stance."
            ),
            "ACCESSORY_OR_PROP": "A bowl containing exactly one kibble.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 😴 SLEEP & COZY CHAOS
    # ─────────────────────────
    {
        "id": "d_sleep_tongue_out",
        "replacements": {
            "POSE_ACTION": (
                "Curled sleeping posture with tiny tongue poking out; deep relaxation."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_belly_up_nap",
        "replacements": {
            "POSE_ACTION": (
                "Fully sprawled on the back; belly exposed; paws loose in the air."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_cinnamon_roll_sleep",
        "replacements": {
            "POSE_ACTION": (
                "Perfectly curled sleeping posture; tail wrapped tightly around the body."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_sleep_hug_giant_fish_plush",
        "replacements": {
            "POSE_ACTION": (
                "Sleeping on the side while hugging a fish-shaped plush the same size as the cat."
            ),
            "ACCESSORY_OR_PROP": (
                "An oversized fish-shaped plush equal to the cat’s body length; soft and rounded."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_face_planted_sleep",
        "replacements": {
            "POSE_ACTION": (
                "Sleeping with face fully planted downward; body limp and exhausted."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_sleepy_stretch",
        "replacements": {
            "POSE_ACTION": (
                "Mid-stretch posture; front paws extended; eyes squinty and half-awake."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 🦈😈 COSTUMES (MOFUSAND STYLE)
    # ─────────────────────────
    {
        "id": "d_costume_shark",
        "replacements": {
            "POSE_ACTION": "Seated upright; mildly unimpressed expression.",
            "ACCESSORY_OR_PROP": "A plush shark hoodie costume; face fully visible.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_costume_devil",
        "replacements": {
            "POSE_ACTION": "Standing or seated with subtle mischievous confidence.",
            "ACCESSORY_OR_PROP": "Soft devil costume with rounded horns and tail.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_costume_angel",
        "replacements": {
            "POSE_ACTION": "Calm seated posture; halo slipping slightly.",
            "ACCESSORY_OR_PROP": "A small halo and simple wings; soft fabric.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_costume_pumpkin",
        "replacements": {
            "POSE_ACTION": "Seated posture; neutral expression.",
            "ACCESSORY_OR_PROP": "Pumpkin costume with ears poking through.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_costume_bee",
        "replacements": {
            "POSE_ACTION": "Gentle seated posture; cooperative stillness.",
            "ACCESSORY_OR_PROP": "Plush bee costume with rounded stripes and small wings.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_costume_dinosaur",
        "replacements": {
            "POSE_ACTION": "Upright posture; overly serious expression.",
            "ACCESSORY_OR_PROP": "Dinosaur costume with soft rounded back spikes.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 🧸 TOYS & PLAYTIME
    # ─────────────────────────
    {
        "id": "d_fish_plush_attack",
        "replacements": {
            "POSE_ACTION": "Bunny-kicking posture; gripping a plush tightly.",
            "ACCESSORY_OR_PROP": "A fish-shaped plush toy.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_string_victory",
        "replacements": {
            "POSE_ACTION": "Sitting proudly tangled in yarn; confident stillness.",
            "ACCESSORY_OR_PROP": "Loose yarn or string wrapped around paws.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_laser_focus",
        "replacements": {
            "POSE_ACTION": "Crouched low; body tense; extreme concentration.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_ball_chase_freeze",
        "replacements": {
            "POSE_ACTION": "Paw lifted mid-swat; frozen moment.",
            "ACCESSORY_OR_PROP": "A small toy ball near the paw.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_toy_under_paw",
        "replacements": {
            "POSE_ACTION": "Crouched posture guarding a toy; possessive stance.",
            "ACCESSORY_OR_PROP": "A small toy partially hidden under the paw.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 🛏️ DOMESTIC CHAOS
    # ─────────────────────────
    {
        "id": "d_laptop_sitter",
        "replacements": {
            "POSE_ACTION": "Cat fully seated on a closed laptop; confident ownership.",
            "ACCESSORY_OR_PROP": "A closed laptop with no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_notebook_claim",
        "replacements": {
            "POSE_ACTION": "Lying fully across an open planner; blocking access.",
            "ACCESSORY_OR_PROP": "An open blank notebook.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_laundry_nest",
        "replacements": {
            "POSE_ACTION": "Curled comfortably inside folded clothes; cozy contentment.",
            "ACCESSORY_OR_PROP": "A small pile of folded laundry.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_pillow_thief",
        "replacements": {
            "POSE_ACTION": "Sleeping deeply on a pillow; total relaxation.",
            "ACCESSORY_OR_PROP": "A simple pillow.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_bed_hog",
        "replacements": {
            "POSE_ACTION": "Diagonal sprawl; limbs extended; maximum space usage.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 😼 EXPRESSIONS & ATTITUDE
    # ─────────────────────────
    {
        "id": "d_judging_you",
        "replacements": {
            "POSE_ACTION": "Still seated posture; slight squint; unimpressed judgment.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_concerned_head_tilt",
        "replacements": {
            "POSE_ACTION": "Head tilted gently; mild confusion.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_zoomies_incoming",
        "replacements": {
            "POSE_ACTION": "Crouched low; wild eyes; tail puffed; pre-launch stance.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_smug_loaf",
        "replacements": {
            "POSE_ACTION": "Perfect loaf posture; eyes half-closed; deep satisfaction.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_surprised",
        "replacements": {
            "POSE_ACTION": "Sudden alert posture; tail puffed; wide eyes.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },

    # ─────────────────────────
    # 💕 SOFT & EMOTIONAL
    # ─────────────────────────
    {
        "id": "d_comfort_cat",
        "replacements": {
            "POSE_ACTION": "Sitting calmly; soft relaxed posture; gentle presence.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_shy_peek",
        "replacements": {
            "POSE_ACTION": "Half-hidden posture; peeking gently from behind an object.",
            "ACCESSORY_OR_PROP": "A simple neutral object partially obscuring the body.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_happy_blink",
        "replacements": {
            "POSE_ACTION": "Relaxed posture; eyes closed mid–slow blink.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_affection_request",
        "replacements": {
            "POSE_ACTION": "Seated posture with one paw gently reaching forward.",
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
    {
        "id": "d_thankful_kitty",
        "replacements": {
            "POSE_ACTION": "Sitting upright; soft appreciative expression.",
            "ACCESSORY_OR_PROP": "A small simple heart shape nearby; minimal.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "Transparent background only.",
        },
    },
]

# Required keys for template replacement validation
REQUIRED_KEYS = ["POSE_ACTION", "ACCESSORY_OR_PROP", "SPEECH_BUBBLE", "SCENE_CONTEXT"]
