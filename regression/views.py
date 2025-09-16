from django.http import HttpResponse
from django.template import loader
import numpy as np
from django.views.decorators.csrf import csrf_exempt
import os
from django.conf import settings

# Load theta values
#theta = [2.5, 1.2, 0.8, 3.4]

theta_file_path = os.path.join(settings.BASE_DIR, 'regression', 'model_files', 'theta_v2.csv')
mean_file_path = os.path.join(settings.BASE_DIR, 'regression', 'model_files', 'mean.csv')
std_file_path = os.path.join(settings.BASE_DIR, 'regression', 'model_files', 'std.csv')

theta = np.loadtxt(theta_file_path, delimiter=',')
mean = np.loadtxt(mean_file_path, delimiter=',')
std = np.loadtxt(std_file_path, delimiter=',')

@csrf_exempt
def regression(request):
    if request.method == 'POST':
        # Get features from the form
        feature1 = float(request.POST.get('feature1'))
        feature2 = float(request.POST.get('feature2'))
        feature3 = float(request.POST.get('feature3'))
        feature4 = float(request.POST.get('feature4'))
        feature5 = float(request.POST.get('feature5'))
        feature6 = float(request.POST.get('feature6'))
        feature7 = float(request.POST.get('feature7'))
        feature8 = float(request.POST.get('feature8'))

        #print(f"Theta: {theta}")
        #print(f"Mean: {mean}")
        #print(f"std: {std}")

        # Create a feature array, with 1 as the bias term
        features = np.array([1, feature1, feature2, feature3, feature4, feature5, feature6, feature7, feature8])
        #print("\nbefore normalize")
        #print(features)
        normalized_features = (features-mean)/std
        #print("\nAfter normalize:")
        #print(normalized_features)
        # Compute the predicted price using the theta values
        #predicted_price = np.dot(normalized_features, theta)
        predicted_price = np.array(normalized_features@theta)

        # Pass the result to the template for display
        template_result = loader.get_template('result.html')
        return HttpResponse(template_result.render({'predicted_price': predicted_price}, request))
    
    template_predict = loader.get_template('regression_page.html')
    return HttpResponse(template_predict.render())
  
def main(request):
  template = loader.get_template('main.html')
  return HttpResponse(template.render())