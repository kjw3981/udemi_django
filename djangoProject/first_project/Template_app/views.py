from django.shortcuts import render

# Create your views here.
def index(request):
    a = dict()
    a["word"] = "halo"
    return render(request, 'index.html', a)

def home(request):
    a = {
        "word" : "apple",
        "cars" : ['nbox', 'honda'],
        "Dictfluts" : {
            "apple" : "red",
            "banana" : "yellow",
            "orange" : "orange"
        }
        
   }
    return render(request, 'home.html', a)

def sample(request):
    a = dict()
    a["word"] = "halo"
    return render(request,  'sample.html', a)