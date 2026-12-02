# coot-custom-config

[English](#coot-custom-config) | [中文说明](#中文说明)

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
| `Q` | Backup (`.bak`) and overwrite active model |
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
- **Ramachandran Plot** (one-click for active/first model)
- **Rotamer Analysis** (one-click for active/first model)
- **Density Fit** (one-click for active/first model)

---

## 中文说明

面向 Coot (0.9.x) 的自定义 Python 配置文件，包含高频左手快捷键、一键打开的验证工具栏按钮以及常用建模/精修辅助函数。

### 安装方法

将 `coot_z_shortcuts.py` 复制到 Coot 偏好设置目录：

```bash
cp coot_z_shortcuts.py ~/.coot-preferences/
```

重启 Coot 即可生效。

> **为什么文件名以 `coot_z_` 开头？**  
> Coot 会按字母顺序加载 `~/.coot-preferences/` 中的 `.py` 文件。将文件命名为 `coot_z_shortcuts.py` 可以确保它在 Coot 自动生成的 `coot_preferences.py` **之后**加载，从而防止在界面点击 Save Preferences 时覆盖自定义配置。

### 快捷键列表

#### 文件与视图
| 按键 | 功能 |
| :--- | :--- |
| `Q` | 备份原文件（`.bak`）并覆盖保存当前模型 |
| `g` | 跳转到未解释密度团（Go to Blob） |
| `e` | 开关残基环境氢键显示（Show Residue Environment） |
| `v` | 打开当前模型的序列视图（Sequence View） |

#### 精修（Refinement）
| 按键 | 功能 |
| :--- | :--- |
| `r` | 精修当前激活残基 |
| `R` | 区域精修（依次点击起止原子） |
| `s` | 球形精修（4.5 Å 范围） |
| `t` | 连续 7 残基精修（Tandem Refinement） |

#### 建模与编辑
| 按键 | 功能 |
| :--- | :--- |
| `a` | 自动拟合侧链构象（Autofit Rotamer） |
| `q` | 翻转肽键（Flip Peptide） |
| `C` | 弹出 20 种氨基酸选择框，突变后自动精修（Simple Mutate + Refine） |
| `P` | 在指针处放置原子（Place atom at pointer） |
| `y` | 延伸末端残基（Add terminal residue） |
| `k` | 补全残基缺失侧链（Fill Partial） |
| `K` | 删除侧链（Delete Sidechain） |

### 工具栏按钮

- **Measure distance**（距离测量）
- **Ramachandran Plot**（一键打开拉氏图）
- **Rotamer Analysis**（一键打开侧链构象分析图）
- **Density Fit**（一键打开密度拟合分析图）
