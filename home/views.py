from django.http import HttpResponse
def home(request):
    return HttpResponse("welcome to my Django website")
def about(request):
    return HttpResponse("this is about page")
def contact(request):
    return HttpResponse("this is contact page")