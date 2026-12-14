from pathlib import Path
import re
import shutil
import xml.etree.ElementTree as ET

DESKTOP = Path(r"C:\Users\A\Desktop")

def change_style(style: str, *, font_size=None, font_style=None):
    if font_size is not None:
        if re.search(r"(?:^|;)fontSize=", style):
            style = re.sub(r"(?:^|;)fontSize=[^;]*", lambda m: m.group(0).split('fontSize=')[0] + f"fontSize={font_size}", style, count=1)
        else:
            style += f"fontSize={font_size};"
    if font_style is not None:
        if re.search(r"(?:^|;)fontStyle=", style):
            style = re.sub(r"(?:^|;)fontStyle=[^;]*", lambda m: m.group(0).split('fontStyle=')[0] + f"fontStyle={font_style}", style, count=1)
        else:
            style += f"fontStyle={font_style};"
    return style

def cell_map(diagram):
    return {c.get('id'): c for c in diagram.iter('mxCell') if c.get('id')}

def set_cell(cells, id_, value=None, *, font_size=None, font_style=None):
    if id_ not in cells:
        return
    c = cells[id_]
    if value is not None:
        c.set('value', value)
    if font_size is not None or font_style is not None:
        c.set('style', change_style(c.get('style',''), font_size=font_size, font_style=font_style))

def patch_compact_page(cells):
    # Short semantic labels replace the equations in the overview strip.
    set_cell(cells, 'tcrg_new_trend_equation', 'Reference trend', font_size=15, font_style=0)
    set_cell(cells, 'tcrg_new_score_formula', 'Position-weighted deviation', font_size=14, font_style=0)
    set_cell(cells, 'tcrg_new_weight_formula', 'Higher deviation \u2192 lower weight', font_size=14, font_style=0)
    set_cell(cells, 'tcrg_new_loss_term1_text', 'high weight', font_size=14, font_style=0)
    set_cell(cells, 'tcrg_new_loss_term2_text', 'low weight', font_size=14, font_style=0)
    set_cell(cells, 'tcrg_new_loss_plus', '')
    set_cell(cells, 'tcrg_new_loss_more', '')
    set_cell(cells, 'tcrg_new_loss_formula', 'Weighted training objective', font_size=15, font_style=0)
    set_cell(cells, 'tcrg_new_loss_inputs', '')
    set_cell(cells, 'compact_position_note', 'Recent positions receive higher weight', font_size=16, font_style=0)

def patch_mechanism_page(cells):
    # Keep three load-bearing relationships and turn the supporting equations into prose.
    set_cell(cells, 'trend_argmin', 'Reference trend', font_size=23, font_style=1)
    set_cell(cells, 'trend_objective', 'Used for window scoring', font_size=21, font_style=0)
    set_cell(cells, 'trend_use_note', '')
    set_cell(cells, 'point_deviation', 'Deviation from reference trend', font_size=19, font_style=0)
    set_cell(cells, 'pos_monotonic', '')
    set_cell(cells, 'weight_beta', '')
    set_cell(cells, 'error_definition', '')
    set_cell(cells, 'loss_product_lo', 'high contribution', font_size=20, font_style=0)
    set_cell(cells, 'loss_product_hi', 'low contribution', font_size=20, font_style=0)
    set_cell(cells, 'loss_final', 'L<sub>TCRG</sub> = (1/N) &#8721;<sub>n=1</sub><sup>N</sup> &#969;<sub>n</sub> |&#375;<sub>n</sub> &#8722; y<sub>n</sub>|', font_size=24, font_style=2)

def patch_file(path: Path, backup: Path):
    if not backup.exists():
        shutil.copy2(path, backup)
    tree = ET.parse(path)
    diagrams = tree.findall('diagram')
    if path.name == 'RMPF-Orion_TCRG_detail.drawio':
        # First page is the compact overview; second page is the mechanism detail.
        patch_compact_page(cell_map(diagrams[0]))
        patch_mechanism_page(cell_map(diagrams[1]))
    elif path.name == 'RMPF-Orion_TCRG_revised.drawio':
        cells = cell_map(diagrams[0])
        patch_compact_page(cells)
        # The prototype module needs only semantic wording in the overview.
        set_cell(cells, 'similarity_title', 'Prototype weighting', font_size=16, font_style=1)
        set_cell(cells, 'sim_lhs', '')
        set_cell(cells, 'sim_numerator', 'prototype affinity', font_size=15, font_style=0)
        set_cell(cells, 'sim_denominator', 'normalized weights', font_size=15, font_style=0)
    ET.indent(tree, space='  ')
    tree.write(path, encoding='utf-8', xml_declaration=False)

detail = DESKTOP / 'RMPF-Orion_TCRG_detail.drawio'
revised = DESKTOP / 'RMPF-Orion_TCRG_revised.drawio'
patch_file(detail, DESKTOP / 'RMPF-Orion_TCRG_detail.before-formula-edit.drawio')
patch_file(revised, DESKTOP / 'RMPF-Orion_TCRG_revised.before-formula-edit.drawio')
print('patched:', detail)
print('patched:', revised)
