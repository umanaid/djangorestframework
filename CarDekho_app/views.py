from django.shortcuts import render
from .models import Carlist,Showroomlist,Review
from django.http import JsonResponse
from .api_file.serializers import CarSerializer,ShowroomSerializer,ReviewSerializers
from .api_file.permissions import AdminOrReadOnlyPermission, ReviewUserOrReadOnlypermission
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
#from rest_framework import mixins
from rest_framework import viewsets
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.authentication import BasicAuthentication,SessionAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser,DjangoModelPermissions
from rest_framework.exceptions import ValidationError
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.throttling import UserRateThrottle,AnonRateThrottle,ScopedRateThrottle
from .api_file.throttling import ReviewDetailThrottle, ReviewlistThrottle
from .api_file.pagination import Reviewlistpagination, Reviewlistlimitoffpag,Reviewlistcursorpag



# class ReviewCreate(generics.CreateAPIView):
#     serializer_class = ReviewSerializers
#     def get_queryset(self):
#         return Review.objects.all()
#     def perform_create(self, serializer):
#         pk = self.kwargs['pk']
#         showroom = Showroomlist.objects.get(pk=pk)
#         car = Carlist.objects.filter(showroom=showroom).first()
#         useredit = self.request.user
#         Review_queryset = Review.objects.filter(car=car,apiuser=useredit)
#         if Review_queryset.exists():
#             raise ValidationError("you have already reviewed this car")
#             serializer.save(car=car,apiuser=useredit)
#         if car is None:
#             raise serializers.ValidationError("No cars found in this showroom.")
#             serializer.save(car=car)  # ✅ Assign Carlist instance
class ReviewCreate(generics.CreateAPIView):
    serializer_class = ReviewSerializers

    def get_queryset(self):
        return Review.objects.all()

    def perform_create(self, serializer):
        pk = self.kwargs['pk']
        showroom = Showroomlist.objects.get(pk=pk)
        car = Carlist.objects.filter(showroom=showroom).first()
        useredit = self.request.user
        Review_queryset = Review.objects.filter(car=car, apiuser=useredit)

        if Review_queryset.exists():
            raise ValidationError("You have already reviewed this car.")

        if car is None:
            raise ValidationError("No cars found in this showroom.")

        # ✅ Save only if no ValidationErrors
        serializer.save(car=car, apiuser=useredit)


    # def perform_create(self, serializer):
    #     pk = self.kwargs['pk']
    #     cars = Showroomlist.objects.get(pk=pk)
    #     serializer.save(car=cars)




# class ReviewList(generics.ListAPIView):
#     #queryset = Review.objects.all()
#     serializer_class = ReviewSerializers
#     authentication_classes = [TokenAuthentication]
#     permission_classes = [AdminOrReadOnlyPermission]
#     def get_queryset(self):
#         pk = self.kwargs['pk']
#         return Review.objects.filter(car=pk)
class ReviewList(generics.ListAPIView):
    serializer_class = ReviewSerializers
    #permission_classes = [AdminOrReadOnlyPermission]
    # authentication_classes = [JWTAuthentication]
    #authentication_classes = [TokenAuthentication]

    # throttle_classes = [ReviewlistThrottle, AnonRateThrottle]
    #throttle_classes = [ScopedRateThrottle]
    #throttle_scope = 'review_list_scope'
    pagination_class = Reviewlistcursorpag

    #permission_classes = [IsAuthenticated]




    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(car__id=pk)  # ✅ Ensure `car__id=pk`



class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    authentication_classes = [TokenAuthentication]
    #throttle_classes = [ReviewDetailThrottle, AnonRateThrottle]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'review_detail_scope'


    #permission_classes = [AdminOrReadOnlyPermission]
    #permission_classes = [IsAuthenticated]





# class ReviewDetail(mixins.RetrieveModelMixin, generics.GenericAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializers
#     authentication_classes = [BasicAuthentication]
#     permission_classes = [DjangoModelPermissions]


#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)



# class Reviewlist(mixins.ListModelMixin,
#                  mixins.CreateModelMixin,
#                  generics.GenericAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializers

#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)

#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)

class showroom_Viewset(viewsets.ModelViewSet):
    queryset = Showroomlist.objects.all()
    serializer_class = ShowroomSerializer




# class showroom_Viewset(viewsets.ViewSet):   
#     def list(self, request):
#         queryset = Showroomlist.objects.all()
#         serializer = ShowroomSerializer(queryset, many=True)
#         return Response(serializer.data)
#     def get_serializer_context(self):
#         # Add the request to the context for HyperlinkedRelatedField
#         context = super().get_serializer_context()
#         context['request'] = self.request  # Pass the request object to the serializer context
#         return context

  


#     def retrieve(self, request, pk=None):
#         queryset = Showroomlist.objects.all()
#         user = get_object_or_404(queryset, pk=pk)
#         serializer = ShowroomSerializer(user)
#         return Response(serializer.data)


# class showroom_Viewset(viewsets.ViewSet):
#     """
#     Custom ViewSet for Showroomlist.
#     """

#     def get_serializer_context(self):
#         # This ensures that the request is passed in the context for the serializer.
#         context = super().get_serializer_context()
#         context['request'] = self.request  # Pass request in context
#         return context

#     def list(self, request):
#         """
#         List all showrooms.
#         """
#         queryset = Showroomlist.objects.all()
#         serializer = ShowroomSerializer(queryset, many=True, context={'request': request})  # Ensure request is passed here
#         return Response(serializer.data)

#     def retrieve(self, request, pk=None):
#         """
#         Retrieve a single showroom by ID.
#         """
#         queryset = Showroomlist.objects.all()
#         showroom = get_object_or_404(queryset, pk=pk)
#         serializer = ShowroomSerializer(showroom, context={'request': request})  # Ensure request is passed here
#         return Response(serializer.data)

#     def create(self,request):
#         serializer = ShowroomSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        


class showroom_view(APIView):
    # authentication_classes = [BasicAuthentication]
    # permission_classes = [IsAuthenticated]
    # #permission_classes = [AllowAny]
    #permission_classes = [IsAdminUser]
    #authentication_classes = [SessionAuthentication]
    #permission_classes = [IsAuthenticated]
    #permission_classes = [IsAdminUser]





    def get(self, request):
        showroom = Showroomlist.objects.all()
        serializer = ShowroomSerializer(showroom, many=True, context={'request': request})
        return Response(serializer.data)


    def post(self, request):
        serializer = ShowroomSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)


class showroom_Details(APIView):
    def get(self, request, pk):
        try:
            showroom = Showroomlist.objects.get(pk=pk)
        except Showroomlist.DoesNotExist:
            return Response({'Error': 'showroom not found'},status=status.HTTP_404_NOT_FOUND)

        serializer = ShowroomSerializer(showroom)
        return Response(serializer.data)
    def put(self,request,pk):
        showroom = Showroomlist.objects.get(pk=pk)
        serializer = ShowroomSerializer(showroom,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        showroom = Showroomlist.objects.get(pk=pk)
        showroom.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)






#from django.http import HttpResponse
#import json
# Create your views here.

#def car_list_view(request):
    #cars = Carlist.objects.all()
#     data = {
#         'cars': list(cars.values()),
#     }
#     data_json = json.dumps(data)
#     #return JsonResponse(data)
#     return HttpResponse(data_json, content_type = 'application/json')


# def car_detail_view(request,pk):
#     car = Carlist.objects.get(pk=pk)
#     data ={
#         'name':car.name,
#         'description':car.description,
#         'active':car.active
#     }
#     return JsonResponse(data)

@api_view(['GET', 'POST'])
def car_list_view(request):
    if request.method =='GET':
        car = Carlist.objects.all()
        serializer = CarSerializer(car, many=True)
        return Response(serializer.data)
    if request.method == 'POST':
        serializer = CarSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)

@api_view(['GET', 'PUT', 'DELETE'])
def car_detail_view(request,pk):
    if request.method == 'GET':
        try:
            car = Carlist.objects.get(pk=pk)
        except:
            return Response({'Error': 'car not found'},status=status.HTTP_404_NOT_FOUND)
        serializer = CarSerializer(car)
        return Response(serializer.data)

    if request.method == 'PUT':
        car = Carlist.objects.get(pk=pk)
        serializer = CarSerializer(car, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        

    if request.method =='DELETE':
        car = Carlist.objects.get(pk=pk)
        car.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


    


