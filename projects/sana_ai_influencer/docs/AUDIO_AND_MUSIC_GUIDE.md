# Audio & Music Guide — Sonic Identity & Licensing

**Acoustic Architecture, Sound Design Standards, and Rights Compliance**

---

## 1. Sonic Identity & Musical Palette

Sana's soundscape is warm, acoustic, organic, and evocative:
- **Acoustic Guitar & Piano:** Gentle fingerpicking, reflective chords, slow indie progressions.
- **Traditional Bengali Instruments (Modern Treatment):** Subtle esraj, bansuri (bamboo flute), or dotara woven into modern lo-fi or indie-folk beds.
- **Environmental Sound Beds (Essential Layer):**
  - Rain on tin roofs and puddles
  - Distant clanging of tram bells
  - Street vendor calls and gentle afternoon chatter
  - Teaspoon stirring sugar in roadside clay cup
  - Rustling of old book pages on College Street

---

## 2. Audio Engineering Standards

| Parameter | Standard Target | Enforcement Tool |
|---|---|---|
| **Integrated Loudness** | $-16.0\text{ LUFS} \pm 1.0\text{ LUFS}$ | FFmpeg `ebur128` |
| **Loudness Range (LRA)** | $\le 10.0\text{ LU}$ | Dynamic compression |
| **Maximum True Peak** | $-1.5\text{ dBTP}$ | Limiter |
| **Voiceover / Speech** | $-12.0\text{ to } -14.0\text{ LUFS}$ | Crisp center presence |
| **BGM Ducking** | Attenuate by $-14\text{ to } -18\text{ dB}$ under speech | Remotion `interpolate()` |
| **Audio Sample Rate** | $48,000\text{ Hz}$ (48 kHz), Stereo 16-bit | High-quality master |

---

## 3. Licensing & Copyright Compliance

- **Permitted Music:** Only tracks with documented royalty-free commercial licenses, Creative Commons Attribution rights, or verified studio-licensed library tracks may be used.
- **Verification:** Every audio asset must be registered in `source_assets/sana_ai_influencer/audio/` with its source URL, license type, and creator attribution.
- **Instagram Native Audio Pairing:** When publishing to Instagram, the post can also be paired with trending in-app audio while retaining Sana's ambient sound design bed for maximum reach.
