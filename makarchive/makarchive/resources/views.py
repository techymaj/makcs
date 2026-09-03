from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'resources/resources.html')

def resource_detail(request, pk):
    return render(request, 'resources/resource_detail.html', {'pk': pk})