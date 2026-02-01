from django.contrib import admin
from django.urls import path , include
from front import views
from rest_framework.routers import DefaultRouter
# from .views import Render_student

router = DefaultRouter()
router.register('studentapi' , views.StudentModelViewSet)

urlpatterns = [
    # path('' , views.studed.as_view()),
    # path('<int:id>/' , views.Render_student),
    path('' , include(router.urls)),
]