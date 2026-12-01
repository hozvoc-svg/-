# Lessons learned (appended by the afternoon report)

## 2026-11-29 (from the old English channel, 10 reels, 3 932 views, 2 followers)
- English psychology reels got 130–830 views and almost no follows: switched to Ukrainian true stories.
- Best retention: "nervous laughter" — 24 s average watch, 3 shares. Short (≤26 s), one relatable situation, ends with "send this to…".
- Skip rate 37–65 %: the first second decides; open on the most shocking image, never on a title card.
- Owner feedback: Piper voice = robotic (use ElevenLabs Daniel); flat 2D drawings = not lively enough (prefer real footage via Pexels).

## 2026-11-29 — owner feedback on reel ua/001
- Do NOT reveal the story on the cover, in the hook or in the caption. ua/001 said "атомний вибух на Харківщині" on the
  cover and in the first line, so there was no reason to watch. Make people curious first, give the answer at the end.

## 2026-11-29 daily report
- ua/003 (cigarette hook, Nedelin) got 145 views in 2 h vs 19 and 5 for the morning reels: evening slot + a human-object hook
  ("Одна сигарета врятувала йому життя") works best so far; 42% watched (17.8 s of 42).
- ua/001 (spoiled cover) is the weakest: 14% watched. Curiosity covers/hooks clearly beat answer-first ones.
- Still 0 shares and 0 comments: end with a sharper question that invites an opinion, and put one surprising number on screen early.

## 2026-11-29 — owner: every video uses the free HolosTTS voice Speaker_84 (no more ElevenLabs).

## 2026-11-30 morning — YouTube Shorts is the strongest platform
- First 10 h on YouTube: «Що сталося під Харковом у 1972?» 1 271 views (19 likes, 2 comments), «Одна сигарета…» 869,
  «Це квиток в один кінець» 189 — vs ~200 views total for the same reels on Instagram.
- The same Fakel reel was the weakest on Instagram (spoiler caption/cover) and the best on YouTube (question title):
  the title/caption hook decides. Always use a question or an unfinished statement as the title.

## 2026-11-30 — Наголоси (відгук власника)
- Власник почув неправильні наголоси. Мої типові помилки: глибоко́→глибо́ко, майже́→ма́йже, тобто́→то́бто,
  по́тому→пото́му, «потом»→по́тім, пору́ч→по́руч, ма́шини→маши́ни, іноді́→і́ноді, досі́→до́сі, загибе́ль→заги́бель,
  гори́зонті→горизо́нті, ли́ше→лише́, но́ву→нову́, слабше́→сла́бше, ва́рто, лиході́їв.
- Тепер `voice_holos.py` спершу запускає `stress_fix.py`: він примусово ставить наголоси зі `stress_dict.txt`
  і показує слова без позначки. Кожне слово, яке власник назве неправильним, ОДРАЗУ додавати в `stress_dict.txt`.
- Не ставити «+» навмання: якщо не впевнений — перевірити в словнику (горох.уа / slovnyk.ua) або перефразувати.

## 2026-11-30 — Звіт дня
- YouTube: канал 2 349 переглядів, 12 підписників. Шортс «Пирогов» — 201 перегляд за 1,5 год (найшвидший старт), 10 лайків.
  «Факел» шортс — 1 307. Довге відео «Факел» — 4 перегляди за 7 год: лонги на новому каналі стартують повільно.
- Висновок: тема з трендів (Пирогов, 327K у конкурента) + питання-обкладинка «ХТО ЦЕ?» дає найкращий старт. Брати свіжі
  тренди UA Shorts з високим ratio і переказувати у своєму стилі з поворотом наприкінці.
- Статистика Instagram/TikTok: безкоштовний vidiq_instagram_owner_insights прибрали; нові інструменти коштують 5 кредитів.
  Не витрачати кредити (правило власника): для звіту брати YouTube Data API (безкоштовно).
- 30.11 23:50: IG-ролик «Пирогов» (20:00) мав 1 перегляд через кілька годин; статус акаунта чистий (рекомендації дозволені),
  тобто це затримка/малий тестовий показ, не бан. TikTok той самий ролик — 59. Перевірити вранці; якщо застрягає регулярно —
  рознести IG і TikTok у часі або знизити IG до 2 роликів/день. Не видаляти і не перевикладати ролики.

## 2026-12-01 — Instagram не роздав ролик «Пирогов»
- IG-статистика ролика: 2 перегляди за 12 год, лінія рівна з першої хвилини (типовий наш ролик — ~100 за перші години).
  Статус акаунта чистий. Отже IG не пустив у рекомендації сам ролик — найімовірніше через тему (мертве тіло, саркофаг, свічки).
  У TikTok і YouTube той самий ролик пішов нормально (59 / 201+).
- ПРАВИЛО для Instagram: без мертвих тіл, трун, склепів, крові на обкладинці та в перших 3 секундах. Такі теми подавати через
  документ, місце, дату, предмет. Перевірка гіпотези — ролик «Бондаренко» (01.12, 08:00, без тіла на обкладинці).
- 01.12 13:40 ПІДТВЕРДЖЕНО: «Краматорськ» (стіна + порожнє ліжко) — 134 перегляди за 3 год у IG; «Бондаренко» (людина у вогні на
  обкладинці) — 0; «Пирогов» (тіло) — 2. Це НЕ бан акаунта: IG не роздає ролики, де на обкладинці людина в небезпеці/мертва.
  ПРАВИЛО: на обкладинці та в перших 3 с — ніякої постраждалої людини (тіло, вогонь на людині, кров). Предмети, місця, документи — ок.

## 2026-12-01 — Звіт дня
- YouTube: канал 4 353 перегляди (+2 004 за добу), 12 підписників. «Пирогов» — 1 372 за добу (на YouTube тема тіла НЕ шкодить, шкодить лише в IG).
  «Водолази» виросли з 228 до 1 208 — шортси розкручуються 2–3 дні. Довге відео «Факел» — 7 переглядів: лонги поки не працюють.
- Висновок: тренд-теми з українським кутом + питання на обкладинці. Для IG — без постраждалих людей на обкладинці.
- 01.12 20:46 IG (скрін власника): звичайний ролик 115–151 переглядів; «Міст» 46 за 53 хв; «Бондаренко» 0, «Пирогов» 3 — правило
  «без постраждалої людини на обкладинці» підтверджене. Лайків мало (0–7): додати в кінець ролика сильніше питання для коментарів.
- 01.12 TikTok (скрін, 24–30.11): 1,2 тис. переглядів, 30 лайків, 0 репостів; 29.11 ≈340, 30.11 ≈800 — ріст ×2,3 за добу.
  Профіль відкривають рідко (2) → потрібен заклик «більше таких історій — у профілі» наприкінці ролика.
