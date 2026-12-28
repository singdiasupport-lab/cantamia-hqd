# Источники, которые я отслеживаю

Приоритет: **A** — каждую неделю, **B** — раз в 2 недели или по поиску, **C** — по поводу.
Как читаю: WebSearch/WebFetch по сайту за последние 7 дней + поисковые запросы ниже. Новые полезные источники дописываю сюда.

## 1. Конкуренты (прямой мониторинг)

| Что | Где | Приоритет | Что ищу |
|---|---|---|---|
| Сайты из `competitors/data.yaml` | url в карточке | A | Цены, паки, новые поводы, новые фичи |
| Trustpilot конкурентов | trustpilot.com/review/<домен> | A | Число отзывов (темп = прокси продаж), жалобы |
| Meta Ad Library | https://www.facebook.com/ads/library/ (MX, ES, US) | A, нужен браузер | Активные объявления, хуки, сколько дней крутится (долго = окупается) |
| TikTok Creative Center | https://ads.tiktok.com/business/creativecenter/ | B, нужен браузер | Топ-объявления категории «подарки» |
| Поиск Google | запросы ниже | A | Новые игроки, кто в рекламе |

**Поисковые запросы (каждую неделю):** `canción personalizada IA`, `canción personalizada regalo México`, `canción personalizada para mamá`, `regalo canción personalizada España`, `canción personalizada desde Estados Unidos`, `custom song gift AI`, `música personalizada IA` (BR), + текущий повод (`canción para Reyes`, `canción San Valentín`).

> Приём (2026-12-21): пока сеть сессии закрыта для сайтов, свежие новости MBW и DMN находятся через WebSearch с `allowed_domains` (musicbusinessworldwide.com, digitalmusicnews.com, elevenlabs.io). Без фильтра выдача отдаёт материалы полугодовой давности.

> Приём (2026-12-28): Similarweb и www.trustpilot.com открываются через WebFetch (curl получает отказ). Для отзывов добавлять `?languages=all`, для испанских `?languages=es`. Similarweb даёт процент без знака: сверять с прошлым месяцем в `data.yaml`. Новых игроков лучше искать поиском по домену trustpilot.com, обычная выдача их не показывает.

> Предупреждение (2026-12-14): агрегаторы вроде themusic.tech, blog.mean.ceo и Medium-обзоров «AI music news» выдают выдуманные или неверно датированные события (например, «YouTube перестал платить за ИИ-музыку 04.12», «TIDAL удаляет песни Suno 10.12», «Udio переносит запуск на 2027», «ElevenLabs Impact Album 11.12» — ни одно не подтвердилось). В журнал только с первоисточником.

## 2. ИИ-музыка и музыкальная индустрия

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| Suno blog | https://suno.com/blog | A | Наш поставщик: модели, лимиты, условия |
| Suno release notes | https://suno.com/release-notes | A | Точнее блога: все изменения по датам. Смотреть первым делом (в дайджесте 2026-12-21 из-за пропуска не заметили v6.1) |
| RSS MBW и DMN | https://www.musicbusinessworldwide.com/feed/, https://www.digitalmusicnews.com/feed/ | A | Полный список статей с датами, открывается через curl; надёжнее поиска |
| Цены Gemini API | https://ai.google.dev/gemini-api/docs/pricing | B | Цена Lyria за песню |
| Kie.ai (API-шлюз) | https://kie.ai | C | Сторонний шлюз к Suno и другим моделям. Мы через него НЕ работаем (поправка Максима 2026-12-22: работаем с Suno напрямую); смотреть только как рынок цен |
| Music Business Worldwide | https://www.musicbusinessworldwide.com | A | Сделки лейблов, суды, ИИ |
| Digital Music News | https://www.digitalmusicnews.com | A | Быстрые новости ИИ-музыки |
| Music Ally | https://musically.com | B | Аналитика стартапов музыки |
| Google blog (Lyria, Gemini) | https://blog.google | A | Заменитель №1 и возможный поставщик |
| ElevenLabs blog | https://elevenlabs.io/blog | B | Запасной генератор музыки и голоса |
| ElevenLabs docs changelog | https://elevenlabs.io/docs/changelog.rss | A | Сроки удаления моделей (music_v1 → 31.01.2027) |
| Udio blog | https://www.udio.com/blog | B | Лицензированная альтернатива |
| Billboard (tech/business) | https://www.billboard.com/c/pro/ | B | Правила чартов, ИИ-лейблы |

## 3. ИИ и технологии, которые могут помочь

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| TechCrunch AI | https://techcrunch.com/category/artificial-intelligence/ | B | Новые модели, запуски, инвестиции в нишу |
| The Verge AI | https://www.theverge.com/ai-artificial-intelligence | B | Потребительские ИИ-фичи (заменители) |
| Gemini API docs (Lyria) | https://ai.google.dev/gemini-api/docs/models/lyria-3.5 | B | Модели, цены и лимиты Lyria как запасного генератора |
| Каталоги запусков | https://whatlaunched.today, https://www.promoteproject.com | C | Ранний поиск новых клонов «ИИ-песня в подарок» |
| Hugging Face (audio) | https://huggingface.co/models?pipeline_tag=text-to-audio | C | Открытые модели музыки и голоса |
| Higgsfield / генераторы видео | — | C | Креативы и UGC-аватары дешевле |

## 4. Маркетинг и e-commerce: Мексика и ЛатАм

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| Meta LatAm newsroom | https://about.fb.com/ltam/news/ | A | Новые форматы и инструменты рекламы, исследования сезонов |
| Merca2.0 | https://www.merca20.com | B | Кейсы и тренды рекламы в МХ |
| Marketing4eCommerce MX | https://marketing4ecommerce.mx | A | E-commerce МХ, Meta/WhatsApp, сезонность |
| AMVO | https://www.amvo.org.mx | B | Исследования онлайн-продаж МХ, Hot Sale, Buen Fin |
| Expansión (tecnología) | https://expansion.mx/tecnologia | B | Бизнес и регуляторика МХ |
| Think with Google | https://www.thinkwithgoogle.com/intl/es-419/ | C | Поисковые тренды ЛатАм |
| Google Trends | https://trends.google.com | A | Спрос на «canción personalizada» по МХ и ES, пики поводов |

## 5. Маркетинг: Испания

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| Reason Why | https://www.reasonwhy.es | B | Реклама и бренды в Испании |
| Marketing4eCommerce | https://marketing4ecommerce.net | B | E-commerce Испании |
| PuroMarketing | https://www.puromarketing.com | C | Тренды соцсетей |
| Xataka | https://www.xataka.com | C | Как массовый испанец видит ИИ |

## 6. Платёжки и площадки

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| Stripe blog и changelog | https://stripe.com/blog | B | OXXO, Bizum, новые методы, правила для ОАЭ-аккаунтов |
| Mercado Pago developers | https://www.mercadopago.com.mx/developers/es/news | B | Наш альтернативный провайдер для МХ |
| Bizum | https://bizum.es/noticias/ | C | Платежи в Испании |
| Meta Business Help / Ad Standards | https://transparency.meta.com/policies/ad-standards | A | Правила рекламы, ИИ-маркировка |
| TikTok newsroom | https://newsroom.tiktok.com | B | Форматы, TikTok Shop МХ |

## 7. Регуляторика и права

| Источник | URL | Приоритет | Зачем |
|---|---|---|---|
| Трекеры ИИ-сделок и судов | https://www.chartlex.com/blog/business/ai-music-licensing-deals-tracker-2026 | B | Риски Suno |
| EU AI Act / AESIA | https://digital-strategy.ec.europa.eu | C | Требования маркировки ИИ-контента в ES |
| PROFECO | https://www.gob.mx/profeco | C | Защита потребителей МХ (возвраты, реклама) |
