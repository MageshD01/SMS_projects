from django.urls import path
from .views import *

urlpatterns = [
    path('', login_view, name='login'),
    path('signup/', signup_view, name='signup'),
    path('home/', home, name='home'),

    path('student/add/', student_form, name='student_form'),
    path('student/list/', student_list, name='student_list'),
    path('student/details/<int:id>/', student_detail, name='student_detail'),
    path('student/edit/<int:id>/', student_edit, name='student_edit'),
    path('student/delete/<int:id>/', student_delete, name='student_delete'),

    path('logout/', logout_user, name='logout'),

    # API
    path('api/login/', api_login, name='api_login'),
]
