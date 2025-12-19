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
    {
        "id": "apollo_m_sphinx_regal",
        "replacements": {
            "POSE_ACTION": (
                "Classic sphinx pose: chest down, forelegs extended with front paws crossed; "
                "head held high; regal stillness; looking slightly downward with judgment."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "apollo_d_upside_down_chair_sleep",
        "replacements": {
            "POSE_ACTION": (
                "Sleeping upside down, belly up, draped on a chair cushion; "
                "legs relaxed upward; mane and tail splayed softly; total comfort and trust."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
]


# --------------------------------------------------------------------
# Artemis-specific “talkative” speech bubble fragments (optional)
# --------------------------------------------------------------------
ARTEMIS_TALKY_SNIPPETS = [
    {
        "id": "artemis_d_needy_talk",
        "replacements": {
            "POSE_ACTION": (
                "Leaning forward slightly with attentive posture; tail relaxed; "
                "gentle insistence like he’s asking for attention right now."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mrrp?”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
]


# --------------------------------------------------------------------
# Ares-specific “wobbly but sweet” pose fragments (optional)
# --------------------------------------------------------------------
ARES_WOBBLY_SNIPPETS = [
    {
        "id": "ares_d_wobbly_nuzzle",
        "replacements": {
            "POSE_ACTION": (
                "Standing with a slight gentle wobble in posture; head tilted; "
                "leaning in as if nuzzling; sweetness and affection, not slapstick."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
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

    {
        "id": "m_calm_neutral",
        "replacements": {
            "POSE_ACTION": (
                "Standing or softly settled posture; body relaxed and balanced; neutral forward gaze; "
                "no active motion; calm baseline day indicator."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_focus_deep_work",
        "replacements": {
            "POSE_ACTION": (
                "Seated or grounded posture with a subtle forward lean; face reads focused; "
                "minimal movement; composed and intentional."
            ),
            "ACCESSORY_OR_PROP": (
                "Wearing simple matte over-ear headphones; no logos; headphones sit naturally over ears."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_tired_low_energy",
        "replacements": {
            "POSE_ACTION": (
                "Slightly slumped posture; lowered head; heavy, slow body language; "
                "quiet fatigue without exaggeration."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_overwhelmed",
        "replacements": {
            "POSE_ACTION": (
                "Compressed posture; body slightly hunched; tense stillness; "
                "emotion conveyed through posture, not facial exaggeration."
            ),
            "ACCESSORY_OR_PROP": (
                "A small, simple checklist card near one paw, lightly touched; no readable text."
            ),
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_rest_recovery",
        "replacements": {
            "POSE_ACTION": (
                "Fully relaxed posture; loafed, curled, or tucked; resting permission; "
                "calm and cozy rather than sleepy-comedic."
            ),
            "ACCESSORY_OR_PROP": "A small neutral blanket corner tucked under the cat; no patterns.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_appointment_obligation",
        "replacements": {
            "POSE_ACTION": (
                "Upright, alert posture; waiting stance; calm readiness; polite and steady."
            ),
            "ACCESSORY_OR_PROP": (
                "A tiny minimalist clock icon near the cat; no numbers; matte neutral tone."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_travel_away",
        "replacements": {
            "POSE_ACTION": (
                "Contained travel posture; sitting calmly with body subtly compressed as if in a seat; "
                "grounded and steady, not dramatic."
            ),
            "ACCESSORY_OR_PROP": (
                "A small luggage tag near one paw; no readable text; no logos."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_productive_momentum",
        "replacements": {
            "POSE_ACTION": (
                "Open posture with a slight upward lift; gentle forward motion implied; "
                "quiet confidence, not excitement."
            ),
            "ACCESSORY_OR_PROP": "A simple pen near one paw, lightly held; no branding.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_quiet_joy",
        "replacements": {
            "POSE_ACTION": (
                "Softly uplifted posture; relaxed openness; subtle content expression; "
                "emotion conveyed through ease and balance."
            ),
            "ACCESSORY_OR_PROP": "A small heart charm resting near the cat; matte and minimal.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_reflection_pause",
        "replacements": {
            "POSE_ACTION": (
                "Still, centered posture; gaze angled slightly downward; calm inward focus; "
                "quiet pause without sadness."
            ),
            "ACCESSORY_OR_PROP": "A small closed journal near the cat; no text; no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },

    # ================================================================
    # B) DAILY PAGE (10)
    # More expressive; supports tasks, notes, journaling; still restrained.
    # ================================================================

    {
        "id": "d_start_day_stretch",
        "replacements": {
            "POSE_ACTION": (
                "Gentle morning stretch; body waking up; subtle upward motion; "
                "not exaggerated; calm start."
            ),
            "ACCESSORY_OR_PROP": "A tiny sun icon near the cat; matte; no text.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_top_3_priorities",
        "replacements": {
            "POSE_ACTION": (
                "Grounded attentive posture; calm readiness; positioned like a companion to planning."
            ),
            "ACCESSORY_OR_PROP": (
                "A small priorities card with three blank lines; no readable text; simple marks only."
            ),
            "SPEECH_BUBBLE": "A small speech bubble reading “hm.”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_deep_focus_session",
        "replacements": {
            "POSE_ACTION": (
                "Forward-leaning focused posture; minimal distractions; composed, steady work mode."
            ),
            "ACCESSORY_OR_PROP": "Wearing simple matte over-ear headphones; no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_task_completion_relief",
        "replacements": {
            "POSE_ACTION": (
                "Relaxed exhale posture; shoulders easing down; subtle sense of release; "
                "no celebration, just calm relief."
            ),
            "ACCESSORY_OR_PROP": (
                "A small checkmark card near the cat; abstract check mark only; no readable text."
            ),
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_stuck_procrastination",
        "replacements": {
            "POSE_ACTION": (
                "Paused posture; slight head tilt; motion arrested; quiet resistance to starting; "
                "emotion conveyed through stillness."
            ),
            "ACCESSORY_OR_PROP": (
                "A small blank sticky note near one paw, untouched; matte neutral tone."
            ),
            "SPEECH_BUBBLE": "A small speech bubble reading “later.”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_decision_making",
        "replacements": {
            "POSE_ACTION": (
                "Thoughtful pose; head slightly tilted; gaze off-center; calm evaluation, not anxiety."
            ),
            "ACCESSORY_OR_PROP": (
                "A small open notebook near the cat; blank pages; no text."
            ),
            "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_creative_play_break",
        "replacements": {
            "POSE_ACTION": (
                "Open exploratory posture; gentle paw movement implied; quiet curiosity; "
                "playful but planner-friendly."
            ),
            "ACCESSORY_OR_PROP": (
                "Batting a small fluffy yarn ball with one paw; neutral colors; no clutter."
            ),
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_late_afternoon_fatigue",
        "replacements": {
            "POSE_ACTION": (
                "Heavier posture; lowered energy; soft droop in stance; not asleep yet, just drained."
            ),
            "ACCESSORY_OR_PROP": "A tiny battery icon near the cat; low level; no text.",
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_evening_winddown",
        "replacements": {
            "POSE_ACTION": (
                "Relaxed seated or reclining posture; face softened; body decompressing; calm wind-down."
            ),
            "ACCESSORY_OR_PROP": "A small matte tea mug near the cat; no logos; minimal steam.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "d_end_of_day_reflection",
        "replacements": {
            "POSE_ACTION": (
                "Still, grounded posture; inward-facing calm; quiet presence meant to close the day."
            ),
            "ACCESSORY_OR_PROP": "A small closed journal near the cat; no text; no logos.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
]

# --------------------------------------------------------------------
# Optional: add your special Scoot-like signature actions (works for all cats)
# --------------------------------------------------------------------
EXTRA_STYLES = [
    {
        "id": "d_side_belly_up_cuddle",
        "replacements": {
            "POSE_ACTION": (
                "Lying fully on the side with belly partially exposed; legs lifted gently into the air; "
                "front paws softly curled upward; body relaxed and floppy, conveying trust and cozy affection."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_meerkat_checking_up",
        "replacements": {
            "POSE_ACTION": (
                "Sitting upright like a meerkat, balanced on hind legs; body stretched tall; "
                "front paws lifted close to chest; endearing upward peer as if checking a couch surface."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "m_meerkat_ready_to_jump",
        "replacements": {
            "POSE_ACTION": (
                "Upright meerkat stance with body stretched tall; front paws raised slightly forward; "
                "cute tension as if preparing to jump upward onto a nearby surface."
            ),
            "ACCESSORY_OR_PROP": "None.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
]

# Required keys for template replacement validation
REQUIRED_KEYS = ["POSE_ACTION", "ACCESSORY_OR_PROP", "SPEECH_BUBBLE", "SCENE_CONTEXT"]
