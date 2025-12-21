import cv2
import os
import numpy as np

# input folder
input_path = r''
# output folder
output_path = r''


if not os.path.exists(output_path):
    os.makedirs(output_path)


for filename in os.listdir(input_path):
    if filename.endswith('.png'):

        binary_image_path = os.path.join(input_path, filename)
        binary_image = cv2.imread(binary_image_path,cv2.IMREAD_ANYCOLOR | cv2.IMREAD_ANYDEPTH)
        binary_image = cv2.imread(binary_image_path)
        # convert 0 to [0, 0, 0]，convert 1 to [255, 255, 255]
        black_white_image = np.where(binary_image[..., None] == 0, 255, 0).astype(np.uint8)
        binary_image[binary_image != 0] = 255
        #binary_image = np.expand_dims(binary_image,-1)
        # black_white_image = np.repeat(binary_image, 3, axis=-1)  

        # save images
        output_image_path = os.path.join(output_path, filename)
        cv2.imwrite(output_image_path, binary_image)

        print(f'Processed and saved: {output_image_path}')

print('All images have been processed and saved.')

