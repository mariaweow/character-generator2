"""Консольный интерфейс генератора персонажей."""
import argparse
import random

from character import RACES, CLASSES, generate


def main():
    p = argparse.ArgumentParser(description="Генератор персонажей для фэнтезийной RPG")
    p.add_argument("--race", choices=list(RACES), help="раса (по умолчанию случайная)")
    p.add_argument("--cls", choices=list(CLASSES), help="класс (по умолчанию случайный)")
    p.add_argument("--level", type=int, default=1, help="уровень, 1-20")
    p.add_argument("--count", type=int, default=1, help="сколько персонажей создать")
    p.add_argument("--seed", type=int, help="зерно генератора для повторяемости")
    p.add_argument("--json", action="store_true", help="вывести в формате JSON")
    p.add_argument("--save", metavar="ФАЙЛ", help="сохранить результат в файл")
    args = p.parse_args()

    rng = random.Random(args.seed)
    try:
        chars = [generate(args.race, args.cls, args.level, rng) for _ in range(args.count)]
    except ValueError as err:
        p.error(str(err))
    sep = ",\n" if args.json else "\n\n"
    text = sep.join(c.to_json() if args.json else c.to_text() for c in chars)
    if args.json and args.count > 1:
        text = "[\n" + text + "\n]"
    print(text)
    if args.save:
        with open(args.save, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"\nСохранено в {args.save}")


if __name__ == "__main__":
    main()
