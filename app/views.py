from django.shortcuts import render, get_object_or_404, redirect
from .models import  Course, Module, Topic, Teacher, Testimonial, BlogPost, Subject
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required



# -------------------------
# Home page
# -------------------------
def home_view(request):
    courses = Course.objects.all()
    teachers = Teacher.objects.all()
    testimonials = Testimonial.objects.all()
    posts = BlogPost.objects.all()
    subjects = Subject.objects.all()  

    return render(request, 'app/index.html', {
        'courses': courses,
        'teachers': teachers,
        'testimonials': testimonials,
        'posts': posts,
        'subjects': subjects,  
    })


# -------------------------
# About page
# -------------------------
def about_view(request):
    return render(request, 'app/about.html')

# -------------------------
# Contact page
# -------------------------
def contact_view(request):
    return render(request, 'app/contact.html')

# -------------------------
# Teacher page
# -------------------------
def teacher_view(request):
    teachers = Teacher.objects.all()  
    return render(request, 'app/teacher.html', {'teachers': teachers})

# -------------------------     
# All courses page
# -------------------------
def all_courses_view(request):
    courses = Course.objects.all()
    return render(request, 'app/course_list.html', {'courses': courses})



def course_detail_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    modules = course.modules.all()
    return render(request, 'app/course_detail.html', {'course': course, 'modules': modules})


def module_detail_view(request, module_id, topic_id=None):
    module = get_object_or_404(Module, id=module_id)
    topics = module.topics.all().order_by('order')

    if topic_id:
        selected_topic = get_object_or_404(Topic, id=topic_id, module=module)
    elif topics.exists():
        selected_topic = topics.first()
    else:
        selected_topic = None

    return render(request, 'app/module_detail.html', {
        'module': module,
        'topics': topics,
        'selected_topic': selected_topic,
    })



def topic_detail_view(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    return render(request, 'app/topic_detail.html', {'topic': topic})





def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created! You can now log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'app/register.html', {'form': form})




def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('app:index') 
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'app/login.html')






@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('app:index')



def subject_detail(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    courses = subject.courses.all() 
    return render(request, 'app/course_list.html', {
        'subject': subject, 
        'courses': courses
    })