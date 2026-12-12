# ---------------------------------------------------------------------------
#  RefViews Switcher - Traductions
#  Code développé par AuthInteractive - https://authinteractive.com
#  Copyright (C) 2026 AuthInteractive - All rights reserved / Tous droits réservés.
#
#  SPDX-License-Identifier: GPL-3.0-or-later
#
#  Langue de base : anglais (les clés ci-dessous).
#  La langue peut suivre Blender ("AUTO") ou être imposée dans les
#  préférences de l'add-on.
#  Pour ajouter une langue : ajouter son code Blender à LANGS, puis une
#  traduction à la même position dans chaque ligne de MESSAGES.
# ---------------------------------------------------------------------------

LANGS = (
    "fr_FR",    # Français
    "es",       # Español
    "de_DE",    # Deutsch
    "it_IT",    # Italiano
    "pt_BR",    # Português (Brasil)
    "ru_RU",    # Русский
    "uk_UA",    # Українська
    "pl_PL",    # Polski
    "tr_TR",    # Türkçe
    "ja_JP",    # 日本語
    "ko_KR",    # 한국어
    "zh_HANS",  # 简体中文
    "zh_HANT",  # 繁體中文
)

# Liste affichée dans les préférences : (code, nom dans sa propre langue).
LANGUAGE_ITEMS = (
    ("AUTO", "Automatic (Blender language)"),
    ("en_US", "English"),
    ("fr_FR", "Français"),
    ("es", "Español"),
    ("de_DE", "Deutsch"),
    ("it_IT", "Italiano"),
    ("pt_BR", "Português (Brasil)"),
    ("ru_RU", "Русский"),
    ("uk_UA", "Українська"),
    ("pl_PL", "Polski"),
    ("tr_TR", "Türkçe"),
    ("ja_JP", "日本語"),
    ("ko_KR", "한국어"),
    ("zh_HANS", "简体中文"),
    ("zh_HANT", "繁體中文"),
)

# Tous les codes de langue de Blender (4.0 -> 5.x), pour imposer la langue
# de l'add-on quelle que soit celle de Blender.
BLENDER_LOCALES = (
    "en_US", "en_GB", "ja_JP", "nl_NL", "it_IT", "de_DE", "fi_FI", "sv_SE", "fr_FR",
    "es", "es_ES", "ca_AD", "cs_CZ", "pt_PT", "pt_BR", "zh_HANS", "zh_HANT", "zh_CN",
    "zh_TW", "ru_RU", "hr", "sr_RS", "sr_RS@latin", "uk_UA", "pl_PL", "ro_RO", "ar_EG",
    "bg_BG", "el_GR", "ko_KR", "az", "fa_IR", "id_ID", "ky_KG", "tr_TR", "hu_HU",
    "he_IL", "eo", "hi_IN", "vi_VN", "eu_EU", "ab", "th_TH", "sk_SK", "ka", "ta",
    "sw", "be", "da", "sl", "ur", "lt", "ml", "nb",
)

# Codes équivalents (anciennes versions de Blender, variantes régionales).
ALIASES = {
    "es": ("es_ES",),
    "pt_BR": ("pt_PT",),
    "zh_HANS": ("zh_CN",),
    "zh_HANT": ("zh_TW",),
}

# Contextes de traduction utilisés par Blender pour l'interface et les opérateurs.
CONTEXTS = ("*", "Operator")

# msgid anglais: (fr, es, de, it, pt_BR, ru, uk, pl, tr, ja, ko, zh_HANS, zh_HANT)
MESSAGES = {
    # --- Vues ---
    "Front": ("Face", "Frente", "Vorne", "Fronte", "Frente", "Спереди", "Спереду",
              "Przód", "Ön", "前", "앞", "前", "前"),
    "Back": ("Arrière", "Atrás", "Hinten", "Retro", "Trás", "Сзади", "Ззаду",
             "Tył", "Arka", "後", "뒤", "后", "後"),
    "Right": ("Droite", "Derecha", "Rechts", "Destra", "Direita", "Справа", "Справа",
              "Prawo", "Sağ", "右", "오른쪽", "右", "右"),
    "Left": ("Gauche", "Izquierda", "Links", "Sinistra", "Esquerda", "Слева", "Зліва",
             "Lewo", "Sol", "左", "왼쪽", "左", "左"),
    "Top": ("Dessus", "Arriba", "Oben", "Sopra", "Topo", "Сверху", "Зверху",
            "Góra", "Üst", "上", "위", "顶", "頂"),
    "Bottom": ("Dessous", "Abajo", "Unten", "Sotto", "Base", "Снизу", "Знизу",
               "Dół", "Alt", "下", "아래", "底", "底"),

    # --- Profondeur ---
    "Behind": ("Derrière", "Detrás", "Dahinter", "Dietro", "Atrás", "Позади", "Позаду",
               "Z tyłu", "Arkada", "背面", "뒤쪽", "后方", "後方"),
    "Image is always drawn behind the model": (
        "L'image est toujours dessinée derrière le modèle",
        "La imagen siempre se dibuja detrás del modelo",
        "Das Bild wird immer hinter dem Modell gezeichnet",
        "L'immagine è sempre disegnata dietro il modello",
        "A imagem é sempre desenhada atrás do modelo",
        "Изображение всегда отображается позади модели",
        "Зображення завжди відображається позаду моделі",
        "Obraz jest zawsze rysowany za modelem",
        "Görüntü her zaman modelin arkasında çizilir",
        "画像は常にモデルの背後に描画されます",
        "이미지가 항상 모델 뒤에 그려집니다",
        "图像始终绘制在模型后方",
        "影像始終繪製在模型後方",
    ),
    "Default": ("Par défaut", "Predeterminado", "Standard", "Predefinito", "Padrão",
                "По умолчанию", "За замовчуванням", "Domyślnie", "Varsayılan",
                "デフォルト", "기본", "默认", "預設"),
    "Image is blended into the scene according to its position": (
        "L'image se mélange à la scène selon sa position",
        "La imagen se integra en la escena según su posición",
        "Das Bild wird je nach Position in die Szene eingefügt",
        "L'immagine si fonde con la scena in base alla sua posizione",
        "A imagem se mistura à cena de acordo com sua posição",
        "Изображение встраивается в сцену в зависимости от положения",
        "Зображення вбудовується у сцену залежно від положення",
        "Obraz jest wtapiany w scenę zgodnie z jego położeniem",
        "Görüntü konumuna göre sahneyle harmanlanır",
        "画像は位置に応じてシーンに合成されます",
        "이미지가 위치에 따라 장면에 섞입니다",
        "图像根据其位置融入场景",
        "影像依其位置融入場景",
    ),
    "In Front": ("Devant", "Delante", "Davor", "Davanti", "À frente", "Впереди",
                 "Попереду", "Z przodu", "Önde", "前面", "앞쪽", "前方", "前方"),
    "Image is drawn over the model": (
        "L'image est dessinée par-dessus le modèle",
        "La imagen se dibuja sobre el modelo",
        "Das Bild wird über dem Modell gezeichnet",
        "L'immagine è disegnata sopra il modello",
        "A imagem é desenhada sobre o modelo",
        "Изображение отображается поверх модели",
        "Зображення відображається поверх моделі",
        "Obraz jest rysowany na modelu",
        "Görüntü modelin üzerine çizilir",
        "画像はモデルの手前に描画されます",
        "이미지가 모델 위에 그려집니다",
        "图像绘制在模型前方",
        "影像繪製在模型前方",
    ),

    # --- Réglages de scène ---
    "References Enabled": (
        "Références actives", "Referencias activas", "Referenzen aktiv",
        "Riferimenti attivi", "Referências ativas", "Референсы включены",
        "Референси увімкнено", "Odniesienia włączone", "Referanslar etkin",
        "参照を有効化", "참조 활성화", "启用参考", "啟用參考",
    ),
    "Show or hide all reference images": (
        "Affiche ou masque toutes les images de référence",
        "Muestra u oculta todas las imágenes de referencia",
        "Alle Referenzbilder ein- oder ausblenden",
        "Mostra o nasconde tutte le immagini di riferimento",
        "Mostra ou oculta todas as imagens de referência",
        "Показать или скрыть все референсные изображения",
        "Показати або сховати всі референсні зображення",
        "Pokaż lub ukryj wszystkie obrazy odniesienia",
        "Tüm referans görüntülerini göster veya gizle",
        "すべての参照画像を表示/非表示",
        "모든 참조 이미지 표시/숨기기",
        "显示或隐藏所有参考图像",
        "顯示或隱藏所有參考影像",
    ),
    "Opacity": ("Opacité", "Opacidad", "Deckkraft", "Opacità", "Opacidade",
                "Непрозрачность", "Непрозорість", "Krycie", "Opaklık",
                "不透明度", "불투명도", "不透明度", "不透明度"),
    "Opacity of all reference images": (
        "Opacité de toutes les images de référence",
        "Opacidad de todas las imágenes de referencia",
        "Deckkraft aller Referenzbilder",
        "Opacità di tutte le immagini di riferimento",
        "Opacidade de todas as imagens de referência",
        "Непрозрачность всех референсных изображений",
        "Непрозорість усіх референсних зображень",
        "Krycie wszystkich obrazów odniesienia",
        "Tüm referans görüntülerinin opaklığı",
        "すべての参照画像の不透明度",
        "모든 참조 이미지의 불투명도",
        "所有参考图像的不透明度",
        "所有參考影像的不透明度",
    ),
    "Size": ("Taille", "Tamaño", "Größe", "Dimensione", "Tamanho", "Размер", "Розмір",
             "Rozmiar", "Boyut", "サイズ", "크기", "尺寸", "尺寸"),
    "Width of the reference images": (
        "Largeur des images de référence",
        "Ancho de las imágenes de referencia",
        "Breite der Referenzbilder",
        "Larghezza delle immagini di riferimento",
        "Largura das imagens de referência",
        "Ширина референсных изображений",
        "Ширина референсних зображень",
        "Szerokość obrazów odniesienia",
        "Referans görüntülerinin genişliği",
        "参照画像の幅",
        "참조 이미지의 너비",
        "参考图像的宽度",
        "參考影像的寬度",
    ),
    "Distance": ("Recul", "Distancia", "Abstand", "Distanza", "Distância", "Расстояние",
                 "Відстань", "Odległość", "Mesafe", "距離", "거리", "距离", "距離"),
    "Distance of the images behind the scene origin": (
        "Distance des images derrière l'origine de la scène",
        "Distancia de las imágenes detrás del origen de la escena",
        "Abstand der Bilder hinter dem Szenenursprung",
        "Distanza delle immagini dietro l'origine della scena",
        "Distância das imagens atrás da origem da cena",
        "Расстояние изображений позади начала координат сцены",
        "Відстань зображень позаду початку координат сцени",
        "Odległość obrazów za początkiem układu sceny",
        "Görüntülerin sahne orijininin arkasındaki mesafesi",
        "シーン原点から背後への画像の距離",
        "장면 원점 뒤로의 이미지 거리",
        "图像位于场景原点后方的距离",
        "影像位於場景原點後方的距離",
    ),
    "Perspective": ("Perspective", "Perspectiva", "Perspektive", "Prospettiva",
                    "Perspectiva", "Перспектива", "Перспектива", "Perspektywa",
                    "Perspektif", "透視投影", "원근", "透视", "透視"),
    "Also show the reference images in perspective views": (
        "Affiche aussi les images de référence dans les vues en perspective",
        "Muestra también las imágenes de referencia en las vistas en perspectiva",
        "Referenzbilder auch in Perspektivansichten anzeigen",
        "Mostra le immagini di riferimento anche nelle viste in prospettiva",
        "Mostra também as imagens de referência nas vistas em perspectiva",
        "Также показывать референсные изображения в перспективных видах",
        "Також показувати референсні зображення в перспективних видах",
        "Pokazuj obrazy odniesienia także w widokach perspektywicznych",
        "Referans görüntülerini perspektif görünümlerde de göster",
        "透視投影ビューでも参照画像を表示",
        "원근 뷰에서도 참조 이미지 표시",
        "在透视视图中也显示参考图像",
        "在透視檢視中也顯示參考影像",
    ),
    "Depth": ("Profondeur", "Profundidad", "Tiefe", "Profondità", "Profundidade",
              "Глубина", "Глибина", "Głębia", "Derinlik", "深度", "깊이", "深度", "深度"),
    "Lock": ("Verrouiller", "Bloquear", "Sperren", "Blocca", "Bloquear",
             "Заблокировать", "Заблокувати", "Zablokuj", "Kilitle",
             "ロック", "잠금", "锁定", "鎖定"),
    "Prevent selecting the images by mistake in the 3D Viewport": (
        "Empêche de sélectionner les images par erreur dans la vue 3D",
        "Evita seleccionar las imágenes por error en la vista 3D",
        "Verhindert versehentliches Auswählen der Bilder im 3D-Viewport",
        "Impedisce di selezionare le immagini per errore nella vista 3D",
        "Impede selecionar as imagens por engano na viewport 3D",
        "Не даёт случайно выделить изображения в 3D-вьюпорте",
        "Запобігає випадковому виділенню зображень у 3D-в'юпорті",
        "Zapobiega przypadkowemu zaznaczeniu obrazów w widoku 3D",
        "3D görünümde görüntülerin yanlışlıkla seçilmesini önler",
        "3Dビューポートで画像を誤って選択しないようにします",
        "3D 뷰포트에서 실수로 이미지를 선택하지 않도록 합니다",
        "防止在 3D 视图中误选图像",
        "防止在 3D 視圖中誤選影像",
    ),

    # --- Préférences ---
    "Base Opacity": ("Opacité de base", "Opacidad base", "Basis-Deckkraft",
                     "Opacità di base", "Opacidade base", "Базовая непрозрачность",
                     "Базова непрозорість", "Krycie bazowe", "Temel opaklık",
                     "基本の不透明度", "기본 불투명도", "基础不透明度", "基礎不透明度"),
    "Opacity applied to the images of a new scene": (
        "Opacité appliquée aux images d'une nouvelle scène",
        "Opacidad aplicada a las imágenes de una nueva escena",
        "Deckkraft für die Bilder einer neuen Szene",
        "Opacità applicata alle immagini di una nuova scena",
        "Opacidade aplicada às imagens de uma nova cena",
        "Непрозрачность изображений в новой сцене",
        "Непрозорість зображень у новій сцені",
        "Krycie stosowane do obrazów w nowej scenie",
        "Yeni bir sahnedeki görüntülere uygulanan opaklık",
        "新しいシーンの画像に適用される不透明度",
        "새 장면의 이미지에 적용되는 불투명도",
        "应用于新场景图像的不透明度",
        "套用於新場景影像的不透明度",
    ),
    "Base Size": ("Taille de base", "Tamaño base", "Basisgröße", "Dimensione di base",
                  "Tamanho base", "Базовый размер", "Базовий розмір", "Rozmiar bazowy",
                  "Temel boyut", "基本サイズ", "기본 크기", "基础尺寸", "基礎尺寸"),
    "Show in Perspective": (
        "Afficher en perspective", "Mostrar en perspectiva", "In Perspektive anzeigen",
        "Mostra in prospettiva", "Mostrar em perspectiva", "Показывать в перспективе",
        "Показувати в перспективі", "Pokazuj w perspektywie", "Perspektifte göster",
        "透視投影で表示", "원근에서 표시", "在透视中显示", "在透視中顯示",
    ),
    "Pack into .blend": (
        "Empaqueter dans le .blend", "Empaquetar en el .blend", "In .blend packen",
        "Impacchetta nel .blend", "Empacotar no .blend", "Упаковать в .blend",
        "Пакувати в .blend", "Spakuj do .blend", ".blend içine paketle",
        ".blend にパック", ".blend에 패킹", "打包进 .blend", "封裝進 .blend",
    ),
    "Embed the images in the .blend file to share it without losing them": (
        "Intègre les images au fichier .blend pour le partager sans les perdre",
        "Incrusta las imágenes en el archivo .blend para compartirlo sin perderlas",
        "Bettet die Bilder in die .blend-Datei ein, um sie ohne Verlust zu teilen",
        "Incorpora le immagini nel file .blend per condividerlo senza perderle",
        "Incorpora as imagens no arquivo .blend para compartilhá-lo sem perdê-las",
        "Встраивает изображения в файл .blend, чтобы делиться им без потерь",
        "Вбудовує зображення у файл .blend, щоб ділитися ним без втрат",
        "Osadza obrazy w pliku .blend, aby udostępniać go bez ich utraty",
        "Görüntüleri kaybetmeden paylaşmak için .blend dosyasına gömer",
        "画像を .blend ファイルに埋め込み、失わずに共有できるようにします",
        "이미지를 .blend 파일에 포함해 손실 없이 공유합니다",
        "将图像嵌入 .blend 文件，分享时不会丢失",
        "將影像嵌入 .blend 檔案，分享時不會遺失",
    ),
    "Default Settings (New Scenes)": (
        "Réglages par défaut (nouvelles scènes)",
        "Ajustes predeterminados (escenas nuevas)",
        "Standardeinstellungen (neue Szenen)",
        "Impostazioni predefinite (nuove scene)",
        "Configurações padrão (novas cenas)",
        "Настройки по умолчанию (новые сцены)",
        "Налаштування за замовчуванням (нові сцени)",
        "Ustawienia domyślne (nowe sceny)",
        "Varsayılan ayarlar (yeni sahneler)",
        "既定の設定（新規シーン）",
        "기본 설정(새 장면)",
        "默认设置（新场景）",
        "預設設定（新場景）",
    ),
    "Images are chosen in the 3D Viewport: Sidebar (N) > RefViews": (
        "Les images se choisissent dans la vue 3D : barre latérale (N) > RefViews",
        "Las imágenes se eligen en la vista 3D: barra lateral (N) > RefViews",
        "Bilder werden im 3D-Viewport gewählt: Seitenleiste (N) > RefViews",
        "Le immagini si scelgono nella vista 3D: barra laterale (N) > RefViews",
        "As imagens são escolhidas na viewport 3D: barra lateral (N) > RefViews",
        "Изображения выбираются в 3D-вьюпорте: боковая панель (N) > RefViews",
        "Зображення вибираються у 3D-в'юпорті: бічна панель (N) > RefViews",
        "Obrazy wybiera się w widoku 3D: panel boczny (N) > RefViews",
        "Görüntüler 3D görünümde seçilir: Kenar çubuğu (N) > RefViews",
        "画像は3Dビューポートで選択します：サイドバー (N) > RefViews",
        "이미지는 3D 뷰포트에서 선택합니다: 사이드바 (N) > RefViews",
        "在 3D 视图中选择图像：侧边栏 (N) > RefViews",
        "在 3D 視圖中選擇影像：側邊欄 (N) > RefViews",
    ),
    "All rights reserved": (
        "Tous droits réservés", "Todos los derechos reservados", "Alle Rechte vorbehalten",
        "Tutti i diritti riservati", "Todos os direitos reservados", "Все права защищены",
        "Усі права захищено", "Wszelkie prawa zastrzeżone", "Tüm hakları saklıdır",
        "無断転載を禁じます", "모든 권리 보유", "保留所有权利", "保留所有權利",
    ),

    # --- Opérateurs ---
    "Choose Reference Image": (
        "Choisir l'image de référence", "Elegir imagen de referencia", "Referenzbild wählen",
        "Scegli immagine di riferimento", "Escolher imagem de referência",
        "Выбрать референсное изображение", "Вибрати референсне зображення",
        "Wybierz obraz odniesienia", "Referans görüntüsü seç",
        "参照画像を選択", "참조 이미지 선택", "选择参考图像", "選擇參考影像",
    ),
    "Choose the reference image for this view (it is copied into the add-on folder)": (
        "Choisir l'image de référence de cette vue (elle est copiée dans le dossier de l'add-on)",
        "Elige la imagen de referencia de esta vista (se copia en la carpeta del complemento)",
        "Referenzbild für diese Ansicht wählen (es wird in den Add-on-Ordner kopiert)",
        "Scegli l'immagine di riferimento di questa vista (viene copiata nella cartella dell'add-on)",
        "Escolhe a imagem de referência desta vista (ela é copiada para a pasta do add-on)",
        "Выбрать референсное изображение для этого вида (оно копируется в папку аддона)",
        "Вибрати референсне зображення для цього виду (воно копіюється в теку додатка)",
        "Wybierz obraz odniesienia dla tego widoku (zostanie skopiowany do folderu dodatku)",
        "Bu görünüm için referans görüntüsü seç (eklenti klasörüne kopyalanır)",
        "このビューの参照画像を選択（アドオンのフォルダーにコピーされます）",
        "이 뷰의 참조 이미지 선택 (애드온 폴더에 복사됩니다)",
        "为此视图选择参考图像（将复制到插件文件夹）",
        "為此檢視選擇參考影像（將複製到附加元件資料夾）",
    ),
    "Choose…": ("Choisir…", "Elegir…", "Wählen…", "Scegli…", "Escolher…", "Выбрать…",
                "Вибрати…", "Wybierz…", "Seç…", "選択…", "선택…", "选择…", "選擇…"),
    "Remove Image": ("Retirer l'image", "Quitar imagen", "Bild entfernen",
                     "Rimuovi immagine", "Remover imagem", "Убрать изображение",
                     "Прибрати зображення", "Usuń obraz", "Görüntüyü kaldır",
                     "画像を削除", "이미지 제거", "移除图像", "移除影像"),
    "Remove the reference image of this view": (
        "Retirer l'image de référence de cette vue",
        "Quita la imagen de referencia de esta vista",
        "Referenzbild dieser Ansicht entfernen",
        "Rimuovi l'immagine di riferimento di questa vista",
        "Remove a imagem de referência desta vista",
        "Убрать референсное изображение этого вида",
        "Прибрати референсне зображення цього виду",
        "Usuń obraz odniesienia tego widoku",
        "Bu görünümün referans görüntüsünü kaldır",
        "このビューの参照画像を削除",
        "이 뷰의 참조 이미지 제거",
        "移除此视图的参考图像",
        "移除此檢視的參考影像",
    ),
    "Show / Hide Reference": (
        "Afficher / masquer la référence", "Mostrar / ocultar referencia",
        "Referenz ein-/ausblenden", "Mostra / nascondi riferimento",
        "Mostrar / ocultar referência", "Показать / скрыть референс",
        "Показати / сховати референс", "Pokaż / ukryj odniesienie",
        "Referansı göster / gizle", "参照の表示/非表示", "참조 표시/숨기기",
        "显示/隐藏参考", "顯示/隱藏參考",
    ),
    "Show or hide this reference image": (
        "Afficher ou masquer cette image de référence",
        "Muestra u oculta esta imagen de referencia",
        "Dieses Referenzbild ein- oder ausblenden",
        "Mostra o nasconde questa immagine di riferimento",
        "Mostra ou oculta esta imagem de referência",
        "Показать или скрыть это референсное изображение",
        "Показати або сховати це референсне зображення",
        "Pokaż lub ukryj ten obraz odniesienia",
        "Bu referans görüntüsünü göster veya gizle",
        "この参照画像を表示/非表示",
        "이 참조 이미지 표시/숨기기",
        "显示或隐藏此参考图像",
        "顯示或隱藏此參考影像",
    ),
    "Select Reference": ("Sélectionner la référence", "Seleccionar referencia",
                         "Referenz auswählen", "Seleziona riferimento",
                         "Selecionar referência", "Выделить референс", "Виділити референс",
                         "Zaznacz odniesienie", "Referansı seç", "参照を選択", "참조 선택",
                         "选择参考", "選取參考"),
    "Select this reference image to move it": (
        "Sélectionner cette image de référence pour la déplacer",
        "Selecciona esta imagen de referencia para moverla",
        "Dieses Referenzbild auswählen, um es zu verschieben",
        "Seleziona questa immagine di riferimento per spostarla",
        "Seleciona esta imagem de referência para movê-la",
        "Выделить это референсное изображение, чтобы переместить его",
        "Виділити це референсне зображення, щоб перемістити його",
        "Zaznacz ten obraz odniesienia, aby go przesunąć",
        "Taşımak için bu referans görüntüsünü seç",
        "移動するためにこの参照画像を選択",
        "이동하려면 이 참조 이미지를 선택",
        "选择此参考图像以移动它",
        "選取此參考影像以移動它",
    ),
    "Refresh": ("Actualiser", "Actualizar", "Aktualisieren", "Aggiorna", "Atualizar",
                "Обновить", "Оновити", "Odśwież", "Yenile", "更新", "새로 고침",
                "刷新", "重新整理"),
    "Reload the images and reapply the settings to all references": (
        "Recharger les images et réappliquer les réglages à toutes les références",
        "Recarga las imágenes y vuelve a aplicar los ajustes a todas las referencias",
        "Bilder neu laden und Einstellungen erneut auf alle Referenzen anwenden",
        "Ricarica le immagini e riapplica le impostazioni a tutti i riferimenti",
        "Recarrega as imagens e reaplica as configurações a todas as referências",
        "Перезагрузить изображения и заново применить настройки ко всем референсам",
        "Перезавантажити зображення й повторно застосувати налаштування до всіх референсів",
        "Wczytaj ponownie obrazy i zastosuj ustawienia do wszystkich odniesień",
        "Görüntüleri yeniden yükle ve ayarları tüm referanslara yeniden uygula",
        "画像を再読み込みし、すべての参照に設定を再適用",
        "이미지를 다시 불러오고 모든 참조에 설정을 다시 적용",
        "重新加载图像并将设置重新应用到所有参考",
        "重新載入影像並將設定重新套用到所有參考",
    ),
    "RefViews Preferences": (
        "Préférences RefViews", "Preferencias de RefViews", "RefViews-Einstellungen",
        "Preferenze RefViews", "Preferências do RefViews", "Настройки RefViews",
        "Налаштування RefViews", "Preferencje RefViews", "RefViews tercihleri",
        "RefViews の設定", "RefViews 환경설정", "RefViews 偏好设置", "RefViews 偏好設定",
    ),
    "Open the add-on preferences (default settings)": (
        "Ouvrir les préférences de l'add-on (réglages par défaut)",
        "Abre las preferencias del complemento (ajustes predeterminados)",
        "Add-on-Einstellungen öffnen (Standardwerte)",
        "Apri le preferenze dell'add-on (impostazioni predefinite)",
        "Abre as preferências do add-on (configurações padrão)",
        "Открыть настройки аддона (значения по умолчанию)",
        "Відкрити налаштування додатка (значення за замовчуванням)",
        "Otwórz preferencje dodatku (ustawienia domyślne)",
        "Eklenti tercihlerini aç (varsayılan ayarlar)",
        "アドオンの設定を開く（既定の設定）",
        "애드온 환경설정 열기 (기본 설정)",
        "打开插件偏好设置（默认设置）",
        "開啟附加元件偏好設定（預設設定）",
    ),
    "Open Images Folder": (
        "Ouvrir le dossier des images", "Abrir carpeta de imágenes", "Bilderordner öffnen",
        "Apri cartella immagini", "Abrir pasta de imagens", "Открыть папку изображений",
        "Відкрити теку зображень", "Otwórz folder obrazów", "Görüntü klasörünü aç",
        "画像フォルダーを開く", "이미지 폴더 열기", "打开图像文件夹", "開啟影像資料夾",
    ),
    "Open the folder containing the image copies": (
        "Ouvrir le dossier contenant les copies des images",
        "Abre la carpeta que contiene las copias de las imágenes",
        "Ordner mit den Bildkopien öffnen",
        "Apri la cartella che contiene le copie delle immagini",
        "Abre a pasta que contém as cópias das imagens",
        "Открыть папку с копиями изображений",
        "Відкрити теку з копіями зображень",
        "Otwórz folder z kopiami obrazów",
        "Görüntü kopyalarını içeren klasörü aç",
        "画像のコピーを含むフォルダーを開く",
        "이미지 사본이 있는 폴더 열기",
        "打开包含图像副本的文件夹",
        "開啟包含影像副本的資料夾",
    ),

    # --- Langue ---
    "Language": ("Langue", "Idioma", "Sprache", "Lingua", "Idioma", "Язык", "Мова",
                 "Język", "Dil", "言語", "언어", "语言", "語言"),
    "Automatic (Blender language)": (
        "Automatique (langue de Blender)", "Automático (idioma de Blender)",
        "Automatisch (Blender-Sprache)", "Automatico (lingua di Blender)",
        "Automático (idioma do Blender)", "Автоматически (язык Blender)",
        "Автоматично (мова Blender)", "Automatycznie (język Blendera)",
        "Otomatik (Blender dili)", "自動（Blender の言語）", "자동 (Blender 언어)",
        "自动（Blender 语言）", "自動（Blender 語言）",
    ),

    # --- Panneau ---
    "Reference Images": ("Images de référence", "Imágenes de referencia", "Referenzbilder",
                         "Immagini di riferimento", "Imagens de referência",
                         "Референсные изображения", "Референсні зображення",
                         "Obrazy odniesienia", "Referans görüntüleri", "参照画像",
                         "참조 이미지", "参考图像", "參考影像"),

    # --- Messages ---
    "File not found": ("Fichier introuvable", "Archivo no encontrado", "Datei nicht gefunden",
                       "File non trovato", "Arquivo não encontrado", "Файл не найден",
                       "Файл не знайдено", "Nie znaleziono pliku", "Dosya bulunamadı",
                       "ファイルが見つかりません", "파일을 찾을 수 없습니다", "未找到文件",
                       "找不到檔案"),
    "Copy failed: {}": ("Copie impossible : {}", "Error al copiar: {}",
                        "Kopieren fehlgeschlagen: {}", "Copia non riuscita: {}",
                        "Falha ao copiar: {}", "Не удалось скопировать: {}",
                        "Не вдалося скопіювати: {}", "Kopiowanie nie powiodło się: {}",
                        "Kopyalama başarısız: {}", "コピーに失敗しました: {}",
                        "복사 실패: {}", "复制失败：{}", "複製失敗：{}"),
    "{} reference(s) refreshed": (
        "{} référence(s) actualisée(s)", "{} referencia(s) actualizada(s)",
        "{} Referenz(en) aktualisiert", "Riferimenti aggiornati: {}",
        "{} referência(s) atualizada(s)", "Обновлено референсов: {}",
        "Оновлено референсів: {}", "Odświeżone odniesienia: {}",
        "{} referans yenilendi", "{} 件の参照を更新しました",
        "참조 {}개를 새로 고쳤습니다", "已刷新 {} 个参考", "已重新整理 {} 個參考",
    ),
    "No image: use “Choose…” for each view": (
        "Aucune image : utilisez « Choisir… » pour chaque vue",
        "Ninguna imagen: usa «Elegir…» en cada vista",
        "Kein Bild: „Wählen…“ für jede Ansicht verwenden",
        "Nessuna immagine: usa «Scegli…» per ogni vista",
        "Nenhuma imagem: use “Escolher…” em cada vista",
        "Нет изображений: используйте «Выбрать…» для каждого вида",
        "Немає зображень: використовуйте «Вибрати…» для кожного виду",
        "Brak obrazu: użyj „Wybierz…” dla każdego widoku",
        "Görüntü yok: her görünüm için “Seç…” kullanın",
        "画像がありません：各ビューで「選択…」を使用してください",
        "이미지 없음: 각 뷰에서 \"선택…\"을 사용하세요",
        "没有图像：请在每个视图中使用“选择…”",
        "沒有影像：請在每個檢視中使用「選擇…」",
    ),
}


for _msgid, _texts in MESSAGES.items():
    if len(_texts) != len(LANGS):
        raise ValueError(f"Traduction incomplète pour : {_msgid!r}")

# Tables de recherche rapide : {langue: {msgid: texte}}
LOOKUP = {lang: {msgid: texts[i] for msgid, texts in MESSAGES.items()}
          for i, lang in enumerate(LANGS)}


def text(lang, msgid):
    """Texte traduit dans une langue précise (anglais si inconnu)."""
    return LOOKUP.get(lang, {}).get(msgid, msgid)


def build(forced="AUTO"):
    """Dictionnaire pour bpy.app.translations.register().
    - "AUTO" : chaque langue de Blender reçoit sa traduction ;
    - langue imposée : toutes les langues de Blender reçoivent celle-ci
      (infobulles comprises)."""
    table = {}

    def put(locale, msgid, txt):
        catalog = table.setdefault(locale, {})
        for ctx in CONTEXTS:
            catalog[(ctx, msgid)] = txt

    if forced in (None, "AUTO"):
        for lang in LANGS:
            for locale in (lang,) + ALIASES.get(lang, ()):
                for msgid, txt in LOOKUP[lang].items():
                    put(locale, msgid, txt)
    else:
        for locale in BLENDER_LOCALES:
            for msgid in MESSAGES:
                put(locale, msgid, text(forced, msgid))
    return table
