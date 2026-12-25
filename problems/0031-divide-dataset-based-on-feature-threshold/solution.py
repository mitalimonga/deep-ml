import numpy as np

def divide_on_feature(X, feature_i, threshold):
    # Your code here
    greater_thresh = X[X[:,feature_i]>= threshold]
    less_thresh = X[X[:,feature_i]< threshold]

    return [greater_thresh,less_thresh]
    pass