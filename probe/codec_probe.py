"""codec_probe.py - asks the engine which video formats it plays. Exit 1 when H.264 or AAC is missing."""
import json
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS", "--disable-gpu")
from PySide6.QtCore import QTimer, QUrl  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402
from PySide6.QtWebEngineWidgets import QWebEngineView  # noqa: E402

JS = """JSON.stringify((function(){var v=document.createElement('video'),r={};
[['h264','video/mp4; codecs="avc1.42E01E"'],['h264_aac','video/mp4; codecs="avc1.42E01E, mp4a.40.2"'],
 ['aac','audio/mp4; codecs="mp4a.40.2"'],['vp9','video/webm; codecs="vp9"']].forEach(function(x){r[x[0]]=v.canPlayType(x[1]);});
r.mse_h264=!!(window.MediaSource&&MediaSource.isTypeSupported('video/mp4; codecs="avc1.42E01E"'));
r.mse_aac=!!(window.MediaSource&&MediaSource.isTypeSupported('audio/mp4; codecs="mp4a.40.2"'));
return r;})())"""

app = QApplication([])
view = QWebEngineView()
result = {}


def done(r):
    result.update(json.loads(r) if isinstance(r, str) else {})
    app.quit()


view.loadFinished.connect(lambda ok: view.page().runJavaScript(JS, 0, done))
view.setHtml("<html><body>probe</body></html>", QUrl("https://example.com/"))
QTimer.singleShot(60000, app.quit)
app.exec()
print(json.dumps(result))
ok = result.get("h264") in ("probably", "maybe") and result.get("aac") in ("probably", "maybe") and result.get("mse_h264")
print("H.264 + AAC:", "YES" if ok else "NO")
sys.exit(0 if ok else 1)
