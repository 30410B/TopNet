# TopNet
This is the official code of parper "Topology-preserving embedded network for peripherally inserted central catheter segmentation in infant and toddler X-rays".  

Our code is based on [nnU-Net](https://github.com/MIC-DKFZ/nnUNet). Please refer to [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) to process environment setup.  
Download pretrained model in [Google drive](https://drive.google.com/file/d/1zCO5lID0ylf4q6heRJbIw9FTZt5QhZL2/view?usp=drive_link). Once completed, you can prepare dataset with Figure folder, and testing with checkpoint_best.pth. The testing code is:
```
nnUNetv2_predict -i (your input foler) -o (output folder) -c 2d -f 0 -d (task id)
```
To visualize of predicted results, please running code generatecolor.py.  
The quantitative results can obtain by running code calmetrics.py.  
