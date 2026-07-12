import os
import pytest


# ─────────────────────────────────────────────
# Hook: simpan hasil test (pass/fail) ke setiap
# test node, dibutuhkan untuk screenshot on failure
# ─────────────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


# ─────────────────────────────────────────────
# Konfigurasi browser: viewport dan headless
# Berlaku untuk semua UI test
# ─────────────────────────────────────────────
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
    }


# ─────────────────────────────────────────────
# Override fixture "page" dari pytest-playwright
# Tambahkan: screenshot otomatis jika test gagal
# Hanya berlaku untuk test yang pakai fixture "page"
# ─────────────────────────────────────────────
@pytest.fixture
def page(page, request):
    yield page

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs("reports/screenshots", exist_ok=True)
        screenshot_path = f"reports/screenshots/{request.node.name}.png"
        page.screenshot(path=screenshot_path, full_page=True)
