"""Загрузка шпаргалок правил (rules/*.json) и выбор семейства по имени модели."""

import json
import os

_RULES_DIR = os.path.join(os.path.dirname(__file__), "rules")
_CACHE = {}


class RulesError(Exception):
    pass


def _rules_path(name):
    return os.path.join(_RULES_DIR, name + ".json")


def available_families():
    """Список доступных семейств (по файлам rules/<family>.json, кроме служебных)."""
    out = []
    for fn in sorted(os.listdir(_RULES_DIR)):
        if fn.endswith(".json") and not fn.startswith("_"):
            out.append(fn[:-5])
    return out


def load_family(family):
    """Загрузить шпаргалку семейства ('claude' | 'openai'). Кэшируется."""
    if family in _CACHE:
        return _CACHE[family]
    path = _rules_path(family)
    if not os.path.exists(path):
        raise RulesError(
            "Нет шпаргалки для семейства %r. Доступны: %s"
            % (family, ", ".join(available_families()))
        )
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    _CACHE[family] = data
    return data


def load_sources():
    """Манифест самообновления (_sources.json)."""
    path = _rules_path("_sources")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def family_for(family_or_alias):
    """Нормализовать вход ('claude code', 'codex', 'gpt', ...) в id семейства."""
    key = (family_or_alias or "").strip().lower()
    if not key:
        return None
    for fam in available_families():
        data = load_family(fam)
        if key == fam:
            return fam
        det = data.get("detect", {})
        for alias in det.get("aliases", []):
            if key == alias.lower():
                return fam
    return None


def scopes_for(family, generation):
    """Какие scope-ключи применимы к этому поколению.

    Вендор иногда прямо пишет, что правила одной модели применимы к другой
    (Mythos 5 ключуется на страницу Fable 5; guidance Opus 4.7 применим к 4.8).
    Такие связи описаны полем "rules_of" в generations — здесь мы их
    разворачиваем, чтобы правило с scope="fable-5" сработало и для mythos-5.
    """
    if not generation:
        return set()
    data = load_family(family)
    gens = data.get("generations", {})
    out, cur, guard = {generation}, generation, 0
    while guard < 5:
        parent = (gens.get(cur) or {}).get("rules_of")
        if not parent or parent in out:
            break
        out.add(parent)
        cur = parent
        guard += 1
    return out


def generation_for(family, model_id):
    """По id/имени модели найти поколение внутри семейства (например 'opus-5')."""
    if not model_id:
        return None
    data = load_family(family)
    m = model_id.strip().lower().replace(" ", "-")
    for gen_id, gen in data.get("generations", {}).items():
        for token in gen.get("match", []):
            if token.lower() in m:
                return gen_id
    return None


# ── Среды запуска (харнессы), не привязанные к одному вендору ─────────
#
# Antigravity запускает и Gemini 4, и Claude; DeepSeek Harness — DeepSeek и
# сторонних провайдеров. Правила промптинга при этом дают модели, а команды
# запуска, файл правил проекта и способ задать уровень усилий — среда. Поэтому
# среда живёт отдельным слоем (`rules/_surfaces.json`) и накладывается поверх
# семейства, когда человек явно сказал, где работает (`--cli antigravity`).


def load_surfaces():
    """Все среды из `_surfaces.json`: {id: данные}. Кэшируется."""
    if "_surfaces" in _CACHE:
        return _CACHE["_surfaces"]
    path = _rules_path("_surfaces")
    if not os.path.exists(path):
        _CACHE["_surfaces"] = {}
        return {}
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f).get("surfaces", {})
    _CACHE["_surfaces"] = data
    return data


def surface_for(name):
    """Имя или синоним среды ('antigravity', 'agy', 'dsh') → id среды или None."""
    key = (name or "").strip().lower()
    if not key:
        return None
    for sid, data in load_surfaces().items():
        if key == sid or key in [a.lower() for a in data.get("aliases", [])]:
            return sid
    return None


def load_surface(surface):
    """Данные среды по id или синониму. Незнакомое имя — RulesError."""
    sid = surface_for(surface)
    if sid is None:
        raise RulesError(
            "Нет среды %r. Доступны: %s" % (surface, ", ".join(load_surfaces()))
        )
    return load_surfaces()[sid]


def rules_for(family, surface=None):
    """Правила, которые действуют для семейства в данной среде.

    Без среды — правила семейства как есть. Со средой два шага:
    1) правила семейства с проверками из `replaces_checks` среды уходят: совет
       «вынесите правила в CLAUDE.md» в Antigravity неверен, там файл другой;
    2) правила среды добавляются, если у семейства нет правила на ту же
       проверку. Совет вендора модели важнее совета среды, и две находки об
       одном и том же человеку не нужны.
    """
    rules = list(load_family(family).get("rules", []))
    if not surface:
        return rules
    data = load_surface(surface)
    replaced = set(data.get("replaces_checks", []))
    rules = [r for r in rules if r.get("check") not in replaced]
    taken = {r.get("check") for r in rules}
    for r in data.get("rules", []):
        if r.get("check") not in taken:
            rules.append(r)
    return rules


def surface_of(family, surface=None):
    """Среда, в которой идёт работа: названная явно или родная для семейства.

    У DeepSeek своего CLI под одно семейство нет: родная среда — DeepSeek
    Harness, а он работает и с чужими моделями. Поэтому семейство ссылается
    на среду (`default_surface`), а не копирует её команды к себе.
    """
    if surface:
        return surface
    if not family:
        return None
    return load_family(family).get("default_surface")
