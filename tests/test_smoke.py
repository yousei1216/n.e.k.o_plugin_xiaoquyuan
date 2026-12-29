from pathlib import Path


def test_plugin_manifest_exists() -> None:
    root = Path(__file__).resolve().parents[1]
    manifest = root / "plugin.toml"
    assert manifest.is_file()
    text = manifest.read_text(encoding="utf-8")
    assert 'id = "xiaoquyuan"' in text
    assert 'entry = "plugin.plugins.xiaoquyuan:XiaoquyuanPlugin"' in text


def test_game_runtime_bundled() -> None:
    root = Path(__file__).resolve().parents[1]
    game = root / "static" / "game"
    assert (root / "static" / "index.html").is_file()
    assert (game / "index.html").is_file()
    assets = game / "assets"
    assert assets.is_dir()
    for name in ("hero_idle.webp", "cameo_dev_front.webp", "bgm_work.mp3", "bgm_title.mp3", "door_red.webp"):
        assert (assets / name).is_file(), name


def test_no_external_urls_in_game_html() -> None:
    root = Path(__file__).resolve().parents[1]
    html = (root / "static" / "game" / "index.html").read_text(encoding="utf-8")
    assert "http://" not in html and "https://" not in html


def test_game_info_entry() -> None:
    import importlib.util
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("xiaoquyuan_plugin", root / "__init__.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    res = mod.XiaoquyuanPlugin().game_info()
    assert res.value["game"] == "小区员" and res.value["ready"] is True
