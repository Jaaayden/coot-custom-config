# -*- coding: utf-8 -*-
# ##############################################################################
#  1. BASIC SETTINGS (基础配置)
# ##############################################################################

# === [1.1] Model & Refinement ===
set_auto_fit_best_rotamer_clash_flag(1)          # Consider clashes when autofitting rotamers
set_rotamer_search_mode(ROTAMERSEARCHLOWRES)     # Use "Backrub" rotamers as default (best at low res)
allow_duplicate_sequence_numbers()               # Allow duplicate sequence numbers (some PDBs require this)
set_nomenclature_errors_on_read("auto-correct")  # Auto-fix nomenclature errors on read without prompting
set_add_terminal_residue_n_phi_psi_trials(1000)  # Increase trials for add terminal residue
set_add_terminal_residue_do_post_refine(1)       # Post-refine when adding terminal residue (better for low res)
set_terminal_residue_do_rigid_body_refine(0)     # Disable rigid body fit when adding terminal residue
set_mutate_auto_fit_do_post_refine(1)            # Real-space refine after Mutate & Auto-Fit

# === [1.2] Map & Scrolling ===
set_map_sampling_rate(3.0)                       # Use finer map sampling
set_map_radius(25)                               # Default map radius
set_map_radius_em(25)                            # Default EM map radius
set_smooth_scroll_flag(1)                        # Enable smooth scrolling
set_smooth_scroll_steps(3)                       # Short/snappy recentering animation
set_smooth_scroll_limit(10.0)
set_active_map_drag_flag(1)                      # Update map after dragging (faster with large map radius)

# === [1.3] Symmetry & Environment Distances ===
set_symmetry_colour(255, 35, 0)                  # Make symmetry copies a brighter color
set_symmetry_size(30)                            # Set symmetry radius to 30 A
set_show_environment_distances(0)                # Default to not showing environment distances
set_show_environment_distances_bumps(0)          # Hide bumps by default
set_show_environment_distances_h_bonds(1)        # Only show H-bonds when environment distances are enabled
set_environment_distances_distance_limits(2.1, 3.2)

# === [1.4] Bonds ===
set_default_bond_thickness(3)
try:
    set_use_variable_bond_thickness(1)           # Use variable width bonds
    set_default_bond_thickness(7)
except Exception:
    print("Your coot is a bit old... consider upgrading...")


# ##############################################################################
#  2. MODULES (功能模块)
# ##############################################################################

# add_module_cryo_em_gui()
add_module_refine()
# add_module_restraints()
add_module_carbohydrate_gui()


# ##############################################################################
#  3. TOOLBAR BUTTONS (工具栏按钮)
# ##############################################################################

coot_toolbar_button("Measure distance", "do_distance_define()", icon_name="geom.svg")
coot_toolbar_button("Merge Molecules", lambda: _tkb_open_merge_molecules(),
                    icon_name="merge-molecules.svg", tooltip="Open Merge Molecules dialog")
coot_toolbar_button("Delete Hydrogens", lambda: _tkb_delete_hydrogens(),
                    icon_name="Trash-hydrogens-Andy_Trash_Can.svg", tooltip="Delete all hydrogen atoms from active model")
coot_toolbar_button("Ramachandran Plot", lambda: _tkb_open_rama_plot(),
                    icon_name="ramachandran.png", tooltip="Open Ramachandran Plot for active model")
coot_toolbar_button("Rotamer Analysis", lambda: _tkb_open_rotamer_analysis(),
                    icon_name="rotamers.svg", tooltip="Open Rotamer Analysis graph for active model")
coot_toolbar_button("Density Fit", lambda: _tkb_open_density_fit(),
                    icon_name="density-fit.svg", tooltip="Open Density Fit Analysis for active model")

# Toggle display of symmetry copies
# coot_toolbar_button("Sym?", "set_show_symmetry_master(not get_show_symmetry())", icon_name="cell+symm.svg")


# ##############################################################################
#  4. KEYBINDINGS (快捷键总览)
#     * 所有自定义函数实现均放在第 5 节 (HELPER FUNCTIONS)
# ##############################################################################

def _add_key_binding_force(name, key, thunk):
    """Bind a key even if listed in Coot's Python std_key_bindings."""
    global std_key_bindings
    std_key_bindings[:] = [item for item in std_key_bindings if item[1] != key]
    add_key_binding(name, key, thunk)


# === [4.1] File & View ===
add_key_binding("Save active model with sequence number", "Q", lambda: quicksave_active())
add_key_binding("Go To Blob",                      "g", lambda: blob_under_pointer_to_screen_centre())
add_key_binding("Toggle Residue Environment",      "e", lambda: _tkb_toggle_environment_distances())
add_key_binding("Sequence View",                   "v", lambda: _tkb_sequence_view())

# === [4.2] Refinement ===
add_key_binding("Refine Active Residue",           "r", lambda: manual_refine_residues(0))
add_key_binding("Refine zone",                     "R", lambda: refine_residues_click())
_add_key_binding_force("Sphere Refinement",        "s", lambda: _tkb_spatial_refine(4.5))
add_key_binding("Tandem Refinement",               "t", lambda: refine_tandem_residues())

# === [4.3] Building, Rotamer & Editing ===
_add_key_binding_force("Autofit Rotamer",          "a", lambda: auto_fit_rotamer_active_residue())
add_key_binding("Flip peptide",                    "q", lambda: pepflip_active_residue())
add_key_binding("Simple Mutate and Refine",        "C", lambda: _tkb_simple_mutate_and_refine())
add_key_binding("Place atom at pointer",           "P", lambda: place_atom_at_pointer())
add_key_binding("Add terminal residue",            "y", lambda: _tkb_add_terminal_residue())
add_key_binding("Fill Partial",                    "k", lambda: _tkb_fill_partial())
add_key_binding("Delete Sidechain",                "K", lambda: _tkb_delete_sidechain())


# ##############################################################################
#  5. HELPER FUNCTIONS (自定义脚本函数实现)
# ##############################################################################

def quicksave_active():
    """Save the active model to a new sequentially numbered file without overwriting."""
    import os
    import re
    mol_id = _tkb_get_active_or_first_mol()
    if mol_id is None:
        return
    filename = molecule_name(mol_id)
    if not filename:
        add_status_bar_text("Active model has no file path")
        return
    root, ext = os.path.splitext(filename)
    match = re.match(r"^(.*)_(\d{3})$", root)
    if match:
        base, idx = match.group(1), int(match.group(2)) + 1
    else:
        base, idx = root, 1
    while True:
        new_filename = "{0}_{1:03d}{2}".format(base, idx, ext)
        if not os.path.exists(new_filename):
            break
        idx += 1
    save_coordinates(mol_id, new_filename)
    add_status_bar_text("Saved {0} (molecule {1})".format(new_filename, mol_id))
    print("Quicksaved molecule {0} to {1}".format(mol_id, new_filename))
    info_dialog("Saved {0} (molecule {1}).".format(new_filename, mol_id))


def refine_residues_click():
    """Refine a residue zone by clicking two atoms in the same molecule and chain."""
    def refine_residues_click_a(res1, res2):
        mol_id_1, ch_id_1, resno_1, ins_code_1 = res1[1], res1[2], res1[3], res1[6]
        mol_id_2, ch_id_2, resno_2 = res2[1], res2[2], res2[3]
        if (mol_id_1 == mol_id_2) and (ch_id_1 == ch_id_2):
            if resno_1 >= resno_2:
                resno_1, resno_2 = resno_2, resno_1  # Swap if clicked in reverse order
            refine_zone(mol_id_1, ch_id_1, resno_1, resno_2, ins_code_1)
        else:
            info_dialog("Sorry, start and end residues must be in same mol and chain!")
    user_defined_click(2, refine_residues_click_a)


def _tkb_add_terminal_residue():
    aa = active_residue()
    if aa:
        add_terminal_residue(aa[0], aa[1], aa[2], "auto", 1)
    else:
        add_status_bar_text("No active residue")


def _tkb_fill_partial():
    aa = active_residue()
    if aa:
        fill_partial_residue(aa[0], aa[1], aa[2], aa[3])
    else:
        add_status_bar_text("No active residue")


def _tkb_delete_sidechain():
    aa = active_residue()
    if aa:
        delete_residue_sidechain(aa[0], aa[1], aa[2], aa[3], 0)
    else:
        add_status_bar_text("No active residue")


def _tkb_spatial_refine(radius, auto_accept=False, regularize=False):
    """Sphere refinement or regularization within `radius` A of the active residue."""
    if not regularize and not valid_map_molecule_qm(imol_refinement_map()):
        info_dialog("Must set the refinement map")
        return
    aa = active_residue()
    if not aa:
        add_status_bar_text("No active residue")
        return
    imol = aa[0]
    rc_spec = [aa[1], aa[2], aa[3]]
    ls = residues_near_residue(imol, rc_spec, radius) or []
    specs = [rc_spec] + ls
    if regularize:
        regularize_residues(imol, specs)
    elif auto_accept:
        with_auto_accept([refine_residues, imol, specs])
    else:
        refine_residues(imol, specs)


def _tkb_toggle_environment_distances():
    """Toggle Show Residue Environment distances and redraw immediately."""
    if show_environment_distances_state():
        set_show_environment_distances(0)
        add_status_bar_text("Residue Environment: OFF")
    else:
        set_show_environment_distances(1)
        add_status_bar_text("Residue Environment: ON")
    graphics_draw()


def _tkb_get_active_or_first_mol():
    """Return active residue's molecule ID, or the first loaded model molecule ID."""
    aa = active_residue()
    if aa:
        return aa[0]
    mols = model_molecule_list()
    if mols:
        return mols[0]
    add_status_bar_text("No model molecule loaded")
    return None


def _tkb_sequence_view():
    """Open Sequence View for the active residue's molecule (or first loaded model)."""
    imol = _tkb_get_active_or_first_mol()
    if imol is not None:
        do_sequence_view(imol)


def _tkb_open_rama_plot():
    """Open Ramachandran Plot for the active (or first loaded) model."""
    imol = _tkb_get_active_or_first_mol()
    if imol is not None:
        do_ramachandran_plot(imol)


def _tkb_open_rotamer_analysis():
    """Open Rotamer Analysis graph for the active (or first loaded) model."""
    imol = _tkb_get_active_or_first_mol()
    if imol is not None:
        rotamer_graphs(imol)


def _tkb_menu_item_text(item):
    txt = ""
    if hasattr(item, "get_label"):
        txt = item.get_label() or ""
    if not txt:
        children = item.get_children()
        if children and hasattr(children[0], "get_text"):
            txt = children[0].get_text() or ""
    return txt.replace("_", "")


def _tkb_find_and_activate_menu(menu, target_lower):
    if not menu:
        return False
    for item in menu.get_children():
        if target_lower in _tkb_menu_item_text(item).lower():
            item.activate()
            return True
        sub = item.get_submenu() if hasattr(item, "get_submenu") else None
        if sub and _tkb_find_and_activate_menu(sub, target_lower):
            return True
    return False


def _tkb_delete_hydrogens():
    """Delete all hydrogen atoms from the active (or first loaded) model."""
    imol = _tkb_get_active_or_first_mol()
    if imol is not None:
        delete_hydrogens(imol)
        add_status_bar_text("Deleted hydrogens from molecule {0}".format(imol))


def _tkb_open_merge_molecules():
    """Open Edit -> Merge Molecules dialog."""
    import coot_python
    if _tkb_find_and_activate_menu(coot_menubar_menu("Edit"), "merge molecules"):
        return
    if _tkb_find_and_activate_menu(coot_python.main_menubar(), "merge molecules"):
        return
    add_status_bar_text("Merge Molecules menu item not found")


def _tkb_open_density_fit():
    """Open Density Fit Analysis graph for the active (or first loaded) model."""
    imol = _tkb_get_active_or_first_mol()
    if imol is None:
        return
    if not valid_map_molecule_qm(imol_refinement_map()):
        info_dialog("Must set the refinement/density map first")
        return

    menu = coot_menubar_menu("Validate")
    if not menu:
        add_status_bar_text("Validate menu not found")
        return
    for item in menu.get_children():
        if "density fit" in _tkb_menu_item_text(item).lower():
            item.activate()
            sub = item.get_submenu()
            if sub:
                children = sub.get_children()
                target = None
                for sub_item in children:
                    if _tkb_menu_item_text(sub_item).startswith(str(imol) + " "):
                        target = sub_item
                        break
                if target is None and children:
                    target = children[0]
                if target:
                    target.activate()
                    return
    add_status_bar_text("Density fit analysis menu item not found")


def _tkb_simple_mutate_and_refine():
    """Open a 20-AA selector to simple-mutate the active residue, then refine it."""
    aa = active_residue()
    if not aa:
        add_status_bar_text("No active residue")
        return
    imol, chain_id, res_no, ins_code, atom_name, alt_conf = aa[:6]
    cur_name = residue_name(imol, chain_id, res_no, ins_code) or ""

    import gtk
    window = gtk.Window(gtk.WINDOW_TOPLEVEL)
    window.set_title("Simple Mutate + Refine: {0} {1}{2} ({3})".format(
        chain_id, res_no, ins_code.strip(), cur_name))
    window.set_position(gtk.WIN_POS_MOUSE)
    window.set_border_width(8)

    vbox = gtk.VBox(False, 6)
    window.add(vbox)

    table = gtk.Table(5, 4, True)
    table.set_row_spacings(4)
    table.set_col_spacings(4)
    vbox.pack_start(table, True, True, 0)

    aa_list = [
        ("ALA", "Ala (A)"), ("ARG", "Arg (R)"), ("ASN", "Asn (N)"), ("ASP", "Asp (D)"),
        ("CYS", "Cys (C)"), ("GLN", "Gln (Q)"), ("GLU", "Glu (E)"), ("GLY", "Gly (G)"),
        ("HIS", "His (H)"), ("ILE", "Ile (I)"), ("LEU", "Leu (L)"), ("LYS", "Lys (K)"),
        ("MET", "Met (M)"), ("PHE", "Phe (F)"), ("PRO", "Pro (P)"), ("SER", "Ser (S)"),
        ("THR", "Thr (T)"), ("TRP", "Trp (W)"), ("TYR", "Tyr (Y)"), ("VAL", "Val (V)"),
    ]

    def on_select(_widget, target_res):
        window.destroy()
        mutate(imol, chain_id, res_no, ins_code, target_res)
        if valid_map_molecule_qm(imol_refinement_map()):
            refine_zone(imol, chain_id, res_no, res_no, alt_conf)
        else:
            add_status_bar_text("Mutated {0} {1} to {2} (no refinement map set)".format(
                chain_id, res_no, target_res))

    for idx, (code3, label) in enumerate(aa_list):
        btn = gtk.Button(label)
        btn.connect("clicked", on_select, code3)
        row, col = divmod(idx, 4)
        table.attach(btn, col, col + 1, row, row + 1)

    cancel_btn = gtk.Button("Cancel")
    cancel_btn.connect("clicked", lambda _w: window.destroy())
    vbox.pack_start(cancel_btn, False, False, 0)

    def on_key_press(_widget, event):
        if event.keyval == gtk.keysyms.Escape:
            window.destroy()
            return True
        return False

    window.connect("key-press-event", on_key_press)
    window.show_all()
