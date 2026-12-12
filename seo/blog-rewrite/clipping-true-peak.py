L={}
L['uk']='''
TITLE: True Peak і кліпінг: чому трек хрипить після завантаження і як цього уникнути
DESC: Що таке кліпінг і True Peak, чому трек звучить чисто у WAV, але хрипить після завантаження на стримінги, як знайти перегруз у зведенні та мастері і які рівні піків безпечні.
H1: True Peak і кліпінг: як уникнути спотворень
LEAD: Трек звучить чисто у вашій DAW, а після завантаження на Spotify чи YouTube у приспіві з’являється хрипіння, тарілки «тріщать», а вокал на гучних нотах звучить брудно. Це класичні наслідки кліпінгу й неконтрольованих міжсемплових піків. Розбираємо, звідки вони беруться, як їх знайти і які налаштування безпечні для релізу.
KW: кліпінг, true peak, трек хрипить, перегруз у мастері, міжсемплові піки, спотворення після завантаження, dbtp
SVC: mastering
## Що таке кліпінг
Кліпінг — це момент, коли сигнал намагається перевищити максимальний рівень, і верхівки хвилі «обрізаються». У цифровому аудіо максимум — 0 dBFS. Усе, що вище, просто зрізається, і з’являються гармоніки, яких не було в оригіналі: хрипіння, тріск, «пісок».

Кліпінг буває різним:

- **випадковий** — перегруз під час запису, на мастер-шині чи в плагіні;
- **навмисний** — м’який кліпер як інструмент: інженери інколи використовують його на ударних чи в мастері, щоб додати щільності без пампінгу;
- **прихований** — міжсемплові піки, які не видно на звичайному індикаторі.

## Sample Peak і True Peak
Звичайний індикатор показує піки за значеннями семплів. Але між семплами реальна хвиля може підніматися вище — це **міжсемплові піки**. Коли цифровий сигнал перетворюється на аналоговий у навушниках чи колонках, або коли трек конвертують у MP3, AAC чи Ogg, ці піки стають реальними.

**True Peak (dBTP)** — вимірювання, яке оцінює саме ці реальні піки. Тому мастер може показувати −0,1 dBFS за семплами, але мати True Peak +1 dBTP — і після конвертації захрипіти.

## Чому трек хрипить саме після завантаження
Стримінги не відтворюють ваш WAV — вони стискають його у власні формати. Під час стиснення форма хвилі змінюється, і піки можуть вирости. Якщо мастер уже «впритул» до нуля, частина піків виходить за межу. До того ж після конвертації частина сервісів притишує трек через нормалізацію, але хрипіння вже «вшите» в файл.

Про те, як нормалізація впливає на звучання, — у статті [чому гучний мастер звучить тихіше у Spotify](/spotify-loudness-true-peak-ua.html).

## Безпечні рівні для релізу
Практичні орієнтири:

- **True Peak мастеру** — не вище −1 dBTP;
- **для дуже гучних мастерів** (гучніших за −14 LUFS) — краще −2 dBTP або нижче;
- **мастер-шина у зведенні** — без кліпінгу, з запасом кілька децибел перед мастерингом;
- **лімітер** — із режимом True Peak або оверсемплінгом.

Більше про цільову гучність — у статті [гучність і LUFS на стримінгах](/streaming-loudness-lufs-ua.html).

## Як знайти, де саме кліпінг
1. **Перевірте запис** — відкрийте вихідні доріжки: якщо хвиля «пласка» зверху, перегруз був ще під час запису. Його не виправити повністю.
2. **Перевірте плагіни** — деякі плагіни перегружаються всередині, навіть якщо вихід виглядає нормально. Пройдіться ланцюжком і подивіться рівні.
3. **Перевірте мастер-шину** — чи не горить індикатор перегрузу.
4. **Виміряйте True Peak** — будь-яким вимірювачем гучності.
5. **Послухайте конвертацію** — зробіть MP3 чи AAC із мастеру й порівняйте з оригіналом на гучних місцях.

## Як виправити
- **кліпінг у записі** — частково допомагають спеціальні інструменти відновлення, але краще перезаписати;
- **кліпінг у зведенні** — знизити рівні на каналах і шині, перебудувати гейн-стейджинг;
- **кліпінг у мастері** — зменшити гучність, налаштувати лімітер із True Peak, перевірити баланс низу, який часто «з’їдає» запас;
- **різкість на тарілках і шиплячих** — часто це не кліпінг, а надлишок високих частот; тут допоможе деесер і еквалайзер.

## Кліпінг і AI-треки
Треки, згенеровані Suno та іншими AI-сервісами, часто вже мають спотворення й артефакти, які легко сплутати з кліпінгом. Мастеринг їх не прибере — потрібна чистка стемів або перезбірка. Детальніше — у статті [AI-артефакти в аудіо](/ai-audio-artifacts-ua.html).

## Перевірка мастеру в R Music Records
Кожен мастер я перевіряю на True Peak і слухаю після конвертації у стримінгові формати, щоб на Spotify, Apple Music і YouTube він звучав так само чисто, як у студії. Мастеринг — **1 000 ₴**, зведення вокалу під біт — 3 500 ₴. Якщо ваш трек уже хрипить — надішліть його, я скажу, де проблема: у записі, зведенні чи мастері. Приклади робіт — на сторінці [мастеринг](/mastering-ua.html).

FAQ:
? Чому трек хрипить на Spotify, а у WAV звучить нормально?
Під час конвертації у стиснені формати піки зростають. Якщо мастер має True Peak близько 0 dBTP або вище, з’являються спотворення.
? Який True Peak безпечний для стримінгів?
Не вище −1 dBTP, для дуже гучних мастерів — −2 dBTP або нижче.
? Чи можна прибрати кліпінг із запису?
Частково, спеціальними інструментами відновлення. Сильний перегруз краще перезаписати.
? Чи завжди кліпінг — це погано?
Ні. Навмисний м’який кліпінг — інструмент для щільності. Погано, коли він випадковий і чутний як хрипіння.
? Скільки коштує перевірка й мастеринг треку?
Мастеринг у R Music Records — 1 000 ₴ за трек, з перевіркою True Peak і прослуховуванням після конвертації.
'''
L['ru']='''
TITLE: Клиппинг и True Peak: почему трек хрипит после загрузки и как этого избежать
DESC: Что такое клиппинг и True Peak, почему трек звучит чисто в WAV, но хрипит после загрузки на стриминги, как найти перегруз в сведении и мастере и какие уровни пиков безопасны.
H1: Клиппинг и True Peak: как избежать искажений
LEAD: Трек звучит чисто в вашей DAW, а после загрузки на Spotify или YouTube в припеве появляется хрип, тарелки «трещат», а вокал на громких нотах звучит грязно. Это классические последствия клиппинга и неконтролируемых межсэмпловых пиков. Разбираем, откуда они берутся, как их найти и какие настройки безопасны для релиза.
KW: клиппинг, true peak, трек хрипит, перегруз в мастере, межсэмпловые пики, искажения после загрузки, dbtp
SVC: mastering
## Что такое клиппинг
Клиппинг — это момент, когда сигнал пытается превысить максимальный уровень, и вершины волны «обрезаются». В цифровом аудио максимум — 0 dBFS. Всё, что выше, просто срезается, и появляются гармоники, которых не было в оригинале: хрип, треск, «песок».

Клиппинг бывает разным:

- **случайный** — перегруз при записи, на мастер-шине или в плагине;
- **намеренный** — мягкий клиппер как инструмент: инженеры иногда используют его на ударных или в мастере, чтобы добавить плотности без пампинга;
- **скрытый** — межсэмпловые пики, которые не видно на обычном индикаторе.

## Sample Peak и True Peak
Обычный индикатор показывает пики по значениям сэмплов. Но между сэмплами реальная волна может подниматься выше — это **межсэмпловые пики**. Когда цифровой сигнал преобразуется в аналоговый в наушниках или колонках, или когда трек конвертируют в MP3, AAC или Ogg, эти пики становятся реальными.

**True Peak (dBTP)** — измерение, которое оценивает именно эти реальные пики. Поэтому мастер может показывать −0,1 dBFS по сэмплам, но иметь True Peak +1 dBTP — и после конвертации захрипеть.

## Почему трек хрипит именно после загрузки
Стриминги не воспроизводят ваш WAV — они сжимают его в собственные форматы. При сжатии форма волны меняется, и пики могут вырасти. Если мастер уже «впритык» к нулю, часть пиков выходит за предел. К тому же после конвертации часть сервисов приглушает трек из-за нормализации, но хрип уже «вшит» в файл.

О том, как нормализация влияет на звучание, — в статье [почему громкий мастер на Spotify звучит тише](/ru/spotify-loudness-true-peak.html).

## Безопасные уровни для релиза
Практические ориентиры:

- **True Peak мастера** — не выше −1 dBTP;
- **для очень громких мастеров** (громче −14 LUFS) — лучше −2 dBTP или ниже;
- **мастер-шина в сведении** — без клиппинга, с запасом в несколько децибел перед мастерингом;
- **лимитер** — с режимом True Peak или оверсэмплингом.

Больше о целевой громкости — в статье [громкость и LUFS на стримингах](/ru/streaming-loudness-lufs.html).

## Как найти, где именно клиппинг
1. **Проверьте запись** — откройте исходные дорожки: если волна «плоская» сверху, перегруз был ещё при записи. Его не исправить полностью.
2. **Проверьте плагины** — некоторые плагины перегружаются внутри, даже если выход выглядит нормально. Пройдитесь по цепочке и посмотрите уровни.
3. **Проверьте мастер-шину** — не горит ли индикатор перегруза.
4. **Измерьте True Peak** — любым измерителем громкости.
5. **Послушайте конвертацию** — сделайте MP3 или AAC из мастера и сравните с оригиналом на громких местах.

## Как исправить
- **клиппинг в записи** — частично помогают специальные инструменты восстановления, но лучше перезаписать;
- **клиппинг в сведении** — снизить уровни на каналах и шине, перестроить гейн-стейджинг;
- **клиппинг в мастере** — уменьшить громкость, настроить лимитер с True Peak, проверить баланс низа, который часто «съедает» запас;
- **резкость на тарелках и шипящих** — часто это не клиппинг, а избыток высоких частот; здесь поможет деэссер и эквалайзер.

## Клиппинг и AI-треки
Треки, сгенерированные Suno и другими AI-сервисами, часто уже имеют искажения и артефакты, которые легко спутать с клиппингом. Мастеринг их не уберёт — нужна чистка стемов или пересборка. Подробнее — в статье [AI-артефакты в аудио](/ru/ai-audio-artifacts.html).

## Проверка мастера в R Music Records
Каждый мастер я проверяю на True Peak и слушаю после конвертации в стриминговые форматы, чтобы на Spotify, Apple Music и YouTube он звучал так же чисто, как в студии. Мастеринг — **от 25 $**, сведение вокала под бит — от 78 $. Если ваш трек уже хрипит — пришлите его, я скажу, где проблема: в записи, сведении или мастере. Примеры работ — на странице [мастеринга](/ru/mastering.html).

FAQ:
? Почему трек хрипит на Spotify, а в WAV звучит нормально?
При конвертации в сжатые форматы пики растут. Если у мастера True Peak около 0 dBTP или выше, появляются искажения.
? Какой True Peak безопасен для стримингов?
Не выше −1 dBTP, для очень громких мастеров — −2 dBTP или ниже.
? Можно ли убрать клиппинг из записи?
Частично, специальными инструментами восстановления. Сильный перегруз лучше перезаписать.
? Всегда ли клиппинг — это плохо?
Нет. Намеренный мягкий клиппинг — инструмент для плотности. Плохо, когда он случайный и слышен как хрип.
? Сколько стоит проверка и мастеринг трека?
Мастеринг в R Music Records — от 25 $ за трек, с проверкой True Peak и прослушиванием после конвертации.
'''
L['en']='''
TITLE: Clipping and True Peak: Why Your Track Distorts After Upload and How to Avoid It
DESC: What clipping and True Peak are, why a track sounds clean as WAV but distorts after uploading to streaming, how to find overloads in the mix and master, and which peak levels are safe.
H1: Clipping and True Peak: avoiding distortion
LEAD: Your track sounds clean in the DAW, but after uploading to Spotify or YouTube the chorus starts to crackle, cymbals sound brittle and the vocal gets dirty on loud notes. These are the classic results of clipping and uncontrolled inter-sample peaks. Here’s where they come from, how to find them and which settings are safe for release.
KW: clipping, true peak, track distorts after upload, master clipping, inter-sample peaks, distortion on spotify, dbtp
SVC: mastering
## What clipping is
Clipping happens when a signal tries to exceed the maximum level and the tops of the waveform get cut off. In digital audio the maximum is 0 dBFS. Anything above it is simply chopped off, creating harmonics that weren’t in the original: crackle, buzz, grit.

There are different kinds:

- **accidental** — overload while recording, on the master bus or inside a plugin;
- **intentional** — a soft clipper used as a tool: engineers sometimes use one on drums or in mastering to add density without pumping;
- **hidden** — inter-sample peaks that a normal meter doesn’t show.

## Sample Peak vs True Peak
A regular meter reads peaks from sample values. But between samples the real waveform can rise higher — these are **inter-sample peaks**. When the digital signal is converted to analog in headphones or speakers, or when the track is encoded to MP3, AAC or Ogg, those peaks become real.

**True Peak (dBTP)** measures exactly those real peaks. So a master can read −0.1 dBFS on sample peaks yet have a True Peak of +1 dBTP — and distort after conversion.

## Why the track distorts after upload
Streaming services don’t play your WAV — they encode it into their own formats. Encoding changes the waveform, and peaks can rise. If the master already sits right at zero, some peaks go over. And although some services then turn the track down through normalization, the distortion is already baked into the file.

How normalization affects the sound: [why a loud master can sound quieter on Spotify](/spotify-loudness-true-peak.html).

## Safe levels for release
Practical guidelines:

- **master True Peak** — no higher than −1 dBTP;
- **very loud masters** (louder than −14 LUFS) — better −2 dBTP or lower;
- **mix bus** — no clipping, with a few dB of headroom before mastering;
- **limiter** — with a True Peak mode or oversampling.

More on target loudness: [streaming loudness and LUFS](/streaming-loudness-lufs.html).

## How to find where the clipping is
1. **Check the recording** — open the source tracks: if the waveform is flat on top, it clipped during recording. That can’t be fully fixed.
2. **Check the plugins** — some plugins overload internally even if the output looks fine. Walk through the chain and check levels.
3. **Check the master bus** — is the clip indicator lit?
4. **Measure True Peak** — with any loudness meter.
5. **Listen to an encode** — make an MP3 or AAC of the master and compare loud passages with the original.

## How to fix it
- **clipping in the recording** — restoration tools help partly, but re-recording is better;
- **clipping in the mix** — lower channel and bus levels, rebuild the gain staging;
- **clipping in the master** — reduce loudness, set the limiter to True Peak, check the low-end balance, which often eats headroom;
- **harsh cymbals and sibilance** — often not clipping but excess highs; a de-esser and EQ help here.

## Clipping and AI tracks
Tracks generated by Suno and other AI services often already contain distortion and artifacts that are easy to confuse with clipping. Mastering won’t remove them — stem cleanup or a rebuild is needed. More in [AI artifacts in audio](/ai-audio-artifacts.html).

## Master checks at R Music Records
I check every master for True Peak and listen after encoding to streaming formats, so it sounds as clean on Spotify, Apple Music and YouTube as in the studio. Mastering **from $25**, vocals over a beat from $78. If your track already distorts, send it and I’ll tell you where the problem is: the recording, the mix or the master. Examples on the [mastering page](/mastering.html).

FAQ:
? Why does my track distort on Spotify but sound fine as WAV?
Encoding to compressed formats raises peaks. If the master’s True Peak is around 0 dBTP or higher, distortion appears.
? What True Peak is safe for streaming?
No higher than −1 dBTP; for very loud masters −2 dBTP or lower.
? Can clipping be removed from a recording?
Partly, with restoration tools. Heavy clipping is better re-recorded.
? Is clipping always bad?
No. Intentional soft clipping is a tool for density. It’s bad when it’s accidental and audible as distortion.
? How much does checking and mastering a track cost?
Mastering at R Music Records is from $25 per track, with True Peak checks and listening after encoding.
'''
L['de']='''
TITLE: Clipping und True Peak: Warum ein Track nach dem Upload verzerrt und wie man es vermeidet
DESC: Was Clipping und True Peak sind, warum ein Track als WAV sauber klingt, nach dem Upload auf Streamingdienste aber verzerrt, wie man Übersteuerung in Mix und Master findet und welche Spitzenpegel sicher sind.
H1: Clipping und True Peak: Verzerrungen vermeiden
LEAD: Dein Track klingt in der DAW sauber, doch nach dem Upload auf Spotify oder YouTube knistert der Refrain, die Becken klingen spröde und der Gesang wird bei lauten Tönen schmutzig. Das sind typische Folgen von Clipping und unkontrollierten Intersample-Peaks. Hier erfährst du, woher sie kommen, wie man sie findet und welche Einstellungen für ein Release sicher sind.
KW: Clipping, True Peak, Track verzerrt nach Upload, Master übersteuert, Intersample Peaks, Verzerrung Spotify, dBTP
SVC: mastering
## Was Clipping ist
Clipping entsteht, wenn ein Signal den Maximalpegel überschreiten will und die Spitzen der Wellenform abgeschnitten werden. Im digitalen Audio liegt das Maximum bei 0 dBFS. Alles darüber wird abgeschnitten, und es entstehen Obertöne, die im Original nicht vorhanden waren: Knistern, Kratzen, „Sand“.

Es gibt verschiedene Arten:

- **ungewollt** – Übersteuerung bei der Aufnahme, auf dem Summenbus oder in einem Plugin;
- **gewollt** – ein Soft-Clipper als Werkzeug: Engineers nutzen ihn manchmal auf Drums oder im Mastering für mehr Dichte ohne Pumpen;
- **versteckt** – Intersample-Peaks, die ein normales Meter nicht anzeigt.

## Sample Peak und True Peak
Ein normales Meter liest Spitzen aus den Samplewerten. Zwischen den Samples kann die echte Wellenform aber höher steigen – das sind **Intersample-Peaks**. Wird das digitale Signal in Kopfhörern oder Boxen analog gewandelt oder der Track in MP3, AAC oder Ogg kodiert, werden diese Spitzen real.

**True Peak (dBTP)** misst genau diese echten Spitzen. Ein Master kann also bei −0,1 dBFS Sample Peak liegen und trotzdem +1 dBTP True Peak haben – und nach der Konvertierung verzerren.

## Warum der Track gerade nach dem Upload verzerrt
Streamingdienste spielen nicht dein WAV ab – sie kodieren es in eigene Formate. Dabei verändert sich die Wellenform, und die Spitzen können steigen. Liegt der Master schon direkt an der Null, gehen einige Spitzen darüber. Auch wenn manche Dienste den Track danach per Normalisierung leiser machen, ist die Verzerrung bereits in der Datei.

Wie Normalisierung den Klang beeinflusst: [Warum ein lauter Master auf Spotify leiser wirken kann](/de/spotify-loudness-true-peak.html).

## Sichere Pegel für ein Release
Praxiswerte:

- **True Peak des Masters** – höchstens −1 dBTP;
- **sehr laute Master** (lauter als −14 LUFS) – besser −2 dBTP oder weniger;
- **Summenbus im Mix** – kein Clipping, mit einigen dB Reserve vor dem Mastering;
- **Limiter** – mit True-Peak-Modus oder Oversampling.

Mehr zur Ziellautheit: [Lautheit und LUFS beim Streaming](/de/streaming-loudness-lufs.html).

## So findest du das Clipping
1. **Prüfe die Aufnahme** – öffne die Quellspuren: Ist die Wellenform oben flach, wurde schon bei der Aufnahme übersteuert. Das lässt sich nicht vollständig reparieren.
2. **Prüfe die Plugins** – manche übersteuern intern, obwohl der Ausgang normal aussieht. Geh die Kette durch und prüfe die Pegel.
3. **Prüfe den Summenbus** – leuchtet die Clip-Anzeige?
4. **Miss den True Peak** – mit einem beliebigen Lautheitsmesser.
5. **Hör dir eine Kodierung an** – erstelle ein MP3 oder AAC des Masters und vergleiche laute Stellen mit dem Original.

## So behebst du es
- **Clipping in der Aufnahme** – Restaurations-Tools helfen teilweise, eine neue Aufnahme ist besser;
- **Clipping im Mix** – Kanal- und Buspegel senken, Gain-Staging neu aufbauen;
- **Clipping im Master** – Lautheit reduzieren, Limiter auf True Peak stellen, die Bassbalance prüfen, die oft Reserve frisst;
- **scharfe Becken und Zischlaute** – oft kein Clipping, sondern zu viele Höhen; hier helfen De-Esser und EQ.

## Clipping und KI-Tracks
Von Suno und anderen KI-Diensten generierte Tracks enthalten oft schon Verzerrungen und Artefakte, die man leicht mit Clipping verwechselt. Mastering entfernt sie nicht – dafür braucht es Stem-Bereinigung oder einen Neuaufbau. Mehr in [KI-Artefakte im Audio](/de/ai-audio-artifacts.html).

## Master-Prüfung bei R Music Records
Jeden Master prüfe ich auf True Peak und höre ihn nach der Kodierung in Streamingformate, damit er auf Spotify, Apple Music und YouTube so sauber klingt wie im Studio. Mastering **ab 25 $**, Vocals auf einen Beat ab 78 $. Verzerrt dein Track schon? Schick ihn mir, und ich sage dir, wo das Problem liegt: in Aufnahme, Mix oder Master. Beispiele auf der [Mastering-Seite](/de/mastering.html).

FAQ:
? Warum verzerrt mein Track auf Spotify, klingt als WAV aber gut?
Bei der Kodierung in komprimierte Formate steigen die Spitzen. Liegt der True Peak des Masters um 0 dBTP oder höher, entstehen Verzerrungen.
? Welcher True Peak ist für Streaming sicher?
Höchstens −1 dBTP; bei sehr lauten Mastern −2 dBTP oder weniger.
? Lässt sich Clipping aus einer Aufnahme entfernen?
Teilweise, mit Restaurations-Tools. Starkes Clipping nimmt man besser neu auf.
? Ist Clipping immer schlecht?
Nein. Gewolltes Soft-Clipping ist ein Werkzeug für Dichte. Schlecht ist es, wenn es ungewollt und als Verzerrung hörbar ist.
? Was kostet Prüfung und Mastering eines Tracks?
Mastering bei R Music Records ab 25 $ pro Track, mit True-Peak-Prüfung und Abhören nach der Kodierung.
'''
L['fr']='''
TITLE: Clipping et True Peak : pourquoi le morceau sature après mise en ligne
DESC: Ce que sont le clipping et le True Peak, pourquoi un titre sonne propre en WAV mais sature une fois en ligne, comment trouver la saturation dans le mix et le master, et quels niveaux de crête sont sûrs.
H1: Clipping et True Peak : éviter la distorsion
LEAD: Votre titre sonne propre dans le DAW, mais une fois sur Spotify ou YouTube, le refrain grésille, les cymbales deviennent cassantes et la voix sonne sale sur les notes fortes. Ce sont les conséquences classiques du clipping et des crêtes inter-échantillons non contrôlées. Voici d’où elles viennent, comment les trouver et quels réglages sont sûrs pour une sortie.
KW: clipping, true peak, titre sature après mise en ligne, saturation master, crêtes inter-échantillons, distorsion spotify, dbtp
SVC: mastering
## Qu’est-ce que le clipping
Le clipping survient quand un signal tente de dépasser le niveau maximal et que le haut de la forme d’onde est coupé. En audio numérique, le maximum est 0 dBFS. Tout ce qui dépasse est tranché, créant des harmoniques absentes de l’original : grésillement, crépitement, « sable ».

Il en existe plusieurs sortes :

- **accidentel** — saturation à l’enregistrement, sur le bus master ou dans un plugin ;
- **volontaire** — un soft clipper utilisé comme outil : les ingénieurs s’en servent parfois sur la batterie ou au mastering pour gagner en densité sans pompage ;
- **caché** — les crêtes inter-échantillons, invisibles sur un indicateur classique.

## Sample Peak et True Peak
Un indicateur classique lit les crêtes à partir des valeurs d’échantillons. Mais entre deux échantillons, la vraie forme d’onde peut monter plus haut — ce sont les **crêtes inter-échantillons**. Quand le signal numérique est converti en analogique dans un casque ou des enceintes, ou encodé en MP3, AAC ou Ogg, ces crêtes deviennent réelles.

Le **True Peak (dBTP)** mesure précisément ces crêtes réelles. Un master peut donc afficher −0,1 dBFS en sample peak et avoir un True Peak de +1 dBTP — et saturer après conversion.

## Pourquoi le titre sature justement après la mise en ligne
Les plateformes ne lisent pas votre WAV — elles l’encodent dans leurs propres formats. L’encodage modifie la forme d’onde et les crêtes peuvent monter. Si le master est déjà collé à zéro, certaines crêtes dépassent. Et même si certaines plateformes baissent ensuite le titre par normalisation, la distorsion est déjà inscrite dans le fichier.

L’effet de la normalisation sur le son : [pourquoi un master très fort peut sembler plus faible sur Spotify](/fr/spotify-loudness-true-peak.html).

## Les niveaux sûrs pour une sortie
Repères pratiques :

- **True Peak du master** — pas plus de −1 dBTP ;
- **masters très forts** (au-delà de −14 LUFS) — plutôt −2 dBTP ou moins ;
- **bus master au mixage** — sans clipping, avec quelques dB de marge avant le mastering ;
- **limiteur** — avec un mode True Peak ou du suréchantillonnage.

Plus sur le volume cible : [niveau sonore et LUFS en streaming](/fr/streaming-loudness-lufs.html).

## Comment trouver où ça sature
1. **Vérifiez l’enregistrement** — ouvrez les pistes sources : si la forme d’onde est plate en haut, elle a saturé à l’enregistrement. Impossible à réparer complètement.
2. **Vérifiez les plugins** — certains saturent en interne même si la sortie semble normale. Parcourez la chaîne et regardez les niveaux.
3. **Vérifiez le bus master** — l’indicateur de saturation s’allume-t-il ?
4. **Mesurez le True Peak** — avec n’importe quel loudness-mètre.
5. **Écoutez un encodage** — créez un MP3 ou un AAC du master et comparez les passages forts avec l’original.

## Comment corriger
- **clipping à l’enregistrement** — les outils de restauration aident en partie, mais mieux vaut réenregistrer ;
- **clipping au mixage** — baisser les niveaux des pistes et du bus, refaire le gain staging ;
- **clipping au master** — réduire le volume, régler le limiteur en True Peak, vérifier l’équilibre des graves qui mange souvent la marge ;
- **cymbales et sifflantes agressives** — souvent pas du clipping mais un excès d’aigus ; un de-esser et un EQ aident.

## Clipping et titres IA
Les titres générés par Suno et d’autres services IA contiennent souvent déjà de la distorsion et des artefacts faciles à confondre avec du clipping. Le mastering ne les supprime pas — il faut nettoyer les stems ou reconstruire. Plus de détails : [artefacts IA dans l’audio](/fr/ai-audio-artifacts.html).

## Vérification des masters chez R Music Records
Je vérifie le True Peak de chaque master et je l’écoute après encodage aux formats de streaming, pour qu’il sonne aussi propre sur Spotify, Apple Music et YouTube qu’en studio. Mastering **à partir de 25 $**, voix sur instru à partir de 78 $. Votre titre sature déjà ? Envoyez-le, je vous dirai où est le problème : enregistrement, mix ou master. Exemples sur la [page mastering](/fr/mastering.html).

FAQ:
? Pourquoi mon titre sature sur Spotify alors qu’il sonne bien en WAV ?
L’encodage en formats compressés fait monter les crêtes. Si le True Peak du master est autour de 0 dBTP ou plus, la distorsion apparaît.
? Quel True Peak est sûr pour le streaming ?
Pas plus de −1 dBTP ; pour les masters très forts, −2 dBTP ou moins.
? Peut-on supprimer le clipping d’un enregistrement ?
En partie, avec des outils de restauration. Une forte saturation mérite un réenregistrement.
? Le clipping est-il toujours mauvais ?
Non. Le soft clipping volontaire est un outil de densité. Il pose problème quand il est accidentel et audible comme une distorsion.
? Combien coûtent la vérification et le mastering d’un titre ?
Le mastering chez R Music Records coûte à partir de 25 $ par titre, avec vérification du True Peak et écoute après encodage.
'''
