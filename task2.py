import sys
import math


def koch_curve_points(x1, y1, x2, y2, depth):
    if depth == 0:
        return [(x1, y1), (x2, y2)]
    
    dx = x2 - x1
    dy = y2 - y1
    
    p1_x = x1 + dx / 3
    p1_y = y1 + dy / 3
    
    p3_x = x1 + 2 * dx / 3
    p3_y = y1 + 2 * dy / 3
    
    angle = math.atan2(dy, dx) + math.pi / 3
    length = math.sqrt(dx**2 + dy**2) / 3
    p2_x = x1 + dx / 2 + length * math.cos(angle)
    p2_y = y1 + dy / 2 + length * math.sin(angle)
    
    points = []
    points.extend(koch_curve_points(x1, y1, p1_x, p1_y, depth - 1)[:-1])
    points.extend(koch_curve_points(p1_x, p1_y, p2_x, p2_y, depth - 1)[:-1])
    points.extend(koch_curve_points(p2_x, p2_y, p3_x, p3_y, depth - 1)[:-1])
    points.extend(koch_curve_points(p3_x, p3_y, x2, y2, depth - 1))
    
    return points


def draw_line(canvas, x1, y1, x2, y2, width, height):
    steps = max(abs(x2 - x1), abs(y2 - y1))
    if steps == 0:
        steps = 1
    
    for i in range(int(steps) + 1):
        t = i / steps if steps > 0 else 0
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t
        
        ix = int(round(x))
        iy = int(round(y))
        
        if 0 <= ix < width and 0 <= iy < height:
            canvas[iy][ix] = '*'


def draw_koch_snowflake(depth, size=30):
    center_x = size
    center_y = size
    
    height = size * math.sqrt(3) / 2
    
    x1, y1 = center_x, center_y - height * 2/3
    x2, y2 = center_x - size/2, center_y + height * 1/3
    x3, y3 = center_x + size/2, center_y + height * 1/3
    
    all_points = []
    all_points.extend(koch_curve_points(x1, y1, x2, y2, depth)[:-1])
    all_points.extend(koch_curve_points(x2, y2, x3, y3, depth)[:-1])
    all_points.extend(koch_curve_points(x3, y3, x1, y1, depth))
    
    width = size * 2 + 1
    height_arr = size * 2 + 1
    canvas = [[' ' for _ in range(width)] for _ in range(height_arr)]
    
    for i in range(len(all_points) - 1):
        x1, y1 = all_points[i]
        x2, y2 = all_points[i + 1]
        draw_line(canvas, x1, y1, x2, y2, width, height_arr)
    
    for row in canvas:
        print(''.join(row))


if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            depth = int(sys.argv[1])
        else:
            depth_input = input("Введіть рівень рекурсії: ").strip()
            depth = int(depth_input) if depth_input else 3
        
        if depth < 0:
            print("Рівень рекурсії повинен бути невід'ємним числом. Використовується значення за замовчуванням: 3")
            depth = 3
        
        draw_koch_snowflake(depth=depth, size=30)
    except Exception as e:
        print(f"Помилка: {e}")
