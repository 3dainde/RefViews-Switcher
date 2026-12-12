# ---------------------------------------------------------------------------
#  RefViews Switcher
#  Code développé par AuthInteractive - https://authinteractive.com
#  Copyright (C) 2026 AuthInteractive - All rights reserved / Tous droits réservés.
#
#  SPDX-License-Identifier: GPL-3.0-or-later
#
#  Affiche l'image de référence qui correspond à la vue choisie au pavé
#  numérique (Face, Arrière, Droite, Gauche, Dessus, Dessous).
#
#  Langues : anglais (base) + 13 traductions, voir translations.py.
#  La langue suit Blender ou peut être imposée dans les préférences.
#
#  Compatibilité : Blender 4.0 -> 6.0
#    - 4.0 / 4.1 : add-on "legacy" (bl_info ci-dessous)
#    - 4.2 et +  : extension (blender_manifest.toml)
#
#  Principe : chaque vue utilise deux empties qui partagent la même image.
#    - Empty "ortho" (parent) : affiché seulement en vue orthographique
#      alignée sur son axe (Pavé 1, 3, 7...) et vu de face.
#    - Empty "perspective" (enfant) : affiché seulement en perspective,
#      si la case « Perspective » est cochée.
#  Blender gère l'affichage lui-même, vue 3D par vue 3D : aucun timer,
#  aucun raccourci modifié, aucun coût en performance.
# ---------------------------------------------------------------------------

bl_info = {
    "name": "RefViews Switcher",
    "author": "AuthInteractive",
    "version": (1, 5, 0),
    "blender": (4, 0, 0),
    "location": "3D Viewport > Sidebar (N) > RefViews",
    "description": "Shows the reference image matching the numpad view",
    "doc_url": "https://authinteractive.com",
    "category": "3D View",
}

import hashlib
import os
import shutil
from math import pi
from typing import NamedTuple

import bpy
from bpy.app.handlers import persistent
from bpy.props import (
    BoolProperty,
    EnumProperty,
    FloatProperty,
    PointerProperty,
    StringProperty,
)
from bpy.types import AddonPreferences, Operator, Panel, PropertyGroup
from bpy_extras.io_utils import ImportHelper
from mathutils import Euler, Vector

from . import translations

ADDON_ID = __package__ or __name__
COPYRIGHT = "© 2026 AuthInteractive"


# ---------------------------------------------------------------------------
# Langue de l'add-on
# ---------------------------------------------------------------------------

def addon_language():
    prefs = get_prefs()
    return prefs.language if prefs is not None else "AUTO"


def T(msgid):
    """Texte affiché : langue imposée dans les préférences, sinon celle de
    Blender. Tous les textes visibles passent par ici (avec translate=False)
    pour que la langue choisie s'applique même si Blender est dans une autre."""
    lang = addon_language()
    if lang == "AUTO":
        return bpy.app.translations.pgettext_iface(msgid)
    return translations.text(lang, msgid)


def register_translations(*_args):
    """(Ré)enregistre les traductions des infobulles pour la langue choisie."""
    try:
        bpy.app.translations.unregister(ADDON_ID)
    except (ValueError, RuntimeError):
        pass
    bpy.app.translations.register(ADDON_ID, translations.build(addon_language()))
    return None  # utilisé aussi comme timer : ne pas répéter


def _redraw_all():
    wm = getattr(bpy.context, "window_manager", None)
    if wm is None:
        return
    for window in wm.windows:
        for area in window.screen.areas:
            area.tag_redraw()


def _upd_language(self, context):
    register_translations()
    _redraw_all()
COLLECTION_NAME = "RefViews"
IMAGE_GLOB = "*.png;*.jpg;*.jpeg;*.tif;*.tiff;*.bmp;*.tga;*.webp;*.exr;*.hdr"


# ---------------------------------------------------------------------------
# Vues (calculées une seule fois au chargement)
# ---------------------------------------------------------------------------

class View(NamedTuple):
    key: str
    label: str
    shortcut: str
    rotation: Euler    # identique à la rotation de la vue Blender correspondante
    backward: Vector   # direction "derrière l'image", vue depuis sa vue


def _make_view(key, label, shortcut, rot):
    euler = Euler(rot, "XYZ")
    backward = euler.to_matrix() @ Vector((0.0, 0.0, -1.0))
    return View(key, label, shortcut, euler.freeze(), backward.freeze())


VIEWS = (
    _make_view("FRONT", "Front", "1", (pi / 2, 0.0, 0.0)),
    _make_view("BACK", "Back", "Ctrl 1", (pi / 2, 0.0, pi)),
    _make_view("RIGHT", "Right", "3", (pi / 2, 0.0, pi / 2)),
    _make_view("LEFT", "Left", "Ctrl 3", (pi / 2, 0.0, -pi / 2)),
    _make_view("TOP", "Top", "7", (0.0, 0.0, 0.0)),
    _make_view("BOTTOM", "Bottom", "Ctrl 7", (pi, 0.0, 0.0)),
)
VIEW_BY_KEY = {v.key: v for v in VIEWS}
VIEW_ENUM = tuple((v.key, v.label, "") for v in VIEWS)

DEPTH_ITEMS = (
    ("BACK", "Behind", "Image is always drawn behind the model"),
    ("DEFAULT", "Default", "Image is blended into the scene according to its position"),
    ("FRONT", "In Front", "Image is drawn over the model"),
)


# ---------------------------------------------------------------------------
# Utilitaires
# ---------------------------------------------------------------------------

def get_prefs(context=None):
    addon = (context or bpy.context).preferences.addons.get(ADDON_ID)
    return addon.preferences if addon else None


def safe_set(obj, attr, value):
    """Écrit une propriété en ignorant les erreurs : protège contre un
    renommage d'API dans une future version de Blender."""
    try:
        setattr(obj, attr, value)
    except (AttributeError, TypeError, ValueError):
        pass


_storage_cache = None


def storage_dir():
    """Dossier où sont copiées les images choisies."""
    global _storage_cache
    if _storage_cache and os.path.isdir(_storage_cache):
        return _storage_cache
    path = None
    extension_path_user = getattr(bpy.utils, "extension_path_user", None)  # 4.2+
    if extension_path_user is not None:
        try:
            path = extension_path_user(ADDON_ID, path="references", create=True)
        except Exception:
            path = None
    if not path:  # Blender 4.0 / 4.1 ou installation "legacy"
        path = bpy.utils.user_resource(
            "CONFIG", path=os.path.join("refviews_switcher", "references"), create=True
        )
    os.makedirs(path, exist_ok=True)
    _storage_cache = path
    return path


def copy_to_storage(src):
    """Copie l'image dans le dossier de l'add-on. Le nom contient une
    empreinte du contenu : pas de doublon, pas d'écrasement entre homonymes."""
    folder = storage_dir()
    if os.path.dirname(os.path.abspath(src)) == os.path.abspath(folder):
        return src
    digest = hashlib.md5()
    with open(src, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    stem, ext = os.path.splitext(os.path.basename(src))
    dst = os.path.join(folder, f"{stem}_{digest.hexdigest()[:8]}{ext.lower()}")
    if not os.path.isfile(dst):
        shutil.copy2(src, dst)
    return dst


def pack_image(img):
    if not img.packed_file:
        try:
            img.pack()
        except RuntimeError:
            pass


def load_image(filepath, display_name, pack):
    img = bpy.data.images.load(filepath, check_existing=True)
    if img.users == 0:
        img.name = display_name
    if pack:
        pack_image(img)
    return img


def release_image(img):
    """Supprime une image qui n'est plus utilisée (garde le .blend propre)."""
    if img is not None and img.users == 0:
        bpy.data.images.remove(img)


# ---------------------------------------------------------------------------
# Accès aux empties de référence
# ---------------------------------------------------------------------------

def _ortho_attr(key):
    return "obj_" + key.lower()


def _persp_attr(key):
    return "persp_" + key.lower()


def _in_scene(scene, obj):
    # None si l'objet a été supprimé ou retiré de la scène à la main.
    if obj is not None and scene.objects.get(obj.name) is None:
        return None
    return obj


def get_ortho(scene, key):
    return _in_scene(scene, getattr(scene.refviews, _ortho_attr(key)))


def get_persp(scene, key):
    return _in_scene(scene, getattr(scene.refviews, _persp_attr(key)))


def iter_pairs(scene):
    """(vue, empty ortho, empty perspective ou None) pour chaque vue remplie."""
    for view in VIEWS:
        ortho = get_ortho(scene, view.key)
        if ortho is not None:
            yield view, ortho, get_persp(scene, view.key)


def iter_objects(scene):
    """Tous les empties de référence de la scène."""
    for _view, ortho, persp in iter_pairs(scene):
        yield ortho
        if persp is not None:
            yield persp


def ensure_collection(scene):
    coll = bpy.data.collections.get(COLLECTION_NAME)
    if coll is None:
        coll = bpy.data.collections.new(COLLECTION_NAME)
    if scene.collection.children.get(coll.name) is None:
        scene.collection.children.link(coll)
    return coll


def ensure_ortho(scene, view):
    ortho = get_ortho(scene, view.key)
    if ortho is None:
        ortho = bpy.data.objects.new("Ref_" + view.label, None)
        ensure_collection(scene).objects.link(ortho)
        setattr(scene.refviews, _ortho_attr(view.key), ortho)
    ortho.empty_display_type = "IMAGE"
    return ortho


def ensure_persp(scene, view, ortho):
    """Crée au besoin l'empty perspective, enfant de l'empty ortho."""
    persp = get_persp(scene, view.key)
    if persp is None:
        persp = bpy.data.objects.new(ortho.name + "_Persp", None)
        colls = ortho.users_collection
        (colls[0] if colls else ensure_collection(scene)).objects.link(persp)
        setattr(scene.refviews, _persp_attr(view.key), persp)
    if persp.parent is not ortho:
        persp.parent = ortho
        persp.matrix_parent_inverse.identity()
    persp.empty_display_type = "IMAGE"
    if persp.data is not ortho.data:
        persp.data = ortho.data
    return persp


def remove_view(scene, key):
    """Supprime les deux empties d'une vue et libère l'image."""
    ortho = get_ortho(scene, key)
    persp = get_persp(scene, key)
    img = ortho.data if ortho is not None else None
    for obj in (persp, ortho):
        if obj is not None:
            bpy.data.objects.remove(obj, do_unlink=True)
    setattr(scene.refviews, _ortho_attr(key), None)
    setattr(scene.refviews, _persp_attr(key), None)
    release_image(img)


# ---------------------------------------------------------------------------
# Affichage
# ---------------------------------------------------------------------------

def set_alpha(obj, alpha):
    safe_set(obj, "use_empty_image_alpha", True)
    r, g, b, _a = obj.color
    obj.color = (r, g, b, alpha)


def set_projection(obj, persp, show_in_perspective):
    if persp:
        # Toutes les images, vues de face, en perspective (si la case est cochée).
        safe_set(obj, "show_empty_image_only_axis_aligned", False)
        safe_set(obj, "show_empty_image_orthographic", False)
        safe_set(obj, "show_empty_image_perspective", show_in_perspective)
    else:
        # Seulement en ortho alignée sur l'axe de l'image : Pavé 1 n'affiche
        # que « Face », Ctrl + Pavé 1 que « Arrière », etc.
        safe_set(obj, "show_empty_image_only_axis_aligned", True)
        safe_set(obj, "show_empty_image_orthographic", True)
        safe_set(obj, "show_empty_image_perspective", False)


def style(obj, s, persp):
    """Réglages communs aux deux empties (sans toucher à la position)."""
    obj.empty_display_size = s.size
    set_alpha(obj, s.alpha)
    safe_set(obj, "empty_image_side", "FRONT")
    safe_set(obj, "empty_image_depth", s.depth)
    set_projection(obj, persp, s.show_in_perspective)


def apply_view(scene, view, ortho):
    """Place l'image et applique tous les réglages à ses deux empties."""
    s = scene.refviews
    ortho.rotation_mode = "XYZ"
    ortho.rotation_euler = view.rotation
    ortho.location = view.backward * s.distance
    ortho.hide_select = s.locked
    style(ortho, s, persp=False)

    persp = ensure_persp(scene, view, ortho)
    persp.location = (0.0, 0.0, 0.0)
    persp.rotation_mode = "XYZ"
    persp.rotation_euler = (0.0, 0.0, 0.0)
    persp.scale = (1.0, 1.0, 1.0)
    persp.hide_select = True  # on déplace toujours l'empty parent
    persp.hide_viewport = ortho.hide_viewport
    style(persp, s, persp=True)


def init_scene(scene, prefs):
    """Reprend les réglages par défaut des préférences (une fois par scène)."""
    s = scene.refviews
    if s.initialized or prefs is None:
        return
    s.alpha = prefs.default_alpha
    s.size = prefs.default_size
    s.show_in_perspective = prefs.default_perspective
    s.depth = prefs.default_depth
    s.initialized = True


def repair_scene(scene):
    """Met à niveau une scène faite avec une version précédente, sans
    déplacer les images : crée les empties perspective manquants et
    réapplique les règles d'affichage."""
    s = scene.refviews
    for view, ortho, _persp in iter_pairs(scene):
        persp = ensure_persp(scene, view, ortho)
        set_projection(ortho, False, s.show_in_perspective)
        set_projection(persp, True, s.show_in_perspective)
        persp.hide_select = True
        persp.hide_viewport = ortho.hide_viewport


# ---------------------------------------------------------------------------
# Mises à jour des réglages : chacune ne touche que ce qui a changé
# ---------------------------------------------------------------------------

def _upd_enabled(self, context):
    for obj in iter_objects(context.scene):
        obj.hide_viewport = not self.enabled


def _upd_alpha(self, context):
    for obj in iter_objects(context.scene):
        set_alpha(obj, self.alpha)


def _upd_size(self, context):
    for obj in iter_objects(context.scene):
        obj.empty_display_size = self.size


def _upd_distance(self, context):
    for view, ortho, _persp in iter_pairs(context.scene):
        ortho.location = view.backward * self.distance


def _upd_perspective(self, context):
    for _view, _ortho, persp in iter_pairs(context.scene):
        if persp is not None:
            safe_set(persp, "show_empty_image_perspective", self.show_in_perspective)


def _upd_depth(self, context):
    for obj in iter_objects(context.scene):
        safe_set(obj, "empty_image_depth", self.depth)


def _upd_locked(self, context):
    for _view, ortho, _persp in iter_pairs(context.scene):
        ortho.hide_select = self.locked


# ---------------------------------------------------------------------------
# Réglages de scène
# ---------------------------------------------------------------------------

class REFVIEWS_Settings(PropertyGroup):
    initialized: BoolProperty(default=False, options={"HIDDEN"})

    enabled: BoolProperty(
        name="References Enabled",
        description="Show or hide all reference images",
        default=True, update=_upd_enabled,
    )
    alpha: FloatProperty(
        name="Opacity", description="Opacity of all reference images",
        default=0.5, min=0.0, max=1.0, subtype="FACTOR", update=_upd_alpha,
    )
    size: FloatProperty(
        name="Size", description="Width of the reference images",
        default=5.0, min=0.001, soft_max=100.0, unit="LENGTH", update=_upd_size,
    )
    distance: FloatProperty(
        name="Distance", description="Distance of the images behind the scene origin",
        default=0.0, min=0.0, soft_max=50.0, unit="LENGTH", update=_upd_distance,
    )
    show_in_perspective: BoolProperty(
        name="Perspective",
        description="Also show the reference images in perspective views",
        default=True, update=_upd_perspective,
    )
    depth: EnumProperty(
        name="Depth", items=DEPTH_ITEMS, default="BACK", update=_upd_depth,
    )
    locked: BoolProperty(
        name="Lock",
        description="Prevent selecting the images by mistake in the 3D Viewport",
        default=True, update=_upd_locked,
    )

    obj_front: PointerProperty(type=bpy.types.Object)
    obj_back: PointerProperty(type=bpy.types.Object)
    obj_right: PointerProperty(type=bpy.types.Object)
    obj_left: PointerProperty(type=bpy.types.Object)
    obj_top: PointerProperty(type=bpy.types.Object)
    obj_bottom: PointerProperty(type=bpy.types.Object)

    persp_front: PointerProperty(type=bpy.types.Object)
    persp_back: PointerProperty(type=bpy.types.Object)
    persp_right: PointerProperty(type=bpy.types.Object)
    persp_left: PointerProperty(type=bpy.types.Object)
    persp_top: PointerProperty(type=bpy.types.Object)
    persp_bottom: PointerProperty(type=bpy.types.Object)


# ---------------------------------------------------------------------------
# Préférences de l'add-on (réglages par défaut)
# ---------------------------------------------------------------------------

class REFVIEWS_Preferences(AddonPreferences):
    bl_idname = ADDON_ID

    language: EnumProperty(
        name="Language",
        items=tuple((code, name, "") for code, name in translations.LANGUAGE_ITEMS),
        default="AUTO", update=_upd_language,
    )

    default_alpha: FloatProperty(
        name="Base Opacity",
        description="Opacity applied to the images of a new scene",
        default=0.5, min=0.0, max=1.0, subtype="FACTOR",
    )
    default_size: FloatProperty(
        name="Base Size", default=5.0, min=0.001, soft_max=100.0, unit="LENGTH",
    )
    default_perspective: BoolProperty(name="Show in Perspective", default=True)
    default_depth: EnumProperty(name="Depth", items=DEPTH_ITEMS, default="BACK")
    pack_images: BoolProperty(
        name="Pack into .blend",
        description="Embed the images in the .blend file to share it without losing them",
        default=False,
    )

    def draw(self, context):
        layout = self.layout

        row = layout.row()
        row.label(text=T("Language"), icon="WORLD", translate=False)
        row.prop(self, "language", text="", translate=False)

        box = layout.box()
        box.label(text=T("Default Settings (New Scenes)"), icon="PREFERENCES", translate=False)
        col = box.column()
        col.prop(self, "default_alpha", text=T("Base Opacity"), translate=False)
        col.prop(self, "default_size", text=T("Base Size"), translate=False)
        draw_depth(col, self, "default_depth")
        col.prop(self, "default_perspective", text=T("Show in Perspective"), translate=False)
        col.prop(self, "pack_images", text=T("Pack into .blend"), translate=False)
        box.operator(REFVIEWS_OT_open_storage.bl_idname, text=T("Open Images Folder"),
                     translate=False, icon="FILE_FOLDER")
        layout.label(text=T("Images are chosen in the 3D Viewport: Sidebar (N) > RefViews"),
                     icon="INFO", translate=False)
        layout.label(text=f"RefViews Switcher - {COPYRIGHT} - {T('All rights reserved')}",
                     translate=False)


# ---------------------------------------------------------------------------
# Opérateurs
# ---------------------------------------------------------------------------

class _ViewOperator:
    """Base des opérateurs qui agissent sur une vue."""
    bl_options = {"REGISTER", "UNDO", "INTERNAL"}
    view: EnumProperty(items=VIEW_ENUM, options={"HIDDEN"})


class REFVIEWS_OT_pick_image(_ViewOperator, Operator, ImportHelper):
    bl_idname = "refviews.pick_image"
    bl_label = "Choose Reference Image"
    bl_description = "Choose the reference image for this view (it is copied into the add-on folder)"

    filter_glob: StringProperty(default=IMAGE_GLOB, options={"HIDDEN"})

    def execute(self, context):
        if not os.path.isfile(self.filepath):
            self.report({"ERROR"}, T("File not found"))
            return {"CANCELLED"}

        scene = context.scene
        prefs = get_prefs(context)
        view = VIEW_BY_KEY[self.view]
        init_scene(scene, prefs)

        try:
            path = copy_to_storage(self.filepath)
        except OSError as exc:
            self.report({"ERROR"}, T("Copy failed: {}").format(exc))
            return {"CANCELLED"}
        img = load_image(path, os.path.basename(self.filepath),
                         bool(prefs and prefs.pack_images))

        ortho = ensure_ortho(scene, view)
        old = ortho.data if ortho.data is not img else None
        ortho.data = img
        ortho.hide_viewport = not scene.refviews.enabled
        apply_view(scene, view, ortho)  # synchronise aussi l'empty perspective
        release_image(old)

        self.report({"INFO"}, f"{T(view.label)}: {img.name}")
        return {"FINISHED"}


class REFVIEWS_OT_clear_image(_ViewOperator, Operator):
    bl_idname = "refviews.clear_image"
    bl_label = "Remove Image"
    bl_description = "Remove the reference image of this view"

    def execute(self, context):
        if get_ortho(context.scene, self.view) is None:
            return {"CANCELLED"}
        remove_view(context.scene, self.view)
        return {"FINISHED"}


class REFVIEWS_OT_toggle_view(_ViewOperator, Operator):
    bl_idname = "refviews.toggle_view"
    bl_label = "Show / Hide Reference"
    bl_description = "Show or hide this reference image"

    def execute(self, context):
        scene = context.scene
        ortho = get_ortho(scene, self.view)
        if ortho is None:
            return {"CANCELLED"}
        hide = not ortho.hide_viewport
        ortho.hide_viewport = hide
        persp = get_persp(scene, self.view)
        if persp is not None:
            persp.hide_viewport = hide
        return {"FINISHED"}


class REFVIEWS_OT_select(_ViewOperator, Operator):
    bl_idname = "refviews.select"
    bl_label = "Select Reference"
    bl_description = "Select this reference image to move it"

    def execute(self, context):
        scene = context.scene
        ortho = get_ortho(scene, self.view)
        if ortho is None:
            return {"CANCELLED"}
        scene.refviews.locked = False
        if context.mode != "OBJECT" and context.active_object is not None:
            bpy.ops.object.mode_set(mode="OBJECT")
        for obj in context.selected_objects:
            obj.select_set(False)
        ortho.hide_viewport = False
        persp = get_persp(scene, self.view)
        if persp is not None:
            persp.hide_viewport = False
        ortho.select_set(True)
        context.view_layer.objects.active = ortho
        return {"FINISHED"}


class REFVIEWS_OT_refresh(Operator):
    bl_idname = "refviews.refresh"
    bl_label = "Refresh"
    bl_description = "Reload the images and reapply the settings to all references"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        scene = context.scene
        prefs = get_prefs(context)
        init_scene(scene, prefs)
        count = 0
        for view, ortho, _persp in iter_pairs(scene):
            img = ortho.data
            if img is not None:
                if not img.packed_file:
                    try:
                        img.reload()
                    except RuntimeError:
                        pass
                if prefs and prefs.pack_images:
                    pack_image(img)
            apply_view(scene, view, ortho)
            count += 1
        if count:
            self.report({"INFO"}, T("{} reference(s) refreshed").format(count))
        else:
            self.report({"WARNING"}, T("No image: use “Choose…” for each view"))
        return {"FINISHED"}


class REFVIEWS_OT_open_prefs(Operator):
    bl_idname = "refviews.open_prefs"
    bl_label = "RefViews Preferences"
    bl_description = "Open the add-on preferences (default settings)"

    def execute(self, context):
        bpy.ops.screen.userpref_show("INVOKE_DEFAULT")
        context.preferences.active_section = "ADDONS"
        try:
            bpy.ops.preferences.addon_show(module=ADDON_ID)
        except (RuntimeError, AttributeError):
            pass
        return {"FINISHED"}


class REFVIEWS_OT_open_storage(Operator):
    bl_idname = "refviews.open_storage"
    bl_label = "Open Images Folder"
    bl_description = "Open the folder containing the image copies"

    def execute(self, context):
        bpy.ops.wm.path_open(filepath=storage_dir())
        return {"FINISHED"}


# ---------------------------------------------------------------------------
# Panneau Vue 3D (barre latérale N)
# ---------------------------------------------------------------------------

def draw_depth(layout, data, prop):
    """Choix de profondeur en trois boutons (textes dans la langue de l'add-on)."""
    row = layout.row(align=True)
    for key, msgid, _desc in DEPTH_ITEMS:
        row.prop_enum(data, prop, key, text=T(msgid), translate=False)


class REFVIEWS_PT_main(Panel):
    bl_label = ""  # le titre est dessiné dans draw_header (langue de l'add-on)
    bl_idname = "REFVIEWS_PT_main"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "RefViews"

    def draw_header(self, context):
        self.layout.prop(context.scene.refviews, "enabled",
                         text=T("Reference Images"), translate=False)

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        s = scene.refviews

        # Une ligne par vue : œil, nom, choix de l'image, sélection, retrait.
        box = layout.box()
        for view in VIEWS:
            ortho = get_ortho(scene, view.key)
            img = ortho.data if ortho is not None else None
            row = box.row(align=True)
            if ortho is not None:
                row.operator(REFVIEWS_OT_toggle_view.bl_idname, text="", emboss=False,
                             icon="HIDE_ON" if ortho.hide_viewport else "HIDE_OFF"
                             ).view = view.key
            else:
                row.label(text="", icon="BLANK1")

            split = row.split(factor=0.42, align=True)
            split.label(text=f"{T(view.label)}  ({view.shortcut})", translate=False)
            sub = split.row(align=True)
            sub.operator(REFVIEWS_OT_pick_image.bl_idname,
                         text=img.name if img else T("Choose…"), translate=False,
                         icon="FILE_IMAGE" if img else "FILEBROWSER").view = view.key
            if ortho is not None:
                sub.operator(REFVIEWS_OT_select.bl_idname, text="",
                             icon="RESTRICT_SELECT_OFF").view = view.key
                sub.operator(REFVIEWS_OT_clear_image.bl_idname, text="",
                             icon="X").view = view.key

        # Réglages communs à toutes les images.
        col = layout.column()
        col.active = s.enabled
        col.prop(s, "alpha", text=T("Opacity"), translate=False, slider=True)
        col.prop(s, "size", text=T("Size"), translate=False)
        col.prop(s, "distance", text=T("Distance"), translate=False)
        row = col.row(align=True)
        row.prop(s, "show_in_perspective", text=T("Perspective"), translate=False,
                 toggle=True, icon="VIEW_PERSPECTIVE")
        row.prop(s, "locked", toggle=True, text="",
                 icon="LOCKED" if s.locked else "UNLOCKED")
        draw_depth(col, s, "depth")

        row = layout.row(align=True)
        row.operator(REFVIEWS_OT_refresh.bl_idname, text=T("Refresh"), translate=False,
                     icon="FILE_REFRESH")
        row.operator(REFVIEWS_OT_open_prefs.bl_idname, text="", icon="PREFERENCES")


# ---------------------------------------------------------------------------
# Ouverture d'un .blend : mise à niveau des scènes des versions précédentes
# ---------------------------------------------------------------------------

@persistent
def _on_load_post(*_args):
    for scene in bpy.data.scenes:
        if getattr(scene, "refviews", None) is not None:
            repair_scene(scene)


# ---------------------------------------------------------------------------
# Enregistrement
# ---------------------------------------------------------------------------

CLASSES = (
    REFVIEWS_Settings,
    REFVIEWS_Preferences,
    REFVIEWS_OT_pick_image,
    REFVIEWS_OT_clear_image,
    REFVIEWS_OT_toggle_view,
    REFVIEWS_OT_select,
    REFVIEWS_OT_refresh,
    REFVIEWS_OT_open_prefs,
    REFVIEWS_OT_open_storage,
    REFVIEWS_PT_main,
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)
    register_translations()
    # Les préférences ne sont lisibles qu'une fois l'add-on activé :
    # on réapplique la langue choisie juste après.
    bpy.app.timers.register(register_translations, first_interval=0.1)
    bpy.types.Scene.refviews = PointerProperty(type=REFVIEWS_Settings)
    if _on_load_post not in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.append(_on_load_post)


def unregister():
    global _storage_cache
    _storage_cache = None
    if _on_load_post in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load_post)
    if hasattr(bpy.types.Scene, "refviews"):
        del bpy.types.Scene.refviews
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
    if bpy.app.timers.is_registered(register_translations):
        bpy.app.timers.unregister(register_translations)
    try:
        bpy.app.translations.unregister(ADDON_ID)
    except (ValueError, RuntimeError):
        pass


if __name__ == "__main__":
    register()
