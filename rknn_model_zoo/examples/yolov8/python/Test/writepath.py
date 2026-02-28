import os

def write_image_paths_to_file(folder_name, output_file):
    # 获取当前工作目录
    current_dir = os.getcwd()
    
    # 设置图片文件夹路径
    folder_path = os.path.join(current_dir, folder_name)

    # 检查文件夹是否存在
    if not os.path.exists(folder_path):
        print(f"文件夹 '{folder_name}' 不存在!")
        return
    
    # 获取所有图片文件的路径
    image_paths = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                # 构建相对路径
                relative_path = os.path.relpath(os.path.join(root, file), current_dir)
                image_paths.append(relative_path)

    # 将路径写入文件
    with open(output_file, 'w') as f:
        for path in image_paths:
            f.write(f"{path}\n")

if __name__ == "__main__":
    folder_name = 'subset'  # 图片文件夹名称
    output_file = 'test.txt'  # 输出文件名称

    write_image_paths_to_file(folder_name, output_file)
    print(f"所有图片路径已写入 '{output_file}' 文件中。")
