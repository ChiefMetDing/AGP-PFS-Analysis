def assign_comp_group(row):
    if row['m_ox'] in [1.0, 3.0]:
        return 'ST-all'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'BT' and row['m_alt'] == 'SSA':
        return 'Ox-BT-SSA'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'TT' and row['m_alt'] == 'SSA':
        return 'Ox-TT-SSA'
    elif row['m_ox'] == 5.0 and row['m_lith'] in ['BT', 'PT'] and row['m_alt'] != 'SSA':
        return 'Ox-BT-other'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'TT' and row['m_alt'] != 'SSA':
        return 'Ox-TT-other'
    else:
        return 'Ox-others'
    
lith_map = {
    'Bullfrog Tuff': 'BT',
    'Tram Tuff': 'TT',
    'PaintBrush Tuff': 'PT',   
    'Tlr': 'T',
    'Owl Canyon': 'OC',
    'Picture Rock Group': 'PRG',
    'Younger Landslide Breccias': 'YLB',
    'Joshua Hollows': 'JH',
    'Rainer Mesa': 'RM',
    'Sierra Blanca Tuff': 'SBT'
}

alt_map = {
    'Si/ Si Adul': 'SSA',
    'Ill': 'I',
    'Weak Illitic': 'WI'
}

def assign_comp_group_sNt(row):
    if row['m_ox'] == 1.0:
        return 'S-all'
    elif row['m_ox'] == 3.0:
        return 'T-all'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'BT' and row['m_alt'] == 'SSA':
        return 'Ox-BT-SSA'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'TT' and row['m_alt'] == 'SSA':
        return 'Ox-TT-SSA'
    elif row['m_ox'] == 5.0 and row['m_lith'] in ['BT', 'PT'] and row['m_alt'] != 'SSA':
        return 'Ox-BT-other'
    elif row['m_ox'] == 5.0 and row['m_lith'] == 'TT' and row['m_alt'] != 'SSA':
        return 'Ox-TT-other'
    else:
        return 'Ox-others'