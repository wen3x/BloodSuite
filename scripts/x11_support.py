"""Shared X11 harness for integration tests on private displays."""
from contextlib import contextmanager
import os
from pathlib import Path
import subprocess as sub
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[1]
APP = Path(os.environ.get('BLOODSUITE_TEST_APP', ROOT / 'build/bloodsuite')).resolve()


def run(*args, timeout=5):
    return sub.check_output([str(arg) for arg in args], text=True, timeout=timeout).strip()


def require(actual, expected):
    if actual != expected:
        raise AssertionError(f'Expected {expected!r}, got {actual!r}')


class Window:
    def __init__(self):
        self.id = run('xdotool', 'search', '--sync', '--onlyvisible', '--name', 'BloodSuite', timeout=20).splitlines()[0]
        self.focus()
        time.sleep(0.6)

    def focus(self):
        run('xdotool', 'windowfocus', self.id)

    def key(self, *keys):
        run('xdotool', 'key', '--delay', '30', *keys)
        time.sleep(0.18)

    def click(self, x, y):
        run('xdotool', 'mousemove', '--window', self.id, x, y, 'click', '1')
        time.sleep(0.2)

    def copy(self, x, y):
        self.click(x, y)
        return run('xclip', '-selection', 'clipboard', '-o', timeout=3)

    def type_text(self, value):
        run('xdotool', 'type', '--delay', '20', value)
        time.sleep(0.25)

    def resize(self, width, height):
        run('xdotool', 'windowsize', self.id, width, height)
        time.sleep(0.4)


def isolate(script):
    if len(sys.argv) == 1:
        os.execvp('xvfb-run', ['xvfb-run', '-a', '-s', '-screen 0 1400x950x24',
                              sys.executable, script, '--isolated'])
    if sys.argv[1:] != ['--isolated']:
        raise SystemExit(f'Run {Path(script).name} without arguments')


@contextmanager
def application(*args, window_type=Window):
    with tempfile.TemporaryDirectory(prefix='bloodsuite-test-') as tmp:
        env = dict(os.environ, XDG_CONFIG_HOME=tmp, XDG_RUNTIME_DIR=tmp)
        env.pop('WAYLAND_DISPLAY', None)
        with sub.Popen([APP, *args], cwd=ROOT, env=env) as app:
            try:
                window = window_type()
                yield window
                window.key('ctrl+q')
                require(app.wait(timeout=8), 0)
            finally:
                if app.poll() is None:
                    app.terminate()
                    try:
                        app.wait(timeout=5)
                    except sub.TimeoutExpired:
                        app.kill()
