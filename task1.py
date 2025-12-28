import os
import shutil
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Recursive file sorter")
    parser.add_argument("source", help="Source directory")
    parser.add_argument("destination", nargs="?", default="dist", help="Destination directory")
    return parser.parse_args()


def copy_files_recursive(src, dst):
    try:
        for item in os.listdir(src):
            item_path = os.path.join(src, item)

            if os.path.isdir(item_path):
                copy_files_recursive(item_path, dst)

            elif os.path.isfile(item_path):
                ext = os.path.splitext(item)[1][1:] or "no_extension"
                target_dir = os.path.join(dst, ext)
                os.makedirs(target_dir, exist_ok=True)
                shutil.copy2(item_path, target_dir)

    except Exception as e:
        print(f"Помилка при обробці {src}: {e}")


def main():
    args = parse_args()

    if not os.path.exists(args.source):
        print("Вихідна директорія не існує")
        return

    os.makedirs(args.destination, exist_ok=True)
    copy_files_recursive(args.source, args.destination)
    print("Копіювання завершено")


if __name__ == "__main__":
    main()
