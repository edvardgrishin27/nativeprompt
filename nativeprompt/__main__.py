"""CLI: nativeprompt <команда>.

  improve "<промпт>" [--model M] [--json] [--no-metaprompt] [--verify]
                                                              переписать + объяснить
  detect [--model M]                                          какая модель определилась
  rules [семейство]                                           показать правила + источники
  update [--write] [--timeout N]                              сверить свежесть офиц. доков
"""

import argparse
import io
import json
import re
import os
import sys

from . import __version__, catalog, detect as _detect
from .analyze import normalize_prompt
from .explain import build_report, render_report, render_verify, verify_delta, nothing_to_do
from . import update as _update


def _force_utf8_io():
    """Вывод всегда в UTF-8, независимо от системной кодировки консоли.

    На Windows stdout по умолчанию идёт в системной ANSI (у русской локали cp1251).
    Из-за этого `--json` нарушал спецификацию JSON, которая требует UTF-8, и обычный
    разбор падал. Хуже: символы вне cp1251 — стрелка «→», угловые кавычки «‹›» из
    плейсхолдеров — роняли команду целиком с UnicodeEncodeError, а не портили текст.

    stdin тоже: промпт, поданный через pipe, на Windows иначе читается в cp1251
    (PR #4).

    `errors="replace"` оставлен намеренно: даже на экзотической консоли команда обязана
    доработать до конца, а не упасть на одном символе.
    """
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):      # поток подменён или не поддерживает
                pass


def _read_prompt(arg):
    # `arg.strip()`, а не `arg`: аргумент из одних пробелов — truthy, и такой
    # вызов доходил до отчёта. Промпта в нём нет, а на выходе получался
    # «улучшенный промпт», состоящий из одной нашей же добавки. Из stdin то же
    # самое отсеивалось всегда — теперь обе двери одинаковые.
    if arg and arg.strip():
        return arg
    if not sys.stdin.isatty():
        # `strip()` здесь срезал ведущий отступ первой строки — маркер
        # отступного блока кода. И это была ШТАТНАЯ дверь: SKILL.md предписывает
        # передавать промпт именно через stdin, так что исправление 0.3.1 в
        # обычном сценарии просто не работало.
        data = normalize_prompt(sys.stdin.read())
        if data.strip():
            return data
    return None


#: Куда ставить навык. Пути — из документации сред: Claude Code читает
#: ~/.claude/skills, Antigravity — ~/.gemini/config/skills (общий для
#: приложения и CLI), DeepSeek Harness — <agentsHome>/skills, по умолчанию
#: ~/.agents/skills.
_КАТАЛОГ_НАВЫКОВ = {
    "claude": "~/.claude/skills",
    "antigravity": "~/.gemini/config/skills",
    "dsh": "~/.agents/skills",
}
_ГДЕ_НАВЫК = {
    "claude": "Claude Code (терминал или вкладка Code в приложении)",
    "antigravity": "Antigravity (приложение или CLI agy)",
    "dsh": "DeepSeek Harness",
}


def cmd_install(args):
    """Ставит навык в ~/.claude/skills, чтобы его видели и терминал, и приложение.

    Навык лежит в самом пакете, а не только в репозитории: после `pipx install`
    клона у человека нет, и копировать SKILL.md было неоткуда. Ровно на этом
    спотыкались: ставили пакет, навык не появлялся, и в чате «такого инструмента
    не существует».

    Каталог ~/.claude/skills читают обе среды, поэтому отдельной установки
    под приложение не нужно.
    """
    import shutil

    пакет = os.path.dirname(os.path.abspath(__file__))
    исходник = os.path.join(пакет, "assets", "skill", "SKILL.md")
    if not os.path.exists(исходник):
        # Запуск из клона репозитория, где ассетов ещё нет: берём корневой файл.
        корневой = os.path.join(os.path.dirname(пакет), "SKILL.md")
        if os.path.exists(корневой):
            исходник = корневой
        else:
            print("не нашёл SKILL.md в дистрибутиве", file=sys.stderr)
            return 2

    каталог = os.path.expanduser(args.dir or _КАТАЛОГ_НАВЫКОВ[args.target])
    цель_dir = os.path.join(каталог, "nativeprompt")
    цель = os.path.join(цель_dir, "SKILL.md")

    if os.path.exists(цель) and not args.force:
        print(f"{цель} уже есть. Перезаписать: --force", file=sys.stderr)
        return 1

    os.makedirs(цель_dir, exist_ok=True)
    shutil.copyfile(исходник, цель)
    print(f"✓ навык поставлен: {цель}")
    print()
    print("Дальше в %s просто попросите словами, слэш-команды у навыка нет:"
          % _ГДЕ_НАВЫК[args.target])
    print('    улучши мой промпт: <ваш текст>')
    print()
    print("Инструмент улучшает ПРОМПТЫ. Обычную просьбу «напиши поздравление»")
    print("он не тронет: это не промпт, а задача, и улучшать там нечего.")
    return 0


def _surface_arg(args):
    """`--cli` → id среды. None — среда не задана; False — имя незнакомое
    (сообщение уже напечатано): молча разобрать промпт по правилам родного
    CLI вместо названной среды значило бы дать советы не для той программы."""
    name = getattr(args, "cli", None)
    if not name:
        return None
    sid = catalog.surface_for(name)
    if sid is None:
        print("Среда %r не знакома. Доступны: %s"
              % (name, ", ".join(catalog.load_surfaces())), file=sys.stderr)
        return False
    return sid


def cmd_improve(args):
    prompt = _read_prompt(args.prompt)
    if not prompt:
        print("Дайте промпт: nativeprompt improve \"<текст>\"  (или через stdin).", file=sys.stderr)
        return 2
    surface = _surface_arg(args)
    if surface is False:
        return 2
    report = build_report(prompt, model=args.model, surface=surface)
    # Самопроверка — отдельный шаг за флагом. Без флага её нет вовсе: ни
    # второго прогона, ни лишней строки в выводе, ни нового ключа в --json.
    # У людей вызов хука уже прописан в settings.json, и он обязан работать
    # ровно как раньше.
    # На отчёте с ошибкой (модель не опознана) разбора не было вовсе, и пустые
    # корзины прочитались бы как «инструмент ничего не внёс». Молчим — ровно
    # так же, как молчит текстовая ветка и как убран meta.
    delta = verify_delta(report) if (args.verify and not report.get("error")) else None
    if args.json:
        out = dict(report)                        # не мутируем отчёт
        if delta is not None:
            out["verify"] = delta
        # Скилл ходит через --json и по нему решает, выполнять ли мета-промпт.
        # Без этого ключа ему нечем свериться с CLI, и два пути расходятся.
        if not report.get("error"):
            out["nothing_to_do"] = nothing_to_do(report)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0 if not report.get("error") else 1
    print(render_report(report, show_metaprompt=not args.no_metaprompt))
    if delta is not None and not report.get("error"):
        print(render_verify(delta))
    return 0 if not report.get("error") else 1


def cmd_coverage(args):
    """Сколько правил вендора инструмент закрывает на ВАШИХ промптах.

    Это не оценка качества ответа и не бенчмарк: модель не запускается, ответы
    не сравниваются, слова «лучше» здесь нет. Считается ровно одно — сколько
    официальных рекомендаций промпт нарушал, сколько из них инструмент закрыл
    сам, сколько оставил вам на решение и сколько внёс собственными вставками.
    Последнее число обязано быть нулём: если инструмент вносит находки сам,
    это дефект, а не статистика.

    Величина полностью в наших руках и воспроизводима: одни и те же промпты
    дают один и тот же счёт, потому что внутри нет ни модели, ни сети.
    """
    import collections

    путь = args.file
    try:
        сырое = io.open(путь, encoding="utf-8").read()
    except OSError as e:
        print("Не смог прочитать %s: %s" % (путь, e), file=sys.stderr)
        return 2

    # Два формата. JSON-массив строк — точный: промпт с пустой строкой внутри
    # доедет как есть. Простой текст с разделением пустой строкой — удобный,
    # но такой промпт он разорвёт, и это надо знать заранее.
    if сырое.lstrip().startswith("["):
        try:
            промпты = [str(x).strip() for x in json.loads(сырое) if str(x).strip()]
        except ValueError as e:
            print("Файл похож на JSON, но не разбирается: %s" % e, file=sys.stderr)
            return 2
    else:
        промпты = [b.strip() for b in re.split(r"\n\s*\n", сырое) if b.strip()]
    if not промпты:
        print("В файле %s не нашлось ни одного промпта." % путь, file=sys.stderr)
        return 2

    модели = args.models.split(",") if args.models else [args.model or None]
    счёт = collections.Counter()
    закрытые = collections.Counter()
    прогонов = 0
    внесённые = []

    for м in модели:
        цель = _detect.resolve((м or "").strip() or None)
        # Пустое семейство значит «правил для такой модели нет». Считать по ним
        # покрытие нельзя: находок не будет ни одной, и ноль прочитается как
        # «нарушений нет», хотя разбора просто не было.
        if цель.get("error") or not цель.get("family"):
            print("Модель не опознана: %s" % (м or "(автоопределение)"), file=sys.stderr)
            return 1
        for текст in промпты:
            отчёт = build_report(текст, target=цель)
            if отчёт.get("error"):
                continue
            d = verify_delta(отчёт)
            прогонов += 1
            счёт["закрыто"] += len(d["closed"])
            счёт["оставлено"] += len(d["left"])
            счёт["внесено"] += len(d["introduced"])
            for r in d["closed"]:
                закрытые[r] += 1
            if d["introduced"]:
                внесённые.append((текст[:60], d["introduced"]))

    всего = счёт["закрыто"] + счёт["оставлено"]
    if args.json:
        print(json.dumps({
            "prompts": len(промпты), "models": len(модели), "runs": прогонов,
            "findings": всего, "closed": счёт["закрыто"],
            "left": счёт["оставлено"], "introduced": счёт["внесено"],
            "closed_by_rule": dict(закрытые),
        }, ensure_ascii=False, indent=2))
        return 0 if счёт["внесено"] == 0 else 1

    print("Промптов: %d · моделей: %d · прогонов: %d" % (len(промпты), len(модели), прогонов))
    print("Находок всего: %d" % всего)
    if всего:
        print("  закрыто инструментом: %d (%.0f%%)" % (счёт["закрыто"], 100.0 * счёт["закрыто"] / всего))
        print("  оставлено вам:        %d (%.0f%%)" % (счёт["оставлено"], 100.0 * счёт["оставлено"] / всего))
    print("  внесено инструментом: %d%s" % (счёт["внесено"], "" if счёт["внесено"] == 0 else "   ← это дефект"))
    if закрытые:
        print("\nЧто именно закрывает:")
        for r, n in закрытые.most_common():
            print("  %4d  %s" % (n, r))
    for текст, ids in внесённые:
        print("\n  ВНЕСЕНО на «%s…»: %s" % (текст, ", ".join(ids)))
    print("\nЭто счёт правил, а не оценка качества ответа: модель не запускалась.")
    return 0 if счёт["внесено"] == 0 else 1


def cmd_detect(args):
    res = _detect.resolve(args.model)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    if not res.get("family"):
        print("Модель не определена. Задайте --model claude-opus-5 / gpt-5.6 / codex.")
        print("Сигналы: env ANTHROPIC_MODEL/OPENAI_MODEL, ~/.claude/settings.json, ~/.codex/config.toml.")
        return 1
    gen = (" · " + res["generation"]) if res.get("generation") else ""
    print("Модель: %s%s" % (res.get("model_id") or res["family"], gen))
    print("Семейство/CLI: %s (%s)" % (res["family"], res.get("cli", "")))
    print("Определено: %s" % res.get("source", "—"))
    return 0


def cmd_rules(args):
    fam = args.family
    surfaces = []
    if fam:
        if catalog.family_for(fam) is None and catalog.surface_for(fam):
            _print_surface(catalog.surface_for(fam))
            return 0
        fam = catalog.family_for(fam) or fam
        families = [fam]
    else:
        families = catalog.available_families()
        surfaces = list(catalog.load_surfaces())
    for family in families:
        try:
            data = catalog.load_family(family)
        except catalog.RulesError as e:
            print(str(e), file=sys.stderr)
            return 1
        print("=" * 66)
        print("%s — %s  (версия правил: %s)" % (data.get("display", family), data.get("vendor", ""), data.get("rules_version", "?")))
        print(data.get("surface", ""))
        print("=" * 66)

        gens = data.get("generations", {})
        if gens:
            print("\nМОДЕЛИ, КОТОРЫЕ ИНСТРУМЕНТ ЗНАЕТ (%d):" % len(gens))
            own = [g for g, v in gens.items() if v.get("doc")]
            for gid, g in gens.items():
                if g.get("doc"):
                    mark, tail = "★", "своя страница правил у вендора"
                elif g.get("rules_of"):
                    mark, tail = "↳", "правила от %s (так решил вендор)" % g["rules_of"]
                else:
                    mark, tail = "·", "своей страницы нет — правила семейства"
                print("  %s %-12s %-22s %s" % (mark, gid, g.get("label", ""), tail))
            print("  ─ ★ %d из %d моделей имеют собственные правила; остальные работают"
                  % (len(own), len(gens)))
            print("    на правилах семейства — они НЕ выдуманы, их просто не публиковал вендор.")
            print("    Незнакомая новая модель тоже получит правила семейства, а не откажет.")

        print("\nПРАВИЛА:")
        if not data.get("rules"):
            print("  своих правил нет: %s" % data.get("coverage_note", "вендор правил промптинга не публикует."))
        for r in data.get("rules", []):
            scope = "" if r.get("scope") == "family" else ("  [%s]" % r["scope"])
            print("• %s%s" % (r["title"], scope))
            print("  %s" % r["source"])
        h = data.get("harness")
        if h:
            print("\nХАРНЕСС (%s): когда какая команда" % h.get("cli", ""))
            for c in h.get("commands", []):
                print("  [%s] %s → %s" % (c.get("when"), c.get("title"), c.get("command")))
                print("      %s" % c.get("source"))
        e = data.get("effort")
        if e:
            _print_effort(e, data.get("generations", {}))
        print("")
        if data.get("default_surface") and data["default_surface"] not in surfaces:
            _print_surface(data["default_surface"])
    for sid in surfaces:
        _print_surface(sid)
    return 0


def _print_surface(sid):
    """Среда запуска: с какими моделями работает, какой файл правил читает,
    какие команды под какую форму задачи и как ставится уровень усилий."""
    data = catalog.load_surface(sid)
    print("=" * 66)
    print("СРЕДА %s — %s  (--cli %s)" % (data["display"], data.get("vendor", ""), sid))
    print(data.get("summary", ""))
    print("=" * 66)
    print("Модели: %s" % data.get("models", ""))
    print("Файл правил проекта: %s" % data.get("context_file", ""))
    if data.get("rules"):
        print("\nПРАВИЛА СРЕДЫ (добавляются к правилам модели):")
        for r in data["rules"]:
            print("• %s" % r["title"])
            print("  %s" % r["source"])
    h = data.get("harness")
    if h:
        print("\nХАРНЕСС (%s): когда какая команда" % h.get("cli", ""))
        for c in h.get("commands", []):
            print("  [%s] %s → %s" % (c.get("when"), c.get("title"), c.get("command")))
            print("      %s" % c.get("source"))
    e = data.get("effort")
    if e:
        print("\nУРОВЕНЬ УСИЛИЙ (%s): %s" % (e["cli"], e["set"]["command"].format(level="<уровень>")))
        print("  уровни среды: %s" % " · ".join(e["levels"]))
        print("  %s" % e["set"]["how"])
        print("      %s" % e["set"]["source"])
    print("")


def _print_effort(e, gens):
    """Таблица уровней усилий семейства: что значит уровень, у каких моделей какие
    уровни и какой дефолт, какой уровень инструмент советует под форму задачи."""
    print("\nУРОВЕНЬ УСИЛИЙ (%s): %s" % (e["cli"], e["set"]["command"].format(level="<уровень>")))
    for g in e.get("levels_guide", []):
        print("  %-10s %s" % (g["level"], g["text"]))
    if e.get("levels_guide_source"):
        print("      %s" % e["levels_guide_source"])
    print("  Уровни по моделям (* — %s):" % e.get("default_mark", "дефолт"))
    for gid, m in e["models"].items():
        имя = (gens.get(gid) or {}).get("label", gid)
        if m["levels"] is None:
            print("    %-22s список уровней вендор не публикует%s"
                  % (имя, "; стартовый: %s" % m["default"] if m["default"] else ""))
            continue
        if not m["levels"]:
            print("    %-22s effort нет" % имя)
            continue
        print("    %-22s %s" % (имя, " · ".join(l + ("*" if l == m["default"] else "") for l in m["levels"])))
    print("      %s" % e["levels_source"])
    print("  Совет под форму задачи:")
    основа = e.get("default_mark", "дефолт модели")
    for форма, совет in e["by_shape"].items():
        уровень = основа if совет["level"] == "default" else совет["level"]
        if совет.get("floor"):
            уровень += ", не ниже стартового"
        print("    %-9s → %s" % (форма, уровень))
        print("      %s" % совет["source"])


def cmd_update(args):
    res = _update.update(write=args.write, timeout=args.timeout)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(_update.render_update(res, show_diff=args.diff))
    # ненулевой код, если нужны действия (для CI)
    return 1 if res["summary"]["action_needed"] and not args.write else 0


def cmd_audit(args):
    from .audit import audit_paths, render_audit
    surface = _surface_arg(args)
    if surface is False:
        return 2
    res = audit_paths(args.paths, model=args.model, surface=surface)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render_audit(res))
    # Опечатка в пути — ошибка всегда: иначе CI молча проверил бы ничего.
    if res.get("error") or res.get("missing"):
        return 1
    # По умолчанию находки — совет, а не ошибка: код 0. В CI ставят
    # --fail-on any, и тогда каждая неотмеченная строка и каждый файл,
    # который не удалось прочитать, роняют job.
    return 1 if args.fail_on == "any" and (res["findings"] or res["skipped"]) else 0


def cmd_migrate(args):
    from .migrate import migrate, render_migrate
    res = migrate(args.src, args.dst)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render_migrate(res))
    return 1 if res.get("error") else 0


def build_parser():
    p = argparse.ArgumentParser(
        prog="nativeprompt",
        description="Перепиши промпт под родной диалект твоей модели (Claude Code / Codex / Gemini / DeepSeek, а также в Antigravity и DeepSeek Harness) по офиц. правилам вендора — и объясни почему.",
    )
    p.add_argument("--version", action="version", version="nativeprompt " + __version__)
    sub = p.add_subparsers(dest="command")

    pi = sub.add_parser("improve", help="переписать промпт под текущую модель + объяснить")
    pi.add_argument("prompt", nargs="?", help="текст промпта (или из stdin)")
    pi.add_argument("--model", help="целевая модель: claude-opus-5 / gpt-5.6 / codex …")
    pi.add_argument("--cli", help="среда запуска, если это не родной CLI модели: antigravity | dsh")
    pi.add_argument("--json", action="store_true", help="выдать отчёт как JSON")
    pi.add_argument("--no-metaprompt", action="store_true", help="без блока мета-промпта")
    pi.add_argument("--verify", action="store_true",
                    help="прогнать детекторы по собственному результату: закрыто / оставлено вам / внесено инструментом")
    pi.set_defaults(func=cmd_improve)

    pd = sub.add_parser("detect", help="показать, какая модель определилась")
    pd.add_argument("--model", help="переопределить явно")
    pd.add_argument("--json", action="store_true")
    pd.set_defaults(func=cmd_detect)

    pr = sub.add_parser("rules", help="показать правила + источники")
    pr.add_argument("family", nargs="?", help="claude | codex | gemini | deepseek | grok | kimi | qwen, или среда: antigravity | dsh (по умолчанию — все)")
    pr.set_defaults(func=cmd_rules)

    pc = sub.add_parser("coverage", help="сколько правил закрывается на ваших промптах")
    pc.add_argument("file", help="файл с промптами, разделёнными пустой строкой")
    pc.add_argument("--model", help="одна модель")
    pc.add_argument("--models", help="несколько моделей через запятую")
    pc.add_argument("--json", action="store_true")
    pc.set_defaults(func=cmd_coverage)

    pin = sub.add_parser("install", help="поставить навык для Claude Code и приложения")
    pin.add_argument("--for", dest="target", choices=sorted(_КАТАЛОГ_НАВЫКОВ), default="claude",
                     help="для какой среды ставить навык: claude (по умолчанию), antigravity, dsh")
    pin.add_argument("--dir", help="куда ставить (по умолчанию каталог навыков выбранной среды)")
    pin.add_argument("--force", action="store_true", help="перезаписать существующий")
    pin.set_defaults(func=cmd_install)

    pa = sub.add_parser("audit", help="проверить CLAUDE.md, AGENTS.md, скиллы и память: файл:строка: правило")
    pa.add_argument("paths", nargs="+", help="файлы или каталоги")
    pa.add_argument("--model", help="целевая модель: claude-fable-5-2 / gpt-6.1-sol …")
    pa.add_argument("--cli", help="среда запуска, если это не родной CLI модели: antigravity | dsh")
    pa.add_argument("--json", action="store_true")
    pa.add_argument("--fail-on", choices=["never", "any"], default="never",
                    help="any — код 1 при любой находке (для CI и pre-commit)")
    pa.set_defaults(func=cmd_audit)

    pm = sub.add_parser("migrate", help="что меняется при переходе с одной модели на другую")
    pm.add_argument("--from", dest="src", required=True, help="модель, с которой переходите")
    pm.add_argument("--to", dest="dst", required=True, help="модель, на которую переходите")
    pm.add_argument("--json", action="store_true")
    pm.set_defaults(func=cmd_migrate)

    pu = sub.add_parser("update", help="сверить свежесть офиц. доков (self-update)")
    pu.add_argument("--write", action="store_true", help="записать снимки (после ревью правил)")
    pu.add_argument("--diff", action="store_true",
                    help="показать, ЧТО именно изменилось в доке вендора (было → стало)")
    pu.add_argument("--timeout", type=int, default=20)
    pu.add_argument("--json", action="store_true")
    pu.set_defaults(func=cmd_update)

    return p


def main(argv=None):
    _force_utf8_io()
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
