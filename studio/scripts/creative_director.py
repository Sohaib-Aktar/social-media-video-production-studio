"""
Creative Director — Step 2: Creative Intelligence Layer
-------------------------------------------------------
Orchestrates natural-language or structured video briefs into validated,
asset-grounded, editable production plans before any rendering occurs.

Reuses:
  - studio_paths.py (canonical paths)
  - campaign_manager.py (SQLite assets, reference_analyses, content_items)
  - marketing_director.py (hook archetypes & project knowledge)
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from studio_paths import PROJECTS_DIR, REMOTION_DIR, REPO_ROOT, project_dir
from campaign_manager import (
    add_or_update_item,
    init_db,
    list_reference_analyses,
    search_assets,
)
from marketing_director import HOOK_ARCHETYPES, load_project_knowledge


KNOWN_PROJECTS = (
    "block-puzzle-burst",
    "expand-ezisales",
    "sana_ai_influencer",
    "tutorial_video_studio",
    "jamaati",
)

PLATFORM_DEFAULTS: Dict[str, Dict[str, Any]] = {
    "instagram_reels": {"aspect_ratio": "9:16", "resolution": "1080x1920", "default_duration": 15.0},
    "youtube_shorts": {"aspect_ratio": "9:16", "resolution": "1080x1920", "default_duration": 20.0},
    "facebook_reels": {"aspect_ratio": "9:16", "resolution": "1080x1920", "default_duration": 15.0},
    "youtube_standard": {"aspect_ratio": "16:9", "resolution": "1920x1080", "default_duration": 60.0},
    "youtube_tutorial": {"aspect_ratio": "16:9", "resolution": "1920x1080", "default_duration": 60.0},
}


def _scan_existing_remotion_inventory() -> Dict[str, Any]:
    """Inspect actual existing Remotion compositions and reusable components."""
    compositions: List[str] = []
    src_dir = os.path.join(REMOTION_DIR, "src")
    for sub in ("", "sana", "tutorial"):
        d = os.path.join(src_dir, sub) if sub else src_dir
        if os.path.isdir(d):
            for fn in os.listdir(d):
                if fn.endswith(".tsx"):
                    with open(os.path.join(d, fn), "r", encoding="utf-8", errors="replace") as f:
                        compositions.extend(re.findall(r'id\s*=\s*\{?\s*["\']([^"\']+)["\']\s*\}?', f.read()))

    components: Dict[str, str] = {}
    src_dir = os.path.join(REMOTION_DIR, "src")
    for sub in ("shared", "components", "sana", os.path.join("tutorial", "components")):
        d = os.path.join(src_dir, sub)
        if os.path.isdir(d):
            for fn in sorted(os.listdir(d)):
                if fn.endswith(".tsx"):
                    stem = os.path.splitext(fn)[0]
                    components[stem] = os.path.relpath(os.path.join(d, fn), REPO_ROOT).replace("\\", "/")

    return {"compositions": sorted(set(compositions)), "components": components}


def parse_production_brief(brief_input: Any) -> Dict[str, Any]:
    """
    Parse a natural-language string or structured dict into a normalized brief
    with explicit assumptions and unresolved requirements.
    """
    assumptions: List[str] = []
    unresolved: List[str] = []

    if isinstance(brief_input, dict):
        raw = dict(brief_input)
        text_blob = " ".join(str(v) for v in raw.values() if isinstance(v, (str, int, float)))
    else:
        text_blob = str(brief_input or "").strip()
        raw = {}

    low = text_blob.lower()

    # 1. Project detection
    project = raw.get("project")
    if not project:
        if "block puzzle" in low or "bpb" in low or "offline" in low or "airplane" in low:
            project = "block-puzzle-burst"
        elif "ezisales" in low or "erp" in low or "order booking" in low:
            project = "expand-ezisales"
        elif "sana" in low:
            project = "sana_ai_influencer"
        elif any(k in low for k in ("jamaati", "জামাতি", "tasbih", "তসবি", "dua", "দোয়া", "islamic", "jumu", "জুমা", "rajab", "রজব")):
            project = "jamaati"
        elif "tutorial" in low or "jwt" in low or "cache" in low or "indexing" in low:
            project = "tutorial_video_studio"
        else:
            project = ""
            unresolved.append("Target project slug is unspecified.")

    # 2. Platform & Aspect Ratio
    platform = raw.get("platform")
    if not platform:
        if "youtube short" in low or "shorts" in low:
            platform = "youtube_shorts"
        elif "facebook" in low:
            platform = "facebook_reels"
        elif "16:9" in low or "landscape" in low or "youtube" in low or "horizontal" in low:
            platform = "youtube_standard"
        else:
            platform = "instagram_reels"
            assumptions.append("Assumed platform='instagram_reels' (default vertical short-form).")

    pdef = PLATFORM_DEFAULTS.get(platform, PLATFORM_DEFAULTS["instagram_reels"])
    aspect_ratio = raw.get("aspect_ratio")
    if not aspect_ratio:
        if "16:9" in low or "horizontal" in low or "landscape" in low:
            aspect_ratio = "16:9"
        elif "9:16" in low or "vertical" in low or "reel" in low or "short" in low:
            aspect_ratio = "9:16"
        else:
            aspect_ratio = pdef["aspect_ratio"]
            assumptions.append(f"Assumed aspect_ratio='{aspect_ratio}' from platform '{platform}'.")

    # 3. Duration
    dur_val = raw.get("expected_duration_seconds") or raw.get("duration_seconds")
    if dur_val is None:
        m = re.search(r"(\d+(?:\.\d+)?)[-\s]*(?:s|sec|secs|second|seconds)\b", low)
        if m:
            dur_val = float(m.group(1))
        else:
            dur_val = float(pdef["default_duration"])
            assumptions.append(f"Assumed expected_duration_seconds={dur_val}s from platform default.")
    else:
        dur_val = float(dur_val)

    # 4. Language
    language = raw.get("language")
    if not language:
        if "bengali" in low or "bangla" in low or "bn" in low.split() or project == "jamaati":
            language = "bn"
            if project == "jamaati" and "bengali" not in low and "bangla" not in low:
                assumptions.append("Assumed language='bn' (Bengali default for Jamaati).")
        else:
            language = "en"
            assumptions.append("Assumed language='en' (English).")

    # 5. Objective, Audience, Tone, CTA
    objective = raw.get("objective") or (
        "tutorial_explainer" if "tutorial" in low or project in ("tutorial_video_studio", "expand-ezisales")
        else "character_story" if project == "sana_ai_influencer"
        else "islamic_content_and_app" if project == "jamaati"
        else "gameplay_showcase"
    )
    target_audience = raw.get("target_audience") or (
        "Developers and tech learners" if project == "tutorial_video_studio"
        else "B2B distributors and sales teams" if project == "expand-ezisales"
        else "Casual mobile puzzle gamers" if project == "block-puzzle-burst"
        else "Bengali Muslim community and daily worshippers" if project == "jamaati"
        else "General short-form audience"
    )
    if not raw.get("target_audience"):
        assumptions.append(f"Inferred target_audience='{target_audience}' from project/brief.")

    tone = raw.get("tone") or (
        "calm_respectful_personal" if project == "jamaati"
        else "educational_clear" if "tutorial" in objective
        else "energetic_authentic"
    )
    cta = raw.get("cta") or (
        "Play Free Today" if project == "block-puzzle-burst"
        else "দোয়ায় মনে রেখো · জামাতি" if project == "jamaati"
        else "Subscribe for more" if aspect_ratio == "16:9"
        else "Link in bio"
    )
    if not raw.get("cta"):
        assumptions.append(f"Assumed default CTA='{cta}'.")

    # 6. Restrictions
    restrictions = dict(raw.get("restrictions") or {})
    if project == "block-puzzle-burst":
        restrictions.setdefault("english_only_on_screen", True)
        restrictions.setdefault("authentic_gameplay_only", True)
        restrictions.setdefault("no_fake_game_ui", True)
    elif project == "jamaati":
        restrictions.setdefault("authentic_app_ui_only", True)
        restrictions.setdefault("respectful_islamic_tone", True)
        restrictions.setdefault("no_loud_music", True)

    return {
        "raw_input": brief_input,
        "project": project,
        "campaign": raw.get("campaign") or "planned-campaign",
        "objective": objective,
        "target_audience": target_audience,
        "platform": platform,
        "aspect_ratio": aspect_ratio,
        "resolution": "1080x1920" if aspect_ratio == "9:16" else "1920x1080",
        "expected_duration_seconds": dur_val,
        "language": language,
        "tone": tone,
        "cta": cta,
        "branding_required": bool(raw.get("branding_required", True)),
        "requested_composition": raw.get("requested_composition"),
        "restrictions": restrictions,
        "assumptions": assumptions,
        "unresolved_requirements": unresolved,
    }


def _score_asset_for_brief(asset: Dict[str, Any], brief: Dict[str, Any]) -> Tuple[float, str]:
    score = 0.0
    reasons: List[str] = []
    target_orient = "portrait" if brief["aspect_ratio"] == "9:16" else "landscape"
    w = int(asset.get("width") or 0)
    h = int(asset.get("height") or 0)
    if w > 0 and h > 0:
        orient = "portrait" if h > w else ("landscape" if w > h else "square")
        if orient == target_orient:
            score += 3.0
            reasons.append(f"matches {target_orient} orientation ({w}x{h})")
        elif orient == "square":
            score += 1.5
            reasons.append(f"square asset ({w}x{h}) adaptable")
    dur = float(asset.get("duration_seconds") or 0.0)
    if dur >= 3.0:
        score += 1.0
        reasons.append(f"duration {dur:.1f}s")
    if asset.get("project") == brief["project"]:
        score += 2.0
        reasons.append(f"belongs to {brief['project']}")
    return score, "; ".join(reasons) or "project catalog match"


def discover_and_select_assets(brief: Dict[str, Any]) -> Dict[str, Any]:
    """Query SQLite assets & reference_analyses without fabricating any media."""
    init_db()
    proj = brief["project"]
    if not proj:
        return {"selected_assets": [], "reference_analyses": [], "all_project_assets_count": 0}

    proj_assets = search_assets(project=proj)
    shared_audio = search_assets(project="_shared", asset_type="audio")
    refs = list_reference_analyses(project=proj)

    selected: List[Dict[str, Any]] = []
    for atype in ("video", "image", "audio"):
        candidates = [a for a in proj_assets if a.get("asset_type") == atype]
        if atype == "audio" and not candidates:
            candidates = shared_audio
        scored = []
        for c in candidates:
            sc, reason = _score_asset_for_brief(c, brief)
            scored.append((sc, reason, c))
        scored.sort(key=lambda x: x[0], reverse=True)
        for sc, reason, item in scored[:2]:
            abs_p = os.path.join(REPO_ROOT, item["file_path"])
            selected.append({
                "asset_id": item["asset_id"],
                "asset_type": item["asset_type"],
                "file_path": item["file_path"],
                "exists_on_disk": os.path.isfile(abs_p),
                "project": item["project"],
                "duration_seconds": item.get("duration_seconds"),
                "resolution": f"{item.get('width', 0)}x{item.get('height', 0)}" if item.get("width") else None,
                "reason": reason,
                "limitations": "NEEDS_REVIEW licensing" if item.get("project") == "_shared" else None,
            })

    return {
        "selected_assets": selected,
        "reference_analyses": [
            {"ref_id": r["ref_id"], "file_path": r["file_path"], "complexity": r.get("complexity")}
            for r in refs
        ],
        "all_project_assets_count": len(proj_assets),
    }


def detect_missing_assets(
    brief: Dict[str, Any], discovery: Dict[str, Any], knowledge: Dict[str, Any]
) -> Dict[str, List[Dict[str, str]]]:
    """Classify available, generatable, user-supplied, and optional missing assets."""
    selected = discovery["selected_assets"]
    has_video = any(a["asset_type"] == "video" and a["exists_on_disk"] for a in selected)
    has_image = any(a["asset_type"] == "image" and a["exists_on_disk"] for a in selected)
    has_audio = any(a["asset_type"] == "audio" and a["exists_on_disk"] for a in selected)

    available = [
        {"asset_id": a["asset_id"], "asset_type": a["asset_type"], "file_path": a["file_path"]}
        for a in selected if a["exists_on_disk"]
    ]
    can_be_generated = [
        {"item": "narration_audio", "method": "ElevenLabs TTS / voice_sync_engine.py", "language": brief["language"]},
        {"item": "synchronized_captions", "method": "voice_sync_engine.py -> SRT + _sync.json + SyncedCaptions.tsx"},
    ]
    must_be_supplied: List[Dict[str, str]] = []
    optional: List[Dict[str, str]] = []

    if not has_video and brief["project"] != "tutorial_video_studio":
        must_be_supplied.append({
            "item": "primary_video_footage",
            "reason": f"No verified video footage found in SQLite for project '{brief['project'] or 'unspecified'}'.",
        })
    if brief["branding_required"] and not knowledge.get("profile_exists"):
        must_be_supplied.append({
            "item": "project_branding_profile",
            "reason": f"Missing PROJECT_PROFILE.md for '{brief['project'] or 'unspecified'}'.",
        })
    if not has_image:
        optional.append({"item": "logo_or_screenshot_overlay", "reason": "No image/logo asset selected; text-only overlays can still render."})
    if not has_audio:
        optional.append({"item": "background_music", "reason": "No BGM track selected; narration-only or silent bed."})
    if not discovery["reference_analyses"]:
        optional.append({"item": "reference_video", "reason": "No analyzed reference video for this project."})

    return {
        "available_assets": available,
        "can_be_generated": can_be_generated,
        "must_be_supplied_by_user": must_be_supplied,
        "optional_enhancements": optional,
    }


def recommend_remotion_components(
    brief: Dict[str, Any], inventory: Dict[str, Any]
) -> Dict[str, Any]:
    """Map brief requirements to actual existing Remotion compositions and components."""
    comps = inventory["compositions"]
    reusable = inventory["components"]
    requested = brief.get("requested_composition")

    matched_comp = None
    if requested:
        matched_comp = requested if requested in comps else None
    elif brief["project"] == "block-puzzle-burst":
        matched_comp = "DayFourOfflineReel" if "DayFourOfflineReel" in comps else (comps[0] if comps else None)
    elif brief["project"] == "sana_ai_influencer":
        matched_comp = "SanaRainBooksBedReel" if "SanaRainBooksBedReel" in comps else None
    elif brief["project"] == "tutorial_video_studio":
        matched_comp = "TutorialDemo60s" if brief["aspect_ratio"] == "9:16" and "TutorialDemo60s" in comps else "JwtAuthTutorialHorizontal"
    elif brief["project"] == "jamaati":
        matched_comp = "FridayRevealCountdownBn" if "FridayRevealCountdownBn" in comps else None

    recommended_reusable: List[Dict[str, str]] = []
    for name in ("SyncedCaptions", "HookBanner", "OutroCard", "TutorialHeader", "ChapterNavBar", "SanaSubtitles"):
        if name in reusable:
            recommended_reusable.append({"component": name, "path": reusable[name], "status": "EXISTING"})

    proposed_new: List[Dict[str, str]] = []
    if requested and requested not in comps:
        proposed_new.append({
            "component": requested,
            "status": "PROPOSED_NEW",
            "reason": f"Requested composition '{requested}' does not exist in studio/remotion/src/Root.tsx.",
        })

    return {
        "target_composition": matched_comp,
        "requested_composition": requested,
        "composition_exists": (matched_comp is not None) and (not requested or requested in comps),
        "reusable_components": recommended_reusable,
        "proposed_new_components": proposed_new,
    }


def build_scene_timeline(
    brief: Dict[str, Any],
    discovery: Dict[str, Any],
    remotion_rec: Dict[str, Any],
) -> Tuple[List[Dict[str, Any]], Dict[str, Any], List[Dict[str, Any]]]:
    """Build an editable, contiguous scene-by-scene timeline with separated narration/captions/on-screen text."""
    total_dur = float(brief["expected_duration_seconds"])
    hook_dur = round(min(3.0, total_dur * 0.2), 2)
    cta_dur = round(min(3.0, total_dur * 0.2), 2)
    body_dur = round(max(0.5, total_dur - hook_dur - cta_dur), 2)
    # Adjust hook_dur slightly if rounding drifted
    hook_dur = round(total_dur - body_dur - cta_dur, 2)

    videos = [a for a in discovery["selected_assets"] if a["asset_type"] == "video"]
    primary_vid = videos[0] if videos else None
    audio_assets = [a for a in discovery["selected_assets"] if a["asset_type"] == "audio"]
    bgm = audio_assets[0] if audio_assets else None

    hook_text = HOOK_ARCHETYPES["authenticity"]["pattern"] if brief["project"] == "block-puzzle-burst" else "Quick Walkthrough"
    if brief["language"] == "bn" and not brief["restrictions"].get("english_only_on_screen"):
        narration_hook = "আজকের ভিডিওতে স্বাগতম।"
        narration_body = "মূল ধাপগুলো সহজভাবে দেখে নিন।"
        narration_cta = brief["cta"]
    else:
        narration_hook = f"Here is {brief['project'] or 'our product'} in action."
        narration_body = "Watch how smoothly the core workflow runs from start to finish."
        narration_cta = brief["cta"]

    specs = [
        ("Hook", 0.0, hook_dur, hook_text, narration_hook, "HookBanner"),
        ("Core Demonstration", hook_dur, round(hook_dur + body_dur, 2), "Authentic Workflow", narration_body, "SyncedCaptions"),
        ("Closing CTA", round(hook_dur + body_dur, 2), total_dur, brief["cta"], narration_cta, "OutroCard"),
    ]

    scenes: List[Dict[str, Any]] = []
    captions: List[Dict[str, Any]] = []
    narration_segments: List[Dict[str, Any]] = []

    for idx, (purpose, st, en, on_screen, narr, comp) in enumerate(specs, start=1):
        dur = round(en - st, 2)
        scenes.append({
            "scene_number": idx,
            "start_seconds": st,
            "end_seconds": en,
            "duration_seconds": dur,
            "creative_purpose": purpose,
            "source_asset_id": primary_vid["asset_id"] if primary_vid else None,
            "source_file_path": primary_vid["file_path"] if primary_vid else None,
            "source_in_seconds": 0.0 if primary_vid else None,
            "source_out_seconds": dur if primary_vid else None,
            "visual_treatment": "contain_9x16" if brief["aspect_ratio"] == "9:16" else "full_16x9",
            "on_screen_text": on_screen,
            "narration": narr,
            "music_cue": bgm["asset_id"] if bgm else None,
            "sfx_cue": "whoosh_in" if idx == 1 else None,
            "transition": "cut" if idx < len(specs) else "fade_out",
            "remotion_component": comp,
            "validation_requirements": ["no_blank_frames", "caption_sync_verified"],
        })
        narration_segments.append({"scene_number": idx, "start_seconds": st, "end_seconds": en, "text": narr})
        captions.append({"scene_number": idx, "start_seconds": st, "end_seconds": en, "text": narr})

    narration_obj = {
        "language": brief["language"],
        "full_script": " ".join(s["text"] for s in narration_segments),
        "segments": narration_segments,
    }
    return scenes, narration_obj, captions


def validate_production_plan(plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate a production plan before any render is allowed.
    Returns READY, NEEDS_USER_INPUT, or BLOCKED.
    """
    brief = plan["brief"]
    scenes = plan["scene_timeline"]
    missing = plan["missing_assets"]
    remotion_rec = plan["remotion"]

    errors: List[str] = []
    warnings: List[str] = []
    user_questions: List[str] = []

    # 1. Brief & project
    if not brief.get("project"):
        user_questions.append("Which project slug is this video for?")
    if brief.get("aspect_ratio") not in ("9:16", "16:9"):
        errors.append(f"Unsupported aspect_ratio: {brief.get('aspect_ratio')}")
    if float(brief.get("expected_duration_seconds") or 0) <= 0:
        errors.append("expected_duration_seconds must be > 0")
    if brief.get("branding_required") and not brief.get("cta"):
        errors.append("CTA is required when branding_required=True")

    # 2. Scene timing & duration consistency
    prev_end = 0.0
    total_scene_dur = 0.0
    for sc in scenes:
        st = float(sc["start_seconds"])
        en = float(sc["end_seconds"])
        dur = float(sc["duration_seconds"])
        if en <= st or dur <= 0:
            errors.append(f"Scene {sc['scene_number']} has invalid duration ({st} -> {en}).")
        if abs(st - prev_end) > 0.05:
            errors.append(f"Scene {sc['scene_number']} timing gap/overlap ({st} != {prev_end}).")
        prev_end = en
        total_scene_dur += dur

    if abs(total_scene_dur - float(brief["expected_duration_seconds"])) > 0.1:
        errors.append(
            f"Total scene duration ({total_scene_dur:.2f}s) != expected ({brief['expected_duration_seconds']:.2f}s)."
        )

    # 3. Asset existence & traceability
    for a in plan["selected_assets"]:
        abs_p = os.path.join(REPO_ROOT, a["file_path"])
        if not os.path.isfile(abs_p):
            errors.append(f"Selected asset {a['asset_id']} missing on disk: {a['file_path']}")

    # 4. Project-specific restrictions (Block Puzzle Burst)
    if brief.get("restrictions", {}).get("english_only_on_screen"):
        for sc in scenes:
            txt = sc.get("on_screen_text") or ""
            if any("\u0980" <= ch <= "\u09ff" for ch in txt):
                errors.append(f"Scene {sc['scene_number']} violates english_only_on_screen restriction.")

    # 5. Remotion composition availability
    if not remotion_rec.get("composition_exists"):
        warnings.append(
            f"Requested/target Remotion composition unavailable: {remotion_rec.get('requested_composition') or 'None'}"
        )
        user_questions.append("Approve proposed new Remotion composition or select an existing composition.")

    # 6. Missing user-supplied assets
    for item in missing.get("must_be_supplied_by_user", []):
        user_questions.append(f"Supply missing asset '{item['item']}': {item['reason']}")

    if errors:
        status = "BLOCKED"
    elif user_questions:
        status = "NEEDS_USER_INPUT"
    else:
        status = "READY"

    return {
        "status": status,
        "render_allowed": status == "READY",
        "human_approval_required_before_publish": True,
        "errors": errors,
        "warnings": warnings,
        "user_questions": user_questions,
    }


def create_production_plan(
    brief_input: Any,
    output_dir: Optional[str] = None,
    register_in_db: bool = True,
) -> Dict[str, Any]:
    """Generate, validate, and persist a structured creative production plan."""
    brief = parse_production_brief(brief_input)
    knowledge = load_project_knowledge(brief["project"]) if brief["project"] else {"profile_exists": False}
    discovery = discover_and_select_assets(brief)
    missing = detect_missing_assets(brief, discovery, knowledge)
    inventory = _scan_existing_remotion_inventory()
    remotion_rec = recommend_remotion_components(brief, inventory)
    scenes, narration_obj, captions = build_scene_timeline(brief, discovery, remotion_rec)

    plan_id = f"PLAN_{(brief['project'] or 'UNSPEC').upper()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    plan: Dict[str, Any] = {
        "plan_id": plan_id,
        "created_at": datetime.now().isoformat(),
        "brief": brief,
        "creative_direction": {
            "tone": brief["tone"],
            "hook_style": "authenticity" if brief["project"] == "block-puzzle-burst" else "clarity",
            "storytelling_arc": ["Hook", "Core Demonstration", "Closing CTA"],
        },
        "selected_assets": discovery["selected_assets"],
        "reference_analyses": discovery["reference_analyses"],
        "missing_assets": missing,
        "scene_timeline": scenes,
        "narration": narration_obj,
        "captions": captions,
        "audio_cues": {
            "bgm_asset_id": next((a["asset_id"] for a in discovery["selected_assets"] if a["asset_type"] == "audio"), None),
            "target_lufs": -14.0,
        },
        "remotion": {
            **remotion_rec,
            "props": {
                "project": brief["project"],
                "aspectRatio": brief["aspect_ratio"],
                "durationInSeconds": brief["expected_duration_seconds"],
                "ctaText": brief["cta"],
            },
        },
        "assumptions": brief["assumptions"],
    }

    validation = validate_production_plan(plan)
    plan["validation"] = validation
    plan["user_questions"] = validation["user_questions"]

    if output_dir:
        plans_dir = os.path.abspath(output_dir)
    elif brief["project"]:
        plans_dir = os.path.join(project_dir(brief["project"]), "campaigns", brief["campaign"], "plans")
    else:
        plans_dir = os.path.join(PROJECTS_DIR, "_unassigned", "plans")

    os.makedirs(plans_dir, exist_ok=True)
    plan_path = os.path.join(plans_dir, f"{plan_id}.json")
    with open(plan_path, "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2, ensure_ascii=False)
    plan["plan_file_path"] = plan_path

    if register_in_db and brief["project"]:
        add_or_update_item(
            content_id=plan_id.lower(),
            project=brief["project"],
            campaign=brief["campaign"],
            topic=f"Creative Plan: {brief['objective']}",
            platform=brief["platform"],
            status="PLANNED",
            output_location=plans_dir,
        )

    return plan


def main():
    parser = argparse.ArgumentParser(description="Studio Creative Director (Step 2)")
    parser.add_argument("brief", help="Natural-language brief or path to a JSON brief file")
    parser.add_argument("--no-db", action="store_true", help="Do not register plan in SQLite")
    args = parser.parse_args()

    if os.path.isfile(args.brief):
        with open(args.brief, "r", encoding="utf-8") as f:
            brief_data = json.load(f)
    else:
        brief_data = args.brief

    plan = create_production_plan(brief_data, register_in_db=not args.no_db)
    print(json.dumps({
        "plan_id": plan["plan_id"],
        "project": plan["brief"]["project"],
        "aspect_ratio": plan["brief"]["aspect_ratio"],
        "validation": plan["validation"],
        "selected_assets_count": len(plan["selected_assets"]),
        "plan_file_path": plan["plan_file_path"],
    }, indent=2))


if __name__ == "__main__":
    main()
