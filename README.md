# TopNet
This is the official code of parper "Topology-preserving embedded network for peripherally inserted central catheter segmentation in infant and toddler X-rays", our code will update soon.\

Our code is based on [nnU-Net](https://github.com/MIC-DKFZ/nnUNet). Please refer to [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) to process environment setup. Once completed, you can prepare dataset with Figure folder, and testing with checkpoint_best.pth. \

```
nnUNetv2_predict -i (your input foler) -o (output folder) -c 2d -f 0 -d (task id)
```
To visualization of predicted results, please running code generatecolor.py.\
The quantitative results can obtain by running code calmetrics.py.\
