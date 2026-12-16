from django.urls import path
from .api_views import EmployeeDetailAPI, EmployeeListCreateAPIView

urlpatterns = [
    path(
        'employees/',
        EmployeeListCreateAPIView.as_view(),
        name='api_employee_list',
    ),
    path(
        'employees/<int:pk>/',
        EmployeeDetailAPI.as_view(),
        name='api_employee_detail',
    ),
]

