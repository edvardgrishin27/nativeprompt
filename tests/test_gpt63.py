"""GPT-6.3 Astra: поколение, свои правила по гайду вендора, уровень усилий.

До 0.13.0 модель `gpt-6.3-astra` молча узнавалась как GPT-6 Astra (по слову
«astra») и получала правила чужого гайда. Здесь пины на то, что у 6.3 свой
набор и что правила GPT-6 и GPT-6.2 к ней не прилипают.
"""
import json

import pytest

from nativeprompt import catalog
from nativeprompt.detect import resolve
from nativeprompt.effort import recommend_effort
from nativeprompt.explain import build_report

ГАЙД = "https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra"


def ids(prompt, model):
    return {f["id"] for f in build_report(prompt, model)["findings"]}


@pytest.mark.parametrize("model", [
    "gpt-6.3-astra", "GPT-6.3 Astra", "gpt-6-3-astra", "gpt-6.3", "gpt6.3",
])
def test_модель_узнаётся(model):
    r = resolve(model)
    assert r["family"] == "openai"
    assert r["generation"] == "gpt-6.3-astra"


@pytest.mark.parametrize("model,gen", [
    ("gpt-6.2-astra", "gpt-6.2-astra"), ("gpt-6.2-sol", "gpt-6.2-sol"),
    ("gpt-6-astra", "gpt-6-astra"), ("astra", "gpt-6-astra"),
])
def test_соседние_поколения_не_сдвинулись(model, gen):
    assert resolve(model)["generation"] == gen


def test_правила_прошлых_поколений_не_наследуются():
    """Гайд 6.3 не говорит, что советы 6.2 или 6 к ней применимы."""
    scopes = catalog.scopes_for("openai", "gpt-6.3-astra")
    assert scopes == {"gpt-6.3-astra"}
    промпт = "Сделай лендинг для кофейни с меню и формой брони"
    на_63 = ids(промпт, "gpt-6.3-astra")
    assert not any(i.startswith(("gpt62-", "astra-")) for i in на_63)


def test_каждое_правило_ведёт_на_раздел_гайда():
    rules = [r for r in catalog.load_family("openai")["rules"] if r["scope"] == "gpt-6.3-astra"]
    assert len(rules) == 6
    for r in rules:
        assert r["source"].startswith(ГАЙД + "#"), r["id"]
        assert r["id"].startswith("gpt63-")


def test_гайд_в_манифесте_самообновления():
    assert ГАЙД + ".md" in catalog.load_sources()["families"]["openai"]["docs"]


def test_проверка_и_блокировка_заменяют_общий_совет_codex():
    промпт = "Переведи авторизацию на OAuth, пока все тесты не пройдут"
    на_63 = ids(промпт, "gpt-6.3-astra")
    assert "gpt63-verify-and-finish" in на_63
    assert "codex-autonomy" not in на_63


def test_проверка_не_дублируется_при_повторе():
    r = build_report("Переведи авторизацию на OAuth и не останавливайся, пока все тесты не пройдут",
                     "gpt-6.3-astra")
    assert "gpt63-verify-and-finish" in r["applied"]
    второй = build_report(r["improved"], "gpt-6.3-astra")
    assert второй["improved"].count("определи, как проверишь результат") == 1


def test_обновления_по_ходу_на_долгой_работе():
    r = build_report("Переведи авторизацию на OAuth, пока все тесты не пройдут", "gpt-6.3-astra")
    assert "gpt63-progress-updates" in r["applied"]
    assert "раз в минуту" in r["improved"]


def test_короткая_правка_без_обновлений():
    assert "gpt63-progress-updates" not in ids("Исправь опечатку в README", "gpt-6.3-astra")


@pytest.mark.parametrize("промпт", [
    "Пиши чистый код. Переделай модуль оплаты в src/pay.py",
    "Follow best practices and refactor the billing module",
    "Сделай современный дизайн страницы тарифов",
    "Без списков и заголовков: объясни, как устроен кэш",
])
def test_общие_указания_про_стиль(промпт):
    assert "gpt63-retest-broad-instructions" in ids(промпт, "gpt-6.3-astra")


@pytest.mark.parametrize("промпт", [
    "Верни ответ в JSON по схеме из docs/schema.json",
    "Сделай dry run миграции и покажи план",
    "Переведи авторизацию на OAuth",
])
def test_конкретный_формат_не_общее_указание(промпт):
    assert "gpt63-retest-broad-instructions" not in ids(промпт, "gpt-6.3-astra")


def test_общие_указания_только_предупреждение():
    промпт = "Пиши чистый код. Переделай модуль оплаты в src/pay.py"
    r = build_report(промпт, "gpt-6.3-astra")
    assert "gpt63-retest-broad-instructions" not in r["applied"]
    assert "Пиши чистый код" in r["improved"]


def test_читатель_и_цель_текста():
    r = build_report("Напиши письмо клиенту о переносе сроков поставки", "gpt-6.3-astra")
    assert "gpt63-audience" in r["applied"]
    assert "‹" in r["improved"]


@pytest.mark.parametrize("промпт", [
    "Сделай анимацию солнечной системы на three.js",
    "Build a WebGL animation of falling leaves for the landing page",
])
def test_анимация(промпт):
    r = build_report(промпт, "gpt-6.3-astra")
    assert "gpt63-animation" in r["applied"]
    assert "между кадрами" in r["improved"]


def test_анимации_нет_без_анимации():
    assert "gpt63-animation" not in ids("Переделай модуль оплаты в src/pay.py", "gpt-6.3-astra")


def test_ассистент_оценивает_возражения():
    промпт = "Ты ассистент поддержки интернет-магазина, отвечай вежливо"
    r = build_report(промпт, "gpt-6.3-astra")
    assert "gpt63-independent-judgment" in r["applied"]
    assert "gpt63-independent-judgment" not in ids(промпт, "gpt-6.2-astra")


def test_правила_63_не_действуют_на_других_моделях():
    промпт = "Сделай анимацию солнечной системы на three.js"
    for model in ("gpt-6.2-astra", "gpt-6-astra", "gpt-5.6"):
        assert not any(i.startswith("gpt63-") for i in ids(промпт, model)), model


def test_уровень_усилий_без_выдуманного_списка():
    rec = recommend_effort(resolve("gpt-6.3-astra"), "normal")
    assert rec is not None
    model = catalog.load_family("openai")["effort"]["models"]["gpt-6.3-astra"]
    assert model["levels"] is None and model["default"] is None
    assert "Light" in model["note"] and "Persistent" in model["note"]
    assert model["note_source"].startswith("https://learn.chatgpt.com/")


def test_заметка_о_режимах_pro_и_ultrafast():
    data = catalog.load_family("openai")
    note = data["generations"]["gpt-6.3-astra"]["note"]
    assert "Pro" in note and "Ultrafast" in note
    assert ГАЙД in data["config_notes_sources"]


def test_правила_сериализуются():
    rules = [r for r in catalog.load_family("openai")["rules"] if r["scope"] == "gpt-6.3-astra"]
    json.dumps(rules, ensure_ascii=False)
