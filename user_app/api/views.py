
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from user_app.api.serializers import RegisterSerializer
# from rest_framework.authtoken.models import Token



# # @api_view(['POST',])
# # def registration_view(request):
# #     if request.method == 'POST':
# #         serializer = RegisterSerializer(data=request.data)
# #         if serializer.is_valid():
# #             serializer.save()
# #             return Response(serializer.data)
# @api_view(['POST'])
# def register(request):
#     if request.method == 'POST':
#         serializer = Register
#         Serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # ✅ Add a default return statement
#     return Response({'error': 'Invalid request'}, status=status.HTTP_400_BAD_REQUEST)
# from rest_framework.decorators import api_view, authentication_classes
# from rest_framework.response import Response
# from user_app.api.serializers import RegisterSerializer
# from rest_framework import status  # ✅ Import status module
# from rest_framework.authentication import TokenAuthentication

# @api_view(['POST',])
# @authentication_classes([TokenAuthentication])

# def logout_view(request):
#     if request.method == 'POST':
#         request.user.auth_token.delete()
#         return Response(status=status.Http_200_ok)

# @api_view(['POST'])
# def register(request):
#     if request.method == 'POST':
#         serializer = RegisterSerializer(data=request.data)  # ✅ Fixed incorrect split
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     # ✅ Ensure all paths return a response
#     return Response({'error': 'Invalid request'}, status=status.HTTP_400_BAD_REQUEST)
from rest_framework.decorators import api_view, authentication_classes
from rest_framework.response import Response
from user_app.api.serializers import RegisterSerializer
from rest_framework import status  # ✅ Import status module
from rest_framework.authentication import TokenAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
def logout_view(request):
    if request.method == 'POST':
        request.user.auth_token.delete()
        return Response(status=status.HTTP_200_OK)  # ✅ Fixed the typo

@api_view(['POST'])
def register(request):
    if request.method == 'POST':
        serializer = RegisterSerializer(data=request.data)
        data = {}

        if serializer.is_valid():
            account = serializer.save()
            data['username'] = account.username
            data['email'] = account.email
            refresh = RefreshToken.for_user(account)
            data['token'] = {
                                'refresh' : str(refresh),
                                'access' : str(refresh.access_token),
                            }

            # token = Token.objects.get(user=account).key
            # data['token'] = token
              
        else:
            data = serializer.errors
        return Response(data,status=status.HTTP_201_CREATED)

    #         return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
    #     else:
    #         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # return Response({'error': 'Invalid request'}, status=status.HTTP_400_BAD_REQUEST)


