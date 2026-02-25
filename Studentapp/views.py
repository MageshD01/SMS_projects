from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student


# ---------------- HOME ----------------
@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')


# ---------------- SIGNUP ----------------
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if username and password:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            return redirect('login')

    return render(request, 'signup.html')


# ---------------- LOGIN (HTML) ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


# ---------------- API LOGIN ----------------
@csrf_exempt
@api_view(['POST'])
def api_login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({"error": "Username and Password required"}, status=400)

    user = authenticate(username=username, password=password)

    if user:
        return Response({"message": "Login successful"})
    else:
        return Response({"error": "Invalid credentials"}, status=400)


# ---------------- ADD STUDENT ----------------
@login_required(login_url='login')
def student_form(request):

    if request.method == "POST":
        course = request.POST.get('course')

        # Prevent NULL error
        if not course:
            return render(request, 'student_form.html',
                          {'error': "Course is required"})

        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            course=course,
            age=request.POST.get('age'),
            gender=request.POST.get('gender'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            pincode=request.POST.get('pincode')
        )
        return redirect('student_list')

    return render(request, 'student_form.html')


# ---------------- LIST ----------------
@login_required(login_url='login')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# ---------------- EDIT ----------------
@login_required(login_url='login')
def student_edit(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        course = request.POST.get('course')

        if not course:
            return render(request, 'student_edit.html',
                          {'student': student,
                           'error': "Course is required"})

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.course = course
        student.age = request.POST.get('age')
        student.gender = request.POST.get('gender')
        student.address = request.POST.get('address')
        student.city = request.POST.get('city')
        student.state = request.POST.get('state')
        student.pincode = request.POST.get('pincode')

        student.save()
        return redirect('student_list')

    return render(request, 'student_edit.html', {'student': student})


# ---------------- DETAILS ----------------
@login_required(login_url='login')
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'student_fd.html', {'student': student})


# ---------------- DELETE ----------------
@login_required(login_url='login')
def student_delete(request, id):

    if request.method == "POST":
        student = get_object_or_404(Student, id=id)
        student.delete()
        return redirect('student_list')

    return redirect('student_list')


#-----------------SEARCH----------------

@login_required(login_url='login')
def student_list(request):
    query = request.GET.get('q')  # search value

    if query:
        students = Student.objects.filter(
            name__icontains=query
        ) | Student.objects.filter(
            email__icontains=query
        ) | Student.objects.filter(
            course__icontains=query
        )
    else:
        students = Student.objects.all()

    return render(request, 'student_list.html', {
        'students': students,
        'query': query
    })



# ---------------- LOGOUT ----------------
def logout_user(request):
    logout(request)
    return redirect('login')
