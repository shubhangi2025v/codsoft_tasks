from django.shortcuts import render
from .forms import StudentForm
from .models import Student

def home(request):
    message = ""

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"].strip().lower()

            if Student.objects.filter(email__iexact=email).exists():
                message = "Duplicate Email! Record already exists."
            else:
                student = form.save(commit=False)
                student.email = email
                student.save()
                message = "Record Saved Successfully."

    form = StudentForm()
    students = Student.objects.all()

    return render(request, "home.html", {
        "form": form,
        "students": students,
        "message": message,
    })