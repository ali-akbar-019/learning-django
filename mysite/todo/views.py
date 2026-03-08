from django.shortcuts import render,redirect
from django.http import HttpResponse, HttpResponseNotAllowed
from .forms import PersonForm, TodoForm
from .models import Todo, Person
# Create your views here.
def hello_world_view(request):
    return HttpResponse("Hello world")

def hello_python_view(request):
    return HttpResponse("Hello python")

def hello_html_view(request):
    return render(request,'todo/hello.html')


def hello_path(request, name):
    return HttpResponse(f"Hello {name}")

def hello_query(request):
    return HttpResponse(f"Your query was {request.GET.get("q")}")

def special_vew(request):
    return redirect('hello_html')

def post_example(request):
    if(request.method == "POST"):
        form = PersonForm(request.POST)
        if(form.is_valid()):
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']
            return HttpResponse(f"You posted: {name}, {age}, {job}")
    else:
        return HttpResponseNotAllowed('POST');

def submit_example(request):
    return render(request, 'todo/submit.html')

def submit_django_form(request):
    form = PersonForm()
    return render(request, 'todo/submit_django_form.html', {'form': form})

def template_view(request):
    context={
        "name": "ali",
        "age": 30,
        "skills": ["SQL", "MERN", "DJANGO"]
    }
    return render(request, 'todo/templated_demo.html' , context)


def todos_view(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Todo successfully created")
    else:
        form = TodoForm()

    todos = Todo.objects.all()

    return render(request, 'todo/todos.html', {
        'form': form,
        'todos': todos
    })

def person_details_view(request, person_id):
    person = Person.objects.filter(id=person_id).first()
    return render(request, 'todo/person_details.html', {'person': person})

def delete_todo(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    if todo:
        todo.delete()
    return HttpResponse('Todo Successfully deleted')

def toggel_todo_done(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    todo.done = not todo.done
    todo.save()
    return HttpResponse('Todo toggled Successfully')