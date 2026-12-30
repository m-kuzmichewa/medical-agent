# -*- coding: utf-8 -*-
"""Учебный агент-помощник педиатра (офлайн, без нейросети).
Извлекает факты из синтетических документов и собирает черновик резюме.
НЕ ставит диагноз и НЕ назначает лечение.
"""
import os
import re

DATA_DIR = "data"

FIELD_PATTERNS = {
    "ФИО пациента": r"Пациент:\s*(.+)",
    "Дата рождения": r"Дата рождения:\s*(.+)",
    "Возраст": r"Возраст:\s*(.+)",
    "Пол": r"Пол:\s*(.+)",
    "Дата поступления": r"Дата поступления:\s*(.+)",
    "Дата выписки": r"Дата выписки:\s*(.+)",
    "Жалобы при поступлении": r"Жалобы при поступлении:\s*(.+)",
    "Диагноз при выписке": r"Диагноз при выписке:\s*(.+)",
    "Проведённое лечение": r"Проведённое лечение:\s*(.+)",
    "Рекомендации": r"Рекомендации:\s*(.+)",
    "Гемоглобин": r"Гемоглобин:\s*(.+)",
    "Лейкоциты": r"Лейкоциты:\s*(.+)",
    "СОЭ": r"СОЭ:\s*(.+)",
    "Тромбоциты": r"Тромбоциты:\s*(.+)",
    "Рост": r"Рост:\s*(.+)",
    "Вес": r"Вес:\s*(.+)",
}

REQUIRED_FIELDS = [
    "ФИО пациента", "Дата рождения", "Возраст", "Пол",
    "Жалобы при поступлении", "Диагноз при выписке",
    "Гемоглобин", "Лейкоциты", "СОЭ", "Тромбоциты",
    "Рост", "Вес",
]


def list_documents():
    if not os.path.isdir(DATA_DIR):
        return []
    return sorted(f for f in os.listdir(DATA_DIR) if f.endswith(".txt"))


def read_document(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_fields(text, source_name):
    found = {}
    for field, pattern in FIELD_PATTERNS.items():
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            found[field] = {"value": m.group(1).strip(), "source": source_name}
    return found


def check_gaps(found_fields):
    return [f for f in REQUIRED_FIELDS if f not in found_fields]


def render_summary(found_fields, gaps):
    lines = ["# ЧЕРНОВИК РЕЗЮМЕ ПАЦИЕНТА (ДЛЯ КОНСИЛИУМА)", "", "## Данные пациента"]
    for field in REQUIRED_FIELDS:
        if field in found_fields:
            v = found_fields[field]
            lines.append(f"- {field}: {v['value']}  [источник: {v['source']}]")
        else:
            lines.append(f"- {field}: данных нет")
    lines += ["", "## Пробелы в данных"]
    if gaps:
        for g in gaps:
            lines.append(f"- {g}: данных нет")
    else:
        lines.append("- пробелов не выявлено")
    lines += ["", "## Границы",
              "- Агент не ставит диагноз и не назначает лечение.",
              "- Черновик подготовлен для врача. Окончательное решение принимает специалист."]
    return "\n".join(lines)


def run_agent():
    print("=== Агент-помощник педиатра (учебный, офлайн) ===")
    docs = list_documents()
    if not docs:
        print("Документы не найдены в папке data/. Данных нет.")
        return
    print(f"Найдено документов: {len(docs)} -> {docs}")
    all_fields = {}
    for doc in docs:
        text = read_document(doc)
        for k, v in extract_fields(text, doc).items():
            if k not in all_fields:
                all_fields[k] = v
    gaps = check_gaps(all_fields)
    print()
    print(render_summary(all_fields, gaps))


if __name__ == "__main__":
    run_agent()
