#!/usr/bin/env python3
"""Comprehensive Playwright E2E test suite for pure-crystals.html."""

import functools
import http.server
import os
import socketserver
import sys
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

REPO_DIR = Path(__file__).resolve().parent.parent
HTML_FILE = REPO_DIR / "pure-crystals.html"
SCREENSHOT_PATH = os.environ.get("PURE_CRYSTALS_SCREENSHOT", "")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def assert_eq(actual, expected, msg=""):
    if actual != expected:
        raise AssertionError(f"{msg}: expected {expected!r}, got {actual!r}")


def assert_true(cond, msg=""):
    if not cond:
        raise AssertionError(f"Assertion failed: {msg}")


def click_cell(page, x: int, y: int):
    page.locator(f'#game-board-wrap .cell-hit[data-x="{x}"][data-y="{y}"]').click()


def get_rendered_points_count(page) -> int:
    return page.locator("#points-layer .crystal-node").count()


def get_blocked_count(page) -> int:
    return page.locator("#game-board-wrap .cell-blocked-fx.is-blocked").count()


def is_cell_blocked(page, x: int, y: int) -> bool:
    cls = page.locator(
        f'#game-board-wrap .cell-blocked-fx[data-cell="{x},{y}"]'
    ).get_attribute("class")
    return cls is not None and "is-blocked" in cls.split()


def run_tests():
    assert_true(HTML_FILE.exists(), f"{HTML_FILE} must exist")
    httpd, port = start_server(REPO_DIR)
    url = f"http://127.0.0.1:{port}/pure-crystals.html"
    results = []

    def check(name, fn):
        fn()
        results.append(name)
        print(f"  [PASS] {name}")

    page_errors = []
    console_errors = []

    try:
        with sync_playwright() as p:
            chrome_path = "/usr/bin/google-chrome" if Path("/usr/bin/google-chrome").exists() else None
            launch_kwargs = {"headless": True}
            if chrome_path:
                launch_kwargs["executable_path"] = chrome_path
            browser = p.chromium.launch(**launch_kwargs)
            context = browser.new_context(viewport={"width": 1280, "height": 900})
            page = context.new_page()
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            page.on(
                "console",
                lambda msg: console_errors.append(msg.text)
                if msg.type == "error"
                else None,
            )

            page.goto(url, wait_until="networkidle")

            # 1. Initial state
            def test_initial_state():
                assert_eq(
                    page.evaluate("document.documentElement.lang"),
                    "en",
                    "Default lang should be EN",
                )
                title = page.title()
                assert_true("Pure Crystals" in title, f"Title should contain Pure Crystals: {title}")
                assert_true(
                    "Тренажёр мышления" not in title,
                    f"Title must not contain Тренажёр мышления: {title}",
                )
                assert_true(
                    "active" in (page.locator("#panel-game").get_attribute("class") or ""),
                    "Game panel should be active by default",
                )
                assert_true(
                    "active" in (page.locator("#tab-game").get_attribute("class") or ""),
                    "Game tab should be active by default",
                )
                assert_true(
                    "active" not in (page.locator("#panel-map").get_attribute("class") or ""),
                    "Map panel should be inactive by default",
                )

            check("Initial state (EN default, Game active, clean title)", test_initial_state)

            # 2. n=3 placing points 1..6 + rendered count after every click + win state
            def test_n3_place_and_win():
                page.locator('#game-n-selector .n-btn[data-n="3"]').click()
                assert_eq(page.locator("#game-board-wrap .cell-hit").count(), 9, "3x3 has 9 cells")
                assert_eq(page.locator("#game-avail-val").text_content(), "9", "Initial avail=9")

                # Valid 6-point pure crystal on 3x3
                solution = [(0, 0), (1, 0), (0, 1), (2, 1), (1, 2), (2, 2)]
                expected_avail = [8, 6, 4, 2, 1, 0]

                for i, (x, y) in enumerate(solution, start=1):
                    click_cell(page, x, y)
                    assert_eq(
                        get_rendered_points_count(page),
                        i,
                        f"Rendered crystal nodes after click #{i}",
                    )
                    assert_eq(
                        page.locator("#game-placed-val").text_content(),
                        str(i),
                        f"Placed counter after click #{i}",
                    )
                    assert_eq(
                        page.locator("#game-left-val").text_content(),
                        str(6 - i),
                        f"Left counter after click #{i}",
                    )
                    assert_eq(
                        page.locator("#game-avail-val").text_content(),
                        str(expected_avail[i - 1]),
                        f"Available cells after click #{i}",
                    )
                    # Capture screenshot at 3 points (matches the reported bug scenario)
                    if i == 3 and SCREENSHOT_PATH:
                        page.locator(".game-layout").screenshot(path=SCREENSHOT_PATH)

                # Win banner & symmetry badge
                assert_true(
                    "show" in (page.locator("#game-victory").get_attribute("class") or ""),
                    "Victory banner should show on 6-point 3x3 pure crystal",
                )
                sym_text = page.locator("#game-victory-sym").text_content() or ""
                assert_true("D₂" in sym_text, f"3x3 crystal should show D₂ symmetry, got: {sym_text}")
                live_sym = page.locator("#game-live-symmetry")
                assert_true(live_sym.is_visible(), "Live symmetry card should be visible")

            check("n=3 placing points 1..6 (every click renders + win state)", test_n3_place_and_win)

            # 3. Collinearity blocking: horizontal, vertical, 45° diagonal, and slanted 1:2 on n=5
            def test_collinearity_blocking():
                page.locator("#btn-reset").click()
                assert_eq(get_rendered_points_count(page), 0, "Cleared board")

                # Horizontal: (0,0) and (1,0) block (2,0)
                click_cell(page, 0, 0)
                click_cell(page, 1, 0)
                assert_true(is_cell_blocked(page, 2, 0), "(2,0) blocked horizontally")
                click_cell(page, 2, 0)
                assert_eq(get_rendered_points_count(page), 2, "Clicking blocked cell must not add point")

                # Vertical: add (0,1) -> blocks (0,2)
                click_cell(page, 0, 1)
                assert_true(is_cell_blocked(page, 0, 2), "(0,2) blocked vertically")
                click_cell(page, 0, 2)
                assert_eq(get_rendered_points_count(page), 3, "Clicking vertically blocked cell must not add point")

                # 45° diagonal: reset, place (0,0) and (1,1) -> blocks (2,2)
                page.locator("#btn-reset").click()
                click_cell(page, 0, 0)
                click_cell(page, 1, 1)
                assert_true(is_cell_blocked(page, 2, 2), "(2,2) blocked on 45° diagonal")
                click_cell(page, 2, 2)
                assert_eq(get_rendered_points_count(page), 2, "Clicking diagonally blocked cell must not add point")

                # Slanted 1:2 line on n=5: (0,0) and (2,1) block (4,2)
                page.locator('#game-n-selector .n-btn[data-n="5"]').click()
                assert_eq(page.locator("#game-board-wrap .cell-hit").count(), 25, "5x5 has 25 cells")
                click_cell(page, 0, 0)
                click_cell(page, 2, 1)
                assert_true(is_cell_blocked(page, 4, 2), "(4,2) must be blocked by slanted 1:2 line (0,0)-(2,1)")
                click_cell(page, 4, 2)
                assert_eq(get_rendered_points_count(page), 2, "Clicking slanted-blocked cell must not add point")

            check("Collinearity blocking (horizontal, vertical, 45° diag, slanted 1:2)", test_collinearity_blocking)

            # 4. Removing a point frees blocked cells
            def test_remove_point():
                avail_before = int(page.locator("#game-avail-val").text_content())
                assert_eq(get_rendered_points_count(page), 2, "2 points before removal")
                click_cell(page, 2, 1)  # remove (2,1)
                assert_eq(get_rendered_points_count(page), 1, "1 point after removal")
                assert_eq(page.locator("#game-placed-val").text_content(), "1", "Placed=1 after removal")
                assert_true(not is_cell_blocked(page, 4, 2), "(4,2) should be unblocked after removing (2,1)")
                avail_after = int(page.locator("#game-avail-val").text_content())
                assert_true(avail_after > avail_before, "Available cells should increase after removing point")

            check("Removing a placed point updates rendered nodes & frees blocked cells", test_remove_point)

            # 5. Undo, Rotate 90°, Show all lines, Clear
            def test_game_controls():
                click_cell(page, 2, 1)
                click_cell(page, 1, 3)
                assert_eq(get_rendered_points_count(page), 3, "3 points placed")

                # Undo
                page.locator("#btn-undo").click()
                assert_eq(get_rendered_points_count(page), 2, "Undo removes last point")
                assert_eq(page.locator("#game-placed-val").text_content(), "2", "Placed=2 after Undo")

                # Add 3rd point back
                click_cell(page, 1, 3)
                assert_eq(get_rendered_points_count(page), 3, "3 points again")

                # Rotate 90° cycle: 0° -> 90° -> 180° -> 270° -> 0°
                assert_eq(page.locator("#game-rot-badge").text_content(), "0°", "Initial rotation 0°")
                for deg in ["90°", "180°", "270°", "0°"]:
                    page.locator("#btn-rotate-90").click()
                    assert_eq(page.locator("#game-rot-badge").text_content(), deg, f"Rotation badge {deg}")
                    assert_eq(get_rendered_points_count(page), 3, f"3 points remain rendered at {deg}")

                # Show all lines toggle
                assert_eq(page.locator("#all-lines-layer line").count(), 0, "Lines hidden initially")
                page.locator("#toggle-all-lines").check()
                assert_true(
                    page.locator("#all-lines-layer line").count() >= 3,
                    "Lines should be drawn when toggled on",
                )
                page.locator("#toggle-all-lines").uncheck()
                assert_eq(page.locator("#all-lines-layer line").count(), 0, "Lines hidden when toggled off")

                # Clear
                page.locator("#btn-reset").click()
                assert_eq(get_rendered_points_count(page), 0, "Clear removes all points")
                assert_eq(page.locator("#game-placed-val").text_content(), "0", "Placed=0 after Clear")

            check("Game controls (Undo, Rotate 90° cycle, Show all lines, Clear)", test_game_controls)

            # 6. Dead-end (saturated) state on n=3: 2x2 block (0,0),(1,0),(0,1),(1,1) -> 4<6, avail=0
            def test_deadend_state():
                page.locator('#game-n-selector .n-btn[data-n="3"]').click()
                for x, y in [(0, 0), (1, 0), (0, 1), (1, 1)]:
                    click_cell(page, x, y)
                assert_eq(get_rendered_points_count(page), 4, "4 points rendered in dead-end")
                assert_eq(page.locator("#game-avail-val").text_content(), "0", "0 available cells in dead-end")
                assert_true(
                    "show" in (page.locator("#game-deadend").get_attribute("class") or ""),
                    "Dead-end banner should be visible",
                )

            check("Dead-end (saturated) state detection on n=3", test_deadend_state)

            # 7. EN <-> RU toggle mid-game preserves all state
            def test_lang_toggle_mid_game():
                page.locator('#game-n-selector .n-btn[data-n="5"]').click()
                for x, y in [(0, 0), (2, 1), (1, 3)]:
                    click_cell(page, x, y)
                page.locator("#btn-rotate-90").click()
                assert_eq(page.locator("#game-rot-badge").text_content(), "90°", "Rotated to 90°")

                page.locator("#lang-ru").click()
                assert_eq(page.evaluate("document.documentElement.lang"), "ru", "Lang switched to RU")
                assert_eq(get_rendered_points_count(page), 3, "3 points preserved after RU switch")
                assert_eq(page.locator("#game-placed-val").text_content(), "3", "Placed=3 preserved")
                assert_eq(page.locator("#game-rot-badge").text_content(), "90°", "90° preserved after RU switch")
                assert_true(
                    "Поставлено: 3" in (page.locator("#game-progress-label").text_content() or ""),
                    "RU progress label rendered",
                )

                page.locator("#lang-en").click()
                assert_eq(page.evaluate("document.documentElement.lang"), "en", "Lang switched back to EN")
                assert_eq(get_rendered_points_count(page), 3, "3 points preserved after EN switch")
                assert_eq(page.locator("#game-rot-badge").text_content(), "90°", "90° preserved after EN switch")
                assert_true(
                    "Placed: 3" in (page.locator("#game-progress-label").text_content() or ""),
                    "EN progress label rendered",
                )

            check("EN <-> RU toggle mid-game preserves points & rotation", test_lang_toggle_mid_game)

            # 8. Glossary open/close & terminology audit checks (EN & RU)
            def test_glossary_and_terms():
                glossary = page.locator("#game-glossary")
                glossary.locator("summary").click()
                assert_true(glossary.get_attribute("open") is not None, "Game glossary opens")
                en_text = page.locator("#panel-game").text_content() or ""
                assert_true("n ≥ 2" in en_text, "EN glossary mentions n ≥ 2")
                assert_true("project metaphor" in en_text, "EN glossary notes project metaphor")
                assert_true("stabilizer size" in en_text, "EN glossary explains |Aut|")
                assert_true("main diagonals" not in en_text, "EN no longer says 'main diagonals'")
                assert_true("tilted diagonal" not in en_text, "EN no longer says 'tilted diagonal'")
                assert_true("1 straight axis (D₁)" in en_text, "EN D1-axis label updated")
                assert_true("1 diagonal axis (D₁)" in en_text, "EN D1-diag label updated")

                page.locator("#lang-ru").click()
                ru_text = page.locator("#panel-game").text_content() or ""
                assert_true("n ≥ 2" in ru_text, "RU glossary mentions n ≥ 2")
                assert_true("образный термин проекта" in ru_text, "RU glossary notes образный термин проекта")
                assert_true("размер стабилизатора" in ru_text, "RU glossary explains |Aut|")
                assert_true("главных диагоналей" not in ru_text, "RU no longer says 'главных диагоналей'")
                assert_true("косые диагонали" not in ru_text, "RU no longer says 'косые диагонали'")
                assert_true("1 прямая ось (D₁)" in ru_text, "RU D1-axis label updated")
                assert_true("1 диагональная ось (D₁)" in ru_text, "RU D1-diag label updated")

                glossary.locator("summary").click()
                assert_true(glossary.get_attribute("open") is None, "Game glossary closes")
                page.locator("#lang-en").click()

            check("Glossary open/close & corrected EN/RU terminology", test_glossary_and_terms)

            # 9. Map mode: tab switch, n filter counts, symmetry filter, inspector, EN<->RU mid-Map
            def test_map_mode():
                page.locator("#tab-map").click()
                assert_true(
                    "active" in (page.locator("#panel-map").get_attribute("class") or ""),
                    "Map panel active",
                )

                # n filter counts
                for n_val, expected_count in [(3, 1), (4, 4), (5, 5)]:
                    page.locator(f'#map-n-selector .n-btn[data-n="{n_val}"]').click()
                    assert_eq(
                        page.locator("#map-gallery .crystal-card").count(),
                        expected_count,
                        f"Map n={n_val} card count",
                    )

                # Symmetry class filter on n=5
                filter_pills = page.locator("#map-filter-bar .filter-pill")
                assert_true(filter_pills.count() > 1, "Multiple symmetry filter pills on n=5")
                second_pill = filter_pills.nth(1)
                expected_filtered = int(second_pill.locator(".pill-count").text_content())
                second_pill.click()
                assert_eq(
                    page.locator("#map-gallery .crystal-card").count(),
                    expected_filtered,
                    "Filtered gallery count matches pill count",
                )

                # Open inspector & test D4 buttons
                page.locator("#map-gallery .crystal-card").first.click()
                modal = page.locator("#inspector-modal")
                assert_true("open" in (modal.get_attribute("class") or ""), "Inspector modal opens")
                coords_initial = page.locator("#inspector-coords").text_content()

                page.locator("#insp-rot90").click()
                assert_eq(page.locator("#insp-rot-badge").text_content(), "90°", "Inspector rotates 90°")
                page.locator("#insp-flipx").click()
                page.locator("#insp-flipy").click()
                page.locator("#insp-reset").click()
                assert_eq(page.locator("#insp-rot-badge").text_content(), "0°", "Inspector resets to 0°")
                assert_eq(
                    page.locator("#inspector-coords").text_content(),
                    coords_initial,
                    "Inspector reset restores initial coords",
                )

                # Switch language while inspector is open (verifies live modal re-render & no reset)
                page.evaluate('document.getElementById("lang-ru").click()')
                assert_true("open" in (modal.get_attribute("class") or ""), "Inspector stays open on RU switch")
                assert_true(
                    "Чистый кристалл #" in (page.locator("#inspector-title").text_content() or ""),
                    "Inspector title switches to RU",
                )
                assert_true(
                    "Стабилизатор" in (page.locator("#inspector-symmetry-info").text_content() or ""),
                    "Inspector symmetry info switches to RU",
                )

                # Close inspector & verify Map state (n=5 + filter) preserved in RU
                page.locator("#inspector-close").click()
                assert_true("open" not in (modal.get_attribute("class") or ""), "Inspector closes")
                assert_eq(
                    page.locator("#map-gallery .crystal-card").count(),
                    expected_filtered,
                    "Symmetry filter preserved after RU switch",
                )
                map_stats_ru = page.locator("#map-stats").text_content() or ""
                assert_true("Всего решений" in map_stats_ru, "RU map stats uses 'Всего решений'")
                assert_true("полных решений" not in map_stats_ru.lower(), "RU map stats does not say 'полных решений'")
                footer_ru = page.locator("footer").text_content() or ""
                assert_true("полных решений" not in footer_ru.lower(), "RU footer does not say 'полных решений'")

                # Real click back to EN mid-Map -> preserves n=5 & active filter
                page.locator("#lang-en").click()
                assert_eq(
                    page.locator("#map-gallery .crystal-card").count(),
                    expected_filtered,
                    "Symmetry filter preserved after EN click",
                )

            check("Map mode (n filters, symmetry filter, inspector D4, mid-Map lang switch)", test_map_mode)

            # 10. Layout overflow checks at Desktop (1200px) and Mobile (375px) in EN & RU
            def test_zero_overflow():
                page.locator("#map-glossary summary").click()
                for vp_name, width, height in [("desktop-1200", 1200, 900), ("mobile-375", 375, 812)]:
                    page.set_viewport_size({"width": width, "height": height})
                    for lang in ["en", "ru"]:
                        page.locator(f"#lang-{lang}").click()
                        overflows = page.evaluate("""() => {
                            const bad = [];
                            for (const sel of [".sym-legend-item", ".glossary-item", ".crystal-card"]) {
                                document.querySelectorAll(sel).forEach((el, idx) => {
                                    if (el.offsetParent === null) return;
                                    if (el.scrollWidth > el.clientWidth + 1) {
                                        bad.push({ sel, idx, sw: el.scrollWidth, cw: el.clientWidth });
                                    }
                                });
                            }
                            return bad;
                        }""")
                        assert_eq(
                            overflows,
                            [],
                            f"Overflow detected at {vp_name} ({lang})",
                        )
                page.locator("#map-glossary summary").click()
                page.set_viewport_size({"width": 1280, "height": 900})
                page.locator("#lang-en").click()

            check("Zero card/glossary/symmetry overflow at 1200px & 375px (EN & RU)", test_zero_overflow)

            # 11. Zero runtime errors
            def test_no_errors():
                assert_eq(page_errors, [], "Zero uncaught pageerror events")
                assert_eq(console_errors, [], "Zero console.error events")

            check("Zero pageerror and zero console.error throughout suite", test_no_errors)

            browser.close()
    finally:
        httpd.shutdown()

    print(f"\nALL {len(results)} CHECKS PASSED (0 errors)!")


if __name__ == "__main__":
    run_tests()
