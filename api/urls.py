from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register('employees', views.EmployeeModelViewset, basename='employee')

urlpatterns = [
    # students app api endpoints
    path('students/', views.studentsView, name='students'),
    path('students/<str:student_id>/', views.studentDetailView, name='student_detail'),
    path('students/<str:student_id>/update/', views.studentDetailView, name='student_detail'),
    path('students/<str:student_id>/delete/', views.studentDetailView, name='student_delete'),

    # employees app api endpoints
    # path('employees/'<str:p, views.EmployeeListAPIView.as_view(), name='employees'),
    # path('employees/create/', views.EmployeeCreateAPIView.as_view(), name='employees'),
    # path('employees/k>/', views.EmployeeDetailAPIView.as_view(), name='employee_detail'),

    # blogs app api endpoints
    path('blogs/', views.BlogsView.as_view(), name='blogs'),
    path('comments/', views.CommentView.as_view(), name='comments'),
    path('blogs/<str:pk>/', views.BlogsDetailView.as_view(), name='blog_detail'),
    path('comments/<str:pk>/', views.CommentDetailView.as_view(), name='comment_detail'),

    # Employees using Router
    path('', include(router.urls))
]