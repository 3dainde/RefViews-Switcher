<h1 align="center">RefViews Switcher</h1>

<p align="center">
  Reference images that follow your numpad views in Blender.
</p>

<p align="center">
  <a href="https://www.blender.org/"><img src="https://img.shields.io/badge/Blender-4.2%2B-orange.svg?logo=blender&logoColor=white" alt="Blender 4.2+"></a>
  <img src="https://img.shields.io/badge/version-1.5.0-blue.svg" alt="Version 1.5.0">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0--or--later-green.svg" alt="License GPL-3.0-or-later"></a>
  <a href="https://extensions.blender.org/approval-queue/refviews-switcher/"><img src="https://img.shields.io/badge/Blender%20Extensions-pending%20approval-lightgrey.svg" alt="Blender Extensions: pending approval"></a>
  <a href="https://ko-fi.com/authinteractive"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B.svg?logo=ko-fi&logoColor=white" alt="Support on Ko-fi"></a>
</p>

<p align="center">
  <img src="docs/images/scene.png" alt="RefViews Switcher in the Blender 3D Viewport" width="100%">
</p>

## Overview

RefViews Switcher shows the right reference image for the view you are in.
Set a Front, Back, Right, Left, Top and Bottom image once. In orthographic view, only the
image matching the current numpad view is displayed. Orbit freely and the references are hidden.

No more hiding and unhiding reference planes by hand while modeling.

| Key        | View   |   | Key          | View   |
| :--------- | :----- | - | :----------- | :----- |
| `Numpad 1` | Front  |   | `Ctrl` + `1` | Back   |
| `Numpad 3` | Right  |   | `Ctrl` + `3` | Left   |
| `Numpad 7` | Top    |   | `Ctrl` + `7` | Bottom |

## Features

<img src="docs/images/scene_closeup.png" alt="Reference images around a model" align="right" width="420">

- **Automatic switching** in orthographic views, per viewport (Quad View included)
- **Perspective toggle** to also show the references in perspective views
- **One opacity slider** for all reference images
- Size, distance from the origin and depth (Behind / Default / In Front)
- Show, hide, select or remove each view from the sidebar
- **Lock** option to avoid selecting references by mistake
- Chosen images are **copied** into the add-on folder: originals can be moved or deleted
- Optional **packing into the .blend** to share files with their references
- **14 languages**, following Blender or set in the add-on preferences
- Uses Blender's native display options: no timers, no modal operators, no keymap changes

<br clear="right">

## Installation

**From Blender Extensions** (recommended, once approved)
The add-on is currently [pending approval](https://extensions.blender.org/approval-queue/refviews-switcher/)
on extensions.blender.org.

**Manual install**

| Blender      | File                                                                                          |
| :----------- | :-------------------------------------------------------------------------------------------- |
| 4.2 and later | [`RefViews_Switcher-1.5.0-Blender4.2plus.zip`](releases/RefViews_Switcher-1.5.0-Blender4.2plus.zip) |
| 4.0 / 4.1    | [`RefViews_Switcher-1.5.0-Blender4.0-4.1.zip`](releases/RefViews_Switcher-1.5.0-Blender4.0-4.1.zip) |

1. Download the zip for your Blender version (do not unzip it).
2. In Blender: **Edit > Preferences > Add-ons**, open the menu at the top right and choose **Install from Disk…**, then select the zip.
3. Enable **RefViews Switcher**.

<p align="center">
  <img src="docs/images/preferences.png" alt="RefViews Switcher add-on preferences" width="640">
</p>

## Usage

<img src="docs/images/panel.png" alt="RefViews sidebar panel" align="right" width="240">

1. Open the sidebar in the 3D Viewport (`N`) and go to the **RefViews** tab.
2. Click **Choose…** next to each view and pick an image.
3. Press `Numpad 1`, `3`, `7` (or with `Ctrl`) to switch views. The matching reference shows up.
4. Adjust opacity, size, distance and depth for all images at once.

Default values for new scenes, the language and the packing option are in
**Edit > Preferences > Add-ons > RefViews Switcher**.

<br clear="right">

## Languages

English, Français, Español, Deutsch, Italiano, Português (Brasil), Русский, Українська, Polski,
Türkçe, 日本語, 한국어, 简体中文, 繁體中文.

## Repository structure

```
refviews_switcher/
├── __init__.py             # add-on code
├── translations.py         # UI translations
└── blender_manifest.toml   # extension manifest (Blender 4.2+)
releases/                   # installable zips
docs/images/                # screenshots
```

## Links

- Author page on Blender Extensions: <https://extensions.blender.org/author/102148/>
- Add-on page (pending approval): <https://extensions.blender.org/approval-queue/refviews-switcher/>
- Website: <https://authinteractive.com>

## Support the project

RefViews Switcher is free. If it saves you time, you can support its development on Ko-fi.

<a href="https://ko-fi.com/authinteractive"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support me on Ko-fi"></a>

## License

Copyright © 2026 AuthInteractive. All rights reserved.

Distributed under the [GNU General Public License v3.0 or later](LICENSE), as required for
Blender add-ons.
