"""GPT-6.2, Gemini 4 и DeepSeek V4: поколения, правила, уровни усилий."""
import pytest

from nativeprompt import catalog
from nativeprompt.detect import resolve
from nativeprompt.explain import build_report


def ids(prompt, model):
    return {f["id"] for f in build_report(prompt, model)["findings"]}


@pytest.mark.parametrize("model,family,gen", [
    ("gpt-6.2-astra", "openai", "gpt-6.2-astra"),
    ("gpt-6.2-sol", "openai", "gpt-6.2-sol"),
    ("gpt-6.2", "openai", "gpt-6.2"),
    ("gpt-6-astra", "openai", "gpt-6-astra"),
    ("gemini-4-neon", "gemini", "gemini-4-neon"),
    ("gemini-4-carbon", "gemini", "gemini-4-carbon"),
    ("gemini-4-hydrogen", "gemini", "gemini-4-hydrogen"),
    ("gemini-4-argon", "gemini", "gemini-4-argon"),
    ("gemini-2.5-pro", "gemini", "gemini"),
    ("deepseek-v4-pro", "deepseek", "deepseek-v4-pro"),
    ("deepseek-flash", "deepseek", "deepseek-flash"),
    ("deepseek-v4-flash", "deepseek", "deepseek-flash"),
])
def test_модель_узнаётся(model, family, gen):
    r = resolve(model)
    assert r["family"] == family
    assert r["generation"] == gen


def test_gpt62_sol_берёт_правила_astra():
    assert "gpt-6.2-astra" in catalog.scopes_for("openai", "gpt-6.2-sol")
    assert "gpt-6-astra" not in catalog.scopes_for("openai", "gpt-6.2-astra")


@pytest.mark.parametrize("фраза", ["Будь краток.", "Be concise.", "Отвечай лаконично.", "Keep it short."])
def test_gpt62_просьба_о_краткости(фраза):
    промпт = фраза + " Объясни, как устроен модуль оплаты."
    assert "gpt62-concise-revisit" in ids(промпт, "gpt-6.2-sol")
    assert "gpt62-concise-revisit" not in ids(промпт, "gpt-6-astra")


def test_gpt62_отрицание_не_просьба_о_краткости():
    assert "gpt62-concise-revisit" not in ids("Не будь краток, распиши подробно архитектуру.", "gpt-6.2-astra")


def test_gpt62_автономность_заменяет_общий_совет_codex():
    промпт = "Переведи авторизацию на OAuth, пока все тесты не пройдут"
    на_62 = ids(промпт, "gpt-6.2-astra")
    assert "gpt62-act-within-scope" in на_62
    assert "codex-autonomy" not in на_62
    assert "codex-autonomy" in ids(промпт, "gpt-5.6")


def test_gpt62_автономность_не_дублируется_при_повторе():
    r = build_report("Переведи авторизацию на OAuth и не останавливайся, пока все тесты не пройдут",
                     "gpt-6.2-astra")
    второй = build_report(r["improved"], "gpt-6.2-astra")
    assert второй["improved"].count("Не заканчивай ход") == 1


@pytest.mark.parametrize("промпт,rule", [
    ("Переделай модуль оплаты в src/pay.py: вынеси расчёт комиссии и обнови вызовы", "gpt62-code-conventions"),
    ("Сделай лендинг для кофейни с меню и формой брони", "gpt62-frontend-look"),
    ("Напиши письмо клиенту о переносе сроков поставки", "gpt62-audience"),
])
def test_gpt62_плейсхолдеры(промпт, rule):
    r = build_report(промпт, "gpt-6.2-astra")
    assert rule in r["applied"]
    assert "‹" in r["improved"]


def test_gemini4_уровень_мышления_вместо_фразы():
    промпт = "Подумай как следует и найди причину утечки памяти"
    assert "gemini4-thinking-level" in ids(промпт, "gemini-4-neon")
    assert "gemini4-thinking-level" not in ids(промпт, "gemini-2.5-pro")


@pytest.mark.parametrize("model,default,top", [
    ("gemini-4-neon", "high", "xhigh"),
    ("gemini-4-hydrogen", "high", "xhigh"),
    ("gemini-4-carbon", "medium", "high"),
    ("gemini-4-argon", "medium", "high"),
])
def test_gemini4_дефолт_уровня(model, default, top):
    e = build_report("Спроектируй архитектуру очереди задач", model)["effort"]
    assert e["level"] == default and e["is_default"]
    модель = catalog.load_family("gemini")["effort"]["models"][model]
    assert модель["levels"][-1] == top


def test_gemini4_мелкая_правка_на_low():
    e = build_report("Исправь опечатку в README", "gemini-4-neon")["effort"]
    assert e["level"] == "low"


def test_gemini4_без_названной_модели_дефолт_не_угадывается():
    e = build_report("Спроектируй архитектуру очереди задач", "gemini-4")["effort"]
    assert e["level"] is None and e.get("unknown_default")


def test_deepseek_без_своих_правил_но_с_советами_среды():
    data = catalog.load_family("deepseek")
    assert data["rules"] == []
    assert data["default_surface"] == "dsh"
    r = build_report("Всегда используй стиль кода проекта и добавь эндпоинт в src/api.py", "deepseek-v4-pro")
    assert "dsh-context-file" in {f["id"] for f in r["findings"]}
    assert r["harness"]["cli"] == "DeepSeek Harness"
    assert r["effort"] is None
    assert r["meta"]["surface"] == "dsh"


def test_deepseek_план_через_dsh():
    h = build_report("Спроектируй архитектуру очереди задач и предложи план", "deepseek-flash")["harness"]
    assert h["command"].startswith("/plan")
