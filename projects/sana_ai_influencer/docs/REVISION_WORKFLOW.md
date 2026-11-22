# Revision Workflow — Version Management & Non-Destructive Editing

**Protocol for Managing Iterative Feedback, Multi-Version Edits, and Asset Traceability**

---

## 1. Core Revision Safeguards

1. **Immutable Raw Sources:** Raw Google Flow uploads are strictly permanent and never overwritten.
2. **Versioned Compositions & Exports:** Every revision generates a new explicit version:
   - Manifest: `edit_v01.json` $\to$ `edit_v02.json`
   - Remotion Composition: Props or component versioned cleanly
   - Final Export: `sana_reel_001_v01.mp4` $\to$ `sana_reel_001_v02.mp4`
3. **Preservation of Approved Assets:** Never overwrite an approved version or discard previous render history.
4. **Audit Trail:** Every change, trim adjustment, or audio tweak is recorded in `revision_notes.md` with timestamps and rationale.

---

## 2. Typical Revision Scenarios & Response Procedures

| User Request | Action Protocol |
|---|---|
| *"Make the opening hook faster"* | Trim head of Shot 1 by $0.5\text{–}1.0\text{s}$; adjust Remotion Sequence `startFrom`; re-render and generate updated contact sheet comparison. |
| *"Replace Shot 2 with another clip"* | Ingest new clip to `raw_clips/`; update `manifest.json`; update Remotion component layer; verify continuity with Shot 1 and Shot 3. |
| *"Lower background music volume"* | Adjust `volume` curve in Remotion audio layer; re-verify EBU R128 loudness. |
| *"Adjust subtitle font or position"* | Tweak `sana_tokens.ts` typography or safe-zone vertical offset; verify safe-zone overlay check. |
