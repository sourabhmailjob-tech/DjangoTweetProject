from django.shortcuts import render

# Create your views here.

'''
Creating view to test our application oif it is running 
or not
'''
def index(request):
    return render(request, 'index.html')

