"""Среды запуска: Antigravity и DeepSeek Harness поверх правил модели."""
import json
import subprocess
import sys

import pytest

from nativeprompt import catalog
from nativeprompt.analyze import _CHECKS
from nativeprompt.explain import build_report
from nativeprompt.effort import recommend_effort

СРЕДЫ = ["antigravity", "dsh"]
VALID_WHEN = {"trivial", "normal", "planning", "goal", "loop", "workflow", "anytime"}


def ids(prompt, model, cli=None):
    return {f["id"] for f in build_report(prompt, model, surface=cli)["findings"]}


@pytest.mark.parametrize("sid", СРЕДЫ)
def test_среда_описана_полностью(sid):
    s = catalog.load_surface(sid)
    for key in ("display", "vendor", "aliases", "summary", "models", "context_file", "harness", "effort"):
        assert s.get(key), "%s без поля %s" % (sid, key)
    for r in s["rules"]:
        for key in ("id", "title", "why", "unless", "source", "check", "action", "priority"):
            assert r.get(key), "%s: правило %s без %s" % (sid, r.get("id"), key)
        assert r["check"] in _CHECKS
        assert r["source"].startswith("https://")
    whens = {c["when"] for c in s["harness"]["commands"]}
    assert whens <= VALID_WHEN
    assert {"trivial", "planning", "goal", "loop", "workflow"} <= whens
    for c in s["harness"]["commands"]:
        assert c["source"].startswith("https://")
    assert "{level}" in s["effort"]["set"]["command"]


@pytest.mark.parametrize("имя,sid", [("antigravity", "antigravity"), ("agy", "antigravity"),
                                     ("Antigravity", "antigravity"), ("dsh", "dsh"),
                                     ("deepseek-harness", "dsh"), ("vscode", None)])
def test_синонимы_среды(имя, sid):
    assert catalog.surface_for(имя) == sid


def test_среда_не_семейство():
    """Файл сред служебный: в списке семейств его быть не должно."""
    assert "_surfaces" not in catalog.available_families()
    assert "antigravity" not in catalog.available_families()


def test_antigravity_меняет_файл_правил_проекта():
    промпт = "Всегда используй стиль кода проекта и добавь эндпоинт экспорта в src/api.py"
    родной = ids(промпт, "claude-opus-5-5")
    в_среде = ids(промпт, "claude-opus-5-5", "antigravity")
    assert "claude-context-file" not in в_среде or "claude-context-file" not in родной
    assert "antigravity-context-file" in в_среде
    assert "antigravity-context-file" not in родной


def test_правило_вендора_модели_важнее_правила_среды():
    """У Claude своё правило про проверку: правило среды на ту же проверку молчит."""
    промпт = "Переделай модуль оплаты: вынеси расчёт комиссии и обнови вызовы"
    claude = ids(промпт, "claude-opus-5", "antigravity")
    gemini = ids(промпт, "gemini-4-neon", "antigravity")
    assert "antigravity-runnable-check" not in claude
    assert "antigravity-runnable-check" in gemini


def test_antigravity_дописывает_плейсхолдер_проверки():
    r = build_report("Переделай модуль оплаты: вынеси расчёт комиссии и обнови вызовы",
                     "gemini-4-neon", surface="antigravity")
    assert "antigravity-runnable-check" in r["applied"]
    assert "npm test, pytest или /browser" in r["improved"]


@pytest.mark.parametrize("промпт,команда", [
    ("Спроектируй архитектуру очереди задач и предложи план", "/plan"),
    ("Переведи авторизацию на OAuth и не останавливайся, пока все тесты не пройдут", "/goal"),
    ("Каждое утро проверяй новые issues и пиши сводку", "/schedule"),
    ("Проведи аудит безопасности по всему проекту", "/swarm"),
])
def test_antigravity_команды_под_форму(промпт, команда):
    h = build_report(промпт, "gemini-4-neon", surface="antigravity")["harness"]
    assert h["cli"] == "Antigravity"
    assert h["command"].startswith(команда)


def test_dsh_команды_под_форму():
    h = build_report("Переведи авторизацию на OAuth и не останавливайся, пока все тесты не пройдут",
                     "claude-opus-5", surface="dsh")["harness"]
    assert h["cli"] == "DeepSeek Harness"
    assert h["command"].startswith("/goal")


def test_effort_в_antigravity_командой_среды():
    r = build_report("Переведи авторизацию на OAuth и не останавливайся, пока все тесты не пройдут",
                     "gemini-4-neon", surface="antigravity")
    e = r["effort"]
    assert e["cli"] == "Antigravity CLI"
    assert e["command"] == "/effort %s" % e["level"]


def test_effort_уровень_которого_нет_в_среде_подгоняется():
    """Ultra у Codex есть, а в Antigravity нет: уровень опускается и это сказано."""
    target = {"family": "openai", "generation": "gpt-6-astra", "surface_id": "antigravity"}
    e = recommend_effort(target, "workflow")
    assert e["level"] in catalog.load_surface("antigravity")["effort"]["levels"]
    assert e.get("surface_note")


def test_среда_попадает_в_карточку_воспроизводимости():
    r = build_report("Добавь эндпоинт экспорта", "gemini-4-neon", surface="antigravity")
    assert r["meta"]["surface"] == "antigravity"
    assert build_report("Добавь эндпоинт экспорта", "gemini-4-neon")["meta"]["surface"] == "—"


def test_самопроверка_видит_ту_же_среду():
    from nativeprompt.explain import verify_delta
    r = build_report("Переделай модуль оплаты: вынеси расчёт комиссии и обнови вызовы",
                     "gemini-4-neon", surface="antigravity")
    assert not verify_delta(r)["introduced"]


def _cli(*args):
    return subprocess.run([sys.executable, "-m", "nativeprompt", *args],
                          capture_output=True, text=True)


def test_cli_флаг_cli():
    p = _cli("improve", "Спроектируй архитектуру очереди задач", "--model", "gemini-4-neon",
             "--cli", "antigravity", "--json")
    assert p.returncode == 0, p.stderr
    отчёт = json.loads(p.stdout)
    assert отчёт["target"]["surface_id"] == "antigravity"
    assert отчёт["harness"]["command"].startswith("/plan")


def test_cli_незнакомая_среда_не_молчит():
    p = _cli("improve", "Добавь эндпоинт", "--model", "gemini-4-neon", "--cli", "vscode")
    assert p.returncode == 2
    assert "antigravity" in p.stderr


def test_cli_rules_показывает_среду():
    p = _cli("rules", "antigravity")
    assert p.returncode == 0
    assert "/goal" in p.stdout and "/effort" in p.stdout


def test_audit_со_средой(tmp_path):
    f = tmp_path / "prompt.md"
    f.write_text("Перед ответом подумай как следует.\n", encoding="utf-8")
    p = _cli("audit", str(f), "--model", "gemini-4-neon", "--cli", "antigravity", "--json")
    assert p.returncode == 0, p.stderr
    res = json.loads(p.stdout)
    assert res["target"]["surface_id"] == "antigravity"
    assert any(x["id"] == "gemini4-thinking-level" for x in res["findings"])


@pytest.mark.parametrize("среда,путь", [
    ("antigravity", (".gemini", "config", "skills")),
    ("dsh", (".agents", "skills")),
    ("claude", (".claude", "skills")),
])
def test_навык_ставится_в_каталог_среды(tmp_path, среда, путь):
    import os
    env = dict(os.environ, HOME=str(tmp_path))
    p = subprocess.run([sys.executable, "-m", "nativeprompt", "install", "--for", среда],
                       capture_output=True, text=True, env=env)
    assert p.returncode == 0, p.stderr
    assert tmp_path.joinpath(*путь, "nativeprompt", "SKILL.md").exists()
