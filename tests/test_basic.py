def test_import():
    from cwm import __version__
    assert __version__ == "0.1.0"


def test_warehouse_count():
    from cwm.warehouses import INE_WAREHOUSES, LME_HK_WAREHOUSES, LME_ASIA_WAREHOUSES

    assert len(INE_WAREHOUSES) == 11
    assert len(LME_HK_WAREHOUSES) == 15
    assert len(LME_ASIA_WAREHOUSES) == 9
    assert len(INE_WAREHOUSES) + len(LME_HK_WAREHOUSES) + len(LME_ASIA_WAREHOUSES) == 35


def test_create_map():
    from cwm.map import create_map
    m = create_map()
    assert m is not None
    assert m.location is not None


def test_create_map_ine():
    from cwm.map import show_ine
    m = show_ine()
    assert m is not None
