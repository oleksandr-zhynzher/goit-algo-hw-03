import os
import shutil
import argparse
from pathlib import Path


def copy_files_recursive(source_dir: str, dest_dir: str):

    try:
        if not os.path.isdir(source_dir):
            raise ValueError(f"Вихідна директорія не існує: {source_dir}")
        
        os.makedirs(dest_dir, exist_ok=True)
        
        items = os.listdir(source_dir)
        
        for item in items:
            source_path = os.path.join(source_dir, item)
            
            try:
                if os.path.isdir(source_path):
                    copy_files_recursive(source_path, dest_dir)
                
                elif os.path.isfile(source_path):
                    _, ext = os.path.splitext(item)
                    ext = ext[1:] if ext else 'no_extension'
                    
                    ext_dir = os.path.join(dest_dir, ext)
                    os.makedirs(ext_dir, exist_ok=True)
                    
                    dest_path = os.path.join(ext_dir, item)
                    
                    counter = 1
                    base_dest_path = dest_path
                    while os.path.exists(dest_path):
                        name, ext_file = os.path.splitext(base_dest_path)
                        dest_path = f"{name}_{counter}{ext_file}"
                        counter += 1
                    
                    shutil.copy2(source_path, dest_path)

    except Exception as e:
        print(f"Помилка: {e}")


def main():
    parser = argparse.ArgumentParser(
        description='Рекурсивне копіювання та сортування файлів за розширеннями'
    )
    parser.add_argument(
        'source',
        type=str,
        help='Шлях до вихідної директорії'
    )
    parser.add_argument(
        'dest',
        type=str,
        nargs='?',
        default='dist',
        help='Шлях до директорії призначення (за замовчуванням: dist)'
    )
    
    args = parser.parse_args()
    
    source_dir = os.path.abspath(args.source)
    dest_dir = os.path.abspath(args.dest)
    
    print(f"Вихідна директорія: {source_dir}")
    print(f"Директорія призначення: {dest_dir}")
    
    copy_files_recursive(source_dir, dest_dir)
    
    print("Копіювання завершено!")


if __name__ == "__main__":
    main()

