#!/usr/bin/env python3
"""
Character-specific configuration for Highland Cow.
This file contains only the DEFAULT_NEGATIVE and STYLES specific to this character.
Use the centralized build_character_prompts.py script to generate the CSV.
"""

# Put your negative prompt here once; it will be copied into every row.
DEFAULT_NEGATIVE = (
    "Avoid visible detailed eyes; avoid aggressive expressions; "
    "avoid snarling or bared teeth; avoid sharp or spiky fur; "
    "avoid photorealism; avoid anime or chibi styles; "
    "avoid neon colors; avoid harsh lighting; avoid dramatic cinematic effects; "
    "avoid detailed landscapes; "
    "avoid logos or readable text; "
    "avoid Halloween or spooky themes."
)

# Each entry becomes one CSV row.
# Fill these out with your approved swaps; this is the “array of dictionaries” you asked for.
STYLES = [
    # =========================
    # A. MONTHLY VIEW — FAST VISUAL SIGNALS (10)
    # =========================

    {
        "id": "coo_calm_day",
        "replacements": {
            "POSE_ACTION": "standing calmly with a slight head tilt, long bangs fully covering the eyes, ears relaxed outward",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "simple neutral ground shadow only",
            "EMOTIONAL_STATE": "calm, steady, quietly present",
            "MOUTH_STYLE": "small soft closed smile",
        },
    },
    {
        "id": "coo_rest_day",
        "replacements": {
            "POSE_ACTION": "lying down with legs tucked under, body slightly curled",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "minimal cozy grounding, no background elements",
            "EMOTIONAL_STATE": "restful, slow, peaceful",
            "MOUTH_STYLE": "neutral relaxed mouth",
        },
    },
    {
        "id": "coo_busy_day",
        "replacements": {
            "POSE_ACTION": "standing alert with body leaning slightly forward, ears angled outward",
            "ACCESSORY_OR_PROP": "simple satchel resting against the side",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "clean minimal context, planner-safe",
            "EMOTIONAL_STATE": "busy but composed",
            "MOUTH_STYLE": "straight neutral mouth",
        },
    },
    {
        "id": "coo_happy_day",
        "replacements": {
            "POSE_ACTION": "standing with gentle bounce in posture, head slightly lifted",
            "ACCESSORY_OR_PROP": "small flower tucked into fur near ear",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "light, uncluttered planner context",
            "EMOTIONAL_STATE": "content, quietly happy",
            "MOUTH_STYLE": "soft curved smile",
        },
    },
    {
        "id": "coo_low_energy",
        "replacements": {
            "POSE_ACTION": "standing still with slight slouch, head lowered",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "minimal grounding shadow only",
            "EMOTIONAL_STATE": "tired, gentle, low energy",
            "MOUTH_STYLE": "slightly downturned mouth",
        },
    },
    {
        "id": "coo_focus",
        "replacements": {
            "POSE_ACTION": "standing steady with squared stance, head centered",
            "ACCESSORY_OR_PROP": "simple notebook resting against hoof",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "neutral planner-safe context",
            "EMOTIONAL_STATE": "focused and steady",
            "MOUTH_STYLE": "neutral mouth",
        },
    },
    {
        "id": "coo_home_day",
        "replacements": {
            "POSE_ACTION": "sitting comfortably with legs tucked, body relaxed",
            "ACCESSORY_OR_PROP": "small mug resting near hoof",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "minimal cozy hint, no background",
            "EMOTIONAL_STATE": "at ease, homey",
            "MOUTH_STYLE": "soft relaxed smile",
        },
    },
    {
        "id": "coo_reflective",
        "replacements": {
            "POSE_ACTION": "standing with head slightly bowed, ears angled back gently",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "clean minimal space",
            "EMOTIONAL_STATE": "thoughtful, introspective",
            "MOUTH_STYLE": "small neutral mouth",
        },
    },
    {
        "id": "coo_cozy",
        "replacements": {
            "POSE_ACTION": "standing still wrapped slightly inward",
            "ACCESSORY_OR_PROP": "simple scarf draped loosely",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "planner-friendly cozy context",
            "EMOTIONAL_STATE": "cozy and content",
            "MOUTH_STYLE": "gentle smile",
        },
    },
    {
        "id": "coo_neutral",
        "replacements": {
            "POSE_ACTION": "standing centered, relaxed posture",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "",
            "SCENE_CONTEXT": "completely neutral planner space",
            "EMOTIONAL_STATE": "neutral, steady",
            "MOUTH_STYLE": "simple neutral mouth",
        },
    },

    # =========================
    # B. DAILY PAGE — TASK & NOTES COMPANION (10)
    # =========================

    {
        "id": "coo_encouragement",
        "replacements": {
            "POSE_ACTION": "standing close to viewer with slight head tilt forward",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'you’ve got this'",
            "SCENE_CONTEXT": "minimal supportive context",
            "EMOTIONAL_STATE": "encouraging and warm",
            "MOUTH_STYLE": "soft supportive smile",
        },
    },
    {
        "id": "coo_check_in",
        "replacements": {
            "POSE_ACTION": "sitting with head tilted slightly to the side",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'hey'",
            "SCENE_CONTEXT": "clean planner-safe context",
            "EMOTIONAL_STATE": "checking in, gentle",
            "MOUTH_STYLE": "small neutral smile",
        },
    },
    {
        "id": "coo_proud",
        "replacements": {
            "POSE_ACTION": "standing tall with lifted chest",
            "ACCESSORY_OR_PROP": "tiny star charm near hoof",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'nice work'",
            "SCENE_CONTEXT": "minimal",
            "EMOTIONAL_STATE": "quiet pride",
            "MOUTH_STYLE": "confident small smile",
        },
    },
    {
        "id": "coo_overwhelmed",
        "replacements": {
            "POSE_ACTION": "standing with body slightly curled inward",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'one thing at a time'",
            "SCENE_CONTEXT": "clean, calm context",
            "EMOTIONAL_STATE": "overwhelmed but supported",
            "MOUTH_STYLE": "small worried curve",
        },
    },
    {
        "id": "coo_rest_reminder",
        "replacements": {
            "POSE_ACTION": "lying down with head resting on ground",
            "ACCESSORY_OR_PROP": "small pillow",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'rest'",
            "SCENE_CONTEXT": "soft minimal grounding",
            "EMOTIONAL_STATE": "restful encouragement",
            "MOUTH_STYLE": "relaxed neutral mouth",
        },
    },
    {
        "id": "coo_affection",
        "replacements": {
            "POSE_ACTION": "standing close, slight lean inward",
            "ACCESSORY_OR_PROP": "small heart charm near chest",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'mwah'",
            "SCENE_CONTEXT": "minimal",
            "EMOTIONAL_STATE": "affectionate",
            "MOUTH_STYLE": "tiny curved smile",
        },
    },
    {
        "id": "coo_support",
        "replacements": {
            "POSE_ACTION": "standing steady beside viewer",
            "ACCESSORY_OR_PROP": "no accessories",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'I’m here'",
            "SCENE_CONTEXT": "neutral planner-safe space",
            "EMOTIONAL_STATE": "supportive presence",
            "MOUTH_STYLE": "soft neutral smile",
        },
    },
    {
        "id": "coo_motivation",
        "replacements": {
            "POSE_ACTION": "standing alert with lifted head",
            "ACCESSORY_OR_PROP": "small banner ribbon",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'let’s go'",
            "SCENE_CONTEXT": "clean minimal",
            "EMOTIONAL_STATE": "gentle motivation",
            "MOUTH_STYLE": "confident smile",
        },
    },
    {
        "id": "coo_wind_down",
            "replacements": {
            "POSE_ACTION": "sitting low with relaxed posture",
            "ACCESSORY_OR_PROP": "small mug",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'easy now'",
            "SCENE_CONTEXT": "cozy minimal",
            "EMOTIONAL_STATE": "calming",
            "MOUTH_STYLE": "soft neutral mouth",
        },
    },
    {
        "id": "coo_grateful",
        "replacements": {
            "POSE_ACTION": "standing calmly with slight bow of head",
            "ACCESSORY_OR_PROP": "tiny flower at hoof",
            "SPEECH_BUBBLE": "small rounded speech bubble saying 'thank you'",
            "SCENE_CONTEXT": "clean planner context",
            "EMOTIONAL_STATE": "gratitude",
            "MOUTH_STYLE": "gentle closed smile",
        },
    },

]

# Required keys for template replacement validation
REQUIRED_KEYS = ["POSE_ACTION", "ACCESSORY_OR_PROP", "SCENE_CONTEXT", "EMOTIONAL_STATE", "MOUTH_STYLE"]
