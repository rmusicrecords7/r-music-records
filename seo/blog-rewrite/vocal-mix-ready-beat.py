L={}
L['uk']='''
TITLE: Зведення вокалу під готовий мінус: типові проблеми та рішення
DESC: Як звести вокал під готовий біт так, щоб він не «плавав» над музикою: підготовка файлів, конфлікт частот, компресія, простір, гучність і чек-лист перед відправкою на зведення.
H1: Зведення вокалу під готовий мінус
LEAD: Зведення вокалу під готовий мінус — найпопулярніший формат для реперів, співаків і авторів, які купують біт або отримують інструментал одним файлом. Головна складність у тому, що мінус уже зведений і часто вже гучний, а вокал треба «вписати» в нього, не маючи доступу до окремих інструментів. Нижче — типові проблеми й рішення, які я застосовую на практиці.
KW: зведення вокалу під мінус, зведення вокалу під біт, зведення під готовий мінус, обробка вокалу під мінус, зведення голосу онлайн
SVC: mixing
## Чому вокал «не сідає» в мінус
Найчастіша скарга: «голос звучить окремо від музики» — або лежить зверху, як наклейка, або тоне. Причини майже завжди ті самі:

- **мінус уже замастерений** — він гучний і щільний, тож вокалу не лишається місця;
- **конфлікт частот** — голос і мінус борються в діапазоні 1–4 кГц, де живе розбірливість;
- **різний простір** — сухий вокал на тлі музики з довгим ревербом звучить «з іншої кімнати»;
- **нерівна динаміка** — тихі слова губляться, гучні вистрибують;
- **якість запису** — кімнатний відгук, шум, перегруз уже на етапі запису.

## Що надіслати на зведення
Від файлів залежить половина результату. Мінімальний набір:

1. **Мінус у WAV** (24 біт, 44,1 або 48 кГц). Якщо є версія без мастерингу або стеми біту — ще краще.
2. **Вокальні доріжки окремими WAV** — основний вокал, дублі, бек-вокал, ад-ліби, усі з одного стартового моменту.
3. **Темп і тональність**, якщо знаєте.
4. **Референс** — 1–2 треки, звучання яких вам подобається.

Без ефектів і без обробки на вокалі, якщо тільки ефект не є частиною задуму. Детальний чек-лист — у статті [як підготувати доріжки для онлайн-зведення](/prepare-stems-for-online-mixing-ua.html).

## Конфлікт частот: як звільнити місце для голосу
Коли мінус один файл, працювати можна лише з ним цілком. Що допомагає:

- **динамічний еквалайзер на мінусі** — він злегка «присідає» в зоні голосу лише тоді, коли вокал звучить;
- **sidechain-компресія в середині** — та сама ідея, але делікатніше, ніж просто прибрати частоти;
- **чистка низу вокалу** — прибрати гул і «бубніння» нижче 80–120 Гц;
- **присутність вокалу** — підсвітити 2–5 кГц так, щоб слова читалися навіть на телефоні.

Якщо біт має стеми, результат кращий: можна прибрати конкретний синт, який заважає, а не весь середній діапазон.

## Компресія та рівність голосу
Голос під готовий мінус має бути стабільним: кожне слово читається, але без ефекту «розчавленості». Зазвичай це ланцюжок із двох-трьох компресорів, кожен з яких працює помірно, плюс ручне вирівнювання гучності окремих фраз (автоматизація). Деесер прибирає різкі «с» і «ш», які після компресії стають помітнішими.

Детальніше про обробку — у статті [дорогий вокальний ланцюжок](/expensive-vocal-chain-ua.html), а про корекцію інтонації — [автотюн і корекція вокалу](/autotune-vocal-correction-ua.html).

## Простір: ревербрація та дилей
Щоб голос був «в одному просторі» з музикою, я слухаю, який простір уже є в мінусі, і підбираю ревер та дилей під нього. Загальне правило: короткий простір — для щільності й близькості, довший — для атмосфери на кінцях фраз. Ефекти на окремих посилах, з фільтрацією, щоб не забруднювали середину.

## Гучність і фінальний мастеринг
Якщо мінус уже гучний, класичний мастеринг «зверху» мало що дає — частіше достатньо обережної фінальної обробки, щоб трек звучав конкурентно на стрімінгах. Якщо ж мінус тихий або без мастерингу — робимо повноцінний мастеринг. Про цільову гучність — у статті [гучність для стрімінгів (LUFS)](/streaming-loudness-lufs-ua.html).

## Як я працюю і скільки це коштує
Зведення вокалу під мінус у R Music Records — **3 500 ₴**, мастеринг — 1 000 ₴. Процес:

1. Ви надсилаєте файли й референс.
2. Я слухаю матеріал і чесно кажу, якщо є проблеми запису, які варто виправити до зведення.
3. Зводжу, надсилаю версію на прослуховування.
4. Правки за вашими коментарями — як їх правильно сформулювати, читайте в статті [правки до зведення](/mixing-revisions-feedback-ua.html).
5. Фінальні файли для релізу.

Послухайте приклади «до/після» на сторінці [зведення](/mixing-ua.html).

FAQ:
? Чи можна звести вокал, якщо мінус у MP3?
Можна, але WAV дає кращий результат. MP3 має втрати на верхніх частотах, і після обробки вони стають помітнішими.
? Потрібні стеми біту чи вистачить одного файлу?
Одного файлу вистачить, але стеми дають більше контролю: можна прибрати конкретний інструмент, що заважає голосу.
? Скільки коштує зведення вокалу під мінус?
3 500 ₴ за трек, мастеринг — 1 000 ₴. Точну вартість підтверджую після прослуховування файлів.
? Чи виправите ви погано записаний вокал?
Частково: шум, кімнату й нерівність можна зменшити. Але якщо запис сильно перегружений або дуже шумний, краще перезаписати — я скажу про це чесно ще до роботи.
? Скільки часу займає зведення?
Зазвичай кілька днів на першу версію залежно від кількості доріжок і черги. Термін погоджуємо до початку.
'''
L['ru']='''
TITLE: Сведение вокала под готовый минус: частые проблемы и решения
DESC: Как свести вокал под готовый бит, чтобы он не «плавал» над музыкой: подготовка файлов, конфликт частот, компрессия, пространство, громкость и чек-лист перед отправкой на сведение.
H1: Сведение вокала под готовый минус
LEAD: Сведение вокала под готовый минус — самый популярный формат у рэперов, певцов и авторов, которые покупают бит или получают инструментал одним файлом. Главная сложность в том, что минус уже сведён и часто уже громкий, а вокал нужно «вписать» в него без доступа к отдельным инструментам. Ниже — типичные проблемы и решения, которые я применяю на практике.
KW: сведение вокала под минус, сведение вокала под бит, сведение под готовый минус, обработка вокала под минус, сведение голоса онлайн
SVC: mixing
## Почему вокал «не садится» в минус
Самая частая жалоба: «голос звучит отдельно от музыки» — либо лежит сверху, как наклейка, либо тонет. Причины почти всегда одни и те же:

- **минус уже замастерен** — он громкий и плотный, вокалу не остаётся места;
- **конфликт частот** — голос и минус борются в диапазоне 1–4 кГц, где живёт разборчивость;
- **разное пространство** — сухой вокал на фоне музыки с длинным ревербом звучит «из другой комнаты»;
- **неровная динамика** — тихие слова теряются, громкие выпрыгивают;
- **качество записи** — комнатный отзвук, шум, перегруз уже на этапе записи.

## Что прислать на сведение
От файлов зависит половина результата. Минимальный набор:

1. **Минус в WAV** (24 бит, 44,1 или 48 кГц). Если есть версия без мастеринга или стемы бита — ещё лучше.
2. **Вокальные дорожки отдельными WAV** — основной вокал, дубли, бэк-вокал, ад-либы, все с одной стартовой точки.
3. **Темп и тональность**, если знаете.
4. **Референс** — 1–2 трека, звучание которых вам нравится.

Без эффектов и обработки на вокале, если только эффект не часть задумки. Подробный чек-лист — в статье [как подготовить дорожки для онлайн-сведения](/ru/prepare-stems-for-online-mixing.html).

## Конфликт частот: как освободить место для голоса
Когда минус одним файлом, работать можно только с ним целиком. Что помогает:

- **динамический эквалайзер на минусе** — он слегка «приседает» в зоне голоса только тогда, когда звучит вокал;
- **sidechain-компрессия в середине** — та же идея, но деликатнее, чем просто вырезать частоты;
- **чистка низа вокала** — убрать гул и «бубнение» ниже 80–120 Гц;
- **присутствие вокала** — подсветить 2–5 кГц, чтобы слова читались даже на телефоне.

Если у бита есть стемы, результат лучше: можно убрать конкретный синт, который мешает, а не весь средний диапазон.

## Компрессия и ровность голоса
Голос под готовый минус должен быть стабильным: каждое слово читается, но без эффекта «раздавленности». Обычно это цепочка из двух-трёх компрессоров, каждый из которых работает умеренно, плюс ручное выравнивание громкости отдельных фраз (автоматизация). Деэссер убирает резкие «с» и «ш», которые после компрессии становятся заметнее.

Подробнее об обработке — в статье [дорогая вокальная цепочка](/ru/expensive-vocal-chain.html), а о коррекции интонации — [автотюн и коррекция вокала](/ru/autotune-vocal-correction.html).

## Пространство: реверберация и дилей
Чтобы голос был «в одном пространстве» с музыкой, я слушаю, какое пространство уже есть в минусе, и подбираю ревер и дилей под него. Общее правило: короткое пространство — для плотности и близости, более длинное — для атмосферы на концах фраз. Эффекты на отдельных посылах, с фильтрацией, чтобы не загрязняли середину.

## Громкость и финальный мастеринг
Если минус уже громкий, классический мастеринг «сверху» мало что даёт — чаще достаточно аккуратной финальной обработки, чтобы трек звучал конкурентно на стримингах. Если минус тихий или без мастеринга — делаем полноценный мастеринг. О целевой громкости — в статье [громкость для стримингов (LUFS)](/ru/streaming-loudness-lufs.html).

## Как я работаю и сколько это стоит
Сведение вокала под минус в R Music Records — **от 78 $**, мастеринг — 25 $. Процесс:

1. Вы присылаете файлы и референс.
2. Я слушаю материал и честно говорю, если есть проблемы записи, которые стоит исправить до сведения.
3. Свожу, присылаю версию на прослушивание.
4. Правки по вашим комментариям — как их правильно сформулировать, читайте в статье [правки к сведению](/ru/mixing-revisions-feedback.html).
5. Финальные файлы для релиза.

Послушайте примеры «до/после» на странице [сведения](/ru/mixing.html).

FAQ:
? Можно ли свести вокал, если минус в MP3?
Можно, но WAV даёт лучший результат. В MP3 есть потери на верхних частотах, и после обработки они становятся заметнее.
? Нужны стемы бита или хватит одного файла?
Одного файла хватит, но стемы дают больше контроля: можно убрать конкретный инструмент, который мешает голосу.
? Сколько стоит сведение вокала под минус?
От 78 $ за трек, мастеринг — 25 $. Точную стоимость подтверждаю после прослушивания файлов.
? Исправите ли вы плохо записанный вокал?
Частично: шум, комнату и неровность можно уменьшить. Но если запись сильно перегружена или очень шумная, лучше перезаписать — я честно скажу об этом ещё до работы.
? Сколько времени занимает сведение?
Обычно несколько дней на первую версию в зависимости от количества дорожек и очереди. Срок согласуем до начала.
'''
L['en']='''
TITLE: Mixing Vocals into a Finished Beat: Common Problems and Solutions
DESC: How to mix vocals over a finished beat so they don’t float on top of the music: file prep, frequency clashes, compression, space, loudness and a checklist before sending your mix.
H1: Mixing vocals into a finished beat
LEAD: Mixing vocals over a finished beat is the most common job for rappers, singers and songwriters who buy a beat or get the instrumental as one file. The challenge is that the beat is already mixed and often already loud, and the vocal has to fit into it without access to the individual instruments. Here are the typical problems and the solutions I use in practice.
KW: mix vocals over beat, vocal mixing over instrumental, mixing vocals into a finished beat, online vocal mixing, vocal mix service
SVC: mixing
## Why the vocal doesn’t sit in the beat
The most common complaint: “the voice sounds separate from the music” — either stuck on top like a sticker or buried. The causes are nearly always the same:

- **the beat is already mastered** — it’s loud and dense, leaving no room for the vocal;
- **frequency clashes** — voice and beat fight in the 1–4 kHz range where intelligibility lives;
- **different spaces** — a dry vocal over music with long reverb sounds like it’s in another room;
- **uneven dynamics** — quiet words get lost, loud ones jump out;
- **recording quality** — room sound, noise or clipping already at the recording stage.

## What to send for mixing
Half the result depends on the files. The minimum set:

1. **The beat as WAV** (24-bit, 44.1 or 48 kHz). An unmastered version or the beat’s stems is even better.
2. **Vocal tracks as separate WAVs** — lead, doubles, backing vocals, ad-libs, all starting from the same point.
3. **Tempo and key**, if you know them.
4. **A reference** — 1–2 tracks whose sound you like.

No effects or processing on the vocals unless the effect is part of the idea. Full checklist: [how to prepare stems for online mixing](/prepare-stems-for-online-mixing.html).

## Frequency clashes: making room for the voice
When the beat is a single file, you can only work on it as a whole. What helps:

- **a dynamic EQ on the beat** — it dips slightly in the vocal range only while the vocal is playing;
- **mid-range sidechain compression** — the same idea, gentler than just cutting frequencies;
- **cleaning the vocal’s low end** — removing rumble and boominess below 80–120 Hz;
- **vocal presence** — lifting 2–5 kHz so the words read even on a phone.

If the beat has stems, the result is better: you can tame the specific synth that gets in the way instead of the whole midrange.

## Compression and a consistent vocal
A vocal over a finished beat must be stable: every word is clear but nothing sounds squashed. Usually that’s a chain of two or three compressors, each working moderately, plus manual level rides on individual phrases (automation). A de-esser handles harsh “s” and “sh” sounds that become more noticeable after compression.

More on processing in [an expensive-sounding vocal chain](/expensive-vocal-chain.html), and on pitch in [autotune and vocal correction](/autotune-vocal-correction.html).

## Space: reverb and delay
To put the voice in the same space as the music, I listen to the space already in the beat and match the reverb and delay to it. General rule: a short space for density and closeness, a longer one for atmosphere at phrase ends. Effects go on separate sends, filtered so they don’t muddy the midrange.

## Loudness and final mastering
If the beat is already loud, classic mastering on top adds little — careful final processing is often enough to sound competitive on streaming. If the beat is quiet or unmastered, we do full mastering. Target loudness is covered in [streaming loudness (LUFS)](/streaming-loudness-lufs.html).

## How I work and what it costs
Mixing vocals over a beat at R Music Records costs **from $78**, mastering $25. The process:

1. You send the files and a reference.
2. I listen and tell you honestly if there are recording problems worth fixing before the mix.
3. I mix and send a version for review.
4. Revisions based on your notes — how to write them well: [mix revisions and feedback](/mixing-revisions-feedback.html).
5. Final files for release.

Hear before/after examples on the [mixing page](/mixing.html).

FAQ:
? Can you mix vocals if the beat is an MP3?
Yes, but WAV gives a better result. MP3 loses high-frequency detail, and processing makes that more noticeable.
? Do I need the beat’s stems, or is one file enough?
One file is enough, but stems give more control: the specific instrument clashing with the voice can be adjusted.
? How much does mixing vocals over a beat cost?
From $78 per track, mastering $25. I confirm the exact price after listening to the files.
? Can you fix a badly recorded vocal?
Partly: noise, room sound and unevenness can be reduced. But if the recording is heavily clipped or very noisy, re-recording is better — I’ll tell you honestly before starting.
? How long does mixing take?
Usually a few days for the first version, depending on the number of tracks and the queue. We agree on the deadline up front.
'''
L['de']='''
TITLE: Vocals in einen fertigen Beat mischen: typische Probleme und Lösungen
DESC: Wie man Vocals so in einen fertigen Beat mischt, dass sie nicht über der Musik schweben: Dateivorbereitung, Frequenzkonflikte, Kompression, Raum, Lautheit und eine Checkliste.
H1: Vocals in einen fertigen Beat mischen
LEAD: Vocals auf einen fertigen Beat zu mischen ist der häufigste Auftrag von Rappern, Sängerinnen und Songwritern, die einen Beat kaufen oder das Instrumental als eine Datei bekommen. Die Schwierigkeit: Der Beat ist schon gemischt und oft schon laut, und der Gesang muss hineinpassen, ohne Zugriff auf die einzelnen Instrumente. Hier sind die typischen Probleme und die Lösungen, die ich in der Praxis nutze.
KW: Vocals auf Beat mischen, Gesang auf Instrumental mischen, Vocal Mixing online, Vocals in fertigen Beat mischen, Mixing Service
SVC: mixing
## Warum der Gesang nicht im Beat sitzt
Die häufigste Klage: „Die Stimme klingt getrennt von der Musik“ – entweder klebt sie oben drauf oder sie geht unter. Die Ursachen sind fast immer dieselben:

- **der Beat ist schon gemastert** – laut und dicht, ohne Platz für den Gesang;
- **Frequenzkonflikte** – Stimme und Beat kämpfen im Bereich 1–4 kHz, wo die Verständlichkeit liegt;
- **unterschiedliche Räume** – trockener Gesang über Musik mit langem Hall klingt wie aus einem anderen Raum;
- **ungleichmäßige Dynamik** – leise Wörter gehen verloren, laute springen heraus;
- **Aufnahmequalität** – Raumklang, Rauschen oder Übersteuerung schon bei der Aufnahme.

## Was du zum Mischen schicken solltest
Die Hälfte des Ergebnisses hängt von den Dateien ab. Mindestens:

1. **Den Beat als WAV** (24 Bit, 44,1 oder 48 kHz). Eine ungemasterte Version oder die Stems des Beats sind noch besser.
2. **Gesangsspuren als einzelne WAVs** – Lead, Doubles, Backings, Ad-libs, alle mit demselben Startpunkt.
3. **Tempo und Tonart**, falls bekannt.
4. **Eine Referenz** – 1–2 Tracks, deren Sound dir gefällt.

Keine Effekte oder Bearbeitung auf den Vocals, außer der Effekt gehört zur Idee. Die komplette Checkliste: [Spuren für Online-Mixing vorbereiten](/de/prepare-stems-for-online-mixing.html).

## Frequenzkonflikte: Platz für die Stimme schaffen
Ist der Beat eine einzige Datei, kann man nur mit ihm als Ganzes arbeiten. Was hilft:

- **dynamischer EQ auf dem Beat** – senkt den Stimmbereich nur dann leicht ab, wenn gesungen wird;
- **Sidechain-Kompression in den Mitten** – dieselbe Idee, sanfter als ein harter Cut;
- **Bass der Stimme säubern** – Rumpeln und Dröhnen unter 80–120 Hz entfernen;
- **Präsenz** – 2–5 kHz anheben, damit die Worte auch auf dem Handy verständlich sind.

Gibt es Stems vom Beat, wird das Ergebnis besser: Man kann gezielt den störenden Synth bearbeiten statt der gesamten Mitten.

## Kompression und eine gleichmäßige Stimme
Gesang auf einem fertigen Beat muss stabil sein: jedes Wort klar, aber nichts gequetscht. Meist ist das eine Kette aus zwei bis drei moderat arbeitenden Kompressoren plus manuelle Lautstärkefahrten einzelner Phrasen (Automation). Ein De-Esser zähmt scharfe „S“- und „Sch“-Laute, die nach der Kompression stärker auffallen.

Mehr zur Bearbeitung in [eine teuer klingende Vocal-Chain](/de/expensive-vocal-chain.html), zur Intonation in [Autotune und Vocal-Korrektur](/de/autotune-vocal-correction.html).

## Raum: Hall und Delay
Damit die Stimme im selben Raum wie die Musik klingt, höre ich mir den Raum im Beat an und passe Hall und Delay daran an. Faustregel: kurzer Raum für Dichte und Nähe, längerer für Atmosphäre an Phrasenenden. Effekte laufen über separate Sends und werden gefiltert, damit sie die Mitten nicht verschmieren.

## Lautheit und finales Mastering
Ist der Beat schon laut, bringt klassisches Mastering obendrauf wenig – oft reicht eine vorsichtige finale Bearbeitung, um auf Streamingdiensten konkurrenzfähig zu klingen. Ist der Beat leise oder ungemastert, machen wir ein vollständiges Mastering. Zur Ziellautheit: [Lautheit für Streaming (LUFS)](/de/streaming-loudness-lufs.html).

## So arbeite ich und was es kostet
Vocals auf einen Beat mischen kostet bei R Music Records **ab 78 $**, Mastering 25 $. Ablauf:

1. Du schickst die Dateien und eine Referenz.
2. Ich höre rein und sage ehrlich, ob es Aufnahmeprobleme gibt, die man vor dem Mix beheben sollte.
3. Ich mische und schicke eine Version zum Anhören.
4. Korrekturen nach deinen Notizen – wie man sie formuliert: [Mix-Korrekturen und Feedback](/de/mixing-revisions-feedback.html).
5. Finale Dateien für das Release.

Vorher/Nachher-Beispiele findest du auf der [Mixing-Seite](/de/mixing.html).

FAQ:
? Kannst du Vocals mischen, wenn der Beat ein MP3 ist?
Ja, aber WAV liefert ein besseres Ergebnis. MP3 verliert Details in den Höhen, und die Bearbeitung macht das hörbarer.
? Brauche ich die Stems des Beats oder reicht eine Datei?
Eine Datei reicht, aber Stems geben mehr Kontrolle: Das Instrument, das mit der Stimme kollidiert, lässt sich gezielt anpassen.
? Was kostet das Mischen von Vocals auf einen Beat?
Ab 78 $ pro Track, Mastering 25 $. Den genauen Preis bestätige ich nach dem Anhören der Dateien.
? Kannst du schlecht aufgenommenen Gesang retten?
Teilweise: Rauschen, Raumklang und Unregelmäßigkeiten lassen sich reduzieren. Ist die Aufnahme stark übersteuert oder sehr verrauscht, ist eine neue Aufnahme besser – das sage ich ehrlich vor Beginn.
? Wie lange dauert das Mischen?
Meist einige Tage für die erste Version, je nach Spurenanzahl und Warteschlange. Den Termin vereinbaren wir vorher.
'''
L['fr']='''
TITLE: Mixer une voix sur une instru finalisée : problèmes et solutions
DESC: Comment mixer une voix sur une instru déjà finalisée sans qu’elle flotte au-dessus de la musique : préparation des fichiers, conflits de fréquences, compression, espace, volume et checklist.
H1: Mixer une voix sur une instru finalisée
LEAD: Mixer une voix sur une instru finalisée est la demande la plus fréquente des rappeurs, chanteurs et auteurs qui achètent une prod ou reçoivent l’instrumental en un seul fichier. La difficulté : l’instru est déjà mixée et souvent déjà forte, et la voix doit s’y intégrer sans accès aux instruments séparés. Voici les problèmes typiques et les solutions que j’utilise en pratique.
KW: mixer voix sur instru, mixage voix sur beat, mixage vocal en ligne, mixer une voix sur une prod, service de mixage
SVC: mixing
## Pourquoi la voix ne s’intègre pas à l’instru
La plainte la plus courante : « la voix sonne séparée de la musique » — soit collée dessus comme un autocollant, soit noyée. Les causes sont presque toujours les mêmes :

- **l’instru est déjà masterisée** — forte et dense, elle ne laisse pas de place à la voix ;
- **des conflits de fréquences** — voix et instru se disputent la zone 1–4 kHz, celle de l’intelligibilité ;
- **des espaces différents** — une voix sèche sur une musique à longue réverb semble venir d’une autre pièce ;
- **une dynamique irrégulière** — les mots faibles se perdent, les forts ressortent ;
- **la qualité d’enregistrement** — son de pièce, bruit ou saturation dès l’enregistrement.

## Quoi envoyer pour le mixage
La moitié du résultat dépend des fichiers. Le minimum :

1. **L’instru en WAV** (24 bits, 44,1 ou 48 kHz). Une version non masterisée ou les stems de la prod, c’est encore mieux.
2. **Les pistes vocales en WAV séparés** — lead, doublages, chœurs, ad-libs, tous calés sur le même point de départ.
3. **Le tempo et la tonalité**, si vous les connaissez.
4. **Une référence** — 1 ou 2 titres dont vous aimez le son.

Sans effets ni traitement sur la voix, sauf si l’effet fait partie de l’idée. La checklist complète : [préparer ses pistes pour un mixage en ligne](/fr/prepare-stems-for-online-mixing.html).

## Conflits de fréquences : faire de la place à la voix
Quand l’instru est un seul fichier, on ne peut la traiter que dans son ensemble. Ce qui aide :

- **un EQ dynamique sur l’instru** — il creuse légèrement la zone de la voix seulement quand elle chante ;
- **une compression sidechain dans les médiums** — même idée, plus subtile qu’une simple coupe ;
- **nettoyer le bas de la voix** — retirer grondements et résonances sous 80–120 Hz ;
- **la présence** — rehausser 2–5 kHz pour que les mots passent même sur un téléphone.

Si la prod a des stems, le résultat est meilleur : on traite le synthé qui gêne au lieu de tous les médiums.

## Compression et voix régulière
Une voix sur une instru finalisée doit être stable : chaque mot est clair, sans effet écrasé. En général, deux ou trois compresseurs travaillant modérément, plus des ajustements manuels de volume phrase par phrase (automation). Un de-esser calme les « s » et « ch » agressifs qui ressortent après la compression.

Plus de détails dans [une chaîne vocale qui sonne cher](/fr/expensive-vocal-chain.html), et sur la justesse dans [autotune et correction vocale](/fr/autotune-vocal-correction.html).

## L’espace : réverb et delay
Pour mettre la voix dans le même espace que la musique, j’écoute l’espace déjà présent dans l’instru et j’y accorde réverb et delay. Règle générale : un espace court pour la densité et la proximité, plus long pour l’ambiance en fin de phrase. Les effets passent par des envois séparés, filtrés pour ne pas salir les médiums.

## Volume et mastering final
Si l’instru est déjà forte, un mastering classique par-dessus apporte peu — un traitement final prudent suffit souvent pour sonner au niveau des plateformes. Si elle est faible ou non masterisée, on fait un vrai mastering. Le volume cible : [volume pour le streaming (LUFS)](/fr/streaming-loudness-lufs.html).

## Ma méthode et mes tarifs
Mixer une voix sur une instru chez R Music Records coûte **à partir de 78 $**, mastering 25 $. Le déroulé :

1. Vous envoyez les fichiers et une référence.
2. J’écoute et je vous dis honnêtement s’il y a des problèmes d’enregistrement à corriger avant le mix.
3. Je mixe et j’envoie une version à écouter.
4. Les retouches selon vos remarques — comment les formuler : [retouches et retours sur un mix](/fr/mixing-revisions-feedback.html).
5. Les fichiers finaux pour la sortie.

Écoutez des exemples avant/après sur la [page mixage](/fr/mixing.html).

FAQ:
? Peut-on mixer une voix si l’instru est en MP3 ?
Oui, mais le WAV donne un meilleur résultat. Le MP3 perd du détail dans les aigus, et le traitement le rend plus audible.
? Faut-il les stems de la prod ou un seul fichier suffit-il ?
Un fichier suffit, mais les stems donnent plus de contrôle : on peut ajuster l’instrument qui gêne la voix.
? Combien coûte le mixage d’une voix sur une instru ?
À partir de 78 $ par titre, mastering 25 $. Je confirme le prix exact après écoute des fichiers.
? Pouvez-vous rattraper une voix mal enregistrée ?
En partie : bruit, son de pièce et irrégularités peuvent être réduits. Mais si l’enregistrement est très saturé ou bruité, mieux vaut réenregistrer — je vous le dis honnêtement avant de commencer.
? Combien de temps prend le mixage ?
En général quelques jours pour la première version, selon le nombre de pistes et la file d’attente. Le délai est fixé à l’avance.
'''
