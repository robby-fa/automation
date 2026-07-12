# ─────────────────────────────────────────────
# Run All
# ─────────────────────────────────────────────
test:
	pytest

# ─────────────────────────────────────────────
# Run by System
# ─────────────────────────────────────────────
test-digiscore:
	pytest tests/digiscore/

test-daftrix:
	pytest tests/daftrix/

# ─────────────────────────────────────────────
# Run by System + Type
# ─────────────────────────────────────────────
test-digiscore-ui:
	pytest tests/digiscore/test_ui/

test-digiscore-api:
	pytest tests/digiscore/test_api/

test-daftrix-ui:
	pytest tests/daftrix/test_ui/

test-daftrix-api:
	pytest tests/daftrix/test_api/

# ─────────────────────────────────────────────
# Run by Marker
# ─────────────────────────────────────────────
test-smoke:
	pytest -m smoke

test-regression:
	pytest -m regression

test-smoke-digiscore:
	pytest tests/digiscore/ -m smoke

test-smoke-daftrix:
	pytest tests/daftrix/ -m smoke

# ─────────────────────────────────────────────
# Headed Mode (browser visible)
# ─────────────────────────────────────────────
test-headed:
	pytest -m ui --headed --slowmo=500

test-headed-digiscore:
	pytest tests/digiscore/test_ui/ --headed --slowmo=500

test-headed-daftrix:
	pytest tests/daftrix/test_ui/ --headed --slowmo=500

# ─────────────────────────────────────────────
# Debug Mode (Playwright Inspector)
# ─────────────────────────────────────────────
test-debug-digiscore:
	set PWDEBUG=1 && pytest tests/digiscore/test_ui/

test-debug-daftrix:
	set PWDEBUG=1 && pytest tests/daftrix/test_ui/
