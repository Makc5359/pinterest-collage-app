# collage_maker.py
from PIL import Image
import os
from animations import apply_animation

def resize_contain(img, target_size, bg_color=(255, 255, 255)):
    """
    Изменяет размер изображения так, чтобы оно полностью помещалось в target_size,
    сохраняя пропорции. Свободное пространство заполняется bg_color.
    Возвращает новое изображение размером target_size.
    """
    img_ratio = img.width / img.height
    target_ratio = target_size[0] / target_size[1]

    if img_ratio > target_ratio:
        # Изображение шире — масштабируем по ширине
        new_width = target_size[0]
        new_height = int(new_width / img_ratio)
    else:
        # Изображение выше — масштабируем по высоте
        new_height = target_size[1]
        new_width = int(new_height * img_ratio)

    # Масштабируем с высоким качеством
    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Создаём холст нужного размера и вставляем изображение по центру
    result = Image.new("RGB", target_size, bg_color)
    offset_x = (target_size[0] - new_width) // 2
    offset_y = (target_size[1] - new_height) // 2
    result.paste(img, (offset_x, offset_y))

    return result

def create_collage(image_paths, output_path, grid=(3,2), collage_size=(1200,1200)):
    """
    Создаёт коллаж с вписыванием изображений в ячейки без обрезки (режим contain).
    Свободное место заливается белым цветом.
    """
    cell_width = collage_size[0] // grid[0]
    cell_height = collage_size[1] // grid[1]
    cell_size = (cell_width, cell_height)

    images = []
    for path in image_paths:
        if path and os.path.exists(path):
            try:
                img = Image.open(path).convert("RGB")
                img = apply_animation(img)
                img = resize_contain(img, cell_size, bg_color=(255, 255, 255))
                images.append(img)
            except Exception as e:
                print(f"Error loading {path}: {e}")
                images.append(Image.new("RGB", cell_size, color="gray"))
        else:
            images.append(Image.new("RGB", cell_size, color="gray"))

    collage = Image.new("RGB", collage_size, color="white")

    for idx, img in enumerate(images):
        if idx >= grid[0] * grid[1]:
            break
        x = (idx % grid[0]) * cell_width
        y = (idx // grid[0]) * cell_height
        collage.paste(img, (x, y))

    collage.save(output_path, quality=95)
    return output_path