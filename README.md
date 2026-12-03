# coot-custom-config

English | [简体中文](README.zh-CN.md)

Custom Coot (0.9.x) Python configuration featuring ergonomic left-hand keybindings, one-click validation toolbar buttons, and model-building helpers.

## Installation

Copy `coot_z_shortcuts.py` into your Coot preferences directory:

```bash
cp coot_z_shortcuts.py ~/.coot-preferences/
```

Restart Coot for changes to take effect.

> **Why the `coot_z_` prefix?**  
> Coot loads `.py` files in `~/.coot-preferences/` alphabetically. Naming the script `coot_z_shortcuts.py` ensures it loads **after** Coot's auto-generated `coot_preferences.py`, so your custom settings won't be overwritten when saving GUI preferences.

## Keybindings

### File & View
| Key | Action |
| :--- | :--- |
| `Q` | Save active model to a new sequentially numbered file (`_001`, `_002`, ...) |
| `g` | Go to blob |
| `e` | Toggle Show Residue Environment (H-bonds) |
| `v` | Open Sequence View for active model |

### Refinement
| Key | Action |
| :--- | :--- |
| `r` | Refine active residue |
| `R` | Refine zone (click start & end atoms) |
| `s` | Sphere refinement (4.5 Å) |
| `t` | Tandem refinement (7-residue range) |

### Building, Rotamer & Editing
| Key | Action |
| :--- | :--- |
| `a` | Autofit rotamer |
| `q` | Flip peptide |
| `C` | Simple Mutate + Refine (20-AA selector popup) |
| `P` | Place atom at pointer |
| `y` | Add terminal residue |
| `k` | Fill partial residue |
| `K` | Delete sidechain |

## Toolbar Buttons

- **Measure distance**
- **Merge Molecules** (open Merge Molecules dialog)
- **Delete Hydrogens** (delete all hydrogen atoms from active/first model)
- **Ramachandran Plot** (one-click for active/first model)
- **Rotamer Analysis** (one-click for active/first model)
- **Density Fit** (one-click for active/first model)
