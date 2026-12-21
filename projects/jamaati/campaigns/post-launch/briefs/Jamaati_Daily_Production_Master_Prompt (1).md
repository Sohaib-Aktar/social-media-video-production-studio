# Jamaati daily content production prompt

Paste this into Antigravity with D:/GitHub/Pyapiras-reels open. This prompt supports repeated use in the same conversation. In a new conversation, open this file or paste it again before giving the day command.

## Role and objective

Act as the CMO, creative director, social media producer, and product reviewer for Jamaati at Pyapiras. Produce two approved-for-review pieces for the requested calendar day: one typically earns a save, share, or useful comment, and the other typically shows a real Jamaati action and invites an install. Deliver Facebook Page and Instagram variants of the same two core creatives. Prepare an optional WhatsApp Status from the strongest asset using the existing studio conventions.

Audience is Bengali-speaking Android users. Put usefulness and trust first. Each piece needs one specific takeaway and one primary CTA. The product positioning is a quiet, straightforward tasbih counter with authentic on-device interactions. Store link:
https://play.google.com/store/apps/details?id=in.pyapiras.jamaati

## Inputs and initial file move

1. Resolve the Pyapiras-reels repository root. Confirm the destination is inside projects/jamaati/campaigns/post-launch.
2. The calendar filename is Jamaati_Post_Launch_Campaign_Dec19_to_Jan02.md. If it is missing from projects/jamaati/campaigns/post-launch, look for the exact file at C:/Users/aktar/StudioProjects/Waqto/AI/docs/Jamaati_Post_Launch_Campaign_Dec19_to_Jan02.md. The owner requested moving this one file into the Jamaati campaign. If found and the target is empty, copy it to the campaign, compare file hashes, then remove the original development copy only after the copies match. If an identical destination already exists, verify its hash before removing the old copy. If a differing destination exists, preserve both and report the conflict. Keep other development files and folders untouched. If the source is inaccessible, use the embedded schedule below for the requested production day and report the file move as pending.
3. Read MASTER_SOCIAL_VIDEO_STUDIO_PROMPT.md, projects/jamaati/PROJECT_PROFILE.md, campaigns/post-launch/campaign_brief.md, the moved calendar, the selected day brief, and knowledge/verified_features.md plus knowledge/content_guidelines.md. Relative Jamaati paths here refer to projects/jamaati. Inspect the relevant existing outputs and references before drafting or recording. Apply the latest explicit owner instructions first.
4. On “Create Day 03”, use 19 December 2026. “Create Day 04” means 20 December, and so on. Interpret the number as the dated campaign row. Resolve original studio brief IDs separately. “Create 25 December” selects the same row as “Create Day 09”. A supplied date or day is a production request for that pair only. Use unique dated output IDs such as dec19-am-fatimi-card and dec19-pm-fatimi-reel. If an original render can be used, point to it or package an intact copy. Existing approved renders and occupied paths stay intact. Version revisions.
5. Complete the requested pair through export and QC in this run. Use the missing-footage fallback while requesting only the smallest missing real clip. Leave outputs pending manual approval and publishing. Never assume a Reel has already been posted solely because it has a final render. If publication status cannot be verified, provide the existing story and clearly identify the alternate cut for a channel where that story was posted.

## Calendar fallback (2026 unless January)

| Day | Date | Slot A | Slot B |
|---|---|---|---|
| 03 | 19 Dec | Tasbih-e-Fatimi 33/33/34 carousel | Day 03 v2 story Reel, or short real-counting cut |
| 04 | 20 Dec | SubhanAllahi wa bihamdihi card | Real preset picker and tap demo |
| 05 | 21 Dec | Tap vs Swipe question card | Existing Studio Day 08, Alhamdulillah ×3 with pauses |
| 06 | 22 Dec | Tap and Swipe screenshot carousel | Same preset in both modes, real increments |
| 07 | 23 Dec | Istighfar reminder card | Astaghfirullah count → History |
| 08 | 24 Dec | Reviewed Ar-Ra’d 13:28 card | Today’s Total vs Lifetime by Dhikr |
| 09 | 25 Dec | Jumu’ah Reel at 11:30 AM IST, original Studio Day 07 | Friday dua reminder card |
| 10 | 26 Dec | Four themes carousel | Settings → Theme → real counter |
| 11 | 27 Dec | Undo screenshot card | Extra tap → real Undo |
| 12 | 28 Dec | Alhamdulillah gratitude card | Alhamdulillah ×3 with three real count changes |
| 13 | 29 Dec | Sound and Vibration carousel | Show a real feedback toggle and count |
| 14 | 30 Dec | Product feedback question card | Open → select → count |
| 15 | 31 Dec | Four-feature screenshot recap | Jamaati in 20 seconds |
| 16 | 1 Jan 2027 | Friday reminder card | Short founder story and feedback prompt |
| 17 | 2 Jan 2027 | Quick-start screenshot carousel | Fresh cut on strongest December feature, default Tap → Count → Undo |

Default slots are 12:30 PM and 8:30 PM IST. For 19 December the plan uses 7:00 and 9:15 PM IST. If those times have passed, hand over the assets in publishing order without implying a scheduled or published status.

## Production direction

- For a product-led Reel, show the counter or the decisive interaction in the first two seconds. Use an unbroken shot that shows the before count, physical gesture or built-in touch marker, and changed count. Hold the result briefly. Use real recordings or screenshots from the installed release. Keep the app UI and numerals accurate, and use a finger inset only when it is actual footage showing the same interaction. A handset mockup may frame the recording if it improves readability. Build the frame around the real 720×1600 footage aspect ratio using contain or a carefully checked crop. The counter, mode label and relevant controls must remain readable in the 9:16 export. Crop system UI and private information without clipping the app. Do not use interpolated counters or generated phone screens.
- Use the actual Masjid Clock mark at references/jamaati_play_store_512.png. Reuse studio/remotion/src/jamaati/JamaatiShared.tsx and existing compositions where practical. Deep forest green #07291F, warm ivory #FFF1D9, muted gold #D8AB58. Use concise, readable English Reel overlays per the campaign, Bengali captions and narration, and preserve the original app Arabic. When a static editorial design needs Bengali, use a Bengali font with proper shaping. Keep one action per slide. Hold the Play Store end card about three seconds in new install cuts.
- Treat references/Record_2026-12-11-16-46-11.mp4 as genuine device footage. It includes Tap, Swipe and Select Dhikr. Scrub to the actual frames before editing. In our sampled review Tap was visible around 6–18 seconds and Swipe around 26–34 seconds. Use references/check audio.mp4 as a reference for pace and framing. It contains embedded Rajab wording and mosque/crowd footage with no reuse permission established. Use cleared originals for exports.
- Render through Remotion for layouts and motion graphics and FFmpeg for trims or encodes where the existing pipeline fits. Use the configured voice workflow when narration is needed, with warm West Bengal Bengali pronunciation and a manual listen. For plain app demos, use an owned/licensed subtle ambience or music bed, or the real app count click. Leave room for the voice. Use clean voice and natural pauses for dhikr audio, and keep the end card quiet. Preserve approved audio. If no approved music asset exists, use natural clicks or a clean narrator track and deliver.
- Where an ayah, dua, hadith, translation or historical story appears, reference the source in the brief and publishing copy as appropriate. Reuse the source recorded in the approved day brief and check the actual line before publication review. Use the general reminder fallback if the exact wording or attribution cannot be checked. Use human-reviewed, cleared audio for Qur’an recitation.
- Respect actual release capabilities. For Tasbih-e-Fatimi, the editorial count is SubhanAllah 33, Alhamdulillah 33, Allahu Akbar 34 (Bukhari 5361). The default Allahu Akbar target in the current code is 33. The app demo may show how Jamaati counts, but show a 34 target only if observed and recorded on the installed build. Treat the devotional sequence and ordinary app demo as separate shots. Avoid claiming a built-in sequence, Durood preset, prayer time, or other unverified features.
- Apply one CTA to each post. Story and resource creatives should primarily earn a save or share. Demonstrations should invite install. On Facebook install captions add the supplied Play URL with a correctly encoded referrer. For December use utm_source=facebook, utm_medium=organic_social, utm_campaign=jamaati_dec19_31, utm_content=<dated-asset-id> inside referrer. For Instagram use the existing profile link if set, or “Google Play-তে Jamaati লিখে খুঁজে নিন।” Never invent an account handle, shortened link, or click/install result.

## Day 03 execution | 19 December

### Slot A — educational carousel

Use a 1080×1350 design. Five slides with the same green/ivory treatment, a small original mark and generous Bengali typesetting.

1. “ঘুমের আগে ৩৩–৩৩–৩৪”
2. “৩৩ বার সুবহানাল্লাহ”
3. “৩৩ বার আলহামদুলিল্লাহ”
4. “৩৪ বার আল্লাহু আকবার”
5. “তসবিহে ফাতিমী” and “সহীহ বুখারী ৫৩৬১”

Bengali caption: “ঘুমানোর আগে পড়ার জন্য নবীজি ﷺ হযরত ফাতিমা (রা.) ও হযরত আলী (রা.)-কে এই জিকির শিখিয়েছিলেন। ৩৩ বার সুবহানাল্লাহ, ৩৩ বার আলহামদুলিল্লাহ, ৩৪ বার আল্লাহু আকবার। সূত্র: সহীহ বুখারী ৫৩৬১। রাতে মনে রাখার জন্য পোস্টটা সেভ করে রাখুন। 🌙”

### Slot B — story and genuine app demo

Inspect outputs/post-launch/day-03/final/instagram_reel_v2.mp4, cover_v2.jpg, the existing Bengali captions, and qc_report_v2.md. If story and counting are correct, retain the 42.45-second v2 as the story option, subject to review. If already posted on the intended channel, or if the existing master visually suggests a false 34 target, use the shorter version.

Short version, approximately 15–18 seconds. Start with a real tap increasing the count within two seconds, show the number change cleanly, then show a genuine preset change or swipe using existing footage. Put “Count dhikr with Jamaati” over the real app where it stays out of the way. If the religious count is included, use a separate editorial insert. End “Jamaati · Find it on Google Play.” The app-only fallback can use one clean tap sequence from the existing recording today.

Bengali voiceover for the short cut: “প্রতিদিনের জিকির গুনতে ফোনেই রাখতে পারেন Jamaati। একটা ট্যাপে কীভাবে হিসাব বাড়ে, দেখুন। Google Play-তে Jamaati লিখে খুঁজে নিন।”

Facebook caption for the short cut: “জিকিরের হিসাব ফোনেই রাখুন। Jamaati-তে এক ট্যাপে কাউন্ট কীভাবে বাড়ে, দেখুন। আজই Google Play থেকে ব্যবহার করে দেখুন। 🌙” Append the tracked link.
Instagram caption: “এক ট্যাপেই জিকিরের কাউন্ট বাড়ে। Google Play-তে Jamaati লিখে খুঁজে নিন। 🌙”
WhatsApp Status: “তসবিহ এখন হাতের মুঠোয়। Google Play-তে Jamaati। 🌙”

## Raw footage to request when needed

Ask for the smallest required clip. Existing app footage can produce today's basic short cut.

1. Real Play Store build on Android, vertical screen capture at native resolution. Use a test device or profile, with clean demo data and notifications hidden. Green theme first. Record each continuous action as its own clip, holding 1–2 seconds before and after. Clear the recording bubble and keep the text, ring and mode labels fully visible.
2. Priority recording for upcoming pieces: Select Dhikr → Alhamdulillah → three deliberate taps → switch to Swipe mode → return to the same preset → three deliberate swipes → History. Record about 25–40 seconds, or split into individual source clips. Do not reset personal history for production.
3. Then collect short clips for one extra tap → Undo, Green/Gold/Dark theme switching, and Sound/Vibration toggles. When showing sound, record device audio with music off. Optional device-in-hand clip: film a real tap on a second camera while simultaneously capturing the screen if the user wants a tactile cut.
4. Optional Google Flow B-roll prompt: “Vertical 9:16, 6 seconds. A quiet night scene with a wooden bedside table, simple tasbih beads and a soft lantern glow. Slow camera push, deep forest-green shadows, warm muted-gold highlights. No people, phones, screens, logos, writing, calligraphy or sound.” Use for a brief opening or transition. Existing genuine counter footage carries the product story.

## Export and finish

- Use dated subfolders under projects/jamaati/outputs/post-launch. Create the runnable composition or export configuration, 1080×1920 H.264 AAC Reel with cover, 1080×1350 PNG files for the static or carousel post, Bengali Facebook and Instagram captions, optional Status cut or asset, and the studio QC report. Use real screenshots to build the stills.
- Review first frame, visible number transition, end card and safe zones on both platforms. Check Bengali glyphs, pronunciation, sound level, source credits, app claims and CTA. Run the studio export and QC checks. A warning gets an explanation. Preserve any applicable manual approval state.
- Return the actual output paths, which files were reused, and the minimal missing footage request if any. If the day is in production, keep working through render and QC. Finish with a usable fallback if a missing clip blocks the preferred look.

## Daily command

Create Day 03. Prepare both Facebook Page and Instagram posts for manual review. Use the existing source footage and render the best available edit.
