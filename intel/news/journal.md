# Журнал ниши Cantamía

Только дописываем, новые записи сверху. Формат и правила — в [`../README.md`](../README.md#формат-записи-журнала-обязательно).

### 2026-12-28 · ForeverSongs: новый лидер рынка, 34 547 отзывов и ~22,8 млн визитов за ноябрь
- Теги: #конкурент/foreversongs #топ #цены #мх #es
- Факт: ForeverSongs.com (US) на Trustpilot: 4,9, 34 547 отзывов, из них 34 472 за последние 12 месяцев. Similarweb: ~22,8 млн визитов в ноябре, рост +322% к октябрю; US 56%, главные каналы Affiliate (30%) и Paid Social. Есть испанские страны-версии сайта (es-MX, es-CO, es-EC, es-UY), отзывы на испанском идут каждый день из МХ, ES, CO, AR, CL и US (105 страниц фильтра «español», то есть примерно 2 000; оценка). Цена «от 29 $» (на других страницах 39 $, в Эквадоре 19 $), жанры, срочная доставка за 1 ч, безлимитные переделки. Цену в MXN не нашёл. В 1★-отзывах повторяется одно и то же: сначала играет только кусок песни, потом доплата ~67 $ за полную версию или апгрейд, списания без ясного согласия, трудный возврат.
- Источник: [Trustpilot](https://www.trustpilot.com/review/foreversongs.com), [Similarweb](https://www.similarweb.com/website/foreversongs.com/), [страница цен](https://foreversongs.com/pricing), [версия es-MX](https://foreversongs.com/es-MX/custom-songs/for-best-friend), проверено 2026-12-28 (сайт сам не открывал, закрыт в сети сессии; цены из выдачи поиска).
- Что значит для Cantamía: в нише появился игрок на порядки крупнее всех из нашего топ-6, и он уже продаёт в Мексике и Испании на испанском. Это доказывает спрос на песню за 29 $+, но и поднимет цену рекламы на те же аудитории. Его слабое место — непрозрачная доплата: наше «слушаешь до оплаты, цена одна, песня целиком» бьёт точно туда.
- Что делаем: завёл карточку, предлагаю в топ-6 вместо Songfinch (Claude). Пройти воронку es-MX, снять цену в MXN и апселлы (Claude, нужен домен в сети окружения). В креативы — «Un solo pago, canción completa, sin cargos sorpresa» (Кристофер).

### 2026-12-28 · В Испании есть игроки с трафиком: SingaMemory (~42 тыс. визитов) и Notasinfinitas (~21 тыс.)
- Теги: #es #новые-игроки #конкурент/singamemory #конкурент/notasinfinitas
- Факт: SingaMemory: ~42,5 тыс. визитов в ноябре, +145% к октябрю, из видимых стран только Испания, третий канал Paid Social; Trustpilot 4,0, 202 отзыва, 22% из них 1★. Жалобы: песня за ~2 € превращается в подписку ~45–50 € в месяц. Notasinfinitas (в Trustpilot указана Франция): ~20,8 тыс. визитов, Display на втором месте, Trustpilot 4,4, 174 отзыва, почти все за год, 13% 1★; покупатели из ES, US и ЛатАм. У Musikeando за ноябрь ~307 визитов.
- Источник: [Trustpilot SingaMemory](https://www.trustpilot.com/review/singamemory.com), [Similarweb SingaMemory](https://www.similarweb.com/website/singamemory.com/), [Trustpilot Notasinfinitas](https://www.trustpilot.com/review/notasinfinitas.com), [Similarweb Notasinfinitas](https://www.similarweb.com/website/notasinfinitas.com/), проверено 2026-12-28.
- Что значит для Cantamía: испанский рынок не пустой, как казалось по Musikeando: платный трафик на песни-подарки там уже покупают. И главный испанский игрок теряет доверие на скрытой подписке.
- Что делаем: карточки заведены; на es.cantamia.com вынести к цене «Pago único. Sin suscripción» (Claude). Цены обоих снять после открытия доменов (Claude).

### 2026-12-28 · Suno v6.1: чище вокал и произношение, та же цена; прошлый дайджест это пропустил
- Теги: #ии-музыка #suno #поставщик #поправка
- Факт: 14.12 Suno выпустил v6.1 и v6.1-wild для платных планов: лечит «глухой звук» и деградацию длинных песен v6, лучше произношение на разных языках, точнее следует длинным промптам и разметке в скобках. Генерация стоит те же 10 кредитов за 2 песни, v6 остаётся доступна. В документации API-шлюза sunoapi.org модели уже есть как `V6_1` и `V6_1_WILD`. Ещё за декабрь: 07.12 правка текста без смены мелодии и вокала (web), 17.12 Spin (правка песни ползунками, только приложения), 21.12 Studio 2.1. Дайджест 2026-12-21 писал «Suno без изменений» — это было неверно.
- Источник: [Suno release notes](https://suno.com/release-notes), [Music Business Worldwide, 16.12.2026](https://www.musicbusinessworldwide.com/suno-rolls-out-v6-1-ai-music-models-after-users-complain-of-muffled-audio/), [docs.sunoapi.org](https://docs.sunoapi.org/suno-api/generate-music) (из выдачи поиска).
- Что значит для Cantamía: чёткое имя в испанском вокале — суть нашего продукта, и это бесплатное улучшение. В singdia-es модель задаётся переменной `SUNO_MODEL`, менять код, скорее всего, не нужно.
- Что делаем: сравнить v6 и v6.1 на 3–4 испанских песнях с именами (mariachi, banda, pop) и, если лучше, переключить `SUNO_MODEL` (Claude, отдельной задачей в продукте).

### 2026-12-28 · Google выпустил Lyria 4: 0,10 $ за песню по API, до 5 минут
- Теги: #ии-музыка #google #поставщик #заменитель #поправка
- Факт: 15.12 Google запустил Lyria 4: треки от 45 секунд до 5 минут, правка отдельного куска или инструмента без перегенерации, перевод текста с сохранением мелодии. Доступна в Google Flow Music, Gemini API и AI Studio; в приложении Gemini пока только подписчикам AI Ultra. Цена `lyria-4` в API 0,10 $ за песню, каждая правка — отдельный платный запрос, бесплатного уровня нет. В карточке модели Google сам пишет, что произношение в части языков ещё дорабатывается. Прошлый дайджест писал «Lyria 3.5 без изменений» — неверно.
- Источник: [Digital Music News, 15.12.2026](https://www.digitalmusicnews.com/2026/12/15/google-flow-music-lyria-4/), [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/), [цены Gemini API](https://ai.google.dev/gemini-api/docs/pricing), [Model card](https://deepmind.google/models/model-cards/lyria-4/) (последние три — из выдачи поиска).
- Что значит для Cantamía: запасной генератор стал дешёвым и понятным по цене. Бесплатный заменитель пока не усилился: в обычном Gemini Lyria 4 нет.
- Что делаем: в тест запасных генераторов брать `lyria-4` вместо `lyria-3.5-pro-preview`, рядом ElevenLabs `music_v2_5`; первым проверять испанский вокал и имена (Claude).

### 2026-12-28 · Wise Music требует от Suno до 460+ млн $ за 3 071 произведение
- Теги: #ии-музыка #регуляторика #suno
- Факт: издатель Wise Music Group подал иски к Suno и Anthropic. По Suno: 3 071 произведение, 61 пример похожих генераций (в том числе «Tainted Love»), максимум статутных убытков больше 460 млн $ плюс нарушения DMCA; о запрете работы сервиса в статье речи нет.
- Источник: [Digital Music News, 22.12.2026](https://www.digitalmusicnews.com/2026/12/22/wise-music-suno-lawsuit/).
- Что значит для Cantamía: ещё один крупный иск к поставщику, теперь от издателя текстов и мелодий. На работу сейчас не влияет, запасной генератор нужен по-прежнему.
- Что делаем: ничего, наблюдаем.

### 2026-12-28 · Под Reyes и San Valentín конкуренты готовы: страницы живые у двух главных
- Теги: #сезон #мх #конкурент/regalosquecantan #конкурент/cancionita #поправка
- Факт: у RegalosQueCantan работает посадочная Día de Reyes (имена детей, rosca, «что просили у Reyes», примеры куплетов в cumbia и pop) с ценой 29,99 $ за одну версию и 39,99 $ за обе, превью обеих до оплаты, и страница San Valentín. Cancionita вынесла на главную счётчик до Año Nuevo и блок Reyes, страница San Valentín 2027 обновлена 24.12 и объясняет, до какого часа заказать. Дайджест 2026-12-21 писал, что конкурентов под эти поводы не видно: в поиске их не видно, но страницы есть. На cantamia.com на главной упоминаний Reyes и San Valentín не нашёл, `/dia-de-reyes` отдаёт 404.
- Источник: [RegalosQueCantan, Día de Reyes](https://www.regalosquecantan.com/dia-de-reyes), [San Valentín](https://www.regalosquecantan.com/ocasiones/san-valentin), [Cancionita](https://cancionita.com/), [Cancionita San Valentín](https://cancionita.com/canciones-de-san-valentin-personalizadas/), проверено 2026-12-28.
- Что значит для Cantamía: до Reyes 9 дней, до San Valentín 7 недель. Reyes ещё можно взять главной страницей и роликами, San Valentín — полноценной посадочной.
- Что делаем: блок «Para Reyes» на главной до 30.12 и посадочная San Valentín до 10.01 (Claude, в треде продукта); ролик под Reyes (Кристофер).

### 2026-12-28 · Ноябрьский трафик: Hosanna растёт, RegalosQueCantan и Songoven просели вдвое, Cancionparati взлетел
- Теги: #топ #трафик #поправка
- Факт: Similarweb, ноябрь: Hosanna Song 323,7 тыс. визитов (около +49%), GiftSong.ai 169,5 тыс. (около −5%), Songfinch 53,5 тыс. (−24%), Songoven 19,9 тыс. (−54%), RegalosQueCantan 17,9 тыс. (−57%), cancionparati.mx ~17 тыс. (+405%, Мексика). Similarweb отдаёт процент без знака; знак для Songfinch, Songoven и RegalosQueCantan точно сходится с нашими октябрьскими числами, для Hosanna и GiftSong это оценка.
- Источник: страницы доменов на [Similarweb](https://www.similarweb.com/website/hosannasong.com/), проверено 2026-12-28 (оценки).
- Что значит для Cantamía: поправка к записи 2026-12-07. Октябрьские «за 3 месяца» у Songoven оказались числом за один месяц (сходится до сотых), поэтому деление на 3 для Hosanna, GiftSong и Songoven, скорее всего, занижало их втрое, а знаки «+81%» и «+52%» ненадёжны. «RegalosQueCantan растёт» больше не факт. В самой Мексике быстрее всех идёт Cancionparati.
- Что делаем: таблица топ-6 исправлена (Claude). Cancionparati остаётся приоритетом №1 для разбора воронки.

### 2026-12-28 · Отзывы и условия конкурентов: у кого что изменилось
- Теги: #цены #отзывы
- Факт: цены не поменялись у Cancionita, cancionpersonalizada.mx, Recuerdo Musical, Poncho, LiraVoz, Musikeando, Hosanna, Songoven. Отзывы Trustpilot: Cancionparati 168 (было 160, профиль теперь на cancionparati.mx), Canciona 1 579 (без роста), Songfinch 23 604, всего 3 за 12 месяцев, Songoven 3 122 (951 за год), GiftSong.ai 240, Hosanna 6, Cancionita 11. Условия: cancionpersonalizada.mx теперь обещает бесплатную переделку, а потом возврат денег; у Cancionita возвратов нет, одна правка до 20% песни; Hosanna в пакете за 49 $ даёт ваучер на вторую песню другому человеку; Musikeando продаёт «detalles para invitados» — своя песня с QR-карточкой каждому гостю, 5 гостей 29,50 €, 50 гостей 219,49 €.
- Источник: сайты из [`data.yaml`](../competitors/data.yaml) и страницы Trustpilot, проверено 2026-12-28; [Musikeando, invitados](https://musikeando.es/detalles-para-invitados).
- Что значит для Cantamía: ценовой войны за праздники не случилось. Самая интересная идея — песни гостям: чек 30–220 € на том же конвейере, под comuniones и bodas весной.
- Что делаем: идею «песня каждому гостю» вынес в `tasks/decisions.md` (Максим); ваучер на вторую песню — в `for-arthur.md` (Артур).

### 2026-12-22 · Поправка: генерируем через Suno напрямую, не через Kie
- Теги: #поставщик #поправка
- Факт: в записях журнала с 2026-12-07 по 2026-12-21 и в `sources.md` было написано, что мы генерируем «через Kie». Это неверно: Максим поправил 2026-12-22, мы работаем с Suno напрямую.
- Источник: сообщение Максима в треде проекта, 2026-12-22.
- Что значит для Cantamía: новости Kie (цены, модели) нас напрямую не касаются; следим за условиями самого Suno. Действия «через Kie» в старых записях читать как «через Suno».
- Что делаем: Kie в `sources.md` понижен до приоритета C, карточка в `data.yaml` исправлена (Claude).

### 2026-12-21 · ElevenLabs закрывает music_v1 31.01.2027, замена — music_v2_5
- Теги: #ии-музыка #поставщик #elevenlabs
- Факт: в документации ElevenLabs модель `music_v1` помечена устаревшей и будет удалена 31.01.2027, замена — `music_v2_5` (лучше качество и следование промпту, те же режимы: composition plan, Audio Reference, inpainting). При этом эндпоинты Stream music и Video To Music по-прежнему берут `music_v1`, если `model_id` не указан. Отдельно `eleven_text_to_sound_v2` удаляют 01.03.2027.
- Источник: [ElevenLabs Docs, Eleven Music](https://elevenlabs.io/docs/overview/capabilities/music), [Models](https://elevenlabs.io/docs/overview/models), [Stream music API](https://elevenlabs.io/docs/api-reference/music/stream), проверено 2026-12-21.
- Что значит для Cantamía: в тесте запасных генераторов сравнивать уже `music_v2_5`, а не v1; любой код на ElevenLabs без явного `model_id` молча сломается или сменит звук 31.01.
- Что делаем: в тест запасных генераторов (вместе с `lyria-3.5-pro-preview`) брать `music_v2_5` и всегда указывать `model_id` явно (Claude).

### 2026-12-21 · Иски вокруг Suno: музыканты (AFM) ссылаются на v6, инвестор Bond отбился от части запроса
- Теги: #ии-музыка #регуляторика #suno
- Факт: 18.12 профсоюз музыкантов США (AFM) попросил суд разрешить второе изменение иска к UMG и Warner из-за их сделок с Suno и Udio; в новой версии он опирается на иск UMG и Sony, где утверждается, что Suno v6 тоже нарушает права. UMG и Warner против. 10.12 инвестор Suno Bond Capital отбился от большей части запроса документов по делу UMG v. Suno. Иск UMG и Sony против Suno (60 202 записи, подан 18.09) продолжается, решения по fair use пока нет.
- Источник: [Digital Music News, 18.12.2026](https://www.digitalmusicnews.com/2026/12/18/afm-warner-music-lawsuit-leave-to-amend/), [Digital Music News, 10.12.2026](https://www.digitalmusicnews.com/2026/12/10/umg-v-suno-subpoena-updates/) (статьи не открывал, сеть сессии закрыта; факты из выдачи поиска).
- Что значит для Cantamía: v6, на котором мы генерируем (Suno напрямую), всё глубже в судах, но в ближайшие месяцы на работу сервиса это не влияет: споры о документах, а не запрет. Риск долгосрочный, поэтому и нужен запасной генератор.
- Что делаем: ничего, наблюдаем; тест запасных генераторов (Lyria 3.5, ElevenLabs v2.5) не откладывать (Claude).

### 2026-12-14 · Lyria 3.5: бесплатный заменитель стал лучше и доступен по API
- Теги: #ии-музыка #google #заменитель #поставщик
- Факт: Google выпустил Lyria 3.5 в приложении Gemini (для всех пользователей, web и мобильные, шаблоны, выбор длины трека, «более выразительный вокал») и в Gemini API; в документации API модели `lyria-3.5`, `lyria-3.5-pro-preview`, `lyria-3.5-clip-preview`. Запуск в API — сентябрь 2026, в стартовом выпуске журнала пропущен. Цену API и лимиты бесплатного Gemini не нашёл.
- Источник: [Google blog, Lyria 3.5 в Gemini](https://blog.google/innovation-and-ai/products/gemini-app/better-tracks-lyria-gemini/), [Google, новости AI за сентябрь 2026](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-september-2026/), [Gemini API docs](https://ai.google.dev/gemini-api/docs/models/lyria-3.5-pro-preview).
- Что значит для Cantamía: «сделай сам» в Gemini звучит лучше, к 10 мая Google снова может толкать песню маме с главной. С другой стороны, у нас появляется официальный лицензионно-чистый запасной генератор по API, а не только Suno.
- Что делаем: в тест запасных генераторов (неделя 3–4) брать `lyria-3.5-pro-preview` через API, а не Lyria 3 Pro; снять цену за трек и качество испанского вокала с именем (Claude).

### 2026-12-14 · Стриминги размечают ИИ-музыку: TIDAL не платит за 100% ИИ, YouTube ставит метку
- Теги: #ии-музыка #регуляторика #стриминг
- Факт: TIDAL с 15.07.2026 не монетизирует треки, полностью созданные ИИ, ставит им значок «AI», удаляет только имитацию артистов. YouTube Music размечает треки «Fully Gen AI / Partly Gen AI / No Gen AI», но ИИ сам по себе не лишает монетизации.
- Источник: [TechCrunch, 29.06.2026](https://techcrunch.com/2026/06/29/tidal-cracks-down-on-ai-music-by-cutting-off-monetization/), [AI Weekly о метках YouTube Music](https://aiweekly.co/alerts/youtube-music-rolls-out-ai-labels-keeps-them-monetized) (вторичный источник).
- Что значит для Cantamía: для подарка на нас не влияет, мы не выгружаем песни в стриминги. Но апселл «песня в Spotify» (у Hosanna тариф 89 $) для ИИ-песни становится рискованнее: метка «AI» на странице трека портит подарок.
- Что делаем: ничего, наблюдаем; апселл «в стриминги» не планируем.

### 2026-12-14 · Волна дешёвых англоязычных клонов: 2–15 $ за песню, превью бесплатно
- Теги: #рынок #цены #us #новые-игроки
- Факт: в поиске новые сервисы «ИИ-песня в подарок»: Popgift.ai 15 $ разово с бесплатным превью, страница-подарок и обложка; MySongAI 9,99 $; Custom Song Gift — разблокировка 9,90 $; Gift A Song — 2 кредита = 2 $ за песню; SendSong запущен 03.10.2026, «free to try»; GiftSong.net — клонирование голоса покупателя по 30-секундному образцу. Признаков трафика (отзывы, реклама) не видно, в `data.yaml` не добавлял.
- Источник: [Popgift.ai](https://www.popgift.ai/about), [MySongAI](https://www.mysongai.app/en), [Gift A Song](https://www.giftasong.ai/), [SendSong](https://whatlaunched.today/launch/sendsong), [GiftSong.net](https://giftsong.net/), поиск 2026-12-14 (страницы не открывал, данные из выдачи).
- Что значит для Cantamía: в англоязычном сегменте «ИИ-песня» дешевеет до 2–15 $, а превью до оплаты — уже минимум, а не преимущество. Для теста диаспоры в USD цена 14,99–19,99 $ остаётся в рынке только при отстройке испанским языком, региональными жанрами и видео 9:16. Клон с голосом покупателя подтверждает идею премиум-апселла «tu voz».
- Что делаем: добавил контекст к решению про диаспору в `tasks/decisions.md` (Максим решает). Клоны перепроверить через месяц: если появятся отзывы или реклама, завести карточки (Claude).

### 2026-12-07 · Топ рынка по трафику: Hosanna и RegalosQueCantan растут на 81% в месяц
- Теги: #топ #трафик #лендинги #конкурент/hosanna_song #конкурент/regalosquecantan
- Факт: по Similarweb за октябрь 2026: Hosanna Song ~79K визитов в месяц (+81%, Бразилия 74%, половина трафика с медийной рекламы), Songfinch ~70K (−30%), GiftSong.ai ~59K (0%), RegalosQueCantan ~41K (+81%), Songoven ~14K (+52%, 2 807 отзывов Trustpilot). У Musikeando ~150 визитов.
- Источник: [Similarweb](https://www.similarweb.com/website/hosannasong.com/), страницы доменов, 2026-12-07 (оценки).
- Что значит для Cantamía: растут ИИ-игроки с превью до оплаты, видео-реакциями и тарифами-якорями, а лидер на живых артистах теряет долю. Самый сильный испаноязычный конкурент — RegalosQueCantan (диаспора, SEO «жанр × повод»). SEO-блог без продукта трафика не даёт.
- Что делаем: лендинги Cantamía собираем по формуле из [top-players.md](../competitors/top-players.md) (Claude). Топ-6 в отдельном разделе каждого дайджеста.

### 2026-12-07 · Конкурент-приложение AI Music (Comapps): «спой любую песню своим голосом и лицом»
- Теги: #конкурент/ai_music_comapps #реклама #meta #приложения
- Факт: iOS-приложение, ~1,3 млн установок с июля 2024, ~61 тыс. MAU, установки падают (~5 тыс. в месяц, оценка AppGoblin). Модель: бесплатно + песня 2,99 $, паки 4,99–29,99 $, подписка 7,99–11,99 $ в неделю или 24,99–49,99 $ в год. Крутит в Instagram Reels рекламу с меткой AI GENERATED: первый кадр — шокированное лицо, текст «Do you want to sing any song with your voice and face?», дальше ИИ-клип, озвучка «Upload your photo. Choose a song. Record your voice». Рекламу увидел Максим, скриншоты в треде проекта.
- Источник: [App Store](https://apps.apple.com/us/app/6529535168), [AppGoblin](https://appgoblin.info/apps/6529535168), скриншоты Максима 2026-12-07.
- Что значит для Cantamía: это не подарок, а развлечение «я — звезда», поэтому прямо за наш чек не конкурирует. Но три вещи берём. (1) Хук: шок-реакция в первую секунду плюс вопрос в субтитре. (2) Видео с лицом продаёт лучше, чем голое аудио, а у нас уже есть экспорт 9:16 и его можно сделать с фото адресата. (3) Метка AI GENERATED не мешает набрать ~1,5 тыс. лайков, значит, ИИ-креатив допустим, если его промаркировать. Падающие установки говорят, что новизна кавера своим голосом выгорает, а подарочный повод держится дольше.
- Что делаем: Кристофер — 2–3 хука в формате «реакция → вопрос» («¿Y si tu mamá escuchara una canción con su nombre?»). Claude — в бэклог: фото адресата в видео 9:16 и проверить, есть ли у Kie/Suno «свой голос» (кавер голосом покупателя как премиум-апселл). Ad Library по Comapps — когда будет браузер.

### 2026-12-07 · Cancionparati — самый быстрорастущий игрок ЛатАм
- Теги: #конкурент/cancionparati #мх #латам
- Факт: Trustpilot 4.9, 160 отзывов, все с 17.10 по 02.12.2026, клиенты из MX, GT, CO, CL, AR, CR, DO, NI; в отзыве «sabiendo que es una IA».
- Источник: [Trustpilot](https://nl.trustpilot.com/review/cancionparati.es), просмотрено 2026-12-07.
- Что значит для Cantamía: в ЛатАм уже есть игрок, который масштабирует ИИ-песни с правками и WhatsApp. Его воронка и реклама — лучший доступный бенчмарк.
- Что делаем: разобрать сайт и Meta Ad Library в браузере (Claude); запустить сбор отзывов с первой оплаты (Артур).

### 2026-12-07 · Диаспора в США платит за песню для Мексики 29–39 $
- Теги: #конкурент/cancionita #конкурент/regalosquecantan #цены #мх #us
- Факт: Cancionita 29 $ / Express 39 $ / бизнес 89 $ (в МХ 500 / 700 / 1500 MXN), ~2 000 песен, PayPal + Mercado Pago с OXXO и SPEI. RegalosQueCantan от 29,99 $, 20+ региональных жанров, рамка с QR на Día de Muertos.
- Источник: [Cancionita](https://cancionita.com/cancion-personalizada-desde-estados-unidos/), [RegalosQueCantan](https://www.regalosquecantan.com/), 2026-12-07.
- Что значит для Cantamía: сегмент US-латинос готов платить в 3–4 раза больше нашей цены в МХ; у нас нет оффера под него.
- Что делаем: предложить Максиму тест «desde Estados Unidos» с ценой в USD (вынесено в decisions).

### 2026-12-07 · «Сначала послушай, потом плати» — стандарт ИИ-сервисов
- Теги: #воронка #мх #латам
- Факт: превью до оплаты у Regala una Canción («Primero la escucha, después la paga»), Trova-IA, LiraVoz (5,90 $), Hosanna (бесплатные 50 с).
- Источник: [regalaunacancion.ai](https://www.regalaunacancion.ai/), [Trova-IA](https://www.trova-ia.site/), [LiraVoz](https://liravoz.com/es/cancion-personalizada-con-ia/), 2026-12-07.
- Что значит для Cantamía: у нас превью есть, но без акцента на нём мы выглядим как все, кто берёт деньги вслепую.
- Что делаем: вынести в первый экран и хуки Reels (Claude, Кристофер).

### 2026-12-07 · Испания: Musikeando — 3,95 €, паки 2 за 7 € и 3 за 9,5 €, SEO под каждый повод
- Теги: #конкурент/musikeando #es #цены #seo
- Факт: «precios de primera compra», 2 версии, 15–30 мин, статьи под Navidad 2026 и Día del Padre.
- Источник: [Musikeando, Día del Padre](https://musikeando.es/blog/cancion-personalizada-dia-del-padre), 2026-12-07.
- Что значит для Cantamía: наша цена 4 € на их уровне; отличаться придётся не ценой, а видео, жанрами и упаковкой. Их SEO-модель дешёвого трафика применима и к нам.
- Что делаем: блог-лендинги ES под Reyes, San Valentín, Día del Padre (Claude, бэклог).

### 2026-12-07 · Cantale закрылся
- Теги: #конкурент/cantale #рынок
- Факт: заказы не принимает, скачивание песен до 06.11.2026.
- Источник: [cantale.app](https://cantale.app/blog/cuanto-cuesta-una-cancion-personalizada), 2026-12-07.
- Что значит для Cantamía: ИИ-песня как продукт без своего трафика и повторов не выживает. Подтверждает фокус плана на CAC и LTV.
- Что делаем: ничего, наблюдаем; узнать причину, если найдётся.

### 2026-12-07 · Suno запустил ремиксы 40+ рождественских классик
- Теги: #ии-музыка #suno #сезон
- Факт: 02.12.2026 Suno добавил публичные рождественские песни (Jingle Bells, Silent Night и др.) с ремиксом и переписыванием текста. Коммерческое использование только на Pro/Premier, скачивания лимитированы.
- Источник: [Mubert blog](https://mubert.com/blog/suno-holiday-remixes-public-domain-christmas-songs), 2026-12.
- Что значит для Cantamía: формат «известная рождественская мелодия с именем» — сильный хук на Navidad, и DIY-заменитель одновременно.
- Что делаем: проверить, можно ли через Kie сделать «Villancico con su nombre» на мелодию public domain (Claude); если да — оффер до 24.12.

### 2026-12-07 · Риски поставщика: суды и лимиты Suno
- Теги: #ии-музыка #suno #регуляторика #риск
- Факт: лимиты скачиваний по планам с 03.09.2026; Suno v6 (09.09) сделан с WMG, BMG, Believe; GEMA выиграла в Мюнхене (31.07), UMG и Sony подали второй иск (18.09), наследники Элвиса и Eminem — 06.11. ElevenLabs подписал UMG (10.09), Udio — Merlin и Kobalt, но экспорт из Udio закрыт.
- Источник: [Veena Studio, обзор 2026](https://www.veena.studio/blog/ai-music-2026-year-in-review), [Chartlex](https://www.chartlex.com/blog/business/ai-music-licensing-deals-tracker-2026).
- Что значит для Cantamía: весь продукт сидит на одном поставщике под судами. Рынок ES (ЕС, GEMA-прецедент) чувствительнее.
- Что делаем: тест качества запасных генераторов (ElevenLabs Music, Lyria 3 Pro) на испанских песнях с именем (Claude, неделя 3–4).

### 2026-12-07 · Google Gemini делает песню маме бесплатно
- Теги: #заменитель #google #мх #сезон
- Факт: Lyria 3 в Gemini с 18.02.2026, Lyria 3 Pro (до 3 мин) с 25.03.2026. 10.05.2026 Doodle на Día de la Madre в МХ и ЛатАм вёл в Gemini делать песню маме (synth-pop в стиле 80-х).
- Источник: [Google blog](https://blog.google/innovation-and-ai/products/gemini-app/lyria-3/), [RPP](https://rpp.pe/tecnologia/google/dia-de-la-madre-2026-google-lanza-emotivo-doodle-y-una-funcion-de-ia-que-crea-canciones-para-mama-noticia-1687774).
- Что значит для Cantamía: на главный повод года (10 мая) Google сам раздаёт бесплатный аналог. «ИИ-песня за секунды» перестаёт быть ценностью.
- Что делаем: позиционирование «canción completa, con su nombre, en su género, con video y lista para regalar»; к апрелю — сравнительный креатив «gratis vs Cantamía» (Кристофер).

### 2026-12-07 · Meta: обязательная ИИ-маркировка рекламы
- Теги: #реклама #meta #регуляторика
- Факт: обновлённые правила раскрытия ИИ в рекламе Meta с июля 2026; Meta сама определяет C2PA-метаданные; нераскрытый ИИ-контент (особенно фотореалистичные люди) — причина отклонения.
- Источник: [Common Thread](https://commonthreadco.com/blogs/coachs-corner/meta-ai-ad-labels-mandatory-disclosure-ecommerce-2026).
- Что значит для Cantamía: креативы с ИИ-аватарами рискуют отклонением и меткой «AI info»; живой UGC безопаснее.
- Что делаем: в брифы креаторов — правило маркировки ИИ; ставка на реальных креаторов (Кристофер).

### 2026-12-07 · Meta: исследование сезона в Мексике
- Теги: #реклама #мх #сезон #whatsapp
- Факт: пик покупок с середины ноября до начала декабря, вторая волна — Новый год; 41% покупают через соцсети; 58% писали бизнесу в мессенджер, 26% платили через переписку; 97% ориентируются на креаторов. Исследование заказано Meta.
- Источник: [Meta LatAm](https://about.fb.com/ltam/news/2026/10/estudio-muestra-como-la-ia-puede-impulsar-las-ventas-de-las-pymes-mexicanas-en-temporada-de-fin-de-ano/), 10.2026.
- Что значит для Cantamía: мы стартуем после главного пика; вторая волна (Новый год → Reyes 6 января) — наше окно. WhatsApp — канал продаж, а не только поддержки.
- Что делаем: креативы под Reyes и Año Nuevo; WhatsApp-автоответ с ссылкой на генерацию (SMM, Claude).
