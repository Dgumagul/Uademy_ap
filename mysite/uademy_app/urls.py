from django.urls import path, include
from .views import (UserProfileViewSet, CategoryViewSet, SubCategoryViewSet,
                    CourseViewSet, LessonViewSet, AssignmentViewSet, ExamViewSet,
                    QuestionViewSet, OptionViewSet, CertificateViewSet, ReviewViewSet)
from rest_framework import routers
router = routers.DefaultRouter()
router.register('user', UserProfileViewSet)
router.register('category', CategoryViewSet)
router.register('subcategory', SubCategoryViewSet)
router.register('course', CourseViewSet)
router.register('lesson', LessonViewSet)
router.register('assignment', AssignmentViewSet)
router.register('exam', ExamViewSet)
router.register('question', QuestionViewSet)
router.register('option', OptionViewSet)
router.register('certificate', CertificateViewSet)
router.register('review', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls))

]