def hanoi_towers(n, source, destination, auxiliary, towers):
    if n == 1:
        disk = towers[source].pop()
        towers[destination].append(disk)
        print(f"Перемістити диск з {source} на {destination}: {disk}")
        print(f"Проміжний стан: {towers}")
    else:   
        hanoi_towers(n - 1, source, auxiliary, destination, towers)
        
        disk = towers[source].pop()
        towers[destination].append(disk)
        print(f"Перемістити диск з {source} на {destination}: {disk}")
        print(f"Проміжний стан: {towers}")
        
        hanoi_towers(n - 1, auxiliary, destination, source, towers)


def solve_hanoi_towers(n):
    if n <= 0:
        return
    
    towers = {
        'A': list(range(n, 0, -1)),  # [n, n-1, ..., 2, 1]
        'B': [],
        'C': []
    }
  
    print(f"Кількість дисків: {n}")
    print(f"Початковий стан: {towers}")
    print()
    
    hanoi_towers(n, 'A', 'C', 'B', towers)
    
    print(f"Кінцевий стан: {towers}")


def main():
    try:
        n = int(input("Введіть кількість дисків: "))
        solve_hanoi_towers(n)
    except Exception as e:
        print(f"❌ Помилка: {e}")


if __name__ == "__main__":
    main()

