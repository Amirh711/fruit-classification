KNN Data Preparation and Evaluation

1. Dataset Overview

The fruit recognition dataset contains four classes:

- Apple
- Banana
- Pomegranate
- Watermelon

The dataset contains 320 images divided into three subsets.

Dataset Split| Images per Class| Total Images
Train| 56| 224
Validation| 12| 48
Test| 12| 48
Total| 80| 320

2. Input Preparation

Before applying the KNN algorithm, all images are processed using the following steps:

1. Load images from their corresponding class directories.
2. Convert images to RGB format.
3. Resize images to 32 × 32 pixels.
4. Convert pixel values to numerical arrays.
5. Normalize pixel values to the range [0, 1].
6. Flatten each image into a one-dimensional feature vector.

Each image contains 3,072 numerical features.

3. KNN Configuration

The following configuration is used:

- Algorithm: K-Nearest Neighbors
- Number of neighbors: 3
- Distance metric: Euclidean
- Voting method: Uniform

4. Testing Procedure

The trained KNN model is evaluated using the test dataset.

The evaluation process includes:

- Loading the saved model
- Preparing test images
- Predicting fruit classes
- Comparing predictions with actual labels
- Calculating evaluation metrics

5. Evaluation Results

The model was evaluated on 48 test images.

Metric| Result
Accuracy| 52.08%
Macro Precision| 0.61
Macro Recall| 0.52
Macro F1-score| 0.52

The model correctly classified 25 out of 48 test images.

6. Class-wise Results

Class| Precision| Recall| F1-score
Apple| 0.44| 0.67| 0.53
Banana| 0.56| 0.42| 0.48
Pomegranate| 0.44| 0.58| 0.50
Watermelon| 1.00| 0.42| 0.59

7. Conclusion

The KNN algorithm successfully processed the fruit image dataset and produced classification results.

The model achieved 52.08% accuracy on the test dataset.

The results show that pixel-based KNN can recognize some fruit categories effectively, although classification errors remain, especially between visually similar fruit classes.

The evaluation results are saved in "docs/knn_evaluation.txt".
