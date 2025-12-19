#!/usr/bin/env python3
"""
Character-specific configuration for Scoot the Cat.
This file contains only the DEFAULT_NEGATIVE and STYLES specific to this character.
Use the centralized build_character_prompts.py script to generate the CSV.
"""

# Put your negative prompt here once; it will be copied into every row.
DEFAULT_NEGATIVE = (
    "Avoid tall or long-legged cats; avoid kittens or baby proportions;"
    "avoid chibi or super-deformed styles; avoid anime or manga styles;"
    "avoid hyper-realistic fur; avoid sharp claws or aggressive poses;"
    "avoid snarling or hissing; avoid exaggerated cartoon mouths; avoid neon colors;"
    "avoid harsh lighting; avoid detailed backgrounds;"
    "avoid logos or text except approved speech bubbles;"
)

# Each entry becomes one CSV row.
# Fill these out with your approved swaps; this is the “array of dictionaries” you asked for.
STYLES = [
    # -------------------------
    # A) MONTHLY VIEW (10)
    # Fast visual signals; minimal scene; legible in tiny calendar squares.
    # -------------------------

    {
        "id": "scoot_m_calm_neutral",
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
        "id": "scoot_m_focus_deep_work",
        "replacements": {
            "POSE_ACTION": (
                "Seated or grounded posture with a subtle forward lean; eyes gently narrowed with focus; "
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
        "id": "scoot_m_tired_low_energy",
        "replacements": {
            "POSE_ACTION": (
                "Slightly slumped posture; lowered head; soft shoulders; slow, heavy body language; "
                "quiet fatigue without exaggeration."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_m_overwhelmed",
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
        "id": "scoot_m_rest_recovery",
        "replacements": {
            "POSE_ACTION": (
                "Fully relaxed posture; loafed or curled; eyes half-lidded or closed; "
                "rest and permission to recharge."
            ),
            "ACCESSORY_OR_PROP": "A small neutral blanket corner tucked under Scoot; no patterns.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_m_appointment_obligation",
        "replacements": {
            "POSE_ACTION": (
                "Upright, alert posture; waiting stance; eyes forward; calm presence, polite and ready."
            ),
            "ACCESSORY_OR_PROP": "A tiny minimalist clock icon near Scoot; no numbers; matte neutral tone.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_m_travel_away",
        "replacements": {
            "POSE_ACTION": (
                "Contained travel posture; sitting calmly with body subtly compressed as if in a seat; "
                "grounded and steady, not dramatic."
            ),
            "ACCESSORY_OR_PROP": "A small luggage tag near Scoot’s paw; no readable text; no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_m_productive_momentum",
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
        "id": "scoot_m_quiet_joy",
        "replacements": {
            "POSE_ACTION": (
                "Softly uplifted posture; relaxed openness; subtle content expression; "
                "emotion conveyed through ease and balance."
            ),
            "ACCESSORY_OR_PROP": "A small heart charm resting near Scoot; matte and minimal.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_m_reflection_pause",
        "replacements": {
            "POSE_ACTION": (
                "Still, centered posture; gaze angled slightly downward; calm inward focus; "
                "quiet pause without sadness."
            ),
            "ACCESSORY_OR_PROP": "A small closed journal near Scoot; no text; no logos.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },

    # -------------------------
    # B) DAILY PAGE (10)
    # More expressive; still restrained; supports tasks, notes, journaling.
    # -------------------------

    {
        "id": "scoot_d_start_day_stretch",
        "replacements": {
            "POSE_ACTION": (
                "Gentle morning stretch; body waking up; subtle upward motion; "
                "no exaggerated arching; calm start."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_midday_checkin",
        "replacements": {
            "POSE_ACTION": (
                "Balanced, grounded stance; neutral expression; calm presence meant to sit alongside notes."
            ),
            "ACCESSORY_OR_PROP": "A small sticky note near Scoot; blank; matte neutral tone.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_deep_focus_session",
        "replacements": {
            "POSE_ACTION": (
                "Forward-leaning focused posture; attentive eyes; minimal distractions; "
                "composed, steady work mode."
            ),
            "ACCESSORY_OR_PROP": "Wearing simple matte over-ear headphones; no logos.",
            "SPEECH_BUBBLE": "A small speech bubble reading “hmph”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_task_completion_relief",
        "replacements": {
            "POSE_ACTION": (
                "Relaxed exhale posture; shoulders easing down; subtle sense of release; "
                "no celebration, just calm relief."
            ),
            "ACCESSORY_OR_PROP": "A small checkmark card near Scoot; abstract mark only; no readable text.",
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_stuck_procrastination",
        "replacements": {
            "POSE_ACTION": (
                "Paused posture; slight head tilt; motion arrested; quiet resistance to starting; "
                "emotion conveyed through stillness."
            ),
            "ACCESSORY_OR_PROP": "A small yarn string near one paw, untouched; minimal and neat.",
            "SPEECH_BUBBLE": "A small speech bubble reading “hey.”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_decision_making",
        "replacements": {
            "POSE_ACTION": (
                "Thoughtful pose; head slightly tilted; gaze off-center; calm evaluation, not anxiety."
            ),
            "ACCESSORY_OR_PROP": "A small open notebook near Scoot; blank pages; no text.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_creative_work",
        "replacements": {
            "POSE_ACTION": (
                "Open exploratory posture; gentle paw movement implied; quiet curiosity; "
                "playful but restrained."
            ),
            "ACCESSORY_OR_PROP": "Batting a small fluffy yarn ball with one paw; neutral colors; no clutter.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_late_afternoon_fatigue",
        "replacements": {
            "POSE_ACTION": (
                "Heavier posture; lowered energy; soft droop in stance; not asleep yet, just drained."
            ),
            "ACCESSORY_OR_PROP": "No props.",
            "SPEECH_BUBBLE": "A small speech bubble reading “…”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_evening_winddown",
        "replacements": {
            "POSE_ACTION": (
                "Relaxed seated or reclining posture; eyes softened; body decompressing; calm wind-down."
            ),
            "ACCESSORY_OR_PROP": "A small matte tea mug near Scoot; no logos; no steam overload.",
            "SPEECH_BUBBLE": "None.",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },
    {
        "id": "scoot_d_end_of_day_reflection",
        "replacements": {
            "POSE_ACTION": (
                "Still, grounded posture; inward-facing calm; quiet presence meant to close the day."
            ),
            "ACCESSORY_OR_PROP": "A small closed journal near Scoot; no text; no logos.",
            "SPEECH_BUBBLE": "A small speech bubble reading “mwah”",
            "SCENE_CONTEXT": "No background elements; transparent background only.",
        },
    },

    # -------------------------
    # Extras
    # -------------------------
    # {
    #     "id": "scoot_d_side_belly_up_cuddle",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Scoot is lying fully on his side with his belly partially exposed; "
    #             "short legs lifted gently into the air; front paws softly curled upward; "
    #             "body relaxed and floppy, conveying trust, comfort, and cozy affection."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "scoot_d_side_playful_reach",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Scoot is lying on his side with one or both front paws raised upward as if stretching "
    #             "or gently reaching; body slightly twisted; relaxed, playful, and unguarded."
    #         ),
    #         "ACCESSORY_OR_PROP": "A small colorful plastic spring toy near one paw; no logos.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "scoot_m_meerkat_checking_up",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Scoot is sitting upright like a meerkat, balanced on his hind legs; "
    #             "short body stretched as tall as it can go; front paws lifted close to his chest; "
    #             "posture slightly wobbly and endearing as he peers upward to see something above."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "None.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
    # {
    #     "id": "scoot_m_meerkat_ready_to_jump",
    #     "replacements": {
    #         "POSE_ACTION": (
    #             "Scoot is sitting upright like a meerkat with his body stretched tall; "
    #             "front paws raised slightly forward; posture tense but cute, "
    #             "as if preparing to jump upward onto a nearby surface."
    #         ),
    #         "ACCESSORY_OR_PROP": "None.",
    #         "SPEECH_BUBBLE": "A small speech bubble reading “mrrp”.",
    #         "SCENE_CONTEXT": "No background elements; transparent background only.",
    #     },
    # },
]


# Required keys for template replacement validation
REQUIRED_KEYS = ["POSE_ACTION", "ACCESSORY_OR_PROP", "SPEECH_BUBBLE", "SCENE_CONTEXT"]
