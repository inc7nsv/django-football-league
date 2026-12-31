from io import BytesIO
from uuid import uuid4

from PIL import Image, ImageOps, UnidentifiedImageError

from django.core.files.base import ContentFile
from django.core.exceptions import ValidationError


def process_image(
    image_file,
    size=(256, 256),
    mode="contain",
    output_format="PNG"
):

    # Проверяем размер файла
    if image_file.size > 10 * 1024 * 1024:
        raise ValidationError(
            "Размер изображения не должен превышать 10 МБ."
        )

    try:
        image_file.seek(0)

        with Image.open(image_file) as source:

            # Проверяем разрешение изображения
            if source.width * source.height > 25_000_000:
                raise ValidationError(
                    "Слишком большое разрешение изображения."
                )

            # Исправляем ориентацию
            image = ImageOps.exif_transpose(source)

            # Преобразуем цветовой режим
            image = image.convert("RGBA")

            # Изменяем размер изображения
            if mode == "contain":

                image = ImageOps.contain(
                    image,
                    size,
                    method=Image.Resampling.LANCZOS
                )

                canvas = Image.new(
                    "RGBA",
                    size,
                    (0, 0, 0, 0)
                )

                x = (size[0] - image.width) // 2
                y = (size[1] - image.height) // 2

                canvas.paste(image, (x, y))

                image = canvas

            elif mode == "fit":

                image = ImageOps.fit(
                    image,
                    size,
                    method=Image.Resampling.LANCZOS
                )

            else:
                raise ValidationError(
                    "Неизвестный способ обработки изображения."
                )

            # Создаём буфер в оперативной памяти
            buffer = BytesIO()

            # Сохраняем изображение в нужном формате
            if output_format == "PNG":

                image.save(
                    buffer,
                    format="PNG",
                    optimize=True
                )

                extension = "png"

            elif output_format == "WEBP":

                background = Image.new(
                    "RGB",
                    image.size,
                    (255, 255, 255)
                )

                background.paste(
                    image,
                    (0, 0),
                    image.getchannel("A")
                )

                background.save(
                    buffer,
                    format="WEBP",
                    quality=85,
                    method=4
                )

                extension = "webp"

            else:
                raise ValidationError(
                    "Неподдерживаемый формат сохранения."
                )

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError
    ):
        raise ValidationError(
            "Не удалось обработать изображение."
        )

    # Генерируем уникальное имя файла
    filename = f"{uuid4().hex}.{extension}"

    # Возвращаем обработанное изображение
    return ContentFile(
        buffer.getvalue(),
        name=filename
    )