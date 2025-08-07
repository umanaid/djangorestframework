# from django.urls import path,include
# from rest_framework.routers import DefaultRouter
# from .views import showroom_Viewset,ReviewCreate,ReviewList,ReviewDetail
# from . import views

# router = DefaultRouter()
# router.register(r'showroom', showroom_Viewset, basename='showroom')

# # router = DefaultRouter()
# # router.register('showroom',views.ShowroomViewSet, basename='showroom')


# urlpatterns =[
#     path('list', views.car_list_view, name='car_list'),
#     path('<int:pk>', views.car_detail_view,name='car_detail'),
#     path('',include(router.urls)),
#     # path('showroom',views.showroom_view.as_view(),name = 'showroom_view'),
#     # path('showroom/<int:pk>',views.showroom_Details.as_view(),name='showroom_details'),
#     # path('review',views.Reviewlist.as_view(),name='review_list'),
#     # path('review/<int:pk>',views.ReviewDetail.as_view(),name='review_detail')
#     path('showroom/<int:pk>/review/create/', ReviewCreate.as_view(), name='review_create'),
#     path('showroom/<int:pk>/review/', ReviewList.as_view(), name='review_list'),
#     path('showroom/review/<int:pk>/', ReviewDetail.as_view(), name='review_detail'),





# ]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import showroom_Viewset, ReviewCreate, ReviewList, ReviewDetail
from . import views

router = DefaultRouter()
router.register(r'showroom', showroom_Viewset, basename='showroom')

# urlpatterns = [
#     path('list/', views.car_list_view, name='car_list'),
#     path('<int:pk>/', views.car_detail_view, name='car_detail'),
#     path('', include(router.urls)),  # Includes showroom ViewSet

#     # 🚀 Move Review URLs Outside of the ViewSet Conflict
#     path('reviews/<int:pk>/create/', ReviewCreate.as_view(), name='review_create'),
#     path('reviews/<int:pk>/', ReviewList.as_view(), name='review_list'),
#     path('reviews/detail/<int:pk>/', ReviewDetail.as_view(), name='review_detail'),
# ]
urlpatterns = [
    path('list/', views.car_list_view, name='car_list'),
    path('<int:pk>/', views.car_detail_view, name='car_detail'),
    path('', include(router.urls)),  # Includes showroom ViewSet

    # ✅ Correct Order for Review Endpoints
    path('reviews/detail/<int:pk>/', ReviewDetail.as_view(), name='review_detail'),
    path('reviews/<int:pk>/create/', ReviewCreate.as_view(), name='review_create'),
    path('reviews/<int:pk>/', ReviewList.as_view(), name='review_list'),
]
