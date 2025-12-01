from django.urls import path
from . import views

app_name = 'app'

urlpatterns = [
    path('', views.home_view, name='index'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('teacher/', views.teacher_view, name='teacher'),
    path('courses/', views.all_courses_view, name='course'),
    path('course/<int:course_id>/', views.course_detail_view, name='course_detail'),
    path('module/<int:module_id>/', views.module_detail_view, name='module_detail'),
    path('module/<int:module_id>/<int:topic_id>/', views.module_detail_view, name='module_detail_topic'),
    path('topic/<int:topic_id>/', views.topic_detail_view, name='topic_detail'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('subject/<int:pk>/', views.subject_detail, name='subject_detail'),



]
