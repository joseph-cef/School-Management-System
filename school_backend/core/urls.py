from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'classes', views.ClassViewSet)
router.register(r'subjects', views.SubjectViewSet)
router.register(r'class-subjects', views.ClassSubjectViewSet)
router.register(r'courses', views.CourseViewSet)
router.register(r'assignments', views.AssignmentViewSet)
router.register(r'assignment-submissions', views.AssignmentSubmissionViewSet)
router.register(r'grades', views.GradeViewSet)
router.register(r'announcements', views.AnnouncementViewSet)

urlpatterns = [
    path('', include(router.urls)),
]