import os
from PIL import Image


def is_valid_image(filepath):
    """
    验证图像文件是否有效
    """
    try:
        with Image.open(filepath) as img:
            img.verify()  # 验证图像文件是否有效
        return True
    except Exception:
        return False


def validate_images_in_directory(directory):
    """
    递归检查指定目录及其子目录中的所有图像文件
    """
    invalid_images = []
    for root, _, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            # 仅检查常见图像文件扩展名
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.gif')):
                if not is_valid_image(filepath):
                    invalid_images.append(filepath)
                    print(f"Invalid or corrupted image found: {filepath}")
    return invalid_images


# 指定目录
directories_to_check = [
    "../datasets/MOT/crowdhuman/Images"
    "../datasets/MOT/DanceTrack/test",
    "../datasets/MOT/DanceTrack/train",
    "../datasets/MOT/DanceTrack/val"
]

# 验证所有目录中的图像
all_invalid_images = []
for directory in directories_to_check:
    print(f"Checking images in directory: {directory}")
    if 'crowdhuman' in directory:
        invalid_images = validate_images_in_directory(directory)
        all_invalid_images.extend(invalid_images)
    elif 'DanceTrack' in directory:
        file_names = os.listdir(directory)
        for file_name in file_names:
            img = os.path.join(directory, file_name, 'img1')
            invalid_images = validate_images_in_directory(img)
            all_invalid_images.extend(invalid_images)

# 输出损坏的图像文件列表
if all_invalid_images:
    print("\nSummary of invalid or corrupted images:")
    for img in all_invalid_images:
        print(img)
else:
    print("\nAll images are valid!")
