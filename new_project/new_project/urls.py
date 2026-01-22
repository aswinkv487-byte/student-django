
from django.contrib import admin
from django.urls import path
from members import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/all/',views.StudentListView.as_view(),name='stud-list'),
    path('student/create/',views.StudentCreateView.as_view(),name='stud-create'),
    path('student/<int:pk>/',views.StudentDetailView.as_view(),name='stud-detail'),
    path('student/<int:pk>/remove/',views.StudentDeleteView.as_view(),name='stud-delete'),
    path('student/<int:pk>/edit/',views.StudentUpdateView.as_view(),name='stud-edit')
]
