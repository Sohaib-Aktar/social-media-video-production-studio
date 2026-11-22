# SANA — CHARACTER CONSISTENCY GUIDE & INVARIANCE MANDATE

**Project:** SANA — AI INFLUENCER  
**Authority:** Chief AI Creative Director & Visual Continuity Specialist  
**Status:** Absolute Studio Policy (Mandatory Compliance)

---

## 1. The Ground Truth Hierarchy

All visual generation, asset intake, and editing must strictly defer to the following hierarchy:

```
LEVEL 1 (Absolute Ground Truth):
└── Woman_wearing_saree_portrait_13798ce2_2K.jpg (Primary 2K Character Portrait)
    └── Defines permanent facial anatomy, eye shape, lip curve, hair, and left-cheek beauty mark.

LEVEL 2 (Secondary Reference):
└── Elegant_Portrait_in_an_Embroidered_7c5a0d1a.jpg (Standing 3/4 Portrait)
    └── Defines full-body proportions and casual handloom/kurti styling.

LEVEL 3 (Observed Behavioral Reference):
├── Woman_drinking_coffee_in_café_21c4c93f_1080p.mp4 (Seated, contemplative, cafe lighting)
└── Woman_walking_on_festive_street_693472a8_1080p.mp4 (Walking, outdoor festive dusk, hero smile)

LEVEL 4 (Extracted Video Frames):
└── Secondary diagnostic frames stored in references/ (Must never override Level 1).
```

---

## 2. The Four Invariance Laws (Non-Negotiable)

### Law 1: The Beauty Mark Invariance Law
- **Location:** Strictly on the **LEFT CHEEK**, positioned 1.5 cm diagonally downwards from the outer corner of her left eye on the upper cheekbone.
- **Frontal View Orientation:** In all front-facing shots, the beauty mark **MUST ALWAYS APPEAR ON THE VIEWER'S RIGHT**.
- **Three-Quarter Profiles:**
  - When facing left (toward viewer's right): Beauty mark must be visible.
  - When facing right (toward viewer's left): Beauty mark is occluded on the far cheek (only faint freckles visible on her right cheek).
- **Zero Tolerance:** Any generated asset with a mole on the right cheek (viewer's left) or duplicate moles is automatically flagged as **FAILED QC** and discarded.

### Law 2: The Anti-Mirror Mandate
- **Horizontal Flipping Is Strictly Prohibited:** Video clips must **NEVER** be flipped horizontally via CSS, Remotion (`scaleX(-1)`), FFmpeg (`hflip`), or selfie mirror effects.
- **Prompt Guard:** Never include words such as `"mirror"`, `"selfie reflection"`, `"looking into a bathroom mirror"`, or `"inverted camera"`.

### Law 3: The Bindi Rule
- **Ethnic / Traditional Attire (Saree, Dupatta, Pujas):** A small, deep crimson/red circular bindi is **MANDATORY** on her lower forehead.
- **Contemporary Casual Attire (Kurti, Jeans, Cafe Tunic):** The forehead must remain completely **BARE** (no bindi).

### Law 4: The Linguistic Boundary Law
- **On-Screen Burned-In Text:** **ENGLISH ONLY.** All Remotion title banners, lower thirds, subtitles, and outro cards must be rendered in English.
- **Audio & Captions:** Bengali and Hindi are fully authorized for background vocal tracks, dialogue voiceovers, and Instagram caption text.

---

## 3. Continuity Checklist for Google Flow Ingestion

Before any raw clip is accepted into production, run the 7-Point Continuity Checklist:

1. [ ] **Facial Identity:** Does the subject's face match `Woman_wearing_saree_portrait_13798ce2_2K.jpg`?
2. [ ] **Beauty Mark Verification:** Is the mole on the left cheek (viewer's right in frontal angles)?
3. [ ] **Hair Consistency:** Is the hair espresso-black/dark brown with loose natural waves, parted to her right?
4. [ ] **Eye Color & Expression:** Are the eyes warm amber-brown with natural double eyelids?
5. [ ] **Anatomical Physics:** Are fingers, teeth, and hands rendered with natural anatomy (5 fingers, natural nail beds)?
6. [ ] **Lighting & Skin Texture:** Does the skin possess realistic pores and warm golden undertones without plastic sheen?
7. [ ] **Cultural Integrity:** Are the setting and clothing authentically styled without stereotypical caricatures?
