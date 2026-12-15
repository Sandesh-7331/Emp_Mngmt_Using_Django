from django.urls import path
from .views import *
urlpatterns = [
    path(
        '',
        EmployeeListView.as_view(),
        name='employee_list'
    ),
    path(
        'add/',
        EmployeeCreateView.as_view(),
        name='employee_add'
    ),
    path(
        'edit/<init:pk>/',
        EmployeeUpdateView.as_view(),
        name='employee_edit'
    ),
    path(
        'delete/<init:pk>/',
        EmployeeDeleteView.as_view(),
        name='employee_delete'
    ),
]