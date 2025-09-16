from django.http import HttpResponse
from django.template import loader
import numpy as np
from django.views.decorators.csrf import csrf_exempt
import os
from django.conf import settings
#import tensorflow as tf
import numpy as np

# Load theta values
#theta = [2.5, 1.2, 0.8, 3.4]

theta_file_path = os.path.join(settings.BASE_DIR, 'logistic', 'model_files', 'theta_log.csv')
mean_file_path = os.path.join(settings.BASE_DIR, 'logistic', 'model_files', 'mean_log.csv')
std_file_path = os.path.join(settings.BASE_DIR, 'logistic', 'model_files', 'std_log.csv')

theta = np.loadtxt(theta_file_path, delimiter=',')
mean = np.loadtxt(mean_file_path, delimiter=',')
std = np.loadtxt(std_file_path, delimiter=',')

@csrf_exempt
def logistic(request):
    if request.method == 'POST':
        # Get features from the form
        feature1 = float(request.POST.get('feature1'))
        feature2 = float(request.POST.get('feature2'))

        features = np.array([feature1, feature2])
        print(features)

        mapped_features = mapFeatures(np.array([features[0]]), np.array([features[1]]))
        normalized_features = (mapped_features-mean)/std

        classified_bmi = predict(normalized_features, theta)

        # Pass the result to the template for display
        template_result = loader.get_template('log_result.html')
        return HttpResponse(template_result.render({'classified_bmi': classified_bmi}, request))
    
    template_predict = loader.get_template('logistic_page.html')
    return HttpResponse(template_predict.render())

def mapFeatures(X1, X2):

    degree = 6;
    m = X1.shape
    print(m)
    
    out = np.ones(m);

    for i in range(1, degree+1):
        for j in range (0, i+1):
            newCol = (np.power(X1,(i-j)))*(np.power(X2,j));
            out = np.append(out, newCol, axis=0);

    #out = tf.transpose(out).numpy(); 

    return out; 

def sigmoid(z):
    #print("z shape = " + str(z.shape));
    #m = tf.size(z);
    g = np.zeros(z.shape);
    g = 1/(1+np.exp(-z));
    #print("g shape = " + str(g.shape));
    return g;

def predict(X, theta):
    m = np.size(X, axis=0);
    p = np.zeros([m, 1]);
    p = sigmoid(X@theta) >= 0.5;
    if p == True:
        p = "Normal Weight"
    else:
        p = "Non-normal Weight"
    return p;

