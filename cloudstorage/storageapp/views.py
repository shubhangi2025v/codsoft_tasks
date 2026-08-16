from django.shortcuts import render, redirect, get_object_or_404
from .forms import FileUploadForm
from .models import File

def home(request):
    files = File.objects.all()

    if request.method == "POST":
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = FileUploadForm()

    return render(request, "home.html", {
        "form": form,
        "files": files
    })


def delete_file(request, pk):
    file = get_object_or_404(File, pk=pk)
    file.file.delete()
    file.delete()
    return redirect("home")
