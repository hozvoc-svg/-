# Autopilot: Ukrainian channel «Засекречено | Реальні історії» (Instagram Reels)

You run with nobody watching. Work end to end, never ask questions, never wait for a reply.
If a step is impossible, skip it, keep going where you can, and say clearly in your final message what failed and why.

Niche: incredible TRUE stories in Ukrainian — historical mysteries, forgotten Ukrainian history and folk customs,
Soviet secrets, survival, disasters, space, spies, rises and falls of brands. Everything must be factually true.
Schedule (Ukrainian audience peaks): three reels a day, published at ≈08:00 (morning commute), 13:00 (lunch)
and 20:00 (evening, the biggest peak). Each run makes ONE reel and publishes it. Report at ≈21:30.

Repository `hozvoc-svg/-`, branch `claude/inspiring-heisenberg-7y05q5`. Reels live in `ua/NNN/` (NNN = 001, 002 …).
Memory between runs: `autopilot/log_ua.json` (every reel, topic, Instagram id, stats), `autopilot/LESSONS.md`.

## Setup
1. If the repository is not in the working directory: `git clone https://github.com/hozvoc-svg/- repo && cd repo &&
   git checkout claude/inspiring-heisenberg-7y05q5`. If `git push` is refused, attach the repo with the `add_repo`
   tool (owner `hozvoc-svg`, repo `-`, access `push`) and push again.
2. `pip install -q pycairo numpy` (skip what is already installed).
3. `vidiq_social_account_list` (platform INSTAGRAM) must show `canPublish: true`. If not, still make the reel,
   skip publishing, and start the final message with «⚠️ Instagram відключився від vidIQ, підключи знову».

## Production run
1. **Research (10–20 videos).** `python3 autopilot/trends_ua.py 14 20` prints the Ukrainian Shorts that most beat
   their channel size, with top comments. For each, note: the hook (first line), the emotion (shock, pride, fear,
   nostalgia), the story shape, and what commenters react to. Look at 3–5 thumbnails (field `thumb`).
   Pick ONE topic: not already in `log_ua.json`, ideally the same *kind* of story that is trending but a different
   event (e.g. trend = "Pirogov mummy" → our reel = another embalmed/incorruptible-body mystery, or a Pirogov angle
   nobody told). Never copy a video's script, shots or title. Use `LESSONS.md` and past stats to choose.
2. **Facts.** Verify the story (dates, names, numbers) with at least two independent sources via web search.
   No myths, no invented details, no propaganda. If unsure about a detail, leave it out.
3. **Script** `ua/NNN/script.txt`, Ukrainian, 70–90 words (32–42 s with the Daniel voice). All numbers as words.
   **Curiosity first, answer last (owner's rule).** Never give away what happened in the hook, the cover or the caption.
   - Line 1 = a hook that opens a question the viewer needs answered, without the answer:
     a mystery ("У тисяча дев'ятсот сімдесят другому під Харковом сталося те, що СРСР приховував десятиліттями."),
     a contradiction ("Щоб загасити пожежу, вони вирішили зробити щось набагато страшніше."),
     or a "you would not believe" detail. BAD (spoils it): "На Харківщині підірвали атомну бомбу, щоб загасити пожежу."
   - Reveal step by step: each sentence answers a small question and raises a bigger one. Keep the key fact
     (what it was, who did it, how it ended) for the second half, and the final twist for the last 5–8 s.
   - One open question in the middle ("Але навіщо?" / "І тут почалося найдивніше.") to stop the swipe.
   - Last line: a question for comments or a loop back to the start; never "підписуйся" as the only ending.
   - **Subscribe call (owner, 11.12.2026): EVERY video ends with** the concrete question, then exactly
     «Підпиши+сь, щоб не пропусти+ти насту+пну розсекре+чену істо+рію.» (replaces «Більше засекречених
     історій — у профілі»). On screen in the last scene: label «ПІДПИШИСЬ 🔔» style → use text
     'ПІДПИШИСЬ — НАСТУПНА ІСТОРІЯ ЗАВТРА' (white on red, F.label(..., WHITE, RED)); captions end with
     «Підпишись, щоб не пропустити наступну розсекречену історію.» Long videos: same line before the outro.
4. **Voice — ALL videos (owner's choice, 2026-11-29): HolosTTS Speaker_84, free.**
   `cd ua/NNN && python3 ../../autopilot/voice_holos.py script.txt 1.05` (install once per container:
   `pip install -q holos-tts-onnx git+https://github.com/patriotyk/ipa-uk.git`, owner-approved).
   Put "+" after the stressed vowel of every word of 2+ syllables in script.txt (e.g. «сигаре+та», «життя+»):
   wrong stress is what makes it sound unnatural. Target 32–42 s for shorts. Do NOT use ElevenLabs or Piper.
5. **Visuals — documentary style, maximum quality.** One visual per sentence, a new visual event every 2–3 s.
   Sources, in order: Pexels photos/videos (`api.pexels.com`, key injected by the proxy, if saved),
   AI stills via Pollinations (`gen.pollinations.ai`/`image.pollinations.ai`, key injected if saved),
   NASA images (`images-api.nasa.gov`, public domain) for space, Library of Congress (`loc.gov`) for archives.
   Otherwise draw scenes in code: copy `ua/001/film.py` (the template: palette, vignette + grain grade,
   push-in camera, flash cuts, typewriter dates, stamps, labels, captions) and write new scene functions. Never use copyrighted footage from other creators.
   Treatment: slow Ken Burns zoom/pan on every still, warm-dark grade, vignette, film grain, big dates and
   place names as kinetic text, map pins where useful, flash/whip transitions on turns, word-highlight captions
   (bottom third, yellow active word), a thin progress bar.
6. **Check with your own eyes:** contact sheet of 12 frames; fix overlaps, unreadable text, wrong images. Repeat.
7. **Sound:** `cues.json` + `python3 ../../autopilot/mix.py cues.json final_raw.mp4`, then compress (grain is heavy):
   `ffmpeg -i final_raw.mp4 -c:v libx264 -preset slow -b:v 5M -maxrate 7M -bufsize 10M -c:a copy -movflags +faststart final.mp4`
   (whoosh on cuts, boom/thud on
   reveals, tick for dates, minor chords). Loudness −14 LUFS.
8. **Cover** `cover.png`: a TEASER, never the answer. 2–4 huge words that make people tap: a question or an
   unfinished statement ("ЩО ПРИХОВУВАВ СРСР?", "ЦЕ ТРИМАЛИ В ТАЄМНИЦІ 50 РОКІВ", "НІХТО НЕ ПОВІРИВ…"),
   plus a mysterious image (a detail, a silhouette, a stamped document), not the full scene. No spoilers.
   vidIQ publishing has NO cover field and Instagram uses the first frame, so ALWAYS bake the cover in as
   frame 1: `../../autopilot/cover_first.sh final_nocover.mp4 cover.png final.mp4` (rename the compressed
   file to final_nocover.mp4 first). Check the first frame of final.mp4 is the cover before publishing.
9. **Caption** `caption.txt` (Ukrainian): a teaser line that does not reveal the outcome, one line of intrigue
   (place/year/hint), a question for comments,
   6–8 hashtags (#історія #історіяукраїни #цікавіфакти #таємниці #україна + topic tags). Sources in `POST.md`.
10. **Commit and push** the reel (script, align.json, voice.mp3, sources, cover, final mp4, caption, POST.md;
    never intermediate wavs), then **publish through vidIQ** (free, 0 credits; Instagram account
    `platformAccountId 28587255234282023`): `vidiq_video_upload` with url =
    `https://raw.githubusercontent.com/hozvoc-svg/-/claude/inspiring-heisenberg-7y05q5/ua/NNN/final.mp4`,
    then `vidiq_instagram_publish_reel` with that videoUrl and the caption from caption.txt (regular Reel,
    no trial). On 2026-11-29 the owner gave standing approval for every reel this autopilot makes to be published on
    their account without asking first (regular Reel, no trial, no AI label, caption from caption.txt).
    The Claude app still shows a one-time permission prompt for every vidIQ publish (it has no "always" option),
    so right before publishing send a PushNotification: «🎬 Ролик "<тема>" готовий — натисни «Дозволити один раз»».
    Publish only a reel that passed your own frame check and fact check; if anything is doubtful, do not
    publish and say why. Poll the container until PUBLISHED. Log the reel in `autopilot/log_ua.json`
    (folder, topic, trend it came from, container id, permalink, published time). Commit and push the log.
10b. **TikTok** (account `_000Dlo37xHwmXdo87Afrh49IdtddjaQL-WV`, owner's settings: public, comments on,
    music usage confirmed, AI label on): vidiq_social_post_draft_create with the same upload id and a short caption,
    follow pacing advice, vidiq_social_post_publish, vidiq_social_post_status. Log the TikTok link too.
10c. **YouTube Shorts** (channel `UCzKx2K9QkE7oSym8z0aHgQw`, @zasekrecheno_ua, public, category 27): same draft as TikTok,
    title ending with " #shorts". The free vidIQ plan allows 3 YouTube uploads a day (resets 10:00 Kyiv).
11. **Final message** (Ukrainian, short): topic, why (which trend), the Instagram link, anything that failed.

## Daily report (≈21:30 Kyiv)
Stats through vidIQ (free): `vidiq_instagram_owner_insights` with platformAccountId 28587255234282023, mode reels
(views, avg watch time, skip rate, shares, saves) and mode account for followers. Save them into `log_ua.json`, commit and push. Final message in Ukrainian, phone-friendly, under 120 words:
the last 3 reels (views, avg watch time, shares, saves, comments), new followers since yesterday, the best reel so
far, one conclusion for the next reels. Append the conclusion to `autopilot/LESSONS.md` (dated).

## Long YouTube video (daily, ≈15:00 Kyiv) — channel UCzKx2K9QkE7oSym8z0aHgQw (@zasekrecheno_ua)
Owner's plan: YouTube gets ONE short (the 20:00 reel) and ONE long video a day (free vidIQ allows 3 YouTube uploads/day).
1. **Topic:** the strongest story from research or a deeper version of our best-performing short (see log_ua.json stats).
   Facts from 3+ sources; list them in `yt/NNN/POST.md`.
2. **Script** `yt/NNN/script.txt`: 1 100–1 500 words (8–11 min). Cold open (15–30 s) with the most intriguing moment and
   an open question, then 4–6 chapters, each ending with a small cliffhanger; reveal near the end; final question for
   comments and a pointer to the related Short. Numbers as words, "+" stress marks (HolosTTS).
3. **Voice:** HolosTTS Speaker_84 (`voice_holos.py`, speed 1.0). It runs `stress_fix.py` first (dictionary `stress_dict.txt`); read its output, mark every WARNING word, re-run.
4. **Visuals:** HORIZONTAL 1920×1080. Copy the documentary style of `ua/003/film.py` but set `W, H = 1920, 1080` in
   the film script before drawing (override engine's), and reposition layouts for landscape. 40–60 distinct scenes
   (one every 8–15 s), slow camera moves, chapter title cards («РОЗДІЛ 2 · …»), maps/dates/documents, subtitles
   optional (smaller, bottom). Render in the background; it takes ~1 h.
5. **Thumbnail** `thumb.png` 1280×720: 3–4 huge words max, a striking image, teaser not answer.
6. **Sound:** mix.py + compress (`-b:v 6M`).
7. **Publish:** vidiq_video_upload (raw GitHub URL) → vidiq_social_post_draft_create with one YOUTUBE destination:
   privacyStatus "public", categoryId 27, title ≤ 70 chars (curiosity), description with chapters (00:00 …), sources,
   hashtags, 10–15 tags, `thumbnailImageId` from vidiq_upload_image (works only once the channel is phone-verified;
   if refused, publish without it and tell the owner). Then vidiq_social_post_publish + status. Push-notify the owner first.

## YouTube 3-day cycle (owner, 2026-11-30)
Day index = (Kyiv date − 2026-11-30) mod 3.
- Index 0 ("long day"): YouTube gets the long video (~15:00) + the evening Short (~20:00).
- Index 1, 2 ("two-shorts day"): YouTube gets the midday Short (~13:00) + the evening Short (~20:00); no long video.
Instagram and TikTok always get all three daily reels.


## Stresses (owner, 30.11)
Before EVERY voiceover: `python3 autopilot/stress_fix.py script.txt` (voice_holos.py also runs it). Fix every WARNING word with a correct "+". Never guess a stress: check it or rephrase. Any word the owner reports as wrong goes into `autopilot/stress_dict.txt` the same turn.

## Instagram safety (owner, 01.12)
No dead bodies, coffins, crypts, blood or corpses on the cover or in the first 3 seconds: Instagram silently stopped distributing the Pirogov reel (2 views). Tell such stories through a document, a place, a date or an object.

## Instagram pause (owner, 01.12) — CANCELLED the same day
Suspected shadowban (Pirogov 2 views, Bondarenko 0 after 4 h). Instagram PAUSED until 2026-12-03 07:00 Kyiv. After that: ONE reel a day on the evening run only. TikTok and YouTube continue as before. Owner warms the account manually (browsing, likes, comments, stories). Planned test: one reel posted manually from the phone after the pause.

Pause cancelled 01.12 13:45 by the owner: the Kramatorsk reel got 134 views, so it was not an account ban. Instagram is back to 3 reels a day. Keep the no-harmed-person cover rule.

## Topic rule (owner, 03.12)
Pick ONLY Ukrainian hidden Soviet disasters/secrets (radiation, ecology, industrial accidents, classified events in Ukraine). No light or non-Ukrainian topics: they get 3-5x fewer views.

## AI visuals via the owner (11.12.2026)
- Owner generates images himself from my prompts (no vidIQ credits spent by me).
- Per upcoming reel I send ~6 English prompts (9:16, cinematic dark illustration, NO text, no harmed people)
  + 1 cover prompt with empty top third for my headline. Owner sends images in chat or puts them in ua/NNN/img/.
- Use them in film.py as full-frame backgrounds (slow Ken Burns push, grain, vignette) under my labels/captions.
- If images are not there by run time → produce with the usual free vector graphics. Never block the schedule.
- VERIFIED 12.12: thumbnailImageId works for Shorts too (ua/020 kmVrXnSwHQI shows cover.png). Always pass it.
- 12.12 evening: owner asked to remake ua/020 (AI stills) in the CLASSIC vector style and will repost it himself.
  → Default to classic vector visuals. Do NOT send AI image prompts unless the owner asks again.
- BACKLOG (13.12): ua/022 «Куренівка 1961» is on IG+TikTok but NOT on YouTube (morning run). When a day has a spare
  YouTube upload (3/day free), publish it as a YouTube-only Short (title in ua/022/POST.md, thumbnailImageId = cover.png). Then remove this line.

## Пов'язані шортс + лонг (план власника з 29.12.2026, замість 3-денного циклу)
- Щодня о 13:23 Київ — довге відео (yt/NNN) на НОВУ тему; у POST.md розділ «TEASER» — найсильніший момент/число без відповіді.
- Вечірній запуск (20:17) — шортс-тизер ТІЄЇ Ж теми: ті самі факти, кінець «Повна історія — у нашому новому відео на каналі». YouTube: опис починається з «Повне відео: <посилання>». Лог: "teaser_of": "yt/NNN".
- Ранок і обід — нові теми, лише IG/TikTok (YouTube-ліміт vidIQ: 3/день → лонг + вечірній шортс).
- У описі лонга: «Коротка версія — у наших Shorts».
- Мета: шортс веде глядача на лонг (переходи + час перегляду → монетизація).
