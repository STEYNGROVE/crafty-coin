import argparse
import functools

import sys
import tempfile
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from unittest.mock import patch

from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser()
parser.add_argument("--chromium", help="Path to an installed Chromium binary")
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "backend"))
with tempfile.TemporaryDirectory() as scratch:
    with patch.object(Path, "home", return_value=Path(scratch)):
        import server

    server.app.close()

    def browser_test(httpd, browser, test):
        worker = threading.Thread(target=httpd.serve_forever, daemon=True)
        worker.start()
        context = browser.new_context()
        try:
            test(context, f"http://127.0.0.1:{httpd.server_port}")
        finally:
            context.close()
            httpd.shutdown()
            worker.join()
            httpd.server_close()

    def standalone(context, url):
        page = context.new_page()
        page.goto(url)
        expect(page.locator("#status")).to_contain_text("Progress recording is unavailable")
        page.wait_for_function("Boolean(navigator.serviceWorker.controller)")
        context.set_offline(True)
        page.reload()
        expect(page.locator("#offline-status")).to_have_text("22 activities available offline")
        for pathway in ("DISCOVER", "EXPLORER", "FUTURE"):
            page.select_option("#offline-pathway", pathway)
            for module, count in (("academies", 22), ("superheroes", 12), ("worlds", 12)):
                page.select_option("#offline-module", module)
                expect(page.locator("#offline-activities article")).to_have_count(count)
        page.select_option("#offline-pathway", "DISCOVER")
        page.select_option("#offline-module", "academies")
        expect(page.get_by_text("Look at a spoon, a sock and a cup.", exact=False)).to_be_visible()
        print("PASS: static install, disconnected reload, all 138 activities across 9 pathway/module combinations")

    def connected(context, url):
        page = context.new_page()
        page.goto(url)
        expect(page.locator("#progress")).to_have_text("0 of 46 activities recorded")
        expect(page.locator("#activities article")).to_have_count(22)
        expect(page.get_by_text("Look at a spoon, a sock and a cup.", exact=False)).to_be_visible()
        expect(page.locator("#crafty-master")).to_be_visible()
        assert page.locator("#crafty-master").evaluate("(img) => img.complete && img.naturalWidth > 0")
        page.get_by_role("button", name="Record activity tried").first.click()
        expect(page.locator("#progress")).to_have_text("1 of 46 activities recorded")
        page.select_option("#pathway", "FUTURE")
        expect(page.locator("#progress")).to_have_text("0 of 46 activities recorded")
        page.select_option("#pathway", "DISCOVER")
        expect(page.locator("#progress")).to_have_text("1 of 46 activities recorded")
        print("PASS: connected Chromium, original mascot, activity recording, pathway isolation")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium)
        static = functools.partial(SimpleHTTPRequestHandler, directory=str(root / "learning"))
        browser_test(HTTPServer(("127.0.0.1", 0), static), browser, standalone)
        httpd = HTTPServer(("127.0.0.1", 0), server.Handler)
        server.PORT = httpd.server_port
        server.ORIGIN = f"http://127.0.0.1:{server.PORT}"
        run_http = httpd.serve_forever
        def serve_connected():
            server.app = server.Learning(Path(scratch) / "browser")
            try:
                run_http()
            finally:
                server.app.close()
        httpd.serve_forever = serve_connected
        browser_test(httpd, browser, connected)
