L={}
L['uk']='''
TITLE: Гучність і LUFS на стримінгах: скільки насправді потрібно
DESC: Що таке LUFS, як Spotify, Apple Music і YouTube вирівнюють гучність, яку гучність мастеру обирати для свого жанру, навіщо стежити за True Peak і чому «−14 LUFS» — не обов’язкова ціль.
H1: Гучність і LUFS на стримінгах
LEAD: «Під яку гучність робити мастер для Spotify?» — одне з найчастіших питань артистів. Коротка відповідь: стримінги самі вирівнюють гучність, тому гнатися за максимумом немає сенсу, але й робити трек тихим під «−14 LUFS» теж не обов’язково. Нижче — як це працює насправді й як обрати правильну гучність для свого треку.
KW: lufs для стримінгів, гучність мастеру spotify, lufs spotify, яка гучність треку, -14 lufs, нормалізація гучності, мастеринг гучність
SVC: mastering
## Що таке LUFS
LUFS (Loudness Units relative to Full Scale) — одиниця вимірювання гучності, яка враховує, як її сприймає людське вухо. На відміну від піків, LUFS показує «середню відчутну» гучність треку.

Важливі показники:

- **Integrated LUFS** — середня гучність усього треку; саме за нею стримінги вирівнюють звук;
- **Short-term LUFS** — гучність за останні кілька секунд, зручно дивитися на приспіви;
- **True Peak (dBTP)** — реальний пік сигналу з урахуванням того, як він відтворюватиметься після конвертації;
- **LRA** — діапазон гучності, тобто наскільки трек «дихає» між тихими й гучними частинами.

## Як стримінги вирівнюють гучність
Більшість сервісів використовують нормалізацію: якщо трек гучніший за їхній орієнтир, вони його притишують; якщо тихіший — у деяких випадках трохи підсилюють. Орієнтовні рівні (сервіси періодично змінюють налаштування, тож це приблизні значення):

- **Spotify** — близько −14 LUFS за замовчуванням;
- **YouTube** — близько −14 LUFS, тихіші треки зазвичай не підсилює;
- **Apple Music** — близько −16 LUFS з увімкненою функцією Sound Check;
- **Deezer** — близько −15 LUFS.

Головний висновок: якщо ваш мастер −8 LUFS, Spotify притишить його приблизно на 6 дБ. Він не стане «гучнішим за всіх» — він стане таким самим за гучністю, але, можливо, більш пласким.

## Чому гучніший мастер може звучати гірше
Щоб зробити трек дуже гучним, мастеринг-інженер стискає динаміку й обмежує піки. До певної межі це додає щільності й енергії. Але якщо перестаратися:

- зникає удар бочки й малого;
- приспів перестає «вибухати» відносно куплету;
- з’являються спотворення на вокалі й тарілках;
- після нормалізації трек звучить тихіше й пласкіше за конкурентів з динамікою.

Детальніше — у статті [чому гучний мастер звучить тихіше у Spotify](/spotify-loudness-true-peak-ua.html).

## То скільки LUFS робити
Немає однієї правильної цифри. Орієнтири на практиці:

- **акустика, джаз, класика, ембієнт** — часто −16…−12 LUFS, щоб зберегти дихання;
- **поп, інді, рок** — зазвичай −11…−8 LUFS;
- **реп, трап, EDM, метал** — часто −9…−6 LUFS, бо щільність є частиною жанру.

«−14 LUFS» — це рівень, до якого Spotify приводить гучність, а не обов’язкова ціль для мастеру. Мастер варто робити такої гучності, за якої він найкраще звучить у вашому жанрі поруч із референсами. Як обирати референси — у статті [референсні треки](/reference-tracks-ua.html).

## True Peak: не забувайте про запас
Під час конвертації в стримінгові формати (AAC, Ogg, Opus) піки можуть зростати. Якщо мастер має True Peak 0 dBTP, після конвертації можуть з’явитися спотворення. Типова рекомендація — тримати True Peak у межах −1 dBTP, а для дуже гучних мастерів — ще нижче. Що відбувається, коли про це забувають, — у статті [True Peak і кліпінг](/clipping-true-peak-ua.html).

## Як перевірити свій трек
1. Відкрийте мастер у будь-якому вимірювачі гучності (є безкоштовні плагіни).
2. Подивіться Integrated LUFS і True Peak.
3. Порівняйте з 2–3 референсами у своєму жанрі, вирівнявши їх за гучністю.
4. Слухайте не лише гучність, а й удар, ширину й чистоту на однаковому рівні.

## Що дає професійний мастеринг
Мастеринг — це не «зробити гучніше». Це баланс тембру, контроль динаміки, ширина, підготовка до різних систем відтворення й правильна гучність для вашого жанру. У R Music Records мастеринг — **1 000 ₴** за трек, зведення + мастеринг — від 4 500 ₴. Я надсилаю мастер із перевіреним рівнем LUFS і True Peak. Приклади «до/після» — на сторінці [мастеринг](/mastering-ua.html). Різницю між зведенням і мастерингом пояснено в статті [зведення чи мастеринг](/mixing-vs-mastering-ua.html).

FAQ:
? Чи обов’язково робити мастер на −14 LUFS для Spotify?
Ні. −14 LUFS — це рівень, до якого Spotify вирівнює гучність. Мастер варто робити такої гучності, яка найкраще звучить у вашому жанрі, з запасом по True Peak.
? Чи притишить Spotify мій гучний трек?
Так, якщо його гучність вища за рівень нормалізації. Тому надмірна гучність не дає переваги, а лише забирає динаміку.
? Який True Peak обрати для стримінгів?
Зазвичай не вище −1 dBTP. Для дуже гучних мастерів краще залишити більший запас, щоб уникнути спотворень після конвертації.
? Чому мій трек тихіший за інші на YouTube?
Можливо, у нього менша щільність або інший баланс частот. YouTube притишує гучні треки, але тихі зазвичай не підсилює, тому дуже тихий мастер може програвати.
? Скільки коштує мастеринг у R Music Records?
1 000 ₴ за трек; зведення разом із мастерингом — від 4 500 ₴.
'''
L['ru']='''
TITLE: Громкость и LUFS на стримингах: сколько действительно нужно
DESC: Что такое LUFS, как Spotify, Apple Music и YouTube выравнивают громкость, какую громкость мастера выбирать для своего жанра, зачем следить за True Peak и почему «−14 LUFS» — не обязательная цель.
H1: Громкость и LUFS на стримингах
LEAD: «Под какую громкость делать мастер для Spotify?» — один из самых частых вопросов артистов. Короткий ответ: стриминги сами выравнивают громкость, поэтому гнаться за максимумом нет смысла, но и делать трек тихим под «−14 LUFS» тоже не обязательно. Ниже — как это работает на самом деле и как выбрать правильную громкость для своего трека.
KW: lufs для стримингов, громкость мастера spotify, lufs spotify, какая громкость трека, -14 lufs, нормализация громкости, мастеринг громкость
SVC: mastering
## Что такое LUFS
LUFS (Loudness Units relative to Full Scale) — единица измерения громкости, которая учитывает, как её воспринимает человеческое ухо. В отличие от пиков, LUFS показывает «среднюю ощущаемую» громкость трека.

Важные показатели:

- **Integrated LUFS** — средняя громкость всего трека; именно по ней стриминги выравнивают звук;
- **Short-term LUFS** — громкость за последние несколько секунд, удобно смотреть на припевы;
- **True Peak (dBTP)** — реальный пик сигнала с учётом того, как он будет воспроизводиться после конвертации;
- **LRA** — диапазон громкости, то есть насколько трек «дышит» между тихими и громкими частями.

## Как стриминги выравнивают громкость
Большинство сервисов используют нормализацию: если трек громче их ориентира, они его приглушают; если тише — в некоторых случаях немного усиливают. Ориентировочные уровни (сервисы периодически меняют настройки, поэтому значения приблизительные):

- **Spotify** — около −14 LUFS по умолчанию;
- **YouTube** — около −14 LUFS, более тихие треки обычно не усиливает;
- **Apple Music** — около −16 LUFS с включённой функцией Sound Check;
- **Deezer** — около −15 LUFS.

Главный вывод: если ваш мастер −8 LUFS, Spotify приглушит его примерно на 6 дБ. Он не станет «громче всех» — он станет таким же по громкости, но, возможно, более плоским.

## Почему более громкий мастер может звучать хуже
Чтобы сделать трек очень громким, мастеринг-инженер сжимает динамику и ограничивает пики. До определённого предела это добавляет плотности и энергии. Но если перестараться:

- пропадает удар бочки и малого;
- припев перестаёт «взрываться» относительно куплета;
- появляются искажения на вокале и тарелках;
- после нормализации трек звучит тише и площе конкурентов с динамикой.

Подробнее — в статье [почему громкий мастер на Spotify звучит тише](/ru/spotify-loudness-true-peak.html).

## Так сколько LUFS делать
Одной правильной цифры нет. Ориентиры на практике:

- **акустика, джаз, классика, эмбиент** — часто −16…−12 LUFS, чтобы сохранить дыхание;
- **поп, инди, рок** — обычно −11…−8 LUFS;
- **рэп, трэп, EDM, метал** — часто −9…−6 LUFS, потому что плотность — часть жанра.

«−14 LUFS» — это уровень, к которому Spotify приводит громкость, а не обязательная цель для мастера. Мастер стоит делать такой громкости, при которой он лучше всего звучит в вашем жанре рядом с референсами. Как выбирать референсы — в статье [референсные треки](/ru/reference-tracks.html).

## True Peak: не забывайте о запасе
При конвертации в стриминговые форматы (AAC, Ogg, Opus) пики могут вырасти. Если у мастера True Peak 0 dBTP, после конвертации могут появиться искажения. Типичная рекомендация — держать True Peak в пределах −1 dBTP, а для очень громких мастеров — ещё ниже. Что происходит, когда об этом забывают, — в статье [клиппинг и True Peak](/ru/clipping-true-peak.html).

## Как проверить свой трек
1. Откройте мастер в любом измерителе громкости (есть бесплатные плагины).
2. Посмотрите Integrated LUFS и True Peak.
3. Сравните с 2–3 референсами в своём жанре, выровняв их по громкости.
4. Слушайте не только громкость, но и удар, ширину и чистоту на одинаковом уровне.

## Что даёт профессиональный мастеринг
Мастеринг — это не «сделать громче». Это баланс тембра, контроль динамики, ширина, подготовка к разным системам воспроизведения и правильная громкость для вашего жанра. В R Music Records мастеринг — **от 25 $** за трек, сведение — от 78 $. Я отправляю мастер с проверенным уровнем LUFS и True Peak. Примеры «до/после» — на странице [мастеринга](/ru/mastering.html). Разница между сведением и мастерингом объяснена в статье [сведение или мастеринг](/ru/mixing-vs-mastering.html).

FAQ:
? Обязательно ли делать мастер на −14 LUFS для Spotify?
Нет. −14 LUFS — это уровень, к которому Spotify выравнивает громкость. Мастер стоит делать такой громкости, которая лучше всего звучит в вашем жанре, с запасом по True Peak.
? Приглушит ли Spotify мой громкий трек?
Да, если его громкость выше уровня нормализации. Поэтому чрезмерная громкость не даёт преимущества, а только отнимает динамику.
? Какой True Peak выбрать для стримингов?
Обычно не выше −1 dBTP. Для очень громких мастеров лучше оставить больший запас, чтобы избежать искажений после конвертации.
? Почему мой трек тише других на YouTube?
Возможно, у него меньше плотность или другой баланс частот. YouTube приглушает громкие треки, но тихие обычно не усиливает, поэтому очень тихий мастер может проигрывать.
? Сколько стоит мастеринг в R Music Records?
От 25 $ за трек; сведение — от 78 $.
'''
L['en']='''
TITLE: Streaming Loudness and LUFS: How Loud Should Your Track Be?
DESC: What LUFS is, how Spotify, Apple Music and YouTube normalize loudness, how loud to master for your genre, why True Peak matters and why “−14 LUFS” is not a mandatory target.
H1: Streaming loudness and LUFS
LEAD: “How loud should I master for Spotify?” is one of the most common questions artists ask. The short answer: streaming services normalize loudness themselves, so chasing maximum volume is pointless — but you don’t have to master quietly to “−14 LUFS” either. Here’s how it really works and how to choose the right loudness for your track.
KW: lufs for streaming, spotify mastering loudness, lufs spotify, how loud should my master be, -14 lufs, loudness normalization, mastering loudness
SVC: mastering
## What LUFS is
LUFS (Loudness Units relative to Full Scale) measures loudness the way the human ear perceives it. Unlike peaks, LUFS shows a track’s average perceived loudness.

Key measurements:

- **Integrated LUFS** — the average loudness of the whole track; streaming services normalize by it;
- **Short-term LUFS** — loudness over the last few seconds, handy for checking choruses;
- **True Peak (dBTP)** — the real peak level, accounting for how the signal plays back after conversion;
- **LRA** — loudness range, i.e. how much the track breathes between quiet and loud parts.

## How streaming services normalize loudness
Most services normalize: if a track is louder than their target they turn it down, and in some cases they turn quieter tracks up a little. Approximate targets (services change their settings from time to time):

- **Spotify** — around −14 LUFS by default;
- **YouTube** — around −14 LUFS, usually without turning quieter tracks up;
- **Apple Music** — around −16 LUFS with Sound Check on;
- **Deezer** — around −15 LUFS.

The key takeaway: if your master is −8 LUFS, Spotify turns it down by about 6 dB. It won’t be “louder than everyone” — it will be the same loudness, but possibly flatter.

## Why a louder master can sound worse
To make a track very loud, the mastering engineer compresses dynamics and limits peaks. Up to a point that adds density and energy. Overdo it, and:

- the kick and snare lose their punch;
- the chorus no longer lifts above the verse;
- distortion appears on vocals and cymbals;
- after normalization the track sounds quieter and flatter than dynamic competitors.

More in [why a loud master can sound quieter on Spotify](/spotify-loudness-true-peak.html).

## So how many LUFS?
There’s no single right number. Practical guidelines:

- **acoustic, jazz, classical, ambient** — often −16 to −12 LUFS to keep the breathing room;
- **pop, indie, rock** — usually −11 to −8 LUFS;
- **rap, trap, EDM, metal** — often −9 to −6 LUFS, because density is part of the genre.

“−14 LUFS” is the level Spotify brings tracks to, not a mandatory mastering target. Master at the loudness where the track sounds best in your genre next to references. How to pick them: [reference tracks](/reference-tracks.html).

## True Peak: leave headroom
When converted to streaming formats (AAC, Ogg, Opus), peaks can rise. If a master hits 0 dBTP, distortion may appear after conversion. The usual advice is to keep True Peak at or below −1 dBTP, and lower still for very loud masters. What happens if you forget: [clipping and True Peak](/clipping-true-peak.html).

## How to check your track
1. Open the master in any loudness meter (free plugins exist).
2. Check Integrated LUFS and True Peak.
3. Compare with 2–3 references in your genre, loudness-matched.
4. Listen not just to loudness but to punch, width and clarity at equal level.

## What professional mastering gives you
Mastering isn’t “making it louder”. It’s tonal balance, dynamics control, width, translation across playback systems and the right loudness for your genre. At R Music Records mastering costs **from $25** per track, mixing from $78. I deliver masters with checked LUFS and True Peak. Hear before/after examples on the [mastering page](/mastering.html). The difference between the two stages is explained in [mixing vs mastering](/mixing-vs-mastering.html).

FAQ:
? Do I have to master to −14 LUFS for Spotify?
No. −14 LUFS is the level Spotify normalizes to. Master at the loudness that sounds best in your genre, with True Peak headroom.
? Will Spotify turn my loud track down?
Yes, if it’s louder than the normalization level. So excessive loudness gives no advantage and only costs you dynamics.
? What True Peak should I use for streaming?
Usually no higher than −1 dBTP. Very loud masters benefit from more headroom to avoid distortion after conversion.
? Why is my track quieter than others on YouTube?
It may have less density or a different frequency balance. YouTube turns loud tracks down but usually doesn’t turn quiet ones up, so a very quiet master can lose out.
? How much does mastering at R Music Records cost?
From $25 per track; mixing from $78.
'''
L['de']='''
TITLE: Lautheit und LUFS beim Streaming: Wie laut sollte ein Track sein?
DESC: Was LUFS ist, wie Spotify, Apple Music und YouTube die Lautheit normalisieren, wie laut man für sein Genre mastert, warum True Peak wichtig ist und warum „−14 LUFS“ kein Pflichtziel ist.
H1: Lautheit und LUFS beim Streaming
LEAD: „Wie laut soll ich für Spotify mastern?“ ist eine der häufigsten Fragen von Artists. Die kurze Antwort: Streamingdienste normalisieren die Lautheit selbst, deshalb lohnt sich die Jagd nach maximaler Lautstärke nicht – leise auf „−14 LUFS“ mastern muss man aber auch nicht. So funktioniert es wirklich, und so wählst du die richtige Lautheit.
KW: LUFS Streaming, Spotify Mastering Lautheit, LUFS Spotify, wie laut mastern, -14 LUFS, Lautheitsnormalisierung, Mastering Lautheit
SVC: mastering
## Was LUFS ist
LUFS (Loudness Units relative to Full Scale) misst Lautheit so, wie das menschliche Ohr sie wahrnimmt. Anders als Spitzenpegel zeigt LUFS die durchschnittlich empfundene Lautheit eines Tracks.

Wichtige Messwerte:

- **Integrated LUFS** – die durchschnittliche Lautheit des ganzen Tracks; danach normalisieren Streamingdienste;
- **Short-term LUFS** – die Lautheit der letzten Sekunden, praktisch für Refrains;
- **True Peak (dBTP)** – der tatsächliche Spitzenpegel unter Berücksichtigung der Wiedergabe nach der Konvertierung;
- **LRA** – der Lautheitsumfang, also wie stark der Track zwischen leisen und lauten Teilen atmet.

## Wie Streamingdienste die Lautheit normalisieren
Die meisten Dienste normalisieren: Ist ein Track lauter als ihr Zielwert, wird er leiser gemacht; leisere Tracks werden teilweise etwas angehoben. Ungefähre Zielwerte (die Dienste ändern ihre Einstellungen gelegentlich):

- **Spotify** – etwa −14 LUFS standardmäßig;
- **YouTube** – etwa −14 LUFS, leisere Tracks werden meist nicht angehoben;
- **Apple Music** – etwa −16 LUFS mit aktivierter Lautstärkeanpassung;
- **Deezer** – etwa −15 LUFS.

Das Wichtigste: Ist dein Master −8 LUFS laut, senkt Spotify ihn um etwa 6 dB ab. Er wird nicht „lauter als alle“, sondern gleich laut – aber möglicherweise flacher.

## Warum ein lauterer Master schlechter klingen kann
Um einen Track sehr laut zu machen, komprimiert der Mastering Engineer die Dynamik und begrenzt die Spitzen. Bis zu einem Punkt bringt das Dichte und Energie. Übertreibt man es:

- verlieren Kick und Snare ihren Punch;
- hebt sich der Refrain nicht mehr von der Strophe ab;
- entstehen Verzerrungen auf Gesang und Becken;
- klingt der Track nach der Normalisierung leiser und flacher als dynamische Konkurrenz.

Mehr in [Warum ein lauter Master auf Spotify leiser wirken kann](/de/spotify-loudness-true-peak.html).

## Wie viele LUFS also?
Es gibt keine einzig richtige Zahl. Praxiswerte:

- **Akustik, Jazz, Klassik, Ambient** – oft −16 bis −12 LUFS, um Luft zu lassen;
- **Pop, Indie, Rock** – meist −11 bis −8 LUFS;
- **Rap, Trap, EDM, Metal** – oft −9 bis −6 LUFS, weil Dichte zum Genre gehört.

„−14 LUFS“ ist der Wert, auf den Spotify normalisiert, kein Pflichtziel fürs Mastering. Mastere so laut, wie der Track in deinem Genre neben Referenzen am besten klingt. Wie man sie auswählt: [Referenztracks](/de/reference-tracks.html).

## True Peak: Reserve lassen
Bei der Konvertierung in Streamingformate (AAC, Ogg, Opus) können die Spitzen steigen. Erreicht ein Master 0 dBTP, kann es danach verzerren. Üblich ist ein True Peak von höchstens −1 dBTP, bei sehr lauten Mastern noch weniger. Was passiert, wenn man das vergisst: [Clipping und True Peak](/de/clipping-true-peak.html).

## So prüfst du deinen Track
1. Öffne den Master in einem Lautheitsmesser (es gibt kostenlose Plugins).
2. Prüfe Integrated LUFS und True Peak.
3. Vergleiche mit 2–3 Referenzen deines Genres bei angeglichener Lautheit.
4. Achte nicht nur auf Lautheit, sondern auf Punch, Breite und Klarheit bei gleichem Pegel.

## Was professionelles Mastering bringt
Mastering heißt nicht „lauter machen“. Es geht um tonale Balance, Dynamikkontrolle, Breite, Übertragbarkeit auf verschiedene Systeme und die richtige Lautheit für dein Genre. Bei R Music Records kostet Mastering **ab 25 $** pro Track, Mixing ab 78 $. Ich liefere Master mit geprüften LUFS- und True-Peak-Werten. Vorher/Nachher-Beispiele findest du auf der [Mastering-Seite](/de/mastering.html). Den Unterschied der beiden Schritte erklärt [Mixing vs. Mastering](/de/mixing-vs-mastering.html).

FAQ:
? Muss ich für Spotify auf −14 LUFS mastern?
Nein. −14 LUFS ist der Wert, auf den Spotify normalisiert. Mastere so laut, wie es in deinem Genre am besten klingt, mit True-Peak-Reserve.
? Macht Spotify meinen lauten Track leiser?
Ja, wenn er lauter ist als der Normalisierungswert. Übermäßige Lautheit bringt also keinen Vorteil und kostet nur Dynamik.
? Welchen True Peak sollte ich für Streaming wählen?
Meist höchstens −1 dBTP. Sehr laute Master profitieren von mehr Reserve, um Verzerrungen nach der Konvertierung zu vermeiden.
? Warum ist mein Track auf YouTube leiser als andere?
Vielleicht hat er weniger Dichte oder eine andere Frequenzbalance. YouTube senkt laute Tracks ab, hebt leise aber meist nicht an – ein sehr leiser Master kann also verlieren.
? Was kostet Mastering bei R Music Records?
Ab 25 $ pro Track; Mixing ab 78 $.
'''
L['fr']='''
TITLE: Niveau sonore et LUFS en streaming : quelle cible choisir ?
DESC: Ce qu’est le LUFS, comment Spotify, Apple Music et YouTube normalisent le volume, quel niveau viser pour votre genre, pourquoi surveiller le True Peak et pourquoi « −14 LUFS » n’est pas une cible obligatoire.
H1: Niveau sonore et LUFS en streaming
LEAD: « À quel volume masteriser pour Spotify ? » est l’une des questions les plus fréquentes des artistes. Réponse courte : les plateformes normalisent elles-mêmes le volume, donc courir après le maximum ne sert à rien — mais masteriser bas à « −14 LUFS » n’est pas obligatoire non plus. Voici comment cela fonctionne vraiment et comment choisir le bon niveau pour votre titre.
KW: lufs streaming, volume mastering spotify, lufs spotify, quel volume pour un master, -14 lufs, normalisation du volume, niveau mastering
SVC: mastering
## Qu’est-ce que le LUFS
Le LUFS (Loudness Units relative to Full Scale) mesure le volume tel que l’oreille humaine le perçoit. Contrairement aux crêtes, il indique le volume moyen ressenti d’un titre.

Les mesures clés :

- **LUFS intégré** — le volume moyen du titre entier ; c’est sur lui que les plateformes normalisent ;
- **LUFS court terme** — le volume des dernières secondes, pratique pour les refrains ;
- **True Peak (dBTP)** — la crête réelle, compte tenu de la lecture après conversion ;
- **LRA** — la plage de volume, c’est-à-dire combien le titre « respire » entre parties calmes et fortes.

## Comment les plateformes normalisent le volume
La plupart normalisent : si un titre dépasse leur cible, elles le baissent ; s’il est plus faible, certaines le remontent un peu. Cibles approximatives (les plateformes modifient parfois leurs réglages) :

- **Spotify** — environ −14 LUFS par défaut ;
- **YouTube** — environ −14 LUFS, sans remonter les titres plus faibles en général ;
- **Apple Music** — environ −16 LUFS avec Sound Check activé ;
- **Deezer** — environ −15 LUFS.

À retenir : si votre master est à −8 LUFS, Spotify le baissera d’environ 6 dB. Il ne sera pas « plus fort que les autres » — il aura le même volume, mais peut-être en plus plat.

## Pourquoi un master plus fort peut sonner moins bien
Pour rendre un titre très fort, l’ingénieur compresse la dynamique et limite les crêtes. Jusqu’à un certain point, cela ajoute densité et énergie. Au-delà :

- la grosse caisse et la caisse claire perdent leur impact ;
- le refrain ne décolle plus par rapport au couplet ;
- de la distorsion apparaît sur la voix et les cymbales ;
- après normalisation, le titre sonne plus faible et plus plat que des concurrents dynamiques.

Plus de détails : [pourquoi un master très fort peut sembler plus faible sur Spotify](/fr/spotify-loudness-true-peak.html).

## Alors, combien de LUFS ?
Il n’y a pas un seul bon chiffre. Repères pratiques :

- **acoustique, jazz, classique, ambient** — souvent −16 à −12 LUFS pour garder de l’air ;
- **pop, indé, rock** — généralement −11 à −8 LUFS ;
- **rap, trap, EDM, metal** — souvent −9 à −6 LUFS, car la densité fait partie du genre.

« −14 LUFS » est le niveau auquel Spotify ramène les titres, pas une cible de mastering obligatoire. Masterisez au volume où le titre sonne le mieux dans votre genre à côté de vos références. Comment les choisir : [titres de référence](/fr/reference-tracks.html).

## True Peak : gardez de la marge
Lors de la conversion vers les formats de streaming (AAC, Ogg, Opus), les crêtes peuvent augmenter. Un master à 0 dBTP risque de saturer après conversion. Le conseil habituel : un True Peak à −1 dBTP maximum, encore plus bas pour les masters très forts. Ce qui arrive si on l’oublie : [clipping et True Peak](/fr/clipping-true-peak.html).

## Comment vérifier votre titre
1. Ouvrez le master dans un loudness-mètre (il existe des plugins gratuits).
2. Regardez le LUFS intégré et le True Peak.
3. Comparez avec 2 ou 3 références de votre genre, à volume égal.
4. Écoutez non seulement le volume, mais aussi l’impact, la largeur et la clarté à niveau égal.

## Ce qu’apporte un mastering professionnel
Le mastering, ce n’est pas « monter le son ». C’est l’équilibre tonal, le contrôle de la dynamique, la largeur, la compatibilité avec différents systèmes d’écoute et le bon volume pour votre genre. Chez R Music Records, le mastering coûte **à partir de 25 $** par titre, mixage à partir de 78 $. Je livre des masters aux niveaux LUFS et True Peak vérifiés. Écoutez des exemples avant/après sur la [page mastering](/fr/mastering.html). La différence entre les deux étapes : [mixage ou mastering](/fr/mixing-vs-mastering.html).

FAQ:
? Faut-il masteriser à −14 LUFS pour Spotify ?
Non. −14 LUFS est le niveau de normalisation de Spotify. Masterisez au volume qui sonne le mieux dans votre genre, avec une marge de True Peak.
? Spotify va-t-il baisser mon titre trop fort ?
Oui, s’il dépasse le niveau de normalisation. Un volume excessif n’apporte donc aucun avantage et coûte de la dynamique.
? Quel True Peak choisir pour le streaming ?
En général pas plus de −1 dBTP. Les masters très forts gagnent à garder plus de marge pour éviter la distorsion après conversion.
? Pourquoi mon titre est-il plus faible que les autres sur YouTube ?
Il est peut-être moins dense ou a un autre équilibre fréquentiel. YouTube baisse les titres forts mais ne remonte généralement pas les faibles, donc un master très faible peut y perdre.
? Combien coûte le mastering chez R Music Records ?
À partir de 25 $ par titre ; mixage à partir de 78 $.
'''
