#!/usr/bin/env python3
import csv
from pathlib import Path
from datetime import datetime

TEMPLATE_PATH = Path("prompt_template.txt")
OUT_CSV = Path("prompts_generated.csv")

DEFAULT_N = 1
DEFAULT_SIZE = "1024x1024"

# Put your negative prompt here once; it will be copied into every row.
DEFAULT_NEGATIVE = (
    "Avoid tall or stretched silhouettes; avoid bell-shaped or helmet-like domes; "
    "avoid rigid geometry; avoid sharp angles; avoid stone, concrete, or chalk textures; "
    "avoid pale or desaturated greens; avoid neon colors; avoid exaggerated cartoon expressions; "
    "avoid chibi styling; avoid cluttered interiors; avoid horror or grotesque elements; "
    "avoid logos or brand marks;",
    "cinematic lighting, ambient glow, atmospheric haze, vignette, background color cast, scene lighting."
)

# Each entry becomes one CSV row.
# Fill these out with your approved swaps; this is the “array of dictionaries” you asked for.
STYLES = [
   {
        "id": "m_focus_headphones",
        "replacements": {
            "INTERNAL_PRIMARY": "a leaf or branch sprig",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "calm concentration",
            "POSE_PROP_CONTEXT": "wearing over-ear headphones; posture suggests quiet focus; no background elements",
        },
    },
    {
        "id": "m_deep_work",
        "replacements": {
            "INTERNAL_PRIMARY": "a small gear",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "small neutral mouth, barely curved",
            "EMOTIONAL_STATE": "deep work, steady and composed",
            "POSE_PROP_CONTEXT": "subtle forward-leaning posture; no props; no background elements",
        },
    },
    {
        "id": "m_meeting_day",
        "replacements": {
            "INTERNAL_PRIMARY": "a tiny calendar page",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "neutral mouth",
            "EMOTIONAL_STATE": "meeting-heavy day, polite and present",
            "POSE_PROP_CONTEXT": "holding a simple matte notebook; no logos; no background elements",
        },
    },
    {
        "id": "m_admin_errands",
        "replacements": {
            "INTERNAL_PRIMARY": "a small checklist card",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "getting things done, practical and calm",
            "POSE_PROP_CONTEXT": "holding a minimalist clipboard; no text; no background elements",
        },
    },
    {
        "id": "m_deadline_push",
        "replacements": {
            "INTERNAL_PRIMARY": "a small hourglass",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "straight determined mouth",
            "EMOTIONAL_STATE": "deadline push, focused resolve",
            "POSE_PROP_CONTEXT": "upright posture; no props; no background elements",
        },
    },
    {
        "id": "m_travel_day",
        "replacements": {
            "INTERNAL_PRIMARY": "a realistic compass",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "neutral mouth with calm confidence",
            "EMOTIONAL_STATE": "travel day, grounded anticipation",
            "POSE_PROP_CONTEXT": "wearing a small backpack; no background elements",
        },
    },
    {
        "id": "m_family_time",
        "replacements": {
            "INTERNAL_PRIMARY": "a small heart charm",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "family time, warm and steady",
            "POSE_PROP_CONTEXT": "relaxed posture; no props; no background elements",
        },
    },
    {
        "id": "m_rest_recharge",
        "replacements": {
            "INTERNAL_PRIMARY": "a small sprig with leaf",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "relaxed resting mouth",
            "EMOTIONAL_STATE": "rest day, permission to recharge",
            "POSE_PROP_CONTEXT": "lying slightly flatter, more spread at the base; no props; no background elements",
        },
    },
    {
        "id": "m_workout",
        "replacements": {
            "INTERNAL_PRIMARY": "a small kettlebell",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "training day, energized but controlled",
            "POSE_PROP_CONTEXT": "holding a simple matte water bottle; no logos; no background elements",
        },
    },
    {
        "id": "m_sick_day",
        "replacements": {
            "INTERNAL_PRIMARY": "a small thermometer icon",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "small flat mouth",
            "EMOTIONAL_STATE": "low energy, taking it easy",
            "POSE_PROP_CONTEXT": "slumped posture; no props; no background elements",
        },
    },
    {
        "id": "d_coffee_morning",
        "replacements": {
            "INTERNAL_PRIMARY": "coffee beans",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "slow morning readiness",
            "POSE_PROP_CONTEXT": "holding a simple matte coffee mug; steam is subtle and minimal; no background elements",
        },
    },
    {
        "id": "d_planning_session",
        "replacements": {
            "INTERNAL_PRIMARY": "a small pen nib",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "neutral mouth",
            "EMOTIONAL_STATE": "planning and clarity, calm focus",
            "POSE_PROP_CONTEXT": "holding a minimalist pen; no logos; no background elements",
        },
    },
    {
        "id": "d_problem_solving",
        "replacements": {
            "INTERNAL_PRIMARY": "a small puzzle piece",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "small neutral mouth, barely curved",
            "EMOTIONAL_STATE": "working through complexity, steady",
            "POSE_PROP_CONTEXT": "subtle leaning posture; no props; no background elements",
        },
    },
    {
        "id": "d_calls_day",
        "replacements": {
            "INTERNAL_PRIMARY": "a simple phone handset icon",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "calls and follow-ups, present and polite",
            "POSE_PROP_CONTEXT": "holding a minimalist smartphone; blank screen; no background elements",
        },
    },
    {
        "id": "d_finance_day",
        "replacements": {
            "INTERNAL_PRIMARY": "a small coin",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "neutral mouth with calm confidence",
            "EMOTIONAL_STATE": "money admin, clear and disciplined",
            "POSE_PROP_CONTEXT": "holding a simple envelope; no text; no background elements",
        },
    },
    {
        "id": "d_creative_build",
        "replacements": {
            "INTERNAL_PRIMARY": "a small lightbulb",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "tiny subtle closed smile",
            "EMOTIONAL_STATE": "building something new, quietly excited",
            "POSE_PROP_CONTEXT": "holding a minimalist sticky note; no text; no background elements",
        },
    },
    {
        "id": "d_emails_inbox",
        "replacements": {
            "INTERNAL_PRIMARY": "a small envelope",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "small neutral mouth, barely curved",
            "EMOTIONAL_STATE": "inbox cleanup, steady and practical",
            "POSE_PROP_CONTEXT": "holding a simple mail tray; no text; no background elements",
        },
    },
    {
        "id": "d_tired_late",
        "replacements": {
            "INTERNAL_PRIMARY": "a small crescent moon",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "relaxed resting mouth",
            "EMOTIONAL_STATE": "late day fatigue, gentle exhaustion",
            "POSE_PROP_CONTEXT": "slightly slumped posture; no props; no background elements",
        },
    },
    {
        "id": "d_overwhelmed",
        "replacements": {
            "INTERNAL_PRIMARY": "crumpled paper note",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "small flat mouth",
            "EMOTIONAL_STATE": "overloaded, barely holding it together",
            "POSE_PROP_CONTEXT": "posture subtly tense; no props; no background elements",
        },
    },
    {
        "id": "d_journal_reflection",
        "replacements": {
            "INTERNAL_PRIMARY": "a small leaf sprig",
            "INTERNAL_SECONDARY": "air bubbles only",
            "MOUTH_STYLE": "neutral mouth",
            "EMOTIONAL_STATE": "reflection, honest and calm",
            "POSE_PROP_CONTEXT": "resting posture; no props; no background elements",
        },
    },
]

REQUIRED_KEYS = ["INTERNAL_PRIMARY", "INTERNAL_SECONDARY", "MOUTH_STYLE", "EMOTIONAL_STATE", "POSE_PROP_CONTEXT"]


def read_template() -> str:
    if not TEMPLATE_PATH.exists():
        raise SystemExit(f"Missing {TEMPLATE_PATH}. Create it and paste your prompt template inside.")
    text = TEMPLATE_PATH.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit(f"{TEMPLATE_PATH} is empty.")
    return text


def apply_replacements(template: str, repl: dict) -> str:
    # Validate keys
    missing = [k for k in REQUIRED_KEYS if k not in repl or not str(repl[k]).strip()]
    if missing:
        raise ValueError(f"Missing replacement(s): {', '.join(missing)}")

    out = template
    for key, val in repl.items():
        out = out.replace(f"[{key}]", str(val).strip())
    return out


def main():
    template = read_template()

    # Safety: ensure placeholders exist in template
    for k in REQUIRED_KEYS:
        token = f"[{k}]"
        if token not in template:
            raise SystemExit(f"Template missing placeholder {token}")

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = OUT_CSV  # keep stable filename
    # If you prefer versioned outputs, uncomment:
    # out_path = Path(f"prompts_generated_{stamp}.csv")

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "prompt", "negative", "n", "size"])
        writer.writeheader()

        for item in STYLES:
            sid = item["id"]
            prompt = apply_replacements(template, item["replacements"])
            writer.writerow(
                {
                    "id": sid,
                    "prompt": prompt.strip(),
                    "negative": DEFAULT_NEGATIVE,
                    "n": DEFAULT_N,
                    "size": DEFAULT_SIZE,
                }
            )

    print(f"Wrote: {out_path.resolve()}")


if __name__ == "__main__":
    main()
