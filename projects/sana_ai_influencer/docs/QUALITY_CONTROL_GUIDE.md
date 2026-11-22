# Quality Control Guide — Technical, Creative & Character Verification

**Pre-Delivery Quality Assurance Architecture for Sana Reel Productions**

---

## 1. The Five QC Dimensions

Every rendered deliverable must undergo inspection across five distinct quality pillars:

```
┌────────────────────────────────────────────────────────┐
│ 1. CHARACTER QC (Identity invariance, beauty mark)    │
├────────────────────────────────────────────────────────┤
│ 2. VIDEO QC (1080x1920 30fps CFR, zero black frames)   │
├────────────────────────────────────────────────────────┤
│ 3. AUDIO QC (-16 LUFS, zero clipping, smooth ducking)  │
├────────────────────────────────────────────────────────┤
│ 4. CREATIVE QC (Hook retention, pacing, loop seamless) │
├────────────────────────────────────────────────────────┤
│ 5. DELIVERY QC (Playable MP4, safe zones respected)    │
└────────────────────────────────────────────────────────┘
```

---

## 2. Character Consistency Checklist

- [ ] Beauty mark confirmed on Sana's left cheek (appears on viewer's right in frontal angles).
- [ ] No facial warping, eye shape shifts, or unnatural mouth deformations.
- [ ] No porcelain beauty filter applied; realistic skin pores and texture verified.
- [ ] Eye-line and expression feel natural, human, and emotionally nuanced.
- [ ] Zero accidental clip mirroring detected.

---

## 3. Video & Stream Technical Checklist

- [ ] Resolution is strictly $1080 \times 1920$ (9:16 portrait).
- [ ] Frame rate is strictly constant $30.00\text{ fps}$ (CFR).
- [ ] Codec is H.264 (High Profile, Level 4.0), pixel format `yuv420p`.
- [ ] Zero black frames, frozen frames, or unrendered template placeholders.
- [ ] Safe zone audit: All text, icons, and CTA badges are within Instagram safe zones.

---

## 4. Audio Checklist

- [ ] Integrated loudness between $-15.0$ and $-17.0\text{ LUFS}$.
- [ ] True peak $\le -1.5\text{ dBTP}$ (zero inter-sample clipping).
- [ ] Music ducking operates cleanly under dialogue or voiceover.
- [ ] Environmental ambience provides believable spatial depth without muddying speech.

---

## 5. QC Approval Statuses

- **`PASSED`:** Zero defects found; approved for human review and final publish.
- **`PASS_WITH_WARNINGS`:** Minor cosmetic nuance noted; usable upon human review.
- **`REVIEW_REQUIRED`:** Borderline issue (e.g. slight lighting mismatch); requires human judgment.
- **`FAIL`:** Critical defect (e.g. missing beauty mark, black frame, audio clipping); revision mandatory.
