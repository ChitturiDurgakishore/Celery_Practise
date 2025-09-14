from django.shortcuts import render
from TestCeleryApp.tasks import add,mul
from celery.result import AsyncResult
# Create your views here.
# Using delay method to call the task
def index(request):
    resultTask = add.delay(10, 30)
    return render(request, 'TestCeleryApp/home.html', {'id': resultTask.id})


# Using apply_async method to call the task
def about(request):
    result=mul.apply_async((10,30),countdown=10)
    print(result)
    return render(request, 'TestCeleryApp/about.html')

def contact(request):
    return render(request, 'TestCeleryApp/contact.html')

def get_result(request, task_id):
    task_result = AsyncResult(task_id)
    return render(
        request,
        "TestCeleryApp/show_result.html",
        {"task_id": task_id, "status": task_result.status, "result": task_result.result},
    )