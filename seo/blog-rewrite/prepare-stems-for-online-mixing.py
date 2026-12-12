L={}
L['uk']='''
TITLE: Як підготувати стеми для зведення: покрокова інструкція (FL Studio, Ableton, Logic)
DESC: Як правильно експортувати доріжки для онлайн-зведення: формат WAV, частота, одна точка старту, без обробки на майстрі. Чекліст і типові помилки.
H1: Як підготувати стеми для онлайн-зведення
LEAD: Правильно експортовані доріжки — це половина гарного міксу. Коротко: кожна доріжка окремим WAV-файлом, усі з однієї точки старту (з самого початку проєкту), без обробки на майстер-шині, з запасом по гучності й назвами, з яких зрозуміло, що це. Нижче — детальна інструкція та чекліст.
KW: як підготувати стеми, експорт доріжок для зведення, стеми для зведення, як скинути доріжки на зведення, експорт стемів FL Studio, підготовка до зведення
SVC: mixing
## Що таке стеми і доріжки
**Доріжки (трек-аути)** — кожен інструмент і кожен вокальний дубль окремим файлом: бочка, малий, хет, бас, гітара, головний вокал, бек-вокал, адліби. **Стеми** — групи доріжок: усі ударні одним файлом, усі синти одним файлом, вокал окремо.

Для зведення найкраще надсилати саме окремі доріжки: так звукорежисер може обробити кожен звук. Якщо доріжок дуже багато (50+), можна об’єднати схожі: наприклад, три шари клапу в один файл. Головне — вокал, бас, бочка й малий мають бути окремо.

Якщо у вас є лише біт одним файлом (купили мінус) — це нормально. Тоді надсилаєте біт + окремі доріжки вокалу. Це окрема послуга: [зведення вокалу під готовий мінус](/vocal-mix-ready-beat-ua.html).

## Технічні параметри експорту
- **Формат:** WAV (або AIFF). Не MP3 — він втрачає якість.
- **Розрядність:** 24 біт (або 32 біт float).
- **Частота:** така сама, як у проєкті — зазвичай 44,1 або 48 кГц. Не конвертуйте.
- **Моно/стерео:** моно-джерела (вокал, бас, бочка) можна моно, стерео-інструменти — стерео. Якщо не впевнені — експортуйте все в стерео, це не помилка.
- **Пік:** без кліпу. Ідеально, коли найгучніше місце доріжки не вище −6 dBFS.
- **Темп:** вкажіть BPM і тональність у повідомленні або в назві архіву.

## Головне правило: одна точка старту
Усі файли мають починатися **з одного й того самого моменту** — з першого такту проєкту, навіть якщо інструмент вступає лише на другому куплеті. Тоді звукорежисер просто перетягує всі файли на нуль, і вони стають на свої місця.

Якщо експортувати кожен шматок окремо «з того місця, де звук починається», доріжки розсиплються, і на їх вирівнювання піде час (а інколи це неможливо зробити точно).

У більшості DAW це робиться так:

- **FL Studio:** File → Export → WAV, у вікні експорту увімкнути **Split mixer tracks**. Кожен інструмент має стояти на своєму каналі мікшера.
- **Ableton Live:** File → Export Audio/Video → Rendered Track: **All Individual Tracks**, діапазон — від початку пісні до кінця.
- **Logic Pro:** File → Export → **All Tracks as Audio Files**.
- **Cubase:** File → Export → Audio Mixdown → **Channel Batch Export**.
- **Reaper:** Render → Source: **Stems (selected tracks)**, Bounds: Entire project.

## Що вимкнути перед експортом
1. **Обробку на майстер-шині** — лімітер, компресор, «мастеринг»-пресети. Їх робить звукорежисер.
2. **Ефекти, які ви не впевнені, що хочете залишити.** Правило таке: якщо ефект — частина звуку (дисторшн на гітарі, фільтр на синті, автотюн як стиль), залиште його. Якщо це «щоб звучало гучніше/краще» — вимкніть.
3. **Реверб і дилей на вокалі** — найкраще надіслати дві версії: суху (без ефектів) і з вашими ефектами як референс.
4. **Метроном і тестові звуки.**

Якщо в оригінальному біті звук важливий саме з обробкою — надішліть обидві версії. Краще зайвий файл, ніж повторний експорт.

## Як назвати файли
Назви файлів економлять купу часу. Хороші приклади:

- `01_Kick.wav`, `02_Snare.wav`, `05_Bass.wav`
- `20_Lead_Vocal.wav`, `21_Vocal_Double_L.wav`, `22_Adlibs.wav`
- `30_Guitar_Clean.wav`, `31_Pad.wav`

Погані: `Audio 1.wav`, `Track 14 (2).wav`, `new new final.wav`. Покладіть усе в один архів (ZIP) і додайте в повідомлення: темп, тональність, референс-трек і що для вас найважливіше в пісні.

## Чекліст перед відправкою
- усі доріжки WAV, 24 біт, частота проєкту;
- усі файли однієї довжини й починаються з нуля;
- немає кліпу, майстер-обробка вимкнена;
- вокал є сухим (і, за бажання, з ефектами окремо);
- файли підписані зрозуміло;
- є референс (1–2 треки) і кілька слів про бажаний результат;
- вказано BPM і тональність.

## Типові помилки
- **Експорт тільки «потрібних шматків».** Через це доріжки зміщуються. Завжди від початку проєкту.
- **MP3 замість WAV.** Втрачаються деталі, особливо на вокалі.
- **Лімітер на кожній доріжці.** Звукорежисер не може повернути динаміку, яку «з’їли».
- **Забули адліби або дабли.** Перевірте, що в архіві все, що звучить у вашій демці.
- **Різна частота файлів.** Якщо частина доріжок 44,1 кГц, а частина 48 кГц, вони звучатимуть не в тому темпі й тоні.

Не впевнені, що зробили все правильно? Надішліть як є — я подивлюся й скажу, чи потрібно перезбирати. Детальніше про ціну — у статті [скільки коштує зведення й мастеринг](/mixing-mastering-cost-ua.html).

FAQ:
? У якому форматі надсилати доріжки на зведення?
WAV або AIFF, 24 біт, з тією самою частотою, що в проєкті (44,1 або 48 кГц). MP3 не підходить.
? Чи треба залишати ефекти на доріжках?
Ефекти, які є частиною звуку (дисторшн, фільтр, автотюн як стиль), залиште. Майстер-обробку, лімітери й «покращувачі» вимкніть. Вокал краще надіслати сухим і окремо з ефектами.
? Що робити, якщо в мене лише біт одним файлом?
Надішліть біт і окремі доріжки вокалу — це зведення вокалу під готовий мінус. Повний мультитрек не обов’язковий.
? Як надіслати великі файли?
Архівом через Google Drive, Dropbox, WeTransfer або Telegram — як вам зручніше. Головне, щоб посилання було відкрите для перегляду.
? Скільки запасу по гучності залишати?
Без кліпу, бажано з піком не вище −6 dBFS на кожній доріжці. Гучність робиться на зведенні й мастерингу.
'''
L['ru']='''
TITLE: Как подготовить стемы для сведения: пошаговая инструкция (FL Studio, Ableton, Logic)
DESC: Как правильно экспортировать дорожки для онлайн-сведения: формат WAV, частота, одна точка старта, без обработки на мастере. Чек-лист и типичные ошибки.
H1: Как подготовить стемы для онлайн-сведения
LEAD: Правильно экспортированные дорожки — половина хорошего микса. Коротко: каждая дорожка отдельным WAV-файлом, все с одной точки старта (с самого начала проекта), без обработки на мастер-шине, с запасом по громкости и с понятными названиями. Ниже — подробная инструкция и чек-лист.
KW: как подготовить стемы, экспорт дорожек для сведения, стемы для сведения, как скинуть дорожки на сведение, экспорт стемов FL Studio, подготовка к сведению
SVC: mixing
## Что такое стемы и дорожки
**Дорожки (трек-ауты)** — каждый инструмент и каждый вокальный дубль отдельным файлом: бочка, малый, хэт, бас, гитара, основной вокал, бэк-вокал, адлибы. **Стемы** — группы дорожек: все барабаны одним файлом, все синты одним файлом, вокал отдельно.

Для сведения лучше всего присылать именно отдельные дорожки: так звукорежиссёр может обработать каждый звук. Если дорожек очень много (50+), можно объединить похожие: например, три слоя клапа в один файл. Главное — вокал, бас, бочка и малый должны быть отдельно.

Если у вас есть только бит одним файлом (купили минус) — это нормально. Тогда присылаете бит + отдельные дорожки вокала. Это отдельная услуга: [сведение вокала под готовый минус](/ru/vocal-mix-ready-beat.html).

## Технические параметры экспорта
- **Формат:** WAV (или AIFF). Не MP3 — он теряет качество.
- **Разрядность:** 24 бит (или 32 бит float).
- **Частота:** такая же, как в проекте — обычно 44,1 или 48 кГц. Не конвертируйте.
- **Моно/стерео:** моно-источники (вокал, бас, бочка) можно в моно, стерео-инструменты — в стерео. Если не уверены — экспортируйте всё в стерео, это не ошибка.
- **Пик:** без клипа. Идеально, когда самое громкое место дорожки не выше −6 dBFS.
- **Темп:** укажите BPM и тональность в сообщении или в названии архива.

## Главное правило: одна точка старта
Все файлы должны начинаться **с одного и того же момента** — с первого такта проекта, даже если инструмент вступает только во втором куплете. Тогда звукорежиссёр просто ставит все файлы на ноль, и они встают на свои места.

Если экспортировать каждый кусок отдельно «с того места, где начинается звук», дорожки рассыплются, и на их выравнивание уйдёт время (а иногда точно это сделать невозможно).

В большинстве DAW это делается так:

- **FL Studio:** File → Export → WAV, в окне экспорта включить **Split mixer tracks**. Каждый инструмент должен стоять на своём канале микшера.
- **Ableton Live:** File → Export Audio/Video → Rendered Track: **All Individual Tracks**, диапазон — от начала песни до конца.
- **Logic Pro:** File → Export → **All Tracks as Audio Files**.
- **Cubase:** File → Export → Audio Mixdown → **Channel Batch Export**.
- **Reaper:** Render → Source: **Stems (selected tracks)**, Bounds: Entire project.

## Что отключить перед экспортом
1. **Обработку на мастер-шине** — лимитер, компрессор, «мастеринг»-пресеты. Их делает звукорежиссёр.
2. **Эффекты, в которых вы не уверены.** Правило такое: если эффект — часть звука (дисторшн на гитаре, фильтр на синте, автотюн как стиль), оставьте его. Если это «чтобы звучало громче/лучше» — отключите.
3. **Реверб и дилей на вокале** — лучше прислать две версии: сухую (без эффектов) и с вашими эффектами как референс.
4. **Метроном и тестовые звуки.**

Если в оригинальном бите звук важен именно с обработкой — пришлите обе версии. Лучше лишний файл, чем повторный экспорт.

## Как назвать файлы
Названия файлов экономят кучу времени. Хорошие примеры:

- `01_Kick.wav`, `02_Snare.wav`, `05_Bass.wav`
- `20_Lead_Vocal.wav`, `21_Vocal_Double_L.wav`, `22_Adlibs.wav`
- `30_Guitar_Clean.wav`, `31_Pad.wav`

Плохие: `Audio 1.wav`, `Track 14 (2).wav`, `new new final.wav`. Положите всё в один архив (ZIP) и добавьте в сообщение: темп, тональность, референс-трек и что для вас важнее всего в песне.

## Чек-лист перед отправкой
- все дорожки WAV, 24 бит, частота проекта;
- все файлы одной длины и начинаются с нуля;
- нет клипа, мастер-обработка отключена;
- вокал есть сухой (и, по желанию, с эффектами отдельно);
- файлы подписаны понятно;
- есть референс (1–2 трека) и пара слов о желаемом результате;
- указаны BPM и тональность.

## Типичные ошибки
- **Экспорт только «нужных кусков».** Из-за этого дорожки сдвигаются. Всегда от начала проекта.
- **MP3 вместо WAV.** Теряются детали, особенно на вокале.
- **Лимитер на каждой дорожке.** Звукорежиссёр не сможет вернуть динамику, которую «съели».
- **Забыли адлибы или даблы.** Проверьте, что в архиве всё, что звучит в вашей демке.
- **Разная частота файлов.** Если часть дорожек 44,1 кГц, а часть 48 кГц, они будут звучать не в том темпе и тоне.

Не уверены, что всё сделали правильно? Пришлите как есть — я посмотрю и скажу, нужно ли пересобирать. Подробнее о цене — в статье [сколько стоит сведение и мастеринг](/ru/mixing-mastering-cost.html).

FAQ:
? В каком формате присылать дорожки на сведение?
WAV или AIFF, 24 бит, с той же частотой, что в проекте (44,1 или 48 кГц). MP3 не подходит.
? Нужно ли оставлять эффекты на дорожках?
Эффекты, которые являются частью звука (дисторшн, фильтр, автотюн как стиль), оставьте. Мастер-обработку, лимитеры и «улучшайзеры» отключите. Вокал лучше прислать сухим и отдельно с эффектами.
? Что делать, если у меня только бит одним файлом?
Пришлите бит и отдельные дорожки вокала — это сведение вокала под готовый минус. Полный мультитрек не обязателен.
? Как отправить большие файлы?
Архивом через Google Drive, Dropbox, WeTransfer или Telegram — как вам удобнее. Главное, чтобы ссылка была открыта для просмотра.
? Сколько запаса по громкости оставлять?
Без клипа, желательно с пиком не выше −6 dBFS на каждой дорожке. Громкость делается на сведении и мастеринге.
'''
L['en']='''
TITLE: How to Prepare Stems for Mixing: Step-by-Step Guide (FL Studio, Ableton, Logic)
DESC: How to export tracks for online mixing the right way: WAV format, sample rate, one start point, no master-bus processing. Checklist and common mistakes.
H1: How to prepare stems for online mixing
LEAD: Properly exported tracks are half of a great mix. In short: every track as a separate WAV file, all from the same start point (the very beginning of the project), no master-bus processing, with headroom and clear names. Below is a detailed guide and a checklist.
KW: how to prepare stems for mixing, export tracks for mixing, stems for mixing, how to send tracks to a mixing engineer, export stems FL Studio, mix preparation
SVC: mixing
## What stems and tracks are
**Tracks (track-outs, multitracks)** are every instrument and every vocal take as a separate file: kick, snare, hi-hat, bass, guitar, lead vocal, backing vocals, ad-libs. **Stems** are groups of tracks: all drums in one file, all synths in one file, vocals separately.

For mixing it’s best to send individual tracks, so the engineer can process every sound. If there are a lot of them (50+), you can bounce similar ones together — for example three clap layers into one file. What matters is that vocals, bass, kick and snare are separate.

If you only have the beat as a single file (you bought a beat), that’s fine. Send the beat plus separate vocal tracks. That’s a separate service: [mixing vocals into a finished beat](/vocal-mix-ready-beat.html).

## Export settings
- **Format:** WAV (or AIFF). Not MP3 — it loses quality.
- **Bit depth:** 24-bit (or 32-bit float).
- **Sample rate:** the same as the project — usually 44.1 or 48 kHz. Don’t convert.
- **Mono/stereo:** mono sources (vocal, bass, kick) can be mono, stereo instruments stereo. Not sure? Export everything in stereo — that’s not a mistake.
- **Peak level:** no clipping. Ideally the loudest moment of each track stays below −6 dBFS.
- **Tempo:** write the BPM and key in your message or in the archive name.

## The golden rule: one start point
Every file must start **at the same moment** — bar one of the project, even if the instrument only comes in on the second verse. Then the engineer drops all files at zero and they line up perfectly.

If you export each part separately “from where the sound starts”, the tracks fall apart, and lining them up takes time (and sometimes can’t be done precisely).

In most DAWs it works like this:

- **FL Studio:** File → Export → WAV, enable **Split mixer tracks** in the export window. Every instrument must be routed to its own mixer channel.
- **Ableton Live:** File → Export Audio/Video → Rendered Track: **All Individual Tracks**, range from the start of the song to the end.
- **Logic Pro:** File → Export → **All Tracks as Audio Files**.
- **Cubase:** File → Export → Audio Mixdown → **Channel Batch Export**.
- **Reaper:** Render → Source: **Stems (selected tracks)**, Bounds: Entire project.

## What to turn off before exporting
1. **Master-bus processing** — limiter, compressor, “mastering” presets. That’s the engineer’s job.
2. **Effects you aren’t sure about.** Rule of thumb: if the effect is part of the sound (distortion on a guitar, a filter on a synth, Auto-Tune as a style), keep it. If it’s there “to sound louder/better”, turn it off.
3. **Reverb and delay on vocals** — ideally send two versions: dry and with your effects as a reference.
4. **Click track and test sounds.**

If a sound in the original beat only works with its processing, send both versions. An extra file is better than a second export round.

## How to name your files
Good file names save a lot of time. Good examples:

- `01_Kick.wav`, `02_Snare.wav`, `05_Bass.wav`
- `20_Lead_Vocal.wav`, `21_Vocal_Double_L.wav`, `22_Adlibs.wav`
- `30_Guitar_Clean.wav`, `31_Pad.wav`

Bad ones: `Audio 1.wav`, `Track 14 (2).wav`, `new new final.wav`. Put everything into one ZIP archive and add to your message: tempo, key, a reference track and what matters most to you in the song.

## Checklist before sending
- all tracks WAV, 24-bit, project sample rate;
- all files the same length and starting at zero;
- no clipping, master processing off;
- a dry vocal is included (and optionally a version with effects);
- files are clearly named;
- a reference (1–2 tracks) and a few words about the result you want;
- BPM and key are noted.

## Common mistakes
- **Exporting only “the parts that play”.** Tracks shift out of place. Always export from the start of the project.
- **MP3 instead of WAV.** Detail is lost, especially on vocals.
- **A limiter on every track.** The engineer can’t bring back dynamics that were squashed.
- **Forgotten ad-libs or doubles.** Make sure the archive contains everything you hear in your demo.
- **Mixed sample rates.** If some tracks are 44.1 kHz and others 48 kHz, they will play at the wrong speed and pitch.

Not sure you did everything right? Send it as is — I’ll check and tell you if anything needs re-exporting. For pricing, see [how much mixing and mastering cost](/mixing-mastering-cost.html).

FAQ:
? What format should I send tracks for mixing in?
WAV or AIFF, 24-bit, at the same sample rate as the project (44.1 or 48 kHz). MP3 is not suitable.
? Should I leave effects on the tracks?
Keep effects that are part of the sound (distortion, filters, Auto-Tune as a style). Turn off master processing, limiters and “enhancers”. Send the vocal dry, plus a version with effects if you like.
? What if I only have the beat as one file?
Send the beat and separate vocal tracks — that’s vocal mixing over a finished beat. A full multitrack isn’t required.
? How do I send large files?
As an archive via Google Drive, Dropbox, WeTransfer or Telegram — whatever suits you. Just make sure the link is open for viewing.
? How much headroom should I leave?
No clipping, ideally peaks no higher than −6 dBFS on each track. Loudness is handled in mixing and mastering.
'''
L['de']='''
TITLE: Stems fürs Mixing vorbereiten: Schritt-für-Schritt-Anleitung (FL Studio, Ableton, Logic)
DESC: So exportierst du Spuren richtig fürs Online-Mixing: WAV-Format, Samplerate, gemeinsamer Startpunkt, keine Master-Bearbeitung. Checkliste und typische Fehler.
H1: Stems für das Online-Mixing vorbereiten
LEAD: Richtig exportierte Spuren sind die halbe Miete für einen guten Mix. Kurz gesagt: jede Spur als eigene WAV-Datei, alle vom selben Startpunkt (ganz am Anfang des Projekts), ohne Master-Bus-Bearbeitung, mit Headroom und verständlichen Namen. Hier die ausführliche Anleitung und eine Checkliste.
KW: Stems vorbereiten, Spuren exportieren fürs Mixing, Stems fürs Mixing, Spuren an Mixing Engineer schicken, Stems exportieren FL Studio, Mix vorbereiten
SVC: mixing
## Was Stems und Spuren sind
**Spuren (Track-Outs, Multitracks)** sind jedes Instrument und jeder Gesangs-Take als eigene Datei: Kick, Snare, Hi-Hat, Bass, Gitarre, Lead-Vocal, Backings, Adlibs. **Stems** sind Gruppen von Spuren: alle Drums in einer Datei, alle Synths in einer Datei, Gesang separat.

Fürs Mixing schickst du am besten einzelne Spuren, damit jeder Sound bearbeitet werden kann. Bei sehr vielen Spuren (50+) kannst du ähnliche zusammenfassen – etwa drei Clap-Layer in eine Datei. Wichtig ist, dass Gesang, Bass, Kick und Snare getrennt sind.

Hast du nur den Beat als eine Datei (gekaufter Beat), ist das in Ordnung. Dann schickst du den Beat plus die Gesangsspuren einzeln. Das ist eine eigene Leistung: [Vocals auf einem fertigen Beat mischen](/de/vocal-mix-ready-beat.html).

## Export-Einstellungen
- **Format:** WAV (oder AIFF). Kein MP3 – das kostet Qualität.
- **Bittiefe:** 24 Bit (oder 32 Bit Float).
- **Samplerate:** wie im Projekt – meist 44,1 oder 48 kHz. Nicht konvertieren.
- **Mono/Stereo:** Monoquellen (Gesang, Bass, Kick) dürfen mono sein, Stereo-Instrumente stereo. Unsicher? Alles in Stereo exportieren – das ist kein Fehler.
- **Pegel:** kein Clipping. Ideal ist, wenn die lauteste Stelle jeder Spur unter −6 dBFS bleibt.
- **Tempo:** BPM und Tonart in die Nachricht oder in den Archivnamen schreiben.

## Die goldene Regel: ein Startpunkt
Alle Dateien müssen **im selben Moment beginnen** – bei Takt eins des Projekts, auch wenn das Instrument erst in der zweiten Strophe einsetzt. Dann legt der Engineer alle Dateien auf null, und alles sitzt.

Exportierst du jedes Stück einzeln „ab dort, wo der Sound beginnt“, fällt alles auseinander, und das Ausrichten kostet Zeit (und ist manchmal nicht exakt möglich).

In den meisten DAWs geht das so:

- **FL Studio:** File → Export → WAV, im Exportfenster **Split mixer tracks** aktivieren. Jedes Instrument muss auf einem eigenen Mixer-Kanal liegen.
- **Ableton Live:** File → Export Audio/Video → Rendered Track: **All Individual Tracks**, Bereich vom Songanfang bis zum Ende.
- **Logic Pro:** File → Export → **All Tracks as Audio Files**.
- **Cubase:** File → Export → Audio Mixdown → **Channel Batch Export**.
- **Reaper:** Render → Source: **Stems (selected tracks)**, Bounds: Entire project.

## Was du vor dem Export ausschalten solltest
1. **Bearbeitung auf dem Master-Bus** – Limiter, Kompressor, „Mastering“-Presets. Das macht der Engineer.
2. **Effekte, bei denen du unsicher bist.** Faustregel: Gehört der Effekt zum Sound (Distortion auf der Gitarre, Filter auf dem Synth, Auto-Tune als Stilmittel), bleibt er drauf. Ist er nur da, „damit es lauter/besser klingt“, aus damit.
3. **Hall und Delay auf dem Gesang** – am besten zwei Versionen schicken: trocken und mit deinen Effekten als Referenz.
4. **Klick und Testsounds.**

Funktioniert ein Sound im Original-Beat nur mit seiner Bearbeitung, schick beide Versionen. Eine Datei zu viel ist besser als ein zweiter Export.

## So benennst du die Dateien
Gute Dateinamen sparen viel Zeit. Gute Beispiele:

- `01_Kick.wav`, `02_Snare.wav`, `05_Bass.wav`
- `20_Lead_Vocal.wav`, `21_Vocal_Double_L.wav`, `22_Adlibs.wav`
- `30_Guitar_Clean.wav`, `31_Pad.wav`

Schlechte: `Audio 1.wav`, `Track 14 (2).wav`, `new new final.wav`. Pack alles in ein ZIP-Archiv und schreib dazu: Tempo, Tonart, einen Referenztrack und was dir am Song am wichtigsten ist.

## Checkliste vor dem Versand
- alle Spuren WAV, 24 Bit, Projekt-Samplerate;
- alle Dateien gleich lang und ab null;
- kein Clipping, Master-Bearbeitung aus;
- trockener Gesang dabei (optional zusätzlich mit Effekten);
- Dateien verständlich benannt;
- Referenz (1–2 Tracks) und ein paar Worte zum gewünschten Ergebnis;
- BPM und Tonart angegeben.

## Typische Fehler
- **Nur „die Stellen, die spielen“ exportiert.** Die Spuren verrutschen. Immer ab Projektanfang exportieren.
- **MP3 statt WAV.** Details gehen verloren, besonders beim Gesang.
- **Ein Limiter auf jeder Spur.** Plattgedrückte Dynamik lässt sich nicht zurückholen.
- **Adlibs oder Doubles vergessen.** Prüfe, ob im Archiv alles ist, was im Demo zu hören ist.
- **Gemischte Sampleraten.** Sind manche Spuren 44,1 kHz und andere 48 kHz, laufen sie in falschem Tempo und falscher Tonhöhe.

Unsicher, ob alles stimmt? Schick es einfach so – ich prüfe es und sage dir, ob etwas neu exportiert werden muss. Zu den Preisen: [Was kosten Mixing und Mastering](/de/mixing-mastering-cost.html).

FAQ:
? In welchem Format schicke ich Spuren zum Mixing?
WAV oder AIFF, 24 Bit, mit derselben Samplerate wie das Projekt (44,1 oder 48 kHz). MP3 ist ungeeignet.
? Soll ich Effekte auf den Spuren lassen?
Effekte, die zum Sound gehören (Distortion, Filter, Auto-Tune als Stilmittel), bleiben drauf. Master-Bearbeitung, Limiter und „Enhancer“ ausschalten. Den Gesang trocken schicken, optional zusätzlich mit Effekten.
? Was, wenn ich nur den Beat als eine Datei habe?
Schick den Beat und die Gesangsspuren einzeln – das ist Vocal-Mixing auf einem fertigen Beat. Ein kompletter Multitrack ist nicht nötig.
? Wie verschicke ich große Dateien?
Als Archiv über Google Drive, Dropbox, WeTransfer oder Telegram – wie es dir passt. Der Link muss nur zum Ansehen freigegeben sein.
? Wie viel Headroom soll ich lassen?
Kein Clipping, idealerweise Spitzen nicht über −6 dBFS pro Spur. Die Lautheit entsteht im Mixing und Mastering.
'''
L['fr']='''
TITLE: Comment préparer ses stems pour le mixage : guide étape par étape (FL Studio, Ableton, Logic)
DESC: Comment exporter correctement vos pistes pour un mixage en ligne : format WAV, fréquence, même point de départ, pas de traitement sur le master. Checklist et erreurs fréquentes.
H1: Comment préparer ses stems pour un mixage en ligne
LEAD: Des pistes bien exportées, c’est la moitié d’un bon mix. En bref : chaque piste dans un fichier WAV séparé, toutes depuis le même point de départ (le tout début du projet), sans traitement sur le bus master, avec de la marge et des noms clairs. Voici le guide détaillé et une checklist.
KW: préparer ses stems, exporter les pistes pour le mixage, stems pour mixage, envoyer ses pistes à un ingénieur du son, exporter stems FL Studio, préparation mixage
SVC: mixing
## Pistes et stems : de quoi parle-t-on
Les **pistes (multipistes, track-outs)**, ce sont chaque instrument et chaque prise de voix dans un fichier séparé : grosse caisse, caisse claire, charley, basse, guitare, voix lead, chœurs, ad-libs. Les **stems** sont des groupes de pistes : toute la batterie dans un fichier, tous les synthés dans un autre, la voix à part.

Pour le mixage, l’idéal est d’envoyer les pistes séparées, afin que l’ingénieur puisse traiter chaque son. S’il y en a beaucoup (50+), vous pouvez regrouper les sons similaires — par exemple trois couches de clap en un fichier. L’essentiel : voix, basse, grosse caisse et caisse claire séparées.

Si vous n’avez que l’instru en un seul fichier (instru achetée), aucun problème. Envoyez l’instru et les pistes de voix séparées. C’est un service à part : [mixer une voix sur un instrumental fini](/fr/vocal-mix-ready-beat.html).

## Réglages d’export
- **Format :** WAV (ou AIFF). Pas de MP3 — il dégrade la qualité.
- **Résolution :** 24 bits (ou 32 bits flottant).
- **Fréquence :** la même que le projet — en général 44,1 ou 48 kHz. Ne convertissez pas.
- **Mono/stéréo :** les sources mono (voix, basse, grosse caisse) peuvent être en mono, les instruments stéréo en stéréo. Pas sûr ? Exportez tout en stéréo, ce n’est pas une erreur.
- **Niveau :** pas de saturation. Idéalement, le passage le plus fort de chaque piste reste sous −6 dBFS.
- **Tempo :** indiquez le BPM et la tonalité dans votre message ou dans le nom de l’archive.

## La règle d’or : un seul point de départ
Tous les fichiers doivent **commencer au même instant** — la première mesure du projet, même si l’instrument n’entre qu’au deuxième couplet. L’ingénieur pose alors tous les fichiers à zéro et tout se cale parfaitement.

Si vous exportez chaque partie séparément « là où le son commence », tout se décale, et le recalage prend du temps (parfois il est impossible de le faire précisément).

Dans la plupart des DAW :

- **FL Studio :** File → Export → WAV, activez **Split mixer tracks**. Chaque instrument doit être routé sur sa propre piste de mixeur.
- **Ableton Live :** File → Export Audio/Video → Rendered Track : **All Individual Tracks**, du début à la fin du morceau.
- **Logic Pro :** File → Export → **All Tracks as Audio Files**.
- **Cubase :** File → Export → Audio Mixdown → **Channel Batch Export**.
- **Reaper :** Render → Source : **Stems (selected tracks)**, Bounds : Entire project.

## Ce qu’il faut désactiver avant l’export
1. **Le traitement du bus master** — limiteur, compresseur, presets de « mastering ». C’est le travail de l’ingénieur.
2. **Les effets dont vous n’êtes pas sûr.** Règle simple : si l’effet fait partie du son (distorsion sur la guitare, filtre sur un synthé, Auto-Tune comme style), gardez-le. S’il est là « pour sonner plus fort/mieux », désactivez-le.
3. **Réverb et delay sur la voix** — idéalement, envoyez deux versions : sèche et avec vos effets comme référence.
4. **Le métronome et les sons de test.**

Si un son de l’instru d’origine n’existe qu’avec son traitement, envoyez les deux versions. Mieux vaut un fichier de trop qu’un second export.

## Comment nommer les fichiers
De bons noms font gagner beaucoup de temps. Bons exemples :

- `01_Kick.wav`, `02_Snare.wav`, `05_Bass.wav`
- `20_Lead_Vocal.wav`, `21_Vocal_Double_L.wav`, `22_Adlibs.wav`
- `30_Guitar_Clean.wav`, `31_Pad.wav`

Mauvais : `Audio 1.wav`, `Track 14 (2).wav`, `new new final.wav`. Mettez tout dans une archive ZIP et ajoutez dans votre message : tempo, tonalité, un morceau de référence et ce qui compte le plus pour vous.

## Checklist avant l’envoi
- toutes les pistes en WAV, 24 bits, fréquence du projet ;
- tous les fichiers de même durée et commençant à zéro ;
- pas de saturation, traitement master désactivé ;
- une voix sèche incluse (et éventuellement une version avec effets) ;
- des fichiers clairement nommés ;
- une référence (1–2 morceaux) et quelques mots sur le résultat souhaité ;
- BPM et tonalité indiqués.

## Erreurs fréquentes
- **Exporter seulement « les passages qui jouent ».** Les pistes se décalent. Exportez toujours depuis le début du projet.
- **Du MP3 au lieu du WAV.** On perd des détails, surtout sur la voix.
- **Un limiteur sur chaque piste.** Impossible de récupérer une dynamique écrasée.
- **Ad-libs ou doublages oubliés.** Vérifiez que l’archive contient tout ce qu’on entend dans votre démo.
- **Fréquences différentes.** Si certaines pistes sont en 44,1 kHz et d’autres en 48 kHz, elles joueront à la mauvaise vitesse et hauteur.

Pas sûr d’avoir tout bien fait ? Envoyez tel quel — je vérifie et je vous dis s’il faut réexporter. Pour les prix : [combien coûtent le mixage et le mastering](/fr/mixing-mastering-cost.html).

FAQ:
? Dans quel format envoyer les pistes pour le mixage ?
WAV ou AIFF, 24 bits, à la même fréquence que le projet (44,1 ou 48 kHz). Le MP3 ne convient pas.
? Faut-il laisser les effets sur les pistes ?
Gardez les effets qui font partie du son (distorsion, filtres, Auto-Tune comme style). Désactivez le traitement master, les limiteurs et les « enhancers ». Envoyez la voix sèche, et une version avec effets si vous voulez.
? Et si je n’ai que l’instru en un seul fichier ?
Envoyez l’instru et les pistes de voix séparées : c’est le mixage d’une voix sur instrumental. Un multipiste complet n’est pas obligatoire.
? Comment envoyer de gros fichiers ?
En archive via Google Drive, Dropbox, WeTransfer ou Telegram, comme vous préférez. Il suffit que le lien soit accessible en lecture.
? Quelle marge de niveau laisser ?
Pas de saturation, idéalement des crêtes sous −6 dBFS sur chaque piste. Le volume se fait au mixage et au mastering.
'''
