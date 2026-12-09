# Creative Director (`studio/scripts/creative_director.py`)

## 1. Architecture & Responsibilities
The Creative Director is the **Step 2 Creative Intelligence** layer sitting above `studio_paths.py`, `campaign_manager.py`, `asset_intelligence.py`, and `marketing_director.py`. It converts natural-language or structured briefs into validated, asset-grounded JSON production plans **before** any render runs.

- **Brief Understanding (`parse_production_brief`)**: Extracts project, campaign, objective, audience, platform, aspect ratio (`9:16` / `16:9`), duration, language (`en` / `bn`), tone, CTA, branding, and project restrictions while explicitly recording assumptions.
- **Asset Discovery (`discover_and_select_assets`)**: Queries `campaign_tracker.sqlite` (`assets` + `reference_analyses`) and retains exact `asset_id`, `file_path`, `project`, `duration_seconds`, and selection reasons. Never fabricates footage.
- **Missing Asset Detection (`detect_missing_assets`)**: Separates `available_assets`, `can_be_generated`, `must_be_supplied_by_user`, and `optional_enhancements`.
- **Scene Timeline (`build_scene_timeline`)**: Produces contiguous, non-overlapping scenes with separated `on_screen_text`, `narration`, and `captions` fields.
- **Remotion Mapping (`recommend_remotion_components`)**: Inspects `studio/remotion/src/Root.tsx` and reusable components (`SyncedCaptions`, `HookBanner`, `OutroCard`, `TutorialHeader`, `ChapterNavBar`, `SanaSubtitles`); flags missing compositions as `PROPOSED_NEW`.
- **Validation Gate (`validate_production_plan`)**: Outputs `READY`, `NEEDS_USER_INPUT`, or `BLOCKED` (`render_allowed` is `True` only when `READY`). Never auto-renders or bypasses human approval.

## 2. CLI Usage
```bash
python studio\scripts\creative_director.py "Create a 15s vertical Instagram Reel for Block Puzzle Burst showing offline gameplay." --no-db
```

## 3. Known Limitations
- Natural-language parsing uses deterministic keyword/regex rules rather than an external LLM call so it runs offline with zero API cost.
- Semantic visual subject matching (e.g., "person on laptop") is deferred to Step 3 (Advanced Asset Intelligence).
