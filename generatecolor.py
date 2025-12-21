import cv2
import os
import numpy as np

# 输入路径（存放二值图像的文件夹）
input_path = r'F:\desktop\nnUNet-master\DataSet\nnUNet_raw\Dataset600_DSA\1221test'
# 输出路径（保存伪彩图的文件夹）
output_path = r'F:\desktop\nnUNet-master\DataSet\nnUNet_raw\Dataset600_DSA\1221test'

# 如果输出路径不存在，则创建
if not os.path.exists(output_path):
    os.makedirs(output_path)

# 遍历输入路径下的所有PNG文件
for filename in os.listdir(input_path):
    if filename.endswith('.png'):
        # 读取二值图像
        binary_image_path = os.path.join(input_path, filename)
        binary_image = cv2.imread(binary_image_path,cv2.IMREAD_ANYCOLOR | cv2.IMREAD_ANYDEPTH)
        binary_image = cv2.imread(binary_image_path)
        #将0转换为黑色 [0, 0, 0]，1转换为白色 [255, 255, 255]
        black_white_image = np.where(binary_image[..., None] == 0, 255, 0).astype(np.uint8)
        binary_image[binary_image != 0] = 255
        #binary_image = np.expand_dims(binary_image,-1)
        # black_white_image = np.repeat(binary_image, 3, axis=-1)  # 单通道扩展为三通道

        # 保存三通道黑白图
        output_image_path = os.path.join(output_path, filename)
        cv2.imwrite(output_image_path, binary_image)

        print(f'Processed and saved: {output_image_path}')

print('All images have been processed and saved.')
