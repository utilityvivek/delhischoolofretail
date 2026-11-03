# Luxury course: narration and documentary guide

How Course 12 ("Luxury Retail: Service Beyond Selling") is narrated, animated and voiced. The owner generates
the voice in ElevenLabs with a male narrator (changed from female on 2026-11-02); Claude writes the script, then builds the video on the audio. Lessons 2 and 3 use Anant; from lesson 4 the owner's takes use the ElevenLabs voice Babli.

## 1. How we teach (the audit, in short)

| Principle | What it means for our lessons | Source |
| --- | --- | --- |
| One idea per lesson | Each topic = one lesson, about 2 to 3 minutes | Microlearning practice (vendor guidance; test against our completion data) |
| Conversational voice | "Aap" and "kijiye", short spoken sentences, no textbook Hindi | Mayer: personalization principle |
| Natural human-sounding voice | Pick a warm, natural male voice, not a robotic one | Mayer: voice principle |
| Signaling | The word on screen is the word being spoken (chapter cards, highlighted keywords) | Mayer: signaling principle |
| Segmenting | 2 to 4 chapters per lesson, each with a chapter card | Mayer: segmenting principle |
| Coherence | No decorative text; captions carry the full words, the screen carries only the key word | Mayer: coherence / redundancy |
| A real moment first | Cold open: a store moment that goes wrong, then the question "Galti kahaan hui?" | Documentary craft: cold open and driving question |
| Follow one person | One client advisor per lesson carries the story; the wrong way, then the right way | Documentary craft: a character as the spine |
| Recap | One closing line with 3 to 4 contrasts the learner can repeat on the floor | Retrieval and repetition |

## 2. The documentary look (Remotion "doc" mode)

- Letterbox, film grain, slow camera pushes on illustrated store shots, plain subtitles.
- Structure: **cold open** (the wrong way) → **title** → **chapters** (one per idea, with a chapter card) →
  **the same moment, done right** → **recap card**.
- Devices already built: freeze-frame with callouts, rewind, split screen (Galat / Sahi), pinned memo,
  research bars, handover slip, phone close-up. A **luxury boutique set** (glass cases, seating corner, service
  tray, soft light, private viewing room) will be built once and reused for all 16 lessons.
- Pace is slower than the billing lessons: fewer pop-ups, longer holds, calm music. Luxury should feel unhurried.

## 3. Script rules for the narrator

- The narrator is third person ("Neha kehti hain") and never says "main" about himself, so the scripts work with a male or female voice.
- Quoted lines from characters are read as quotes ("Neha kehti hain: '...'").
- Lines of 8 to 20 words, one thought each. A `[pause]` between every line (needed to time the video).
- Devanagari for the voice (better pronunciation), Roman Hinglish for the captions.
- English retail words stay English in Devanagari spelling: क्लाइंट, सर्विस, वैल्यू, डिस्काउंट.
- Numbers are written out in words. No slang or colloquial words ("maal" etc.).
- Audio tags: only **[calm] [warmly] [serious] [confident]**. Others add hums and breaths.

## 4. Your ElevenLabs steps (per lesson)

1. Open the lesson's prompt file: `videos/public/lessons/<slug>/voiceover.elevenlabs-prompt.txt`.
2. Text to Speech → model **Eleven v3** (or v4 if available) → your chosen **male** voice.
   Suggested voice character: Hindi-native, warm, calm, unhurried, mid-low pitch, documentary narrator (not an energetic promo voice). Stability: **Natural**.
3. Paste the whole prompt exactly as it is, including the tags and every `[pause]`.
4. Generate, listen once. Check: no skipped line, numbers read correctly, no hums between lines.
5. Download **MP3** and send it in chat, with the lesson name (e.g. "luxury-alag audio").
6. Use the **same voice and settings for every lesson** in the course, so the series sounds like one narrator.

What happens next: I clean the gaps between lines, time every caption and scene from the pauses, build the
scenes, render landscape + reel, and send both MP4s with the ebook.

Optional, more precise timing: if you also generate in the ElevenLabs workspace connected to this session, I can
run a free word-level alignment on it. Otherwise I time from the pauses, which works because of the `[pause]` tags.

All 16 scripts: `curriculum/luxury-scripts.md`; prompt files in each lesson folder and zipped as `out/luxury-prompts.zip`.

## 5. Lesson 1 script: "What Makes Luxury Retail Different" (luxury-alag)

Captions (what appears on screen). The voice prompt is the Devanagari version in `voiceover.elevenlabs-prompt.txt`.

| # | Tag | Line | Scene plan |
| --- | --- | --- | --- |
| 1 | serious | Ek watch boutique. Arjun andar aate hain, aur ek associate turant kehta hai: 'Sir, kya chahiye? Aaj offer bhi chal raha hai.' | Cold open: boutique, rushed associate, bubble |
| 2 | calm | Arjun muskuraate hain, do minute ghoomte hain, aur chale jaate hain. Galti kahaan hui? | Arjun leaves; freeze-frame, "Galti kahaan hui?" |
| 3 | confident | Yeh tareeka ek busy supermarket mein chal sakta hai. Par luxury retail ke niyam alag hain. | Split: supermarket rush vs quiet boutique; title card |
| 4 | calm | Luxury retail mein customer ko client kehte hain. Kyunki yahan rishta ek bill ka nahi, saalon ka hota hai. | Word card: Customer → Client; a timeline of years |
| 5 | warmly | Pehla fark: kam clients, par har client khaas. Din mein gine-chune log aate hain, aur har visit maayne rakhti hai. | Chapter 1 card; footfall dots: few, each glowing |
| 6 | calm | Kai baar client aaj nahi khareedta. Woh dekhta hai, samajhta hai, aur bharosa banne par wapas aata hai. Yeh bhi ek safal visit hai. | Visit, visit, purchase: a trust meter filling |
| 7 | confident | Doosra fark: client sirf product nahi khareedta. Woh craftsmanship, brand ki kahani, aur aapki service khareedta hai. | Chapter 2 card; watch close-up with three labels |
| 8 | calm | Isliye jaldi nahi, dhyaan. Client ko time dijiye, aaram se baithne dijiye, aur unki baat poori suniye. | Seating corner, service tray, slow push |
| 9 | serious | Teesra fark: baat discount se shuru nahi hoti. Kai luxury brands discount dete hi nahi. Value samjhaana aapka kaam hai. | Chapter 3 card; "Offer?" struck, "Value" in lime |
| 10 | calm | Chautha fark: sale ke baad rishta shuru hota hai. Servicing, follow-up, aur khaas mauke par client ko yaad rakhna, sab isi ka hissa hai. | Chapter 4 card; client book pages: service date, anniversary |
| 11 | warmly | Ab wahi moment, sahi tareeke se. Arjun andar aate hain. Neha eye contact ke saath muskuraati hain, aur shaanti se kehti hain: | Rewind effect; same boutique, Neha |
| 12 | warmly | 'Good evening, sir. Aaram se dekhiye. Koi khaas occasion hai, ya aap apne liye dekh rahe hain?' | Neha's bubble |
| 13 | calm | Neha poori baat sunti hain, sirf do watches dikhaati hain, aur har ek ki kahani batati hain. Arjun us din nahi khareedte, par Neha ka naam yaad rakhte hain. | Two watches on a tray; Arjun leaves smiling |
| 14 | confident | Kuch hafton baad, Arjun apni anniversary ke liye wapas aate hain, seedhe Neha ke paas. Yahi luxury retail hai. | Calendar flips; Arjun returns |
| 15 | confident | Yaad rakhiye: transaction nahi, rishta. Jaldi nahi, dhyaan. Discount nahi, value. Aur sale ke baad bhi, saath. | Recap card, four contrasts |

About 300 words, roughly 2 minutes 20 seconds at a calm pace.

**Claims for the owner to check:** "Kai luxury brands discount dete hi nahi" is a general industry statement, not a
rule for every store. Everything else is practice, not fact.
