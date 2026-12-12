L={}
L['uk']='''
TITLE: Чому гучний мастер звучить тихіше у Spotify: LUFS і True Peak
DESC: Чому трек, який на комп’ютері звучить гучно, у Spotify здається тихішим і пласкішим за інші: нормалізація, щільність, баланс низу, True Peak і що змінити в мастері, щоб він виграв.
H1: Чому гучний мастер звучить тихіше у Spotify
LEAD: Знайома ситуація: ви зробили мастер якомога гучнішим, завантажили на Spotify — а він звучить тихіше й слабше за треки, які стоять поруч у плейлисті. Причина не в «поганому Spotify», а в тому, як працює нормалізація гучності й як ми сприймаємо гучність. Розбираємо, що відбувається і як зробити мастер, який виграє після нормалізації.
KW: чому трек тихий у spotify, гучність spotify, spotify нормалізація, true peak spotify, мастер для spotify, трек тихіший за інші
SVC: mastering
## Нормалізація вирівнює всіх
Spotify за замовчуванням приводить треки приблизно до −14 LUFS. Якщо ваш мастер −7 LUFS, а сусідній трек −10 LUFS, обидва будуть притишені до одного рівня. Після цього вже не важливо, хто був гучнішим на старті, — важливо, хто краще звучить на однаковій гучності.

Детальніше про LUFS і рівні різних сервісів — у статті [гучність і LUFS на стримінгах](/streaming-loudness-lufs-ua.html).

## Чому «гучніший» трек програє
Коли мастер дуже щільний, піки зрізані лімітером, а динаміки майже немає. Після притишення:

- **удари зникають** — бочка й малий без атаки звучать м’якше, ніж у трека з динамікою;
- **приспів не піднімається** — куплет і приспів однаково гучні, тож немає відчуття «вибуху»;
- **спотворення залишаються** — притишення не прибирає перегруз, лише робить його тихішим;
- **трек втомлює** — мозок сприймає надмірну щільність як «шум», і хочеться перемкнути.

Трек із розумною динамікою після нормалізації має сильніші транзієнти, тому здається гучнішим і живішим.

## Низ «з’їдає» гучність
Ще одна часта причина — забагато низьких частот. Суб-бас займає багато енергії й піднімає LUFS, але вухо сприймає його слабше за середину. У результаті трек із «важким» низом після нормалізації може звучати тихіше в середньому діапазоні — там, де вокал і основні інструменти. Баланс низу — одна з головних задач мастерингу.

## True Peak і втрати при конвертації
Spotify конвертує ваш WAV у стиснені формати (Ogg Vorbis, AAC). Під час цього піки можуть зростати на кілька десятих децибела або більше. Якщо мастер «впирається» в 0 dBTP, після конвертації з’являється хрипіння на гучних місцях.

Spotify у своїх рекомендаціях радить тримати True Peak не вище −1 dBTP, а для мастерів, гучніших за −14 LUFS, — не вище −2 dBTP. Детальніше про кліпінг — у статті [True Peak і кліпінг](/clipping-true-peak-ua.html).

## Режим «Loud» у Spotify
У налаштуваннях Spotify слухач може обрати рівень «Гучно» (приблизно −11 LUFS). У цьому режимі тихіші треки підсилюються, а Spotify застосовує власний лімітер. Якщо ваш мастер уже спотворений або має мало запасу по піках, у цьому режимі проблеми стають ще помітнішими.

## Як зробити мастер, який виграє
1. **Порівнюйте з референсами на однаковій гучності** — притишіть їх до рівня вашого треку і слухайте удар, ширину, чистоту.
2. **Не женіться за максимумом** — шукайте точку, після якої трек перестає ставати кращим.
3. **Тримайте баланс низу** — контролюйте суб-бас, щоб він не забирав енергію в середини.
4. **Залиште запас True Peak** — −1 dBTP або нижче.
5. **Перевірте на телефоні й у навушниках** — саме там слухає більшість аудиторії.

## Коли проблема в зведенні
Інколи мастер неможливо зробити конкурентним, бо проблема глибше: вокал тоне, бочка конфліктує з басом, середина перевантажена. У такому разі краще перезвести трек. Як зрозуміти, що саме потрібно, — у статті [зведення чи мастеринг](/mixing-vs-mastering-ua.html).

## Мастеринг для стримінгів у R Music Records
Я роблю мастер із перевіреною гучністю LUFS, запасом True Peak і порівнянням із референсами у вашому жанрі. Мастеринг — **1 000 ₴**, зведення вокалу під біт — 3 500 ₴. Послухайте приклади «до/після» на сторінці [мастеринг](/mastering-ua.html).

FAQ:
? Чому мій трек у Spotify тихіший, ніж на комп’ютері?
Spotify вирівнює гучність усіх треків. Якщо мастер дуже гучний і плаский, після притишення він звучить слабше за треки з динамікою.
? Чи варто вимикати нормалізацію, щоб перевірити трек?
Для перевірки корисно слухати і з нормалізацією, і без. Але більшість слухачів її не вимикають, тож орієнтуйтеся на звучання з нормалізацією.
? Який True Peak рекомендує Spotify?
Не вище −1 dBTP, а для мастерів, гучніших за −14 LUFS, — не вище −2 dBTP.
? Чи допоможе тихіший мастер звучати гучніше?
Не завжди тихіший, але менш перестиснутий — так. Трек із живими транзієнтами після нормалізації часто здається гучнішим.
? Скільки коштує мастеринг для Spotify?
У R Music Records — 1 000 ₴ за трек, з перевіркою LUFS і True Peak.
'''
L['ru']='''
TITLE: Почему громкий мастер на Spotify может звучать тише: LUFS и True Peak
DESC: Почему трек, который на компьютере звучит громко, на Spotify кажется тише и площе других: нормализация, плотность, баланс низа, True Peak и что изменить в мастере, чтобы он выигрывал.
H1: Почему громкий мастер на Spotify звучит тише
LEAD: Знакомая ситуация: вы сделали мастер максимально громким, загрузили на Spotify — а он звучит тише и слабее треков, которые стоят рядом в плейлисте. Причина не в «плохом Spotify», а в том, как работает нормализация громкости и как мы воспринимаем громкость. Разбираем, что происходит и как сделать мастер, который выигрывает после нормализации.
KW: почему трек тихий в spotify, громкость spotify, spotify нормализация, true peak spotify, мастер для spotify, трек тише других
SVC: mastering
## Нормализация выравнивает всех
Spotify по умолчанию приводит треки примерно к −14 LUFS. Если ваш мастер −7 LUFS, а соседний трек −10 LUFS, оба будут приглушены до одного уровня. После этого уже не важно, кто был громче на старте, — важно, кто лучше звучит на одинаковой громкости.

Подробнее о LUFS и уровнях разных сервисов — в статье [громкость и LUFS на стримингах](/ru/streaming-loudness-lufs.html).

## Почему «более громкий» трек проигрывает
Когда мастер очень плотный, пики срезаны лимитером, а динамики почти нет. После приглушения:

- **удары пропадают** — бочка и малый без атаки звучат мягче, чем у трека с динамикой;
- **припев не поднимается** — куплет и припев одинаково громкие, нет ощущения «взрыва»;
- **искажения остаются** — приглушение не убирает перегруз, лишь делает его тише;
- **трек утомляет** — мозг воспринимает чрезмерную плотность как «шум», и хочется переключить.

Трек с разумной динамикой после нормализации имеет более сильные транзиенты, поэтому кажется громче и живее.

## Низ «съедает» громкость
Ещё одна частая причина — слишком много низких частот. Саб-бас забирает много энергии и поднимает LUFS, но ухо воспринимает его слабее середины. В итоге трек с «тяжёлым» низом после нормализации может звучать тише в среднем диапазоне — там, где вокал и основные инструменты. Баланс низа — одна из главных задач мастеринга.

## True Peak и потери при конвертации
Spotify конвертирует ваш WAV в сжатые форматы (Ogg Vorbis, AAC). При этом пики могут вырасти на несколько десятых децибела или больше. Если мастер «упирается» в 0 dBTP, после конвертации появляется хрип на громких местах.

Spotify в своих рекомендациях советует держать True Peak не выше −1 dBTP, а для мастеров громче −14 LUFS — не выше −2 dBTP. Подробнее о клиппинге — в статье [клиппинг и True Peak](/ru/clipping-true-peak.html).

## Режим «Громко» в Spotify
В настройках Spotify слушатель может выбрать уровень «Громко» (примерно −11 LUFS). В этом режиме более тихие треки усиливаются, а Spotify применяет собственный лимитер. Если ваш мастер уже искажён или у него мало запаса по пикам, в этом режиме проблемы становятся ещё заметнее.

## Как сделать мастер, который выигрывает
1. **Сравнивайте с референсами на одинаковой громкости** — приглушите их до уровня вашего трека и слушайте удар, ширину, чистоту.
2. **Не гонитесь за максимумом** — ищите точку, после которой трек перестаёт становиться лучше.
3. **Держите баланс низа** — контролируйте саб-бас, чтобы он не забирал энергию у середины.
4. **Оставьте запас True Peak** — −1 dBTP или ниже.
5. **Проверьте на телефоне и в наушниках** — именно там слушает большая часть аудитории.

## Когда проблема в сведении
Иногда мастер невозможно сделать конкурентным, потому что проблема глубже: вокал тонет, бочка конфликтует с басом, середина перегружена. В таком случае лучше пересвести трек. Как понять, что именно нужно, — в статье [сведение или мастеринг](/ru/mixing-vs-mastering.html).

## Мастеринг для стримингов в R Music Records
Я делаю мастер с проверенной громкостью LUFS, запасом True Peak и сравнением с референсами в вашем жанре. Мастеринг — **от 25 $**, сведение вокала под бит — от 78 $. Послушайте примеры «до/после» на странице [мастеринга](/ru/mastering.html).

FAQ:
? Почему мой трек на Spotify тише, чем на компьютере?
Spotify выравнивает громкость всех треков. Если мастер очень громкий и плоский, после приглушения он звучит слабее треков с динамикой.
? Стоит ли отключать нормализацию, чтобы проверить трек?
Для проверки полезно слушать и с нормализацией, и без. Но большинство слушателей её не отключают, поэтому ориентируйтесь на звучание с нормализацией.
? Какой True Peak рекомендует Spotify?
Не выше −1 dBTP, а для мастеров громче −14 LUFS — не выше −2 dBTP.
? Поможет ли более тихий мастер звучать громче?
Не обязательно более тихий, но менее пережатый — да. Трек с живыми транзиентами после нормализации часто кажется громче.
? Сколько стоит мастеринг для Spotify?
В R Music Records — от 25 $ за трек, с проверкой LUFS и True Peak.
'''
L['en']='''
TITLE: Why a Loud Master Can Sound Quieter on Spotify: LUFS and True Peak
DESC: Why a track that sounds loud on your computer feels quieter and flatter than others on Spotify: normalization, density, low-end balance, True Peak and what to change so your master wins.
H1: Why a loud master can sound quieter on Spotify
LEAD: A familiar story: you made the master as loud as possible, uploaded it to Spotify — and it sounds quieter and weaker than the tracks next to it in the playlist. The cause isn’t “bad Spotify”, it’s how loudness normalization works and how we perceive loudness. Here’s what happens and how to make a master that wins after normalization.
KW: why is my track quiet on spotify, spotify loudness, spotify normalization, true peak spotify, master for spotify, track quieter than others
SVC: mastering
## Normalization levels everyone
By default Spotify brings tracks to around −14 LUFS. If your master is −7 LUFS and the next track is −10 LUFS, both are turned down to the same level. From then on it doesn’t matter who was louder at the start — what matters is who sounds better at equal loudness.

More about LUFS and the levels of different services: [streaming loudness and LUFS](/streaming-loudness-lufs.html).

## Why the “louder” track loses
When a master is very dense, the limiter has shaved off the peaks and there’s almost no dynamics. After turning it down:

- **the hits disappear** — kick and snare without attack sound softer than in a dynamic track;
- **the chorus doesn’t lift** — verse and chorus are equally loud, so there’s no “explosion”;
- **distortion stays** — turning down doesn’t remove clipping, it just makes it quieter;
- **the track is tiring** — the brain hears excessive density as noise and wants to skip.

A track with reasonable dynamics keeps stronger transients after normalization, so it feels louder and more alive.

## The low end eats loudness
Another common cause is too much low end. Sub bass carries a lot of energy and raises LUFS, but the ear perceives it less than the midrange. So a track with a heavy low end can sound quieter in the mids — where the vocal and main instruments live — after normalization. Low-end balance is one of mastering’s main jobs.

## True Peak and conversion losses
Spotify converts your WAV to compressed formats (Ogg Vorbis, AAC). Peaks can rise by a few tenths of a decibel or more in the process. If your master sits at 0 dBTP, you get crunchy distortion on loud passages after conversion.

Spotify’s own guidance recommends keeping True Peak at or below −1 dBTP, and at or below −2 dBTP for masters louder than −14 LUFS. More on clipping: [clipping and True Peak](/clipping-true-peak.html).

## Spotify’s “Loud” setting
In Spotify’s settings a listener can choose the “Loud” level (around −11 LUFS). In this mode quieter tracks are turned up and Spotify applies its own limiter. If your master is already distorted or has little peak headroom, the problems become even more audible.

## How to make a master that wins
1. **Compare with references at equal loudness** — turn them down to your track’s level and listen to punch, width and clarity.
2. **Don’t chase the maximum** — find the point after which the track stops getting better.
3. **Keep the low end in check** — control the sub so it doesn’t steal energy from the mids.
4. **Leave True Peak headroom** — −1 dBTP or lower.
5. **Check on a phone and headphones** — that’s where most of your audience listens.

## When the problem is the mix
Sometimes a master can’t be made competitive because the problem runs deeper: the vocal is buried, the kick fights the bass, the mids are overloaded. Then it’s better to remix. How to tell what you need: [mixing vs mastering](/mixing-vs-mastering.html).

## Streaming mastering at R Music Records
I deliver masters with checked LUFS, True Peak headroom and comparison against references in your genre. Mastering **from $25**, vocals over a beat from $78. Hear before/after examples on the [mastering page](/mastering.html).

FAQ:
? Why is my track quieter on Spotify than on my computer?
Spotify levels the loudness of every track. If the master is very loud and flat, it sounds weaker than dynamic tracks after being turned down.
? Should I turn off normalization to check my track?
It’s useful to listen both with and without it. But most listeners leave it on, so judge by how it sounds with normalization.
? What True Peak does Spotify recommend?
At or below −1 dBTP, and at or below −2 dBTP for masters louder than −14 LUFS.
? Will a quieter master sound louder?
Not necessarily quieter, but less squashed — yes. A track with lively transients often feels louder after normalization.
? How much does mastering for Spotify cost?
At R Music Records, from $25 per track, with LUFS and True Peak checks.
'''
L['de']='''
TITLE: Warum ein lauter Master auf Spotify leiser wirken kann: LUFS und True Peak
DESC: Warum ein Track, der am Computer laut klingt, auf Spotify leiser und flacher wirkt als andere: Normalisierung, Dichte, Bassbalance, True Peak und was du am Master ändern solltest.
H1: Warum ein lauter Master auf Spotify leiser wirkt
LEAD: Kennst du das? Du hast den Master so laut wie möglich gemacht, auf Spotify hochgeladen – und er klingt leiser und schwächer als die Tracks daneben in der Playlist. Schuld ist nicht „das böse Spotify“, sondern die Art, wie Lautheitsnormalisierung funktioniert und wie wir Lautheit wahrnehmen. Hier erfährst du, was passiert und wie ein Master nach der Normalisierung gewinnt.
KW: Track leise auf Spotify, Spotify Lautheit, Spotify Normalisierung, True Peak Spotify, Master für Spotify, Track leiser als andere
SVC: mastering
## Die Normalisierung macht alle gleich laut
Standardmäßig bringt Spotify Tracks auf etwa −14 LUFS. Ist dein Master −7 LUFS und der nächste Track −10 LUFS, werden beide auf denselben Pegel abgesenkt. Danach zählt nicht mehr, wer anfangs lauter war – sondern wer bei gleicher Lautheit besser klingt.

Mehr zu LUFS und den Werten verschiedener Dienste: [Lautheit und LUFS beim Streaming](/de/streaming-loudness-lufs.html).

## Warum der „lautere“ Track verliert
Ist ein Master sehr dicht, hat der Limiter die Spitzen abgeschnitten, und es bleibt kaum Dynamik. Nach dem Absenken:

- **verschwinden die Schläge** – Kick und Snare ohne Attack klingen weicher als in einem dynamischen Track;
- **hebt der Refrain nicht ab** – Strophe und Refrain sind gleich laut, kein „Aufbrechen“;
- **bleiben Verzerrungen** – Absenken entfernt kein Clipping, es macht es nur leiser;
- **ermüdet der Track** – übermäßige Dichte wirkt wie Rauschen, man will weiterskippen.

Ein Track mit vernünftiger Dynamik behält nach der Normalisierung stärkere Transienten und wirkt dadurch lauter und lebendiger.

## Der Bass frisst Lautheit
Ein weiterer häufiger Grund: zu viel Tiefbass. Sub-Bass enthält viel Energie und erhöht den LUFS-Wert, wird aber schwächer wahrgenommen als die Mitten. Ein Track mit schwerem Bass kann daher nach der Normalisierung in den Mitten – wo Gesang und Hauptinstrumente liegen – leiser klingen. Die Bassbalance ist eine der Hauptaufgaben im Mastering.

## True Peak und Verluste bei der Konvertierung
Spotify konvertiert dein WAV in komprimierte Formate (Ogg Vorbis, AAC). Dabei können die Spitzen um einige Zehntel Dezibel oder mehr steigen. Liegt dein Master bei 0 dBTP, entsteht nach der Konvertierung Kratzen an lauten Stellen.

Spotify empfiehlt selbst einen True Peak von höchstens −1 dBTP, bei Mastern lauter als −14 LUFS höchstens −2 dBTP. Mehr zu Clipping: [Clipping und True Peak](/de/clipping-true-peak.html).

## Spotifys Einstellung „Laut“
In den Spotify-Einstellungen kann man die Stufe „Laut“ wählen (etwa −11 LUFS). Dann werden leisere Tracks angehoben, und Spotify setzt einen eigenen Limiter ein. Ist dein Master bereits verzerrt oder hat wenig Reserve, werden die Probleme dort noch hörbarer.

## So gewinnt dein Master
1. **Vergleiche mit Referenzen bei gleicher Lautheit** – senke sie auf den Pegel deines Tracks und achte auf Punch, Breite und Klarheit.
2. **Jag nicht dem Maximum nach** – finde den Punkt, ab dem der Track nicht mehr besser wird.
3. **Halte den Bass im Griff** – kontrolliere den Sub, damit er den Mitten keine Energie raubt.
4. **Lass True-Peak-Reserve** – −1 dBTP oder weniger.
5. **Prüfe auf Handy und Kopfhörern** – dort hört der Großteil deines Publikums.

## Wenn das Problem im Mix liegt
Manchmal lässt sich ein Master nicht konkurrenzfähig machen, weil das Problem tiefer liegt: Der Gesang geht unter, Kick und Bass kollidieren, die Mitten sind überladen. Dann ist ein neuer Mix besser. Wie du erkennst, was nötig ist: [Mixing vs. Mastering](/de/mixing-vs-mastering.html).

## Streaming-Mastering bei R Music Records
Ich liefere Master mit geprüften LUFS-Werten, True-Peak-Reserve und Vergleich mit Referenzen deines Genres. Mastering **ab 25 $**, Vocals auf einen Beat ab 78 $. Vorher/Nachher-Beispiele findest du auf der [Mastering-Seite](/de/mastering.html).

FAQ:
? Warum ist mein Track auf Spotify leiser als am Computer?
Spotify gleicht die Lautheit aller Tracks an. Ist der Master sehr laut und flach, klingt er nach dem Absenken schwächer als dynamische Tracks.
? Sollte ich die Normalisierung zum Prüfen ausschalten?
Es hilft, mit und ohne zu hören. Die meisten Hörer lassen sie aber an, also beurteile den Klang mit Normalisierung.
? Welchen True Peak empfiehlt Spotify?
Höchstens −1 dBTP, bei Mastern lauter als −14 LUFS höchstens −2 dBTP.
? Klingt ein leiserer Master lauter?
Nicht unbedingt leiser, aber weniger gequetscht – ja. Ein Track mit lebendigen Transienten wirkt nach der Normalisierung oft lauter.
? Was kostet Mastering für Spotify?
Bei R Music Records ab 25 $ pro Track, inklusive Prüfung von LUFS und True Peak.
'''
L['fr']='''
TITLE: Pourquoi un master très fort peut sembler plus faible sur Spotify : LUFS et True Peak
DESC: Pourquoi un titre qui sonne fort sur votre ordinateur paraît plus faible et plus plat que les autres sur Spotify : normalisation, densité, équilibre des graves, True Peak et quoi changer pour que votre master s’impose.
H1: Pourquoi un master très fort semble plus faible sur Spotify
LEAD: Situation classique : vous avez masterisé le plus fort possible, mis en ligne sur Spotify — et le titre sonne plus faible et plus mou que ses voisins de playlist. La cause n’est pas « Spotify qui abîme », mais le fonctionnement de la normalisation et notre perception du volume. Voici ce qui se passe et comment obtenir un master qui s’impose après normalisation.
KW: pourquoi mon titre est faible sur spotify, volume spotify, normalisation spotify, true peak spotify, master pour spotify, titre plus faible que les autres
SVC: mastering
## La normalisation met tout le monde au même niveau
Par défaut, Spotify ramène les titres vers −14 LUFS environ. Si votre master est à −7 LUFS et le suivant à −10 LUFS, les deux sont baissés au même niveau. Dès lors, peu importe qui était le plus fort au départ — ce qui compte, c’est qui sonne le mieux à volume égal.

Plus de détails sur le LUFS et les niveaux des plateformes : [niveau sonore et LUFS en streaming](/fr/streaming-loudness-lufs.html).

## Pourquoi le titre « plus fort » perd
Quand un master est très dense, le limiteur a rasé les crêtes et il ne reste presque pas de dynamique. Une fois baissé :

- **les frappes disparaissent** — grosse caisse et caisse claire sans attaque sonnent plus molles qu’un titre dynamique ;
- **le refrain ne décolle pas** — couplet et refrain ont le même volume, pas d’« explosion » ;
- **la distorsion reste** — baisser le volume ne supprime pas la saturation, il la rend seulement plus discrète ;
- **le titre fatigue** — le cerveau perçoit l’excès de densité comme du bruit et on zappe.

Un titre à la dynamique raisonnable garde des transitoires plus forts après normalisation : il paraît plus fort et plus vivant.

## Les graves mangent le volume
Autre cause fréquente : trop de graves. La sub-basse concentre beaucoup d’énergie et fait monter le LUFS, mais l’oreille la perçoit moins que les médiums. Un titre aux graves lourds peut donc sonner plus faible dans les médiums — là où vivent la voix et les instruments principaux — après normalisation. L’équilibre des graves est l’un des rôles clés du mastering.

## True Peak et pertes à la conversion
Spotify convertit votre WAV en formats compressés (Ogg Vorbis, AAC). Les crêtes peuvent alors monter de quelques dixièmes de décibel, voire plus. Si votre master touche 0 dBTP, vous obtenez une saturation grinçante sur les passages forts après conversion.

Spotify recommande lui-même un True Peak de −1 dBTP maximum, et −2 dBTP maximum pour les masters plus forts que −14 LUFS. Plus sur la saturation : [clipping et True Peak](/fr/clipping-true-peak.html).

## Le réglage « Fort » de Spotify
Dans les paramètres de Spotify, l’auditeur peut choisir le niveau « Fort » (environ −11 LUFS). Les titres plus faibles sont alors remontés et Spotify applique son propre limiteur. Si votre master est déjà saturé ou manque de marge, les défauts deviennent encore plus audibles.

## Comment obtenir un master qui s’impose
1. **Comparez avec vos références à volume égal** — baissez-les au niveau de votre titre et écoutez l’impact, la largeur et la clarté.
2. **Ne courez pas après le maximum** — trouvez le point au-delà duquel le titre ne s’améliore plus.
3. **Maîtrisez les graves** — contrôlez la sub pour qu’elle ne vole pas l’énergie des médiums.
4. **Gardez une marge de True Peak** — −1 dBTP ou moins.
5. **Vérifiez sur téléphone et au casque** — c’est là qu’écoute la majorité de votre public.

## Quand le problème vient du mix
Parfois, aucun master ne rend le titre compétitif car le problème est plus profond : voix noyée, grosse caisse qui se bat avec la basse, médiums surchargés. Mieux vaut alors remixer. Comment savoir de quoi vous avez besoin : [mixage ou mastering](/fr/mixing-vs-mastering.html).

## Mastering pour le streaming chez R Music Records
Je livre des masters au LUFS vérifié, avec une marge de True Peak et une comparaison avec des références de votre genre. Mastering **à partir de 25 $**, voix sur instru à partir de 78 $. Écoutez des exemples avant/après sur la [page mastering](/fr/mastering.html).

FAQ:
? Pourquoi mon titre est-il plus faible sur Spotify que sur mon ordinateur ?
Spotify égalise le volume de tous les titres. Un master très fort et plat sonne plus faible que des titres dynamiques une fois baissé.
? Faut-il désactiver la normalisation pour vérifier son titre ?
Écouter avec et sans est utile. Mais la plupart des auditeurs la laissent activée : jugez donc le son avec normalisation.
? Quel True Peak Spotify recommande-t-il ?
−1 dBTP maximum, et −2 dBTP maximum pour les masters plus forts que −14 LUFS.
? Un master plus faible sonnera-t-il plus fort ?
Pas forcément plus faible, mais moins écrasé — oui. Un titre aux transitoires vivants paraît souvent plus fort après normalisation.
? Combien coûte un mastering pour Spotify ?
Chez R Music Records, à partir de 25 $ par titre, avec vérification du LUFS et du True Peak.
'''
