KNN Data Preparation and Evaluation

1. Dataset Overview

The fruit recognition dataset contains four classes:

Apple

Banana

Pomegranate

Watermelon

The dataset contains 320 images divided into three subsets.

Dataset SplitImages per ClassTotal ImagesTrain56224Validation1248Test1248Total80320 

2. Input Preparation

Before applying the KNN algorithm, all images are processed using the following steps:

Load images from their corresponding class directories.

Convert images to RGB format.

Resize images to 32 × 32 pixels.

Convert pixel values to numerical arrays.

Normalize pixel values to the range [0, 1].

Flatten each image into a one-dimensional feature vector.

Each image contains 3,072 numerical features.

3. KNN Configuration

The following configuration is used:

Algorithm: K-Nearest Neighbors

Number of neighbors: 3

Distance metric: Euclidean

Voting method: Uniform

4. Testing Procedure

The trained KNN model is evaluated using the test dataset.

The evaluation process includes:

Loading the saved model

Preparing test images

Predicting fruit classes

Comparing predictions with actual labels

Calculating evaluation metrics

5. Evaluation Results

The model was evaluated on 48 test images.

MetricResultAccuracy52.08%Macro Precision0.61Macro Recall0.52Macro F1-score0.52 

The model correctly classified 25 out of 48 test images.

6. Class-wise Results

ClassPrecisionRecallF1-scoreApple0.440.670.53Banana0.560.420.48Pomegranate0.440.580.50Watermelon1.000.420.59 

7. Conclusion

The KNN algorithm successfully processed the fruit image dataset and produced classification results.

The model achieved 52.08% accuracy on the test dataset.

The results show that pixel-based KNN can recognize some fruit categories effectively, although classification errors remain, especially between visually similar fruit classes.

The evaluation results are saved in docs/knn_evaluation.txt.
