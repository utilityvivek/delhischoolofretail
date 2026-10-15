# Pehle 10 second: Sarvam Bulbul script

`npm run voice -- pehle-10-second` reads all of this from `lesson.json`
(the `say` field of each line). This sheet is for auditioning speakers in the
Sarvam playground and for reviewing the read.

**Settings:** model `bulbul:v3` · language `hi-IN` · temperature 0.75 · base pace 1.0
**Speaker:** `shubh` is a placeholder. Audition 2–3 warm voices on lines 1, 15 and 18,
then set `voice.speaker` in `lesson.json`.

Bulbul has no emotion tags, so the direction is written into the text
(punctuation, `…` for held beats) and into each line's pace and pause.
Hindi words are written in Devanagari so Bulbul pronounces them naturally;
English words like सेल, स्माइल and ग्रीट are spelled the way store staff say them.

| # | Pause before | Pace | Bulbul text (`say`) | Direction |
|---|---|---|---|---|
| l1 | — | 0.95 | कस्टमर दुकान में आया… और आपने देखा तक नहीं? | curious, a little teasing; real question lift |
| l2 | 0.35 | 1.0 | बस। वहीं पे सेल हाथ से निकल गया। | let-down, a small sigh on "बस" |
| l3 | 0.5 | 1.0 | कस्टमर पहले दस सेकंड में ही डिसाइड कर लेता है… | warm, explaining; hold the "…" |
| l4 | 0.2 | 0.92 | यहाँ मेरा स्वागत है, या नहीं। | softer, slower: this is the insight |
| l5 | 0.35 | 1.0 | तो इन दस सेकंड में, सिर्फ़ तीन काम करने हैं। | encouraging, "it's easy" |
| l6 | 0.35 | 1.05 | एक: काम रोको, और नज़र उठाओ। | upbeat, counting |
| l7 | 0.35 | 1.05 | दो: एक असली सी स्माइल। | smiling while speaking |
| l8 | 0.35 | 1.05 | तीन: प्यार से ग्रीट करो। नमस्ते जी, आइए! | cheerful; act the greeting |
| l9 | 0.6 | 1.0 | एक एग्ज़ाम्पल देखते हैं। | storytelling shift |
| l10 | 0.35 | 1.0 | संडे की भीड़, साड़ी की दुकान। रितु साड़ियाँ फ़ोल्ड कर रही है। | scene-setting, busy |
| l11 | 0.35 | 1.0 | एक आंटी अंदर आती हैं, थोड़ा वेट करती हैं… | slowing, tension |
| l12 | 0.35 | 0.9 | और चुपचाप बाहर चली जाती हैं। | quiet, disappointed |
| l13 | 0.6 | 1.0 | अब वही सीन, दूसरी बार। | brightening |
| l14 | 0.35 | 1.0 | रितु साड़ी रखती है, नज़र उठाती है, और स्माइल करके कहती है: | building |
| l15 | 0.35 | 0.95 | नमस्ते आंटी, आइए! आराम से देखिए, मैं यहीं हूँ। | warm and welcoming: the emotional peak |
| l16 | 0.35 | 1.0 | आंटी रुक जाती हैं। और शॉपिंग शुरू। | happy payoff |
| l17 | 0.5 | 1.0 | और हाँ, ग्रीट करके पीछे मत पड़ो। थोड़ी स्पेस दो। | friendly, practical |
| l18 | 0.7 | 0.92 | तो याद रखो: पहले दस सेकंड में, नज़र, स्माइल, नमस्ते। | slower, warm, land each word |
| l19 | 0.35 | 0.9 | बाकी सब, उसके बाद। | smiling sign-off |

If a word comes out wrong, change only that line's `say` and re-run. The other
lines are cached.
