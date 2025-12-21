import cv2
import os
import numpy as np


def calculate_metrics(pred, true):
    tp = np.sum(np.logical_and(pred == 1, true == 1))
    fp = np.sum(np.logical_and(pred == 1, true == 0))
    fn = np.sum(np.logical_and(pred == 0, true == 1))
    tn = np.sum(np.logical_and(pred == 0, true == 0))

    accuracy = (tp + tn) / (tp + fp + fn + tn)
    precision = tp / (tp + fp) if (tp + fp) != 0 else 0
    recall = tp / (tp + fn) if (tp + fn) != 0 else 0
    dice = (2 * tp) / (2 * tp + fp + fn) if (2 * tp + fp + fn) != 0 else 0  # 新增 Dice 计算
    iou = np.sum(np.logical_and(pred, true)) / np.sum(np.logical_or(pred, true)) if np.sum(np.logical_or(pred, true)) != 0 else 0


    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) != 0 else 0
    sen = recall  # Sensitivity is the same as recall
    spc = tn / (tn + fp) if (tn + fp) != 0 else 0  # Specificity



    return accuracy, precision, recall, dice, iou,f1, spc

def load_images_from_folder(folder):
    images = []
    filenames = []
    for filename in os.listdir(folder):
        img = cv2.imread(os.path.join(folder, filename), cv2.IMREAD_GRAYSCALE)
        img = img/255
        if img is not None:
            images.append(img)
            filenames.append(filename)
    return images ,filenames

pred_images, pred_filenames = load_images_from_folder(r'')
true_images, true_filenames = load_images_from_folder(r'')

# Verify the order of files matches
assert pred_filenames == true_filenames, "Prediction and ground truth filenames do not match"

# Calculate metrics for each image
results = []
for pred, true, filename in zip(pred_images, true_images, pred_filenames):
    accuracy, precision, recall, dice, iou, f1, spc = calculate_metrics(pred, true)
    results.append({
        'filename': filename,
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'dice': dice,
        'iou': iou,
        'f1': f1,
        'spc': spc
    })

# Calculate mean metrics
mean_accuracy = np.mean([r['accuracy'] for r in results])
mean_precision = np.mean([r['precision'] for r in results])
mean_recall = np.mean([r['recall'] for r in results])
mean_dice = np.mean([r['dice'] for r in results])
mean_iou = np.mean([r['iou'] for r in results])
mean_f1 = np.mean([r['f1'] for r in results])
mean_spc = np.mean([r['spc'] for r in results])

# Save individual results to text file
output_file = r'test.txt'
with open(output_file, 'w') as f:
    # #Write header
    # f.write("Filename\tAccuracy\tPrecision\tRecall\tDice\tIoU\n")

    #Write individual image results
    for r in results:
        f.write(
            f"{r['filename']}\t{r['accuracy']:.4f}\t{r['precision']:.4f}\t{r['recall']:.4f}\t{r['dice']:.4f}\t{r['iou']:.4f}\n")

    # Write summary statistics
    f.write("\nSummary Statistics:\n")
    f.write(f"Mean Accuracy: {mean_accuracy:.4f}\n")
    f.write(f"Mean Precision: {mean_precision:.4f}\n")
    f.write(f"Mean Recall: {mean_recall:.4f}\n")
    f.write(f"Mean Dice: {mean_dice:.4f}\n")
    f.write(f"Mean IoU: {mean_iou:.4f}\n")

#print(f"Results saved to {output_file}")
print(f'\nMean Accuracy: {mean_accuracy:.4f}')
print(f'Mean Precision: {mean_precision:.4f}')
print(f'Mean Recall: {mean_recall:.4f}')
print(f'Mean Dice: {mean_dice:.4f}')
print(f'Mean IoU: {mean_iou:.4f}')
print(f'Mean f1: {mean_f1:.4f}')
print(f'Mean spc: {mean_spc:.4f}')


