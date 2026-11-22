# Google Flow Prompt Guide — Sana Video Generation

**Production Prompt Standards for Photorealistic, Continuity-Locked Raw Footage**

---

## 1. Prompt Architecture Formula

Every Google Flow prompt for Sana must follow this structured 5-layer formula:

```
[Layer 1: Subject Canon] + [Layer 2: Setting & Atmosphere] + [Layer 3: Exact Action] + [Layer 4: Cinematography & Lighting] + [Layer 5: Negative / Quality Anchors]
```

---

## 2. Mandatory Core Subject Block (Copy verbatim in every prompt)

> **Core Subject Block:**  
> *"Cinematic raw footage of a 24-year-old Bengali woman named Sana, softly oval face, warm almond-shaped dark brown eyes with natural depth, naturally full dark brown eyebrows, long dark espresso wavy hair falling naturally past shoulders with realistic hair texture. Fair warm-neutral complexion with authentic human skin pores and soft natural lighting. Distinct permanent small flat dark-brown beauty mark on her left cheek, 1.5cm below outer corner of her left eye (visible on viewer's right in frontal angles)."*

---

## 3. Shot Parameter Specifications

### 3.1. Character Styling & Wardrobe
- State exact clothing items, textile type (cotton, linen, silk), color, and fit.
- State accessories: minimal oxidized silver earrings, vintage watch, or leather tote bag.
- State expression: subtle wry smile, calm observant eyes, gentle curiosity.

### 3.2. Environmental Context
- State specific Kolkata-inspired settings (e.g., College Street vintage bookstalls, North Kolkata colonial balcony with green shutters, tram window seat, roadside earthen tea stall).
- Specify weather (warm late afternoon sunlight, rainy monsoon overcast with wet pavement reflections, crisp winter morning mist).

### 3.3. Action & Kinematics
- Avoid vague prompts like *"Sana is having fun"*.
- Use specific physical actions: *"She slowly lifts a small terracotta clay tea cup with both hands, steam rising into the cool air, taking a gentle sip while looking thoughtfully towards the street, unhurried natural movement."*

### 3.4. Cinematography & Lens Physics
- **Aspect Ratio:** Vertical 9:16 portrait.
- **Shot Type:** Cinematic Medium Close-Up or Eye-Level Medium Shot.
- **Lens:** 35mm / 50mm prime lens feel, shallow depth of field (f/2.0), organic filmic background blur.
- **Lighting:** Warm golden hour backlighting creating soft amber rim light on hair strands, natural skin diffusion.

### 3.5. Mandatory Negative Constraints
> *"--no porcelain plastic skin, airbrushed beauty filter, missing beauty mark, mirrored face, exaggerated wide eyes, robotic jerky motion, deformed hands, extra fingers, cartoonish CGI look, blurry facial details, unnatural neon saturated colors."*

---

## 4. Multi-Clip Sequence Protocol

When generating a multiple-shot Reel:
- Generate each shot as an independent, distinct Google Flow prompt.
- Retain identical wardrobe, hairstyle, and lighting specifications across all prompts in that sequence.
- Never expect the generator to infer continuity from a previous generation.
