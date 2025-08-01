
from django.shortcuts import render, redirect
from .models import TodoItem
from .forms import TodoItemForm # Import the form you created

def home(request):
    if request.method == 'POST':
        form = TodoItemForm(request.POST) # Create a form instance with submitted data
        if form.is_valid():
            task_text = form.cleaned_data['message'] # Get the validated data
            TodoItem.objects.create(title=task_text)
            return redirect('blog-home')
    else:
        form = TodoItemForm() # Create an empty form for a GET request

    tasks = TodoItem.objects.all().order_by('-created_at')
    context = {
        'tasks': tasks,
        'form': form, # Pass the form to the template
    }

    return render(request, 'blog/home.html', context)
def about(request):
    return render(request, 'blog/about.html')