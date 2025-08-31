from django.shortcuts import render ,redirect ,get_object_or_404
from .models import My_model
# Create your views here.

def page1_web(request):
    return render (request , "page1/page1.html")

def page2_web (request):
    x = My_model.objects.all()
    return render (request , "page1/page2.html" , {"x" : x })

def page3_web(request):
    if request.method == "POST":
        name = request.POST.get("name" , "").strip() 
        info = request.POST.get("info" , "").strip() 
        vaziat = request.POST.get("vaziat") == "on"
        
        if name or info :
            My_model.objects.create(name = name , info = info , vaziat = vaziat)
    return render (request , "page1/page3.html")

def delete_task(request , task_id):
    task = get_object_or_404(My_model , id = task_id)
    task.delete()
    return redirect ("page2")
